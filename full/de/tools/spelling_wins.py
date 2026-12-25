"""In a round's decisions.tsv, turn a merge between two spellings of one word (they differ only by hyphen, space
or accent, not only by capitals) round when the source is the more often written one: the list keeps the spelling
the app's lemmatiser writes (the ne lesson), and the rarer spelling merges into it. Usage: spelling_wins.py <routed.tsv> <decisions.tsv>"""
import sys
import unicodedata


def fold(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s.casefold()) if unicodedata.category(ch) != "Mn")
    return s.replace("-", "").replace(" ", "").replace("ß", "ss")


fr = {}
for l in open(sys.argv[1], encoding="utf-8"):
    if not l.startswith("#"):
        p = l.split("\t")
        fr[p[1]] = int(p[3])
path = sys.argv[2]
L = open(path, encoding="utf-8").read().split("\n")
flip = {}
for l in L:
    if l and not l.startswith("#"):
        f = l.split("\t")
        a, d = f[0], f[1]
        if d.startswith("merge:"):
            b = d[6:]
            if ("#" not in a and "#" not in b and fold(a) == fold(b) and a.casefold() != b.casefold()
                    and b in fr and fr.get(a, 0) > fr[b]):
                flip[a] = b
targets = {b: a for a, b in flip.items()}
out, seen = [], set()
for l in L:
    if l and not l.startswith("#"):
        f = l.split("\t")
        if f[0] in flip:
            f[1], f[2] = "keep", f"the more often written spelling stays; {flip[f[0]]} merges into it (reviewers: merge:{flip[f[0]]})"
            l = "\t".join(f)
        elif f[0] in targets:
            f[1], f[2] = "merge:" + targets[f[0]], f"one word with {targets[f[0]]}, the more often written spelling (reviewers: {f[1]})"
            l = "\t".join(f)
            seen.add(f[0])
    out.append(l)
for b, a in targets.items():
    if b not in seen:
        out.append("\t".join([b, "merge:" + a, f"one word with {a}, the more often written spelling", "", ""]))
open(path, "w", encoding="utf-8").write("\n".join(out))
print(len(flip), "merges turned round:", ", ".join(f"{b} -> {a}" for a, b in list(flip.items())[:60]))
