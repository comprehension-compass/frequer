"""Example sentences for a review queue: candidate lines by surface form in the re-streamed sample, each
confirmed by the runtime (the production sentence stage must file that lemma in that sentence).

    python examples.py <config.json> <queue.tsv> [--actions pending] [--only a,b | --only-file F] [--notes F]

Run from the pinned Honeyeater backend (PYTHONPATH as for route.py). Queue: routed.tsv lemmas with one of
``--actions`` within the window, or exactly the ``--only`` / ``--only-file`` lemmas (one per line: screen.py's
candidates.txt, audit.py's sample). ``--notes`` (screen.py's candidates.tsv) puts the screeners' notes in the
flags column. Output: a queue TSV (common.QUEUE_COLUMNS; up to 3 examples per lemma). Check the share of lemmas
with an example: under ~85 % means the sample is too small or the forms do not match.
"""

from __future__ import annotations

import argparse
import bisect
import gzip
import json
import re
import unicodedata
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

from common import REMOVED_COLUMNS, load, read_tsv, routed_rows, write_queue

from frequer.config import load_manifest
from frequer.runtime import Runtime

# A letter of a word: \w leaves out the combining marks, which ne's vowel signs are.
MARKS = "".join(c for c in map(chr, range(0x300, 0x3000)) if unicodedata.category(c)[0] == "M")
LETTER = rf"[\w{MARKS}]"
WORD = re.compile(LETTER + "+")
ap = argparse.ArgumentParser()
ap.add_argument("config")
ap.add_argument("out")
ap.add_argument("--actions", default="pending")
ap.add_argument("--only")
ap.add_argument("--only-file", type=Path)
ap.add_argument("--notes", type=Path)
args = ap.parse_args()
cfg = load(args.config)
actions = set(args.actions.split(","))
only = set(args.only.split(",")) if args.only else None
if args.only_file:
    only = {line.strip() for line in args.only_file.read_text(encoding="utf-8").splitlines() if line.strip()}
notes = {r["lemma"]: r["notes"] for r in read_tsv(args.notes, ("lemma", "screeners", "notes"))} if args.notes else {}
queue = []
for rank, lemma, action, freq, pos, forms, flags, kept in routed_rows(cfg):
    if (lemma in only) if only else (action in actions and int(kept) <= cfg["window"]):
        queue.append({"rank": int(rank), "lemma": lemma, "freq": int(freq), "pos": pos,
                      "forms": json.loads(forms),
                      "flags": f"screeners: {notes[lemma]}" if lemma in notes else flags, "action": action})
if only:  # a merged lemma is not in routed.tsv; removed.tsv has it (screen.py --pool removed)
    routed = {q["lemma"] for q in queue}
    for r in read_tsv(cfg["work"] / "removed.tsv", REMOVED_COLUMNS) if (cfg["work"] / "removed.tsv").exists() else ():
        if r["lemma"] in only - routed:
            flags = f"screeners: {notes[r['lemma']]}" if r["lemma"] in notes else r["reason"]
            queue.append({"rank": 0, "lemma": r["lemma"], "freq": int(r["freq"]), "pos": r["pos"],
                          "forms": json.loads(r["forms"]), "flags": flags, "action": r["how"]})


def written_as(form: str) -> re.Pattern[str]:
    """The form as a whole word; a combination's tokens may be apart or joined (ne "को रूप मा" is written "को रूपमा")."""
    return re.compile(rf"(?<!{LETTER})" + " ?".join(map(re.escape, form.split(" "))) + rf"(?!{LETTER})")


def sample_lines() -> Iterator[tuple[str, str]]:
    """``(document, line)`` over the cleaned sample."""
    for p in sorted((cfg["work"] / "sample/work").glob("*.tsv.gz")):
        with gzip.open(p, "rt", encoding="utf-8") as fp:
            for raw in fp:
                doc, _part, text = raw.rstrip("\n").split("\t", 2)
                yield f"{p.name}:{doc}", text


# A language that lower-cases its forms (de) must be searched in lower case too, or a capitalised noun never matches.
lower = load_manifest(cfg["lang"]).language.lowercase_forms
# Config "example_lines" and "example_chars" bound the work of a long queue: candidate lines per lemma, each from a
# different document, and the longest line taken.
MAX_LINES, MAX_CHARS = int(cfg.get("example_lines", 12)), int(cfg.get("example_chars", 300))
cand: dict[int, set[str]] = defaultdict(set)
lines: dict[int, str] = {}


def add(li: int, line: str, lemma: str) -> None:
    lines[li] = line
    cand[li].add(lemma)


if cfg.get("join", " "):
    # Words are separated by spaces: match whole words only (a short word is inside many others), in one pass that
    # keeps only the candidate lines.
    by_word: dict[str, list[tuple[re.Pattern[str], str]]] = defaultdict(list)  # first word -> (form, lemma)
    for q in queue:
        for form in q["forms"]:
            parts = form.split(" ")
            written = written_as(form)
            for key in {"".join(parts[:n]) for n in range(1, len(parts) + 1)}:  # the first word, as it may be written
                if hit := WORD.search(key):
                    by_word[hit.group()].append((written, q["lemma"]))
    from_docs: dict[str, set[str]] = defaultdict(set)
    for li, (doc, line) in enumerate(sample_lines()):
        if len(line) > MAX_CHARS:
            continue
        searched = line.lower() if lower else line
        for word in set(WORD.findall(searched)) & by_word.keys():
            for written, lemma in by_word[word]:
                if len(from_docs[lemma]) < MAX_LINES and doc not in from_docs[lemma] and written.search(searched):
                    from_docs[lemma].add(doc)
                    add(li, line, lemma)
else:
    docs, texts = map(list, zip(*sample_lines(), strict=True))
    text = "\n".join(texts)
    text = text.lower() if lower else text
    starts, at = [], 0
    for ln in texts:
        starts.append(at)
        at += len(ln) + 1
    for q in queue:
        seen, n = set(), 0
        for form in sorted(q["forms"], key=lambda f: -q["forms"][f]):
            f = form.replace(" ", "")
            i = text.find(f)
            while i >= 0 and n < MAX_LINES:
                li = bisect.bisect_right(starts, i) - 1
                if docs[li] not in seen and len(texts[li]) <= MAX_CHARS:
                    seen.add(docs[li])
                    add(li, texts[li], q["lemma"])
                    n += 1
                i = text.find(f, starts[li] + len(texts[li]) + 1) if li + 1 < len(starts) else -1
rt = Runtime(load_manifest(cfg["lang"]).language, lemma_dir=Path(cfg["lemma_dir"]), wheel=Path(cfg["wheel"]))
found: dict[str, list[str]] = defaultdict(list)
for li, sent in rt.sentences_many((li, lines[li]) for li in sorted(cand)):
    got = {rt.key(o.lemma, o.kind) for o in sent.occurrences}
    for lemma in cand[li] & got:
        s = cfg.get("join", " ").join(sent.words)  # "" for a language written without spaces (ja)
        if len(found[lemma]) < 3 and s not in found[lemma]:
            found[lemma].append(s[:160])
for q in queue:
    q["examples"] = found.get(q["lemma"], [])
write_queue(Path(args.out), queue)
print(f"queue {len(queue)}; with examples {sum(1 for q in queue if q['examples'])}")
