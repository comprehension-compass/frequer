"""Lemmatiser-fix log: every merge decision in corpora/review/fi.tsv, classified. Input for the next fi release.

    python full/fi/lemmatiser_fixes.py corpora/review/fi.tsv full/fi/removed.tsv full/fi/lemmatiser-fixes.tsv
"""
import csv
import sys
import unicodedata
from collections import Counter

review, removed, out = sys.argv[1:4]


def plain(word: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", word) if not unicodedata.combining(c))


def joined(word: str) -> str:
    return word.replace("-", "").replace(" ", "").replace("\u2019", "").lower()


def category(lemma: str, target: str) -> str:
    if lemma.lower() == target.lower():
        return "capitals"
    if joined(lemma) == joined(target):
        return "hyphen-or-space"
    if plain(lemma.lower()) == plain(target.lower()):
        return "missing-dots"  # paiva for päivä
    if ":" in lemma:
        return "ending-after-colon"  # PC:llä
    if target.startswith(lemma) and len(target) - len(lemma) <= 3:
        return "cut-off"
    if lemma.startswith(target):
        return "ending-left-on"
    if target.endswith(("a", "ä")) and target[-2:-1] in ("a", "ä", "d", "l", "t", "n", "r", "e", "o", "u", "y", "i", "ö"):
        return "verb-or-a-stem"
    return "other"


info = {}
with open(removed, encoding="utf-8") as fp:
    for line in fp:
        p = line.rstrip("\n").split("\t")
        if not line.startswith("#"):
            info[p[0]] = p
last = {}
with open(review, encoding="utf-8") as fp:
    for line in fp:
        if line.strip() and not line.startswith("#"):
            p = line.rstrip("\n").split("\t")
            last[p[0]] = p
rows = []
for lemma, p in last.items():
    if p[1].startswith("merge:") and lemma in info:  # only words this count still holds
        target, seen = p[1][6:], {lemma}
        while target in last and last[target][1].startswith("merge:") and target not in seen:
            seen.add(target)
            target = last[target][1][6:]
        i = info[lemma]
        rows.append([lemma, target, category(lemma, target), i[1], i[2], i[6], p[2] if len(p) > 2 else ""])
rows.sort(key=lambda r: -int(r[3]))
with open(out, "w", encoding="utf-8", newline="") as fp:
    w = csv.writer(fp, delimiter="\t", lineterminator="\n")
    w.writerow(["lemma", "correct", "category", "frequency", "pos", "forms", "reason"])
    w.writerows(rows)
print(len(rows), Counter(r[2] for r in rows).most_common())
