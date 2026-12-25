"""Pairs of list entries that become the same once German's variable endings, capitals, hyphens, spaces and accents
are stripped (the Russian review's 2026-12-25 check): a second form of one word (deutsche beside deutsch, Kinder
beside Kind) that reading entry by entry misses. Usage: endings_check.py <de.json> <out.tsv> [reviewed pairs tsv...]"""
import json, sys, unicodedata
from collections import defaultdict

ENDS = ("ern", "ens", "em", "en", "er", "es", "e", "n", "s")


def base(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s.split("#")[0].casefold()) if unicodedata.category(ch) != "Mn")
    s = s.replace("ß", "ss").replace("-", "").replace(" ", "")
    for e in ENDS:
        if s.endswith(e) and len(s) - len(e) >= 3:
            return s[: -len(e)]
    return s


e = json.load(open(sys.argv[1], encoding="utf-8"))["lemmas"]
seen = set()
for p in sys.argv[3:]:
    for l in open(p, encoding="utf-8"):
        c = l.rstrip("\n").split("\t")
        if len(c) >= 2: seen.add(frozenset(c[:2]))
g = defaultdict(list)
for k, v in e.items():
    g[base(k)].append(k)
n = 0
with open(sys.argv[2], "w", encoding="utf-8") as fp:
    for b, ks in g.items():
        if len(ks) < 2: continue
        ks.sort(key=lambda k: -e[k]["frequency"])
        for k in ks[1:]:
            if frozenset((ks[0], k)) in seen: continue
            a, o = e[ks[0]], e[k]
            fp.write("\t".join([k, str(o["frequency"]), o["pos"], ks[0], str(a["frequency"]), a["pos"]]) + "\n"); n += 1
print(n, "pairs")
