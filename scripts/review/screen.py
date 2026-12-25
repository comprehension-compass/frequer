"""Screening: two independent screeners list candidates for the full protocol (README §Triage, §Institutions).

    python screen.py <config.json> <name> [--pool keep|every|removed|drops] [--prompt FILE] [--from N] [--to N]
                     [--skip-read NAME ...]

``--pool keep`` (default): the unflagged keeps (action keep, no flags) within the window, positions --from..--to
(default the whole window), screened with config ``screener``: anything either screener lists is a suspect.
``--pool every``: every entry of the list within the positions, flagged, reviewed or not, the release's own entries
included and marked (docs/JUNK-CHECK.md: the check of a finished list reads every entry).
``--pool removed``: every row of ``removed.tsv`` (``route.py``), screened with ``prompts/common/removed-screen.md``:
list what today's rules would keep.
``--pool drops``: every review-drop and automatic propn-drop among the ranked lemmas that fill the window,
screened with config ``institutions_screen`` (positive selection: list what might be a famous institution).

Batches of 250 (lemma, POS, top written forms; no examples) go to screeners A and B. The release's own entries
(units, homograph keys, learnable names) are left out of the ``keep`` pool: screeners flag them, but they are not
junk. Writes <work>/<name>/{A,B}/batch-NNN.txt, candidates.tsv (lemma, screeners, notes) and candidates.txt
(one lemma per line, for ``examples.py --only-file``); input.txt lists what was read, so a later screen can
``--skip-read`` it and read only the new arrivals. Read a sample of candidates.tsv before reviewing them.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import (
    KEPT,
    PROMPTS,
    REMOVED_COLUMNS,
    claude,
    learnable_names,
    load,
    read_tsv,
    release_entry,
    routed_rows,
    write_tsv,
    written_together,
)

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("config")
ap.add_argument("name")
ap.add_argument("--pool", choices=("keep", "every", "removed", "drops"), default="keep")
ap.add_argument("--prompt")
ap.add_argument("--from", dest="lo", type=int, default=0, help="first kept position (exclusive)")
ap.add_argument("--to", dest="hi", type=int, help="last kept position (default: the window)")
ap.add_argument("--skip-read", nargs="+", default=[], metavar="NAME", help="leave out what these screens read")
args = ap.parse_args()
cfg = load(args.config)
hi = args.hi or cfg["window"]
out = cfg["work"] / args.name
key = "institutions_screen" if args.pool == "drops" else "screener"
if args.pool == "removed" and not args.prompt:
    args.prompt = PROMPTS / "common" / "removed-screen.md"
if not args.prompt and key not in cfg:
    raise SystemExit(f"config has no {key!r} prompt; pass --prompt")
PROMPT = Path(args.prompt or cfg[key]).read_text(encoding="utf-8").replace(
    "{language}", cfg["language_name"])
names, units = learnable_names(cfg), written_together(cfg)
items, left_out = [], Counter()
if args.pool == "removed":
    for r in read_tsv(cfg["work"] / "removed.tsv", REMOVED_COLUMNS):
        gone = f"merged into {r['into']}" if r["into"] else r["how"]
        items.append(f"{r['lemma']}\t{r['pos']}\t{', '.join(list(json.loads(r['forms']))[:3])}\t{gone}")
for _rank, lemma, action, _freq, pos, forms, flags, kept in routed_rows(cfg) if args.pool != "removed" else ():
    position = int(kept)
    if action in KEPT and position > hi:
        break
    wanted = {"keep": action == "keep" and not flags and position > args.lo,
              "every": action in KEPT and position > args.lo,
              "drops": action in ("review-drop", "propn-drop")}[args.pool]
    if not wanted:
        continue
    why = release_entry(lemma, names, units) if args.pool == "keep" else None
    if why:
        left_out[why] += 1
        continue
    written = ", ".join(f.replace(" ", cfg.get("join", " ")) for f in list(json.loads(forms))[:3])
    own = release_entry(lemma, names, units) if args.pool == "every" else None
    items.append(f"{lemma}\t{pos}\t{written}" + (f"\t({own})" if own else ""))
read = {x for name in args.skip_read for x in (cfg["work"] / name / "input.txt").read_text(encoding="utf-8").splitlines()}
items = [x for x in items if x.split("\t")[0] not in read]
listing = "".join(x.split("\t")[0] + "\n" for x in items)
if (out / "input.txt").exists() and (out / "input.txt").read_text(encoding="utf-8") != listing:
    raise SystemExit(f"{out} already read a different list (its answers are cached): use a new name")
out.mkdir(parents=True, exist_ok=True)
(out / "input.txt").write_text(listing, encoding="utf-8")
batches = [items[i:i + 250] for i in range(0, len(items), 250)]
known = {x.split("\t")[0] for x in items}
jobs = [(w, i) for i in range(len(batches)) for w in ("A", "B")]
with ThreadPoolExecutor(cfg["parallel"]) as ex:
    res = list(ex.map(lambda j: claude(cfg, cfg["reviewer_model"], PROMPT + "\n\n" + "\n".join(batches[j[1]]),
                                       out / j[0] / f"batch-{j[1]:03d}.txt"), jobs))
failed = [f"{w}{i}" for (w, i), text in zip(jobs, res, strict=True) if not text]
seen: Counter[str] = Counter()
notes: dict[str, list[str]] = defaultdict(list)
for text in res:
    for line in text.splitlines():
        parts = line.strip().strip("`").replace("\\t", "\t").split("\t")  # some answers spell the tab out
        if parts[0].strip() in known:
            seen[parts[0].strip()] += 1
            if len(parts) > 1 and parts[1].strip():
                notes[parts[0].strip()].append(parts[1].strip())
order = [x.split("\t")[0] for x in items if x.split("\t")[0] in seen]
write_tsv(out / "candidates.tsv", ("lemma", "screeners", "notes"),
          ({"lemma": k, "screeners": seen[k], "notes": " / ".join(notes[k])} for k in order))
(out / "candidates.txt").write_text("".join(f"{k}\n" for k in order), encoding="utf-8")
print(json.dumps({"pool": args.pool, "screened": len(items), "batches": len(batches), "failed_batches": failed,
                  "candidates": len(order), "both": sum(1 for k in order if seen[k] >= 2),
                  "left_out_release_entries": dict(left_out)}, ensure_ascii=False, indent=1))
if failed:
    print("some screener calls failed: rerun (finished calls are cached) before using candidates.txt")
