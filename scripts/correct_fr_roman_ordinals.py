"""Correct a built ``fr.json`` for the *Le*/*Ce*/*Me* tokens counted as ordinals (2026-12-24).

The number speller of the counting runtime (honeyeater ``bf46e81``) read a capitalised *Le*, *Ce*, *De*,
*Me* as Roman ordinals (50e, 100e, 500e, 1000e). Honeyeater #1257 fixes the speller; this moves the counts
already made, so the 315M tokens need no recount. A one-off: a later count runs the fixed speller.

    python scripts/correct_fr_roman_ordinals.py in.json out.json

Where each number comes from (full/fr/junk-review.md, "Roman ordinals"):

- *Ce* and *Me*: exact, from the forms of ``centième`` and ``millième`` in the snapshot itself.
- *Le*: ``cinquantième``'s total in the build report, less its real uses. Those are 949 on the
  ``fr-shards-p1..p4`` branches, scaled by 0.977, the ratio of snapshot to branch counts of 12 other ordinals.
- *Me* is *me* or *Maître* (*Me Dupont*). The release lemmatised 489 of them, from 12 HPLT files, with the
  fixed speller: 310 *me*, 179 *maître*.
- *De* is not corrected: *cinq centième* fails the lemma pattern, so it was never counted. ``de`` stays about
  0.6% short, and first.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

RANKED_ENTRIES = 40_000  # the ranked list; the learnable names follow it
CINQUANTIEME_TOTAL = 1_030_064
BRANCH_FORMS = {"50e": 455, "50ème": 273, "cinquantième": 201, "50E": 9, "Cinquantième": 5}
BRANCH_REAL = 949
BRANCH_RATIO = 0.977
ME_SAMPLE = {"me": 310, "maître": 179}
FORMS_KEPT = 5


def correct(snapshot: dict[str, Any]) -> dict[str, Any]:
    entries: dict[str, dict[str, Any]] = snapshot["lemmas"]
    names = list(entries.items())[RANKED_ENTRIES:]
    ranked = dict(list(entries.items())[:RANKED_ENTRIES])
    if "cinquantième" in entries:
        raise SystemExit("already corrected: cinquantième is on the list")

    def move(form: str, n: int, to: str) -> None:
        ranked[to]["frequency"] += n
        ranked[to]["forms"][form] = ranked[to]["forms"].get(form, 0) + n

    def take(form: str, lemma: str) -> int:
        n: int = ranked[lemma]["forms"].pop(form)
        ranked[lemma]["frequency"] -= n
        return n

    real = round(BRANCH_REAL * BRANCH_RATIO)
    le = CINQUANTIEME_TOTAL - real
    ce, me = take("Ce", "centième"), take("Me", "millième")
    maitre = round(me * ME_SAMPLE["maître"] / sum(ME_SAMPLE.values()))
    move("Le", le, "le")
    move("Ce", ce, "ce")
    move("Me", me - maitre, "me")
    move("Me", maitre, "maître")
    ranked["cinquantième"] = {
        "frequency": real, "log10_rate_per_billion": 0.0, "pos": "ADJ",
        "forms": {form: round(n * BRANCH_RATIO) for form, n in BRANCH_FORMS.items()},
    }
    for lemma in ("le", "ce", "me", "maître", "centième", "millième", "cinquantième"):
        entry = ranked[lemma]
        entry["log10_rate_per_billion"] = round(math.log10(entry["frequency"] * 1e9 / snapshot["tokens"]), 4)
        entry["forms"] = dict(sorted(entry["forms"].items(), key=lambda kv: (-kv[1], kv[0]))[:FORMS_KEPT])
    # The build's order: frequency, then the lemma; and its cut.
    order = sorted(ranked.items(), key=lambda kv: (-kv[1]["frequency"], kv[0]))[:RANKED_ENTRIES]
    head = {k: v for k, v in snapshot.items() if k not in ("top_n", "lemmas")}
    head["correction"] = {
        "date": "2026-12-24", "script": "frequer scripts/correct_fr_roman_ordinals.py",
        "what": "capitalised Le, Ce, Me counted as the Roman ordinals 50e, 100e, 1000e moved to their own lemmas",
        "moved": {"Le -> le": le, "Ce -> ce": ce, "Me -> me": me - maitre, "Me -> maître": maitre},
        "added": ["cinquantième"], "not_corrected": "De (about 0.6% of de) was never counted",
    }
    lemmas = dict(order) | dict(names)
    return {**head, "top_n": len(lemmas), "lemmas": lemmas}


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    out = correct(json.loads(source.read_text(encoding="utf-8")))
    target.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
