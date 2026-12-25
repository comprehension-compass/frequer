"""Give the city *Serang* its own entry in a built ``id.json`` (2026-12-25).

Release 1.22.0 files every *Serang* under the verb *menyerang* (attack), whose short form is *serang*, so the capital
of Banten had no entry and the verb carried its count. The counts hold lower-cased forms and cannot tell the two apart,
so the share is measured: all 358 *serang* tokens in the 19-million-word review sample, read in their sentences. 224
are the place (207 capitalised, 17 written small, as in *polres serang*) and 134 are the verb (108 written small, 26
capitalised in titles and names of martial-arts moves, one of them a surname). The share is applied to the 9,267 *serang* counted under *menyerang*.

It also lists the language *Tigrinya* under its own name: the release cuts *-nya* off it and the list showed *tigri*.

    python scripts/correct_id_serang.py in.json out.json

A one-off: the next Indonesian release has to learn both, and a count through it needs no correction.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

RANKED_ENTRIES = 40_000  # the ranked list; the learnable names follow it
PLACE, SEEN = 224, 358


def correct(snapshot: dict[str, Any]) -> dict[str, Any]:
    if "correction" in snapshot:
        raise SystemExit("already corrected")
    items = list(snapshot["lemmas"].items())
    ranked, names = dict(items[:RANKED_ENTRIES]), items[RANKED_ENTRIES:]
    verb = ranked["menyerang"]
    moved = round(verb["forms"]["serang"] * PLACE / SEEN)

    def rate(n: int) -> float:
        return round(math.log10(n * 1e9 / snapshot["tokens"]), 4)

    verb["frequency"] -= moved
    verb["forms"]["serang"] -= moved
    verb["forms"] = dict(sorted(verb["forms"].items(), key=lambda kv: (-kv[1], kv[0])))
    verb["log10_rate_per_billion"] = rate(verb["frequency"])
    ranked["Serang"] = {
        "frequency": moved, "log10_rate_per_billion": rate(moved), "pos": "PROPN", "forms": {"serang": moved},
    }
    order = sorted(ranked.items(), key=lambda kv: -kv[1]["frequency"])  # stable: ties keep the build's order
    fell_off = [k for k, _ in order[RANKED_ENTRIES:]]
    tail = {k: v for k, v in names if k != "tigri"} | {"Tigrinya": {"frequency": 0, "pos": "PROPN", "forms": {}}}
    lemmas = dict(order[:RANKED_ENTRIES]) | dict(sorted(tail.items(), key=lambda kv: (-kv[1]["frequency"], kv[0])))
    head = {k: v for k, v in snapshot.items() if k not in ("top_n", "lemmas")}
    head["correction"] = {
        "date": "2026-12-25", "script": "frequer scripts/correct_id_serang.py",
        "what": "the city Serang, which 1.22.0 files under the verb menyerang, has its own entry; Tigrinya, not tigri",
        "moved": [f"serang: menyerang -> Serang {moved} ({PLACE} of {SEEN} sampled tokens)"],
        "fell_off_the_list": fell_off,
    }
    return {**head, "top_n": len(lemmas), "lemmas": lemmas}


if __name__ == "__main__":
    out = correct(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(out["correction"], out["top_n"])
