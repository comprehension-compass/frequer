"""How often lottery and adult-site words come up in each counted shard, to see which crawl files are spam.

    python spam_rates.py <counts dir> [word ...]

One line per shard: name, tokens, then each word's count per million tokens. In most clean zh files 时时 is 5-20
per million; in the lottery files left out on 2026-12-26 it reaches 26,689."""

from __future__ import annotations

import gzip
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

WORDS = sys.argv[2:] or ["时时", "彩", "开奖", "走势图", "私服", "幸运", "龙虎"]


def rates(path: Path) -> str:
    lemmas = json.load(gzip.open(path, "rt", encoding="utf-8"))["lemmas"]
    counts = {word: sum(entry["w"].values()) for word, entry in lemmas.items()}
    total = sum(counts.values())
    return "\t".join([path.name.removesuffix(".json.gz"), str(total),
                      *(f"{counts.get(w, 0) / total * 1e6:.0f}" for w in WORDS)])


if __name__ == "__main__":
    print("\t".join(["shard", "tokens", *WORDS]))
    with ProcessPoolExecutor() as pool:
        for line in pool.map(rates, sorted(Path(sys.argv[1]).glob("*.json.gz"))):
            print(line)
