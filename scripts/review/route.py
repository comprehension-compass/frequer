"""Merge the counts once (cached), apply frequer's filters, write routed.tsv, units.txt and removed.tsv (no snapshot).

removed.tsv holds every lemma the model wrote that is not on the list and is at least as frequent as the last word
on it: what happened to it, where its count went and why. Copy the final one to ``full/<lang>/removed.tsv``.

Run from the pinned Honeyeater backend with frequer and the lemma site on PYTHONPATH:
    python route.py <config.json>
"""

from __future__ import annotations

import copy
import json
import pickle
import sys
from collections import Counter
from pathlib import Path

from common import REMOVED_COLUMNS, load, write_tsv

from frequer import combos, filters, snapshot
from frequer.config import load_manifest
from frequer.merge import merge_counts

KEPT = ("keep", "review-keep", "pending", "pending-names")
cfg = load(sys.argv[1])
work: Path = cfg["work"]
m = load_manifest(cfg["lang"])
cache = work / "merged.pkl"
if cache.exists():
    result = pickle.loads(cache.read_bytes())
else:
    result = merge_counts(Path(cfg["counts"]), m.parts, m.language.top_n * 4)
    cache.write_bytes(pickle.dumps(result))
merged = copy.deepcopy(result.merged)
weights = {s.name: s.weight for s in m.sources}
flt = filters.apply(m, merged, weights, "frequency", Path(cfg["reference"]),
                    cooc=Path(cfg["counts"]).parent / combos.MERGED)  # propn_usage reads it
with (work / "routed.tsv").open("w", encoding="utf-8") as fp:
    fp.write("# rank\tlemma\taction\tfreq\tpos\tforms\tflags\tkept_position\n")
    kept = 0
    for r in flt.routed:
        st = merged.lemmas[r.lemma]
        kept += r.action in KEPT
        fp.write(f"{r.rank}\t{r.lemma}\t{r.action}\t{st.freq}\t{snapshot.majority(st.pos, 'X')}\t"
                 f"{json.dumps(dict(st.forms.most_common(5)), ensure_ascii=False)}\t"
                 + "; ".join(f"{a}: {b}" for a, b in r.flags) + f"\t{kept}\n")
(work / "units.txt").write_text("".join(
    f"{r.lemma}\n" for r in flt.routed if " " not in r.lemma and snapshot.unit_kind(merged.lemmas[r.lemma].kinds)),
    encoding="utf-8")
window = []
for r in flt.routed:
    if sum(x.action in KEPT for x in window) >= cfg["window"]:
        break
    window.append(r)
raw = result.merged.lemmas  # before the merges, as the model wrote it
reasons = flt.review.decisions if flt.review else {}
gone = [(x.source, "merged", x.target, reasons.get(x.source, ("", x.evidence))[1] or x.evidence) for x in flt.merges]
gone += [(x.lemma, "excluded", "", f"{x.cls}: {x.reason}") for x in flt.excluded]
gone += [(r.lemma, r.action, "", reasons.get(r.lemma, ("", ""))[1] or "; ".join(f"{a}: {b}" for a, b in r.flags)
          or (flt.flags.propn_drop.get(r.lemma, "") if flt.flags else ""))
         for r in flt.routed if r.action not in KEPT]
last = [r for r in flt.routed if r.action in KEPT][: m.language.top_n][-1]
floor = merged.lemmas[last.lemma].freq
n = write_tsv(work / "removed.tsv", REMOVED_COLUMNS, (
    {"lemma": lemma, "freq": st.freq, "pos": snapshot.majority(st.pos, "X"), "how": how, "into": into,
     "reason": why, "forms": json.dumps(dict(st.forms.most_common(3)), ensure_ascii=False)}
    for lemma, how, into, why in sorted(gone, key=lambda g: (-raw[g[0]].freq if g[0] in raw else 0, g[0]))
    if (st := raw.get(lemma)) and st.freq >= floor))
print(json.dumps({"window": len(window), "actions": Counter(r.action for r in window), "merges": len(flt.merges),
                  "hits": Counter(f for r in window for f in {a for a, _ in r.flags}),
                  "number_check": flt.number_check, "removed": n, "removed_floor": floor}, ensure_ascii=False, indent=1))
