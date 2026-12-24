"""Where a new lemma release sends the words of the previous list: run it on a sample count before a full count.

    python scripts/compare_counts.py '<data dir>/<lang>/counts/*.json.gz' <honeyeater>/reference/lemmas/<lang>.json [--top N]

For each lemma of the previous list, the tokens written like its commonest forms, and the lemma most of them have
now. A few hundred changes are expected (homographs, new guide rules); a common word whose forms went to an unrelated
word is a fault. Russian 1.15.0 filed раствор under растворить and шина under шить; the release's test sentences did
not show it, a full count had to be thrown away, and 7 million tokens would have shown it.
"""

from __future__ import annotations

import argparse
import glob
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path


def moved(shards: list[str], listed: dict[str, dict], keep: float = 0.3, floor: int = 8) -> list[tuple]:
    """(tokens, old rank, old lemma, its share now, new lemma, that lemma's share), most tokens first."""
    now: dict[str, Counter[str]] = defaultdict(Counter)
    for path in shards:
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            for lemma, cell in json.load(fh)["lemmas"].items():
                for form, n in cell["w"].items():
                    now[form][lemma] += n
    rows = []
    for rank, (lemma, entry) in enumerate(listed.items(), 1):
        if "#" in lemma or " " in lemma:  # keyed homographs and units are not one form's lemma
            continue
        got: Counter[str] = Counter()
        for form in entry["forms"]:
            got.update(now.get(form, {}))
        total = got.total()
        if total < floor:
            continue
        top, n = got.most_common(1)[0]
        if top.split("#")[0] != lemma and got[lemma] < keep * total:
            rows.append((total, rank, lemma, round(got[lemma] / total, 2), top, round(n / total, 2)))
    return sorted(rows, reverse=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("shards", help="a quoted glob of counts files")
    ap.add_argument("previous", type=Path)
    ap.add_argument("--top", type=int, default=200)
    a = ap.parse_args()
    rows = moved(glob.glob(a.shards), json.loads(a.previous.read_text(encoding="utf-8"))["lemmas"])
    print(f"{len(rows)} lemmas moved, {sum(r[0] for r in rows):,} tokens")
    for r in rows[: a.top]:
        print(*r, sep="\t")
