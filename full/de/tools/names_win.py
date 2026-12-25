"""Put back every place on Honeyeater's learnable-names list that a 2026-12-24 review round dropped or merged.

The reviewers of the first rounds were told to drop any place they saw (the rule assumed listed places had been
taken out of their batch, which is not so when every entry is read). The list decides places (docs/JUNK-CHECK.md),
so a listed name's latest line in corpora/review/de.tsv is set to keep. Usage: names_win.py <names json> <review tsv>
"""
import json
import sys

names = set(json.load(open(sys.argv[1], encoding="utf-8"))["names"])
path = sys.argv[2]
lines = open(path, encoding="utf-8").read().split("\n")
last = {l.split("\t")[0]: i for i, l in enumerate(lines) if l and not l.startswith("#")}
n = 0
for k, i in last.items():
    f = lines[i].split("\t")
    if k in names and f[1] != "keep":
        lines[i] = "\t".join([k, "keep", "on Honeyeater's learnable-names list, which decides places (docs/JUNK-CHECK.md); "
                              f"the 2026-12-24 reviewers' {f[1]} is reverted: {f[2]}"])
        n += 1
open(path, "w", encoding="utf-8").write("\n".join(lines))
print(n, "listed names put back")
