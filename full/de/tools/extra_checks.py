"""Three checks other languages found faults with (2026-12-24/25), over routed.tsv and removed.tsv.

1. labels: removed lemmas that the committed labelled sentences give as a lemma two or more times;
2. twice: list entries that differ only in capitals, hyphens or accents (German capitals can make another word,
   so this only lists them for review);
3. spelling: list entries whose own spelling is not among their common written forms.
Usage: extra_checks.py <review work dir> <lemmatiser checkout> <out dir>
"""
import collections
import glob
import json
import sys
import unicodedata
from pathlib import Path

work, lem, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
labels = collections.Counter()
for part in ("train", "gold", "heldout"):
    for f in glob.glob(str(lem / part / "de" / "final" / "*.tsv")):
        for line in open(f, encoding="utf-8"):
            if line.startswith("#") or not line.strip():
                continue
            c = line.rstrip("\n").split("\t")
            if len(c) >= 4 and c[2] not in ("PUNCT", "PROPN", "X", "SYM", "NUM") and c[3] != "_":
                labels[c[3]] += 1
rows = [l.rstrip("\n").split("\t") for l in open(work / "routed.tsv", encoding="utf-8") if not l.startswith("#")]
kept = [r for r in rows if r[2] in ("keep", "review-keep", "pending", "pending-names") and r[7] and int(r[7]) <= 40500]
removed = [l.rstrip("\n").split("\t") for l in open(work / "removed.tsv", encoding="utf-8") if not l.startswith("#")]
with open(out / "labels.tsv", "w", encoding="utf-8") as fp:
    for r in removed:
        if labels[r[0]] >= 2:
            fp.write(f"{r[0]}\t{labels[r[0]]}\t{r[3]}\t{r[4]}\t{r[5]}\n")
def fold(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s.casefold()) if unicodedata.category(ch) != "Mn")
    return s.replace("-", "").replace(" ", "").replace("ß", "ss")
groups = collections.defaultdict(list)
for r in kept:
    groups[fold(r[1].split("#")[0])].append(r[1])
with open(out / "twice.tsv", "w", encoding="utf-8") as fp:
    for k, v in groups.items():
        if len(v) > 1:
            fp.write("\t".join(v) + "\n")
with open(out / "spelling.tsv", "w", encoding="utf-8") as fp:
    for r in kept:
        lemma = r[1].split("#")[0]
        if " " in lemma:
            continue
        forms = json.loads(r[5] or "{}")
        tot = sum(forms.values()) or 1
        common = {f.casefold() for f, n in forms.items() if n / tot >= 0.05}
        if lemma.casefold() not in common:
            top = sorted(forms.items(), key=lambda x: -x[1])[:4]
            fp.write(f"{r[1]}\t{r[3]}\t{json.dumps(dict(top), ensure_ascii=False)}\n")
for n in ("labels", "twice", "spelling"):
    print(n, sum(1 for _ in open(out / f"{n}.tsv", encoding="utf-8")))
