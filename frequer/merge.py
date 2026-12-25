"""Merge finished shard files into one :class:`Merged`, checking they agree.

Shards counted under a different lemma release, override file, honeyeater
commit or hygiene configuration must not be mixed: the snapshot header records
one of each. The merge is two passes so memory is bounded by the candidate set,
not by every lemma type the corpus holds: pass one tallies raw frequency, pass
two keeps the full detail only for the top ``candidates`` lemmas.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from frequer.counts import Merged, iter_counts, merge_shard, read_shard, tally_frequencies, top_candidates


@dataclass
class SourceTotals:
    shards: int = 0
    tokens: int = 0
    docs: int = 0
    lines: int = 0
    raw_chars: int = 0
    dropped: Counter[str] = field(default_factory=Counter)
    config_hash: str = ""


@dataclass
class MergeResult:
    merged: Merged
    runtime: dict[str, Any]
    lang: str
    sources: dict[str, SourceTotals]
    #: Summed stage seconds across shards, and the token total they cover.
    seconds: Counter[str]
    peak_rss_mb: float
    host_tokens: int
    sentences: int
    occurrence_kinds: Counter[str]
    uncounted_occurrences: int
    #: Shards patched by ``frequer patch``: the base runtime, the pattern and what was swapped (None: unpatched).
    patched: dict[str, Any] | None = None


def merge_counts(counts_dir: Path, parts: int, candidates: int | None,
                 only: set[str] | None = None) -> MergeResult:
    """Merge every shard file in ``counts_dir`` (or only the file names in ``only``)."""
    files = [(s, p) for s, p in iter_counts(counts_dir) if only is None or p.name in only]
    if not files:
        raise SystemExit(f"no shard counts in {counts_dir}")
    keep: set[str] | None = None
    if candidates:
        keep = top_candidates(tally_frequencies(read_shard(p) for _s, p in files), candidates)
    merged = Merged(parts=parts)
    sources: dict[str, SourceTotals] = {}
    seconds: Counter[str] = Counter()
    kinds: Counter[str] = Counter()
    runtime: dict[str, Any] | None = None
    lang = ""
    peak = 0.0
    host = sentences = uncounted = 0
    patched: dict[str, Any] | None = None
    patched_shards = 0
    for source, path in files:
        shard = read_shard(path)
        if runtime is None:
            runtime, lang = shard["runtime"], shard["lang"]
        elif shard["runtime"] != runtime or shard["lang"] != lang:
            raise SystemExit(f"{path.name}: counted under a different runtime/language than the others")
        totals = sources.setdefault(source, SourceTotals(config_hash=shard["config_hash"]))
        if totals.config_hash != shard["config_hash"]:
            raise SystemExit(f"{path.name}: hygiene/shard configuration differs within source {source}")
        totals.shards += 1
        totals.tokens += shard["tokens"]
        totals.docs += shard["docs"]
        totals.lines += shard["lines"]
        totals.raw_chars += shard["raw_chars"]
        totals.dropped.update(shard["hygiene_dropped"])
        stats = shard["stats"]
        seconds.update(stats["seconds"])
        kinds.update(stats["occurrence_kinds"])
        peak = max(peak, stats["worker_peak_rss_mb"])
        host += stats["host_tokens"]
        sentences += stats["sentences"]
        uncounted += stats["uncounted_occurrences"]
        if "patched" in shard:
            p = shard["patched"]
            if patched is None:
                patched = {"base_runtime": p["base_runtime"], "pattern": p["pattern"], "documents": 0, "lines": 0,
                           "tokens_removed": 0, "tokens_added": 0}
            elif p["base_runtime"] != patched["base_runtime"] or p["pattern"] != patched["pattern"]:
                raise SystemExit(f"{path.name}: patched from another base runtime or pattern than the others")
            patched_shards += 1
            for key in ("documents", "lines", "tokens_removed", "tokens_added"):
                patched[key] += p[key]
        merge_shard(merged, shard, source, keep)
    assert runtime is not None
    if patched is not None and patched_shards != len(files):
        raise SystemExit(f"{patched_shards} of {len(files)} shards are patched: patch every shard or none")
    return MergeResult(merged, runtime, lang, sources, seconds, peak, host, sentences, kinds, uncounted, patched)


def dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
