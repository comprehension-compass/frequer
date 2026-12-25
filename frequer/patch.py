"""Correct finished counts for a fixed lemma release without a full recount: swap lines.

A shard's counts add up over its lines: frequency, forms, POS, kinds, readings, part
tokens, unit and co-occurrence frequencies are sums of what each line's sentences add,
and what a sentence adds depends only on its own text and the runtime (a sentence's
analysis never depends on its batch, :meth:`frequer.runtime.Runtime.sentences_many`;
the cut is a function of the stream, :mod:`frequer.shards`). For a release that fixes
the analysis of known strings, the lines holding one of them are counted again under
both releases and swapped:

    patched = stored - old(affected lines) + new(affected lines)

The result is the base release's count with every line matching the pattern counted by
the fixed release (recorded in each shard's ``patched`` record and the snapshot header).

Document frequency is a per-document "present or not", so it is not a sum over lines. A
key's document frequency changes in a document only where its affected lines hold it
under one release and not the other; it stays as it was where the document's other
lines hold it as well. Those other lines are read for exactly the keys that changed: a
line that can hold a key must contain every token of one of the forms the stored counts
give that key, and only such lines are counted again (under the base release, which is
what they keep). So lemma document frequencies come out exact. Two cells are swapped
by their affected lines only: the document frequencies of the ``units`` table (a
sidecar the ranking and filters never read) and of the co-occurrence items (part 0
only; the unit detector's association table): a document whose other lines also hold
the item is counted one off for it.

Steps, each resumable per shard:

1. ``select``: get each counted shard's cleaned lines again (a kept copy of the shard
   file when there is one, else a re-cut of its URL, checked against the stored header:
   lines, documents, raw characters, hygiene drops, configuration), and write the
   matching lines (``rows/``) and the other lines of their documents (``rest/``).
2. ``count --tag old`` and ``count --tag new``: count the matching lines under one
   release (two releases of a package cannot share a process): ``old`` is the release
   the shards were counted with.
3. ``count --tag rest`` (the base release again): count the other lines that can hold a
   key whose presence in a document changed.
4. ``apply``: write every shard, patched, to a new counts directory (never in place),
   with ``runtime`` the new release's and a ``patched`` record; the co-occurrence file is
   patched the same way. It refuses a negative cell (the old recount is not inside the
   stored counts) and an ``old`` recount under another runtime than the shard's.
"""

from __future__ import annotations

import gzip
import json
import re
import time
from collections import Counter
from collections.abc import Callable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from multiprocessing import get_context
from pathlib import Path
from typing import Any

from frequer import __version__, counting
from frequer.config import Manifest
from frequer.cooc import CoocAccumulator, merge_items, read_items, read_meta, write_items
from frequer.counts import iter_counts, read_shard, write_shard
from frequer.runtime import StageClock
from frequer.shards import Limits, produce_shards

Rows = list[tuple[int, int, str]]
#: Shard header fields a re-cut must reproduce exactly.
CHECKED = ("lines", "docs", "raw_chars", "hygiene_dropped", "config_hash", "closed_by")
TAGS = ("old", "new", "rest")


def read_rows(path: Path) -> Rows:
    return counting._read_rows(path)


def write_rows(path: Path, rows: Rows) -> None:
    tmp = path.with_name(path.name + ".tmp")
    with gzip.open(tmp, "wt", encoding="utf-8", compresslevel=3) as fp:
        for doc, part, line in rows:
            fp.write(f"{doc}\t{part}\t{line}\n")
    tmp.replace(path)


def split_docs(rows: Rows, pattern: re.Pattern[str]) -> tuple[Rows, Rows]:
    """The lines matching ``pattern``, and the other lines of the documents that hold one."""
    hit = {doc for doc, _part, line in rows if pattern.search(line)}
    matching = [row for row in rows if row[0] in hit and pattern.search(row[2])]
    rest = [row for row in rows if row[0] in hit and not pattern.search(row[2])]
    return matching, rest


def _shard_name(path: Path) -> str:
    return path.name.removesuffix(".json.gz")


def _header_of(rows: Rows) -> dict[str, int]:
    return {"lines": len(rows), "docs": len({doc for doc, _p, _l in rows})}


# -- 1. select -------------------------------------------------------------------------------


def recut(manifest: Manifest, wanted: dict[str, dict[str, Any]], scratch: Path,
          limits: Limits) -> Iterator[tuple[str, Rows, dict[str, Any]]]:
    """``(shard, rows, job header)`` for every wanted shard, re-cut from its URL; the other
    shards of each URL are cut past (sized, never cleaned)."""
    from frequer.hygiene import make_classifier

    classify = make_classifier()
    work, counts = scratch / "work", scratch / "counts"
    work.mkdir(parents=True, exist_ok=True)
    counts.mkdir(parents=True, exist_ok=True)
    by_url: dict[tuple[str, int], set[str]] = {}
    for name in wanted:
        src, url, _shard = name.split(".")
        by_url.setdefault((src, int(url)), set()).add(name)
    for (source_name, url_index), names in sorted(by_url.items()):
        source = manifest.source(source_name)
        last = max(int(n.split(".")[2]) for n in names)
        # Cut past every shard of the URL that is not wanted (up to the last wanted one).
        skip = frozenset(f"{source_name}.{url_index:02d}.{k:05d}.json.gz" for k in range(last + 1)
                         if f"{source_name}.{url_index:02d}.{k:05d}" not in names)
        lim = Limits(max_chars=limits.max_chars, url_indices=(url_index,), stride=source.stride, skip=skip)
        for marker in work.glob(f"{source_name}.{url_index:02d}.done.json"):
            marker.unlink()
        for job in produce_shards(lang=manifest.language.code, source=source, hygiene=manifest.hygiene_for(source),
                                  parts=manifest.parts, work_dir=work, counts_dir=counts, limits=lim,
                                  classify=classify, url_stats={}):
            name = f"{job.source}.{job.url_index:02d}.{job.shard_index:05d}"
            rows = read_rows(job.path)
            job.path.unlink()
            head = {"lines": job.lines, "docs": job.docs, "raw_chars": job.raw_chars,
                    "hygiene_dropped": job.dropped, "config_hash": job.config, "closed_by": job.closed_by}
            yield name, rows, head
            if job.shard_index >= last:
                break


def check_recut(name: str, stored: dict[str, Any], head: dict[str, Any]) -> None:
    for key in CHECKED:
        if key in head and stored[key] != head[key]:
            raise SystemExit(f"{name}: the re-cut differs from the counted shard in {key}: "
                             f"{head[key]!r} != {stored[key]!r}")


def select(manifest: Manifest, counts_dir: Path, patch_dir: Path, pattern: str, *,
           keep_dir: Path | None = None, limits: Limits = Limits(),  # noqa: B008
           log: Callable[[str], None] = print) -> dict[str, Any]:
    """Write ``rows/<shard>.tsv.gz`` (the matching lines) and ``rest/<shard>.tsv.gz`` (their
    documents' other lines) for every counted shard."""
    rx = re.compile(pattern)
    rows_dir, rest_dir = patch_dir / "rows", patch_dir / "rest"
    rows_dir.mkdir(parents=True, exist_ok=True)
    rest_dir.mkdir(parents=True, exist_ok=True)
    stored: dict[str, dict[str, Any]] = {}
    for _source, path in iter_counts(counts_dir):
        name = _shard_name(path)
        if not (rows_dir / f"{name}.tsv.gz").exists():
            shard = read_shard(path)
            stored[name] = {k: shard[k] for k in CHECKED}
    summary: dict[str, Any] = {"pattern": pattern, "shards": {}}
    summary_path = patch_dir / "select.json"
    if summary_path.exists():
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        if summary["pattern"] != pattern:
            raise SystemExit(f"{patch_dir}: selected with another pattern ({summary['pattern']!r})")

    def take(name: str, rows: Rows, how: str) -> None:
        picked, rest = split_docs(rows, rx)
        write_rows(rest_dir / f"{name}.tsv.gz", rest)
        write_rows(rows_dir / f"{name}.tsv.gz", picked)
        summary["shards"][name] = {"from": how, **_header_of(picked), "rest_lines": len(rest)}
        summary_path.write_text(json.dumps(summary, indent=1, sort_keys=True), encoding="utf-8")
        log(f"selected {name} ({how}): {len(picked):,} of {stored[name]['lines']:,} lines, "
            f"{_header_of(picked)['docs']:,} of {stored[name]['docs']:,} documents")

    recut_wanted: dict[str, dict[str, Any]] = {}
    for name, head in stored.items():
        kept = keep_dir / f"{name}.tsv.gz" if keep_dir else None
        if kept is not None and kept.exists():
            rows = read_rows(kept)
            check_recut(name, head, _header_of(rows))
            take(name, rows, "kept")
        else:
            recut_wanted[name] = head
    if recut_wanted:
        for name, rows, head in recut(manifest, recut_wanted, patch_dir / "scratch", limits):
            if name in recut_wanted:
                check_recut(name, recut_wanted[name], head)
                take(name, rows, "recut")
        missing = sorted(set(recut_wanted) - set(summary["shards"]))
        if missing:
            raise SystemExit(f"the re-cut did not reach {len(missing)} shards: {missing[:5]}")
    return summary


# -- 2. count --------------------------------------------------------------------------------


def _count_one(job: tuple[str, str, str, bool]) -> dict[str, Any]:
    name, rows_path, out_dir, with_cooc = job
    runtime = counting._STATE["runtime"]
    manifest: Manifest = counting._STATE["manifest"]
    t0 = time.perf_counter()
    rows = read_rows(Path(rows_path))
    cfg = manifest.cooc
    cooc = CoocAccumulator(cfg.n_min, cfg.n_max) if cfg.enabled and with_cooc else None
    held: dict[str, list[str]] = {}

    def note(doc: int, keys: set[str], _units: set[str]) -> None:
        held[str(doc)] = sorted(keys)

    acc, stats = counting.count_rows(rows, runtime, manifest, StageClock(), cooc, on_document=note)
    out = Path(out_dir)
    meta = {"frequer": __version__, "lang": manifest.language.code, "shard": name,
            "runtime": asdict(runtime.info), "stats": stats}
    if cooc is not None:
        cooc.write(out / f"{name}.cooc.gz", {"shard": name, "lemma_sha256": runtime.info.lemma_sha256})
    _dump_gz(out / f"{name}.docs.json.gz", held)
    write_shard(out / f"{name}.json.gz", meta, acc.to_dict())
    return {"shard": name, "seconds": time.perf_counter() - t0, "docs": acc.docs, "lines": len(rows)}


def _dump_gz(path: Path, obj: Any) -> None:
    tmp = path.with_name(path.name + ".tmp")
    with gzip.open(tmp, "wt", encoding="utf-8", compresslevel=3) as fp:
        json.dump(obj, fp, ensure_ascii=False, separators=(",", ":"))
    tmp.replace(path)


def _load_gz(path: Path) -> Any:
    with gzip.open(path, "rt", encoding="utf-8") as fp:
        return json.load(fp)


def changed_keys(old: dict[str, list[str]], new: dict[str, list[str]]) -> dict[str, list[str]]:
    """Per document, the keys its matching lines hold under one release and not the other."""
    out = {}
    for doc in set(old) | set(new):
        diff = set(old.get(doc, ())) ^ set(new.get(doc, ()))
        if diff:
            out[doc] = sorted(diff)
    return out


def can_hold(line: str, forms: list[list[str]]) -> bool:
    """Whether ``line`` contains every token of one of ``forms`` (a form is its tokens)."""
    return any(all(tok in line for tok in form) for form in forms)


def rest_candidates(counts_dir: Path, patch_dir: Path, log: Callable[[str], None] = print) -> int:
    """Write ``restsel/<shard>.tsv.gz``: the other lines of each document that can hold a key whose
    presence in the document changed, with the changed keys in ``restsel/<shard>.keys.json``."""
    out = patch_dir / "restsel"
    out.mkdir(parents=True, exist_ok=True)
    names = [p.name.removesuffix(".tsv.gz") for p in sorted((patch_dir / "rows").glob("*.tsv.gz"))]
    changed: dict[str, dict[str, list[str]]] = {}
    wanted: set[str] = set()
    for name in names:
        c = changed_keys(_load_gz(patch_dir / "old" / f"{name}.docs.json.gz"),
                         _load_gz(patch_dir / "new" / f"{name}.docs.json.gz"))
        changed[name] = c
        wanted.update(k for keys in c.values() for k in keys)
    # Every form the base release counted each changed key under, anywhere in the corpus.
    forms: dict[str, set[str]] = {k: set() for k in wanted}
    for _source, path in iter_counts(counts_dir):
        lemmas = read_shard(path)["lemmas"]
        for key in wanted:
            cell = lemmas.get(key)
            if cell:
                forms[key].update(cell["w"])
    split = {k: [f.split(" ") for f in sorted(v)] for k, v in forms.items()}
    total = 0
    for name in names:
        rest = read_rows(patch_dir / "rest" / f"{name}.tsv.gz")
        c = changed[name]
        picked = [row for row in rest if str(row[0]) in c
                  and any(can_hold(row[2], split[k]) for k in c[str(row[0])])]
        write_rows(out / f"{name}.tsv.gz", picked)
        (out / f"{name}.keys.json").write_text(json.dumps(c, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        total += len(picked)
        log(f"{name}: {len(c):,} documents with changed keys, {len(picked):,} of {len(rest):,} other lines to read")
    return total


def count(manifest: Manifest, patch_dir: Path, tag: str, *, workers: int, lemma_dir: Path | None,
          wheel: Path | None, cooc: bool = True, counts_dir: Path | None = None,
          log: Callable[[str], None] = print) -> int:
    """Count the matching lines (``old``, ``new``) or the candidate other lines (``rest``, after
    both) of every selected shard under the installed release, into ``<tag>/``."""
    if tag not in TAGS:
        raise SystemExit(f"--tag must be one of {TAGS}")
    src = patch_dir / "rows"
    if tag == "rest":
        if counts_dir is None:
            raise SystemExit("count --tag rest needs the stored counts (for the changed keys' forms)")
        if not (patch_dir / "restsel" / "done").exists():
            rest_candidates(counts_dir, patch_dir, log)
            (patch_dir / "restsel" / "done").write_text("", encoding="utf-8")
        src = patch_dir / "restsel"
    out = patch_dir / tag
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(p.name.removesuffix(".tsv.gz"), str(p), str(out), tag != "rest") for p in sorted(src.glob("*.tsv.gz"))
            if not (out / p.name.replace(".tsv.gz", ".json.gz")).exists()]
    init = (manifest.language.code, None, str(lemma_dir) if lemma_dir else None, str(wheel) if wheel else None, cooc)
    if workers <= 0:
        counting.init_worker(*init)
        results = map(_count_one, jobs)
        for res in results:
            log(f"counted {res['shard']} ({tag}): {res['lines']:,} lines in {res['seconds']:.0f}s")
        return len(jobs)
    with ProcessPoolExecutor(max_workers=workers, mp_context=get_context("spawn"),
                             initializer=counting.init_worker, initargs=init) as pool:
        for res in pool.map(_count_one, jobs):
            log(f"counted {res['shard']} ({tag}): {res['lines']:,} lines in {res['seconds']:.0f}s")
    return len(jobs)


def df_corrections(old: dict[str, list[str]], new: dict[str, list[str]], rest: dict[str, list[str]],
                   changed: dict[str, list[str]]) -> Counter[str]:
    """What the swap of the matching lines' document frequencies must give back: a document
    whose other lines hold a changed key keeps that key whatever its matching lines say."""
    fix: Counter[str] = Counter()
    for doc, keys in changed.items():
        there = set(rest.get(doc, ()))
        had, has = set(old.get(doc, ())), set(new.get(doc, ()))
        for key in keys:
            if key in there:
                fix[key] -= (key in has) - (key in had)
    return fix


# -- 3. apply --------------------------------------------------------------------------------


def _same_release(a: dict[str, Any], b: dict[str, Any]) -> bool:
    keys = ("lemma_package", "lemma_version", "lemma_sha256", "wheel_sha256", "fallback", "units",
            "honeyeater_commit", "overrides_sha256", "theta")
    return all(a.get(k) == b.get(k) for k in keys)


def _add(into: dict[str, int], cells: dict[str, int], sign: int, where: str) -> None:
    for key, n in cells.items():
        v = into.get(key, 0) + sign * n
        if v < 0:
            raise SystemExit(f"{where}: {key} would go negative ({v}): the old recount is not inside the stored counts")
        if v:
            into[key] = v
        else:
            into.pop(key, None)


def patch_body(stored: dict[str, Any], old: dict[str, Any], new: dict[str, Any], where: str = "") -> dict[str, Any]:
    """``stored - old + new`` over a shard's body (pure; refuses any negative cell)."""
    if old["docs"] != new["docs"]:
        raise SystemExit(f"{where}: the two recounts saw different documents ({old['docs']} != {new['docs']})")
    lemmas: dict[str, dict[str, Any]] = json.loads(json.dumps(stored["lemmas"]))
    for sign, side in ((-1, old), (1, new)):
        for lemma, cell in side["lemmas"].items():
            entry = lemmas.setdefault(lemma, {"f": 0, "d": 0, "p": {}, "w": {}, "s": {}, "k": {}})
            for key in ("f", "d"):
                v = entry[key] + sign * cell[key]
                if v < 0:
                    raise SystemExit(f"{where}: {lemma} {key} would go negative: the old recount is not inside "
                                     "the stored counts")
                entry[key] = v
            for key in ("p", "w", "s", "k", "r"):
                if key in cell or key in entry:
                    entry.setdefault(key, {})
                    _add(entry[key], cell.get(key, {}), sign, f"{where} {lemma} {key}")
            if sign > 0:
                for reading, src in cell.get("rs", {}).items():
                    entry.setdefault("rs", {}).setdefault(reading, src)
    for lemma in list(lemmas):
        entry = lemmas[lemma]
        if entry["f"] == 0:
            if entry["d"] or any(entry.get(k) for k in ("p", "w", "s", "k", "r")):
                raise SystemExit(f"{where}: {lemma} has frequency 0 but detail left: inconsistent recount")
            del lemmas[lemma]
            continue
        if "r" in entry:
            if not entry["r"]:
                entry.pop("r")
                entry.pop("rs", None)
            else:
                entry["rs"] = {r: s for r, s in entry.get("rs", {}).items() if r in entry["r"]}
    units: dict[str, list[int]] = {u: list(v) for u, v in stored.get("units", {}).items()}
    for sign, side in ((-1, old), (1, new)):
        for unit, (f, d) in side.get("units", {}).items():
            acc = units.setdefault(unit, [0, 0])
            acc[0] += sign * f
            acc[1] += sign * d
            if acc[0] < 0 or acc[1] < 0:
                raise SystemExit(f"{where}: unit {unit} would go negative")
            if acc == [0, 0]:
                del units[unit]
    part_tokens = [s - o + n for s, o, n in zip(stored["part_tokens"], old["part_tokens"], new["part_tokens"], strict=True)]
    if min(part_tokens) < 0:
        raise SystemExit(f"{where}: a part's tokens would go negative")
    tokens = stored["tokens"] - old["tokens"] + new["tokens"]
    if tokens != sum(e["f"] for e in lemmas.values()):
        raise SystemExit(f"{where}: patched tokens {tokens} != the sum of patched frequencies")
    return {"tokens": tokens, "docs": stored["docs"], "part_tokens": part_tokens, "lemmas": lemmas, "units": units}


def _patch_stats(stored: dict[str, Any], old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    stats = dict(stored)
    for key in ("sentences", "host_tokens", "uncounted_occurrences"):
        stats[key] = stored[key] - old[key] + new[key]
    kinds = dict(stored["occurrence_kinds"])
    _add(kinds, old["occurrence_kinds"], -1, "occurrence kinds")
    _add(kinds, new["occurrence_kinds"], 1, "occurrence kinds")
    stats["occurrence_kinds"] = kinds
    return stats


def apply(counts_dir: Path, patch_dir: Path, out_dir: Path, *,
          log: Callable[[str], None] = print) -> dict[str, Any]:
    """Write every stored shard, patched, to ``out_dir`` (and the co-occurrence running file)."""
    from frequer import combos

    select_info = json.loads((patch_dir / "select.json").read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    new_runtime: dict[str, Any] | None = None
    base_runtime: dict[str, Any] | None = None
    totals: Counter[str] = Counter()
    for _source, path in iter_counts(counts_dir):
        name = _shard_name(path)
        stored = read_shard(path)
        sides = [read_shard(patch_dir / tag / f"{name}.json.gz") for tag in TAGS]
        old, new = sides[0], sides[1]
        if not _same_release(old["runtime"], stored["runtime"]):
            raise SystemExit(f"{name}: the old recount ran {old['runtime']['lemma_version']}, not the release "
                             f"the shard was counted with ({stored['runtime']['lemma_version']})")
        if base_runtime is None or new_runtime is None:
            base_runtime, new_runtime = stored["runtime"], new["runtime"]
        elif not _same_release(stored["runtime"], base_runtime) or not _same_release(new["runtime"], new_runtime):
            raise SystemExit(f"{name}: counted or recounted under another runtime than the other shards")
        if "patched" in stored:
            raise SystemExit(f"{name}: already patched; patch the base counts again instead")
        body = patch_body(stored, old, new, name)
        held = [_load_gz(patch_dir / tag / f"{name}.docs.json.gz") for tag in TAGS]
        fix = df_corrections(held[0], held[1], held[2],
                             json.loads((patch_dir / "restsel" / f"{name}.keys.json").read_text(encoding="utf-8")))
        for key, n in fix.items():
            entry = body["lemmas"].get(key)
            d = (entry["d"] if entry else 0) + n
            if entry is None or not 1 <= d <= min(entry["f"], body["docs"]):
                raise SystemExit(f"{name}: {key}'s corrected document frequency {d} is impossible")
            entry["d"] = d
        for key, entry in body["lemmas"].items():
            if not 1 <= entry["d"] <= entry["f"]:
                raise SystemExit(f"{name}: {key} has frequency {entry['f']} in {entry['d']} documents")
        meta = {k: v for k, v in stored.items() if k not in ("format", "tokens", "docs", "part_tokens", "lemmas", "units")}
        meta["runtime"] = new["runtime"]
        meta["stats"] = _patch_stats(stored["stats"], old["stats"], new["stats"])
        meta["patched"] = {
            "base_runtime": stored["runtime"], "pattern": select_info["pattern"], "frequer": __version__,
            "documents": old["docs"], "lines": select_info["shards"][name]["lines"],
            "tokens_removed": old["tokens"], "tokens_added": new["tokens"],
            "other_lines_read": len(read_rows(patch_dir / "restsel" / f"{name}.tsv.gz")),
            "document_frequency_fixes": sum(abs(n) for n in fix.values()),
            "from": select_info["shards"][name]["from"],
        }
        write_shard(out_dir / path.name, meta, body)
        totals["shards"] += 1
        totals["documents"] += old["docs"]
        totals["lines"] += select_info["shards"][name]["lines"]
        totals["other_lines_read"] += meta["patched"]["other_lines_read"]
        totals["document_frequency_fixes"] += meta["patched"]["document_frequency_fixes"]
        totals["stored_documents"] += stored["docs"]
        totals["tokens_removed"] += old["tokens"]
        totals["tokens_added"] += new["tokens"]
        log(f"patched {name}: {old['docs']:,} documents, {old['tokens']:,} -> {new['tokens']:,} tokens")
    # The co-occurrence counts: the running file and every shard file not yet folded into it.
    acc = counts_dir / combos.ACC
    folded = set(read_meta(acc)["shards"]) if acc.exists() else set()
    sources = [acc] if acc.exists() else []
    sources += [p for p in combos.shard_files(counts_dir) if read_meta(p)["shard"] not in folded]
    for src in sources:
        totals["cooc_rows"] += patch_cooc(src, patch_dir, out_dir / src.name)
        totals["cooc_files"] += 1
    return dict(totals)


def _signed(items: Iterator[tuple[str, int, int]], sign: int) -> Iterator[tuple[str, int, int]]:
    for item, f, d in items:
        yield item, sign * f, sign * d


def patch_cooc(acc: Path, patch_dir: Path, out: Path) -> int:
    """A co-occurrence file (the running file, or one shard's unfolded file) with the documents
    of every shard it holds swapped."""
    meta = read_meta(acc)
    held = set(meta["shards"]) if "shards" in meta else {meta["shard"]}
    streams = [read_items(acc)]
    tokens, sentences = meta["tokens"], meta["sentences"]
    for name in sorted(held):
        for sign, tag in ((-1, "old"), (1, "new")):
            path = patch_dir / tag / f"{name}.cooc.gz"
            if not path.exists():
                raise SystemExit(f"{path}: missing (the shard is in the co-occurrence file; count with it on)")
            side = read_meta(path)
            tokens += sign * side["tokens"]
            sentences += sign * side["sentences"]
            streams.append(_signed(read_items(path), sign))

    def checked() -> Iterator[tuple[str, int, int]]:
        for item, f, d in merge_items(streams, min_count=-(10**18)):
            if f < 0 or d < 0:
                raise SystemExit(f"co-occurrence {item!r} would go negative: the old recount is not inside the file")
            if f:
                yield item, f, d

    head = {k: v for k, v in meta.items() if k != "rows"}
    head.update(tokens=tokens, sentences=sentences, patched={"shards": len(held)})
    return write_items(out, head, checked())
