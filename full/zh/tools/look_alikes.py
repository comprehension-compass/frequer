"""One word listed twice: pairs of entries that sound alike or share a stem, judged by two readers.

    python look_alikes.py <config.json> <labels.json> <out dir> [skip pairs.tsv ...]

Run from scripts/review with route.py's PYTHONPATH after route.py. Pairs: same length, one character different, same
toneless pinyin (干吗 干嘛); one entry with an ending or a -儿 more (静静 静静地); the same characters repeated
(想想 想). ``labels.json`` holds the committed labels' lemma counts ({"c": {lemma: n}}). Writes pairs.tsv, agreed.tsv
and one.tsv (listed by one reader only)."""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import claude, load
from pypinyin import Style, lazy_pinyin

cfg = load(sys.argv[1])
labels = json.load(open(sys.argv[2], encoding="utf-8"))["c"]
out = Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
seen = {tuple(line.split("\t")[:2]) for p in sys.argv[4:] for line in open(p, encoding="utf-8")}
KEPT = {"keep", "review-keep", "pending", "pending-names"}
entries: dict[str, tuple[int, str]] = {}
for line in open(cfg["work"] / "routed.tsv", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    if f[2:3] and f[2] in KEPT and int(f[7]) <= cfg["window"] + 1000:
        entries[f[1]] = (int(f[3]), f[4])
bare = [k for k in entries if "#" not in k and "…" not in k and "〜" not in k and " " not in k]
listed = set(bare)
groups = defaultdict(list)
for k in bare:
    if len(k) > 1:
        sound = lazy_pinyin(k, style=Style.NORMAL)
        if len(sound) == len(k):
            for i in range(len(k)):
                groups[(k[:i], sound[i], k[i + 1:])].append(k)
pairs = {tuple(sorted((a, b), key=lambda x: -entries[x][0]))
         for g in groups.values() for i, a in enumerate(g) for b in g[i + 1:]}
for k in bare:
    for end in "的地得着了过出起道儿":
        if k[-1] == end and k[:-1] in listed and len(k) > 2:
            pairs.add((k[:-1], k))
    if len(k) == 2 and k[0] == k[1] and k[0] in listed:
        pairs.add((k[0], k))
todo = sorted(p for p in pairs if p not in seen)
(out / "pairs.tsv").write_text("".join(f"{a}\t{b}\n" for a, b in todo), encoding="utf-8")
PROMPT = """Each line below holds two entries of a Mandarin Chinese frequency list for learners, with their counts, their tags
and L = how often the hand-labelled sentences use that spelling as a headword. Most pairs are two different words and
stay (必须 / 必需, 权利 / 权力, 哥 / 哥哥). Find the pairs that are ONE word in two spellings (干吗 / 干嘛, 份量 / 分量,
a misspelling, a variant character), or a word beside itself with a grammatical ending glued on (静静 / 静静地).
Words a dictionary defines separately are different words, even when their meanings are close. A reduplicated word
that dictionaries list (慢慢, 常常, 妈妈) is its own word. A verb + complement with its own meaning (看出, 想起) stays.
Answer one line per pair that is one word: <entry to remove><TAB><entry to keep><TAB><short reason>. Keep the standard
mainland spelling; where both are standard, the one with more counts. If there are none, answer none. Nothing else.

"""
lines = [" | ".join(f"{x} ({entries[x][0]}, {entries[x][1]}, L{labels.get(x, 0)})" for x in p) for p in todo]
batches = [lines[i:i + 150] for i in range(0, len(lines), 150)]
print(len(todo), "pairs,", len(batches), "batches", flush=True)
jobs = [(r, i) for i in range(len(batches)) for r in "AB"]
with ThreadPoolExecutor(cfg["parallel"]) as ex:
    answers = list(ex.map(lambda j: claude(cfg, cfg["reviewer_model"], PROMPT + "\n".join(batches[j[1]]),
                                          out / j[0] / f"b{j[1]:03d}.txt"), jobs))
known = {frozenset(p) for p in todo}
got: dict[str, dict[frozenset[str], tuple[str, str, str]]] = {"A": {}, "B": {}}
for (reader, _), text in zip(jobs, answers, strict=True):
    for line in text.replace("\\t", "\t").splitlines():
        f = line.strip().strip("`").split("\t")
        if len(f) > 1 and frozenset(f[:2]) in known:
            got[reader][frozenset(f[:2])] = (f[0], f[1], f[2] if len(f) > 2 else "")
A, B = got["A"], got["B"]
rows = {"agreed.tsv": [A[p] for p in A if p in B and A[p][:2] == B[p][:2]],
        "one.tsv": [v for p, v in {**A, **B}.items() if not (p in A and p in B and A[p][:2] == B[p][:2])]}
for name, found in rows.items():
    (out / name).write_text("".join("\t".join(r) + "\n" for r in found), encoding="utf-8")
    print(name, len(found))
