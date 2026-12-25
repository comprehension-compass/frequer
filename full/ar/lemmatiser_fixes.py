"""lemmatiser-fixes.tsv: every review merge of a lemma this count holds, for the next Arabic lemma release.

    python full/ar/lemmatiser_fixes.py full/ar/removed.tsv corpora/review/ar.tsv full/ar/lemmatiser-fixes.tsv
"""

import csv
import re
import sys
from collections import Counter

removed, review, out = sys.argv[1:4]
MARKS = re.compile("[\u064b-\u0652\u0670]")
FOLD = str.maketrans("أإآٱىة", "اااايه")


def category(lemma: str, target: str) -> str:
    a, b = MARKS.sub("", lemma), MARKS.sub("", target)
    if a == b:
        return "vowels"
    if a.translate(FOLD) == b.translate(FOLD):
        return "hamza-or-ending-letter"
    if a.removeprefix("ال") == b.removeprefix("ال"):
        return "article"
    if a in b:
        return "cut-off"
    if b in a:
        return "inflected-or-glued"
    return "other"


info = {}
with open(removed, encoding="utf-8") as fp:
    for line in fp:
        p = line.rstrip("\n").split("\t")
        if not line.startswith("#"):
            info[p[0]] = (p[1], p[2], p[6])
last = {}
with open(review, encoding="utf-8") as fp:
    for line in fp:
        if line.strip() and not line.startswith("#"):
            p = line.rstrip("\n").split("\t")
            last[p[0]] = p


def final(target: str) -> str:
    while last.get(target, ["", ""])[1].startswith("merge:"):
        target = last[target][1][6:]
    return target


rows = []
for lemma, p in last.items():
    if p[1].startswith("merge:") and lemma in info:
        target = final(p[1][6:])
        if last.get(target, ["", ""])[1] != "drop":
            rows.append([lemma, target, category(lemma, target), *info[lemma], p[2] if len(p) > 2 else ""])
rows.sort(key=lambda r: (-int(r[3]), r[0]))
with open(out, "w", encoding="utf-8", newline="") as fp:
    w = csv.writer(fp, delimiter="\t", lineterminator="\n")
    w.writerow(["lemma", "correct", "category", "frequency", "pos", "forms", "reason"])
    w.writerows(rows)
print(len(rows), Counter(r[2] for r in rows).most_common())
