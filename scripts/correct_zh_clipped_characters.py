"""Correct a built ``zh.json`` for lone characters lemma release 1.20.0 filed as a clipped name (2026-12-25).

Release 1.20.0 filed a lone 太, 朝, 越, 媒, 补 and the like under 太平洋, 朝鲜, 越南, 媒体, 捕 well beyond the uses
where the character really stands for that word, because the labels it learned from were mostly news. Release
1.29.0 (honeyeater-lemmatiser, round 7c) fixes the labels; this moves the counts already made, so the 519M tokens
need no recount. A one-off: a later count runs 1.29.0.

    python scripts/correct_zh_clipped_characters.py in.json full/zh/clip-1.29.0/estimates.json out.json

Where each number comes from (full/zh/clip-1.29.0/README.md): 60,000 HPLT sentences that hold one of the
characters, run through both releases with the production runtime. For every (character, 1.20.0 lemma) pair, the
share of 1.20.0's occurrences that 1.29.0 files under another lemma *at the same span* is applied to the snapshot's
count of that form under that lemma, but only where a blind judge (Opus, 500 sampled changes) found 1.29.0 right on
at least 70% of at least 5 judged occurrences of that move: 1.29.0 also clips some characters 1.20.0 left alone
(日 as 日本, 中 as 中国), and those moves are not made. Occurrences that 1.29.0 cuts differently are left where
they are, and so are pairs seen fewer than ``MIN_SEEN`` times in the sample.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

RANKED_ENTRIES = 40_000  # the ranked list; the learnable names follow it
MIN_SEEN = 10
CUT = "(cut differently)"


def moves(estimates: dict[str, Any], ranked: dict[str, Any]) -> list[tuple[str, str, str, int]]:
    """(form, from lemma, to lemma, count) for every pair the sample measured."""
    out = []
    approved = {k for k, v in estimates["judge"]["triples"].items() if v["move"]}
    for form, lemma, outcomes in estimates["pairs"]:
        seen = sum(outcomes.values())
        if seen < MIN_SEEN or lemma not in ranked or form not in ranked[lemma]["forms"]:
            continue
        counted = ranked[lemma]["forms"][form]
        for target, n in outcomes.items():
            if target in (lemma, CUT) or f"{form}|{lemma}|{target}" not in approved:
                continue
            moved = round(counted * n / seen)
            if moved:
                out.append((form, lemma, target, moved))
    return out


def correct(snapshot: dict[str, Any], estimates: dict[str, Any]) -> dict[str, Any]:
    entries: dict[str, dict[str, Any]] = snapshot["lemmas"]
    names = list(entries.items())[RANKED_ENTRIES:]
    ranked = dict(list(entries.items())[:RANKED_ENTRIES])
    if "correction" in snapshot:
        raise SystemExit("already corrected")
    planned = moves(estimates, ranked)
    done, skipped, touched = [], [], set()
    for form, lemma, target, n in planned:
        if target not in ranked:
            skipped.append(f"{form}: {lemma} -> {target} {n} (target not on the list)")
            continue
        src, dst = ranked[lemma], ranked[target]
        src["frequency"] -= n
        src["forms"][form] -= n
        if src["forms"][form] <= 0:
            del src["forms"][form]
        dst["frequency"] += n
        dst["forms"][form] = dst["forms"].get(form, 0) + n
        touched |= {lemma, target}
        done.append(f"{form}: {lemma} -> {target} {n}")
    for lemma in touched:
        entry = ranked[lemma]
        entry["log10_rate_per_billion"] = round(math.log10(max(entry["frequency"], 1) * 1e9 / snapshot["tokens"]), 4)
        entry["forms"] = dict(sorted(entry["forms"].items(), key=lambda kv: (-kv[1], kv[0])))
    order = sorted(ranked.items(), key=lambda kv: (-kv[1]["frequency"], kv[0]))
    kept, dropped = order[:RANKED_ENTRIES], [k for k, _ in order[RANKED_ENTRIES:]]
    head = {k: v for k, v in snapshot.items() if k not in ("top_n", "lemmas")}
    head["correction"] = {
        "date": "2026-12-25", "script": "frequer scripts/correct_zh_clipped_characters.py",
        "what": "lone characters 1.20.0 filed as a clipped name moved to the lemma release 1.29.0 gives them",
        "estimates": "full/zh/clip-1.29.0/estimates.json (60,000 HPLT sentences through 1.20.0 and 1.29.0)",
        "moved": done, "not_moved": skipped, "fell_off_the_list": dropped,
        "not_corrected": "occurrences 1.29.0 cuts differently, pairs seen fewer than "
        f"{MIN_SEEN} times in the sample, moves the judge did not find right, and every other difference between the releases",
    }
    lemmas = dict(kept) | dict(names)
    return {**head, "top_n": len(lemmas), "lemmas": lemmas}


if __name__ == "__main__":
    source, est, target = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    out = correct(json.loads(source.read_text(encoding="utf-8")), json.loads(est.read_text(encoding="utf-8")))
    target.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    c = out["correction"]
    print(len(c["moved"]), "moves;", len(c["not_moved"]), "not moved;", len(c["fell_off_the_list"]), "fell off")
