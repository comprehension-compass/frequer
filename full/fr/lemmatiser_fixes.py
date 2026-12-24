"""Lemmatiser-fix log: every merge decision in corpora/review/fr.tsv, classified. Input for the next fr release.

    python full/fr/lemmatiser_fixes.py corpora/review/fr.tsv full/fr/removed.tsv full/fr/lemmatiser-fixes.tsv
"""
import csv
import re
import sys
import unicodedata
from collections import Counter

review, removed, out = sys.argv[1:4]


def plain(word: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", word) if not unicodedata.combining(c)).replace("œ", "oe")


def category(lemma: str, target: str) -> str:
    if "#" in lemma:
        return "wrong-homograph-key"
    if plain(lemma) == plain(target):
        return "accent"
    if target.startswith(lemma) and len(target) - len(lemma) <= 3:
        return "cut-off"
    if re.search(r"(er|ir|re|oir)$", lemma) and not re.search(r"(er|ir|re|oir)$", target):
        return "made-up-or-wrong-verb"
    if re.search(r"(er|ir|re|oir)$", target):
        return "verb-form"
    if lemma in (target + "s", target + "x", target + "e", target + "es"):
        return "inflected"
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
rows = []
for lemma, p in last.items():
    if p[1].startswith("merge:") and lemma in info:  # only words this count still holds
        target = p[1][6:]
        rows.append([lemma, target, category(lemma, target), *info[lemma], p[2] if len(p) > 2 else ""])
rows.sort(key=lambda r: -int(r[3]))
with open(out, "w", encoding="utf-8", newline="") as fp:
    w = csv.writer(fp, delimiter="\t", lineterminator="\n")
    w.writerow(["lemma", "correct", "category", "frequency", "pos", "forms", "reason"])
    w.writerows(rows)
print(len(rows), Counter(r[2] for r in rows).most_common())
