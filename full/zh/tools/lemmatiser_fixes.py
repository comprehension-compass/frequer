"""Merges and splits of the zh review file that moved counts on this list: input for the next zh lemma release.

    python lemmatiser_fixes.py corpora/review/zh.tsv full/zh/removed.tsv full/zh/lemmatiser-fixes.tsv
"""

from __future__ import annotations

import csv
import sys

review, removed, out = sys.argv[1:4]


def category(lemma: str, target: str) -> str:
    bare, goal = lemma.split("#")[0], target.split("#")[0]
    if bare == goal:
        return "missing-homograph-key"
    if goal and bare == goal * (len(bare) // len(goal)):
        return "repeated"
    if goal in bare:
        return "fused-with-neighbour"
    if bare in goal:
        return "cut-off-piece"
    if len(bare) == len(goal) and sum(a != b for a, b in zip(bare, goal, strict=True)) == 1:
        return "second-spelling"
    return "other"


with open(review, encoding="utf-8") as fp:
    decided = [f for f in (line.rstrip("\n").split("\t") for line in fp) if len(f) > 2]
splits = {f[0]: f for f in decided if f[1].startswith("split:")}
rows = [[k, f[1].split("|", 1)[1], "filed-under-another-word", "", "", "", f[2]] for k, f in splits.items()]
with open(removed, encoding="utf-8", newline="") as fp:
    for r in csv.DictReader((x.replace("# lemma", "lemma", 1) for x in fp), delimiter="\t", quoting=csv.QUOTE_NONE):
        if r["how"] == "merged" and r["lemma"] not in splits:
            rows.append([r["lemma"], r["into"], category(r["lemma"], r["into"]), r["freq"], r["pos"], r["forms"],
                         r["reason"]])
rows.sort(key=lambda r: -int(r[3] or 10**9))
with open(out, "w", encoding="utf-8", newline="") as fp:
    writer = csv.writer(fp, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
    writer.writerow(["lemma", "correct", "category", "frequency", "pos", "forms", "reason"])
    writer.writerows(rows)
