"""frequer patch: swapping the matching lines gives the counts of counting them under the new release."""

from __future__ import annotations

import gzip
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

import pytest

from frequer import patch
from frequer.combos import ACC
from frequer.cooc import CoocAccumulator, read_items, read_meta
from frequer.counts import ShardAccumulator, write_shard
from frequer.merge import merge_counts

PARTS = 4
RX = re.compile("旨")
# Each document: (part, lines). The old release files 旨い under 上手い, the new one under 美味い.
DOCS: list[tuple[int, list[str]]] = [
    (0, ["このスープは旨い", "店は駅にある"]),
    (1, ["字が上手い", "旨い話"]),  # 上手い stays in the document through its other line
    (2, ["店は駅にある"]),
    (3, ["旨い旨い", "美味い"]),  # 美味い was there already
]
OLD = {"旨い": "上手い"}
NEW = {"旨い": "美味い"}
WORDS = re.compile(r"旨い|上手い|美味い|スープ|店|駅|字|話|この|は|が|に|ある")


def analyse(line: str, release: dict[str, str]) -> list[tuple[str, str]]:
    return [(release.get(w, w), w) for w in WORDS.findall(line)]


def count(lines: list[tuple[int, int, str]], release: dict[str, str]
          ) -> tuple[dict[str, Any], CoocAccumulator, dict[str, list[str]]]:
    """What counting.count_rows does per occurrence, for a toy analyser: body, co-occurrence, keys per document."""
    acc = ShardAccumulator(PARTS)
    cooc = CoocAccumulator(2, 3)
    held: dict[str, list[str]] = {}
    for doc in sorted({d for d, _p, _l in lines}):
        part = next(p for d, p, _l in lines if d == doc)
        local: Counter[str] = Counter()
        units: set[str] = set()
        for _d, _p, line in (r for r in lines if r[0] == doc):
            occ = analyse(line, release)
            for lemma, form in occ:
                local[lemma] += 1
                acc.kinds[(lemma, "word")] += 1
                acc.forms[(lemma, form)] += 1
                acc.pos[(lemma, "ADJ" if lemma.endswith("い") else "NOUN")] += 1
                if lemma == "美味い":
                    acc.readings[(lemma, "うまい")] += 1
                    acc.reading_source[(lemma, "うまい")] = "dictionary"
            if "旨い話" in line:
                name = f"phrase\t{release['旨い']}話"
                acc.units.setdefault(name, [0, 0])[0] += 1
                units.add(name)
            cooc.add_sentence([lemma for lemma, _ in occ], ["X"] * len(occ))
        for name in units:
            acc.units[name][1] += 1
        held[str(doc)] = sorted(local)
        acc.add_document(part, local)
        cooc.end_document()
    return acc.to_dict(), cooc, held


def rows_of(docs: list[tuple[int, list[str]]]) -> list[tuple[int, int, str]]:
    return [(i, part, line) for i, (part, lines) in enumerate(docs) for line in lines]


def stats(body: dict[str, Any], n: int) -> dict[str, Any]:
    return {"sentences": n, "host_tokens": 0, "uncounted_occurrences": 0,
            "occurrence_kinds": {"word": body["tokens"]} if body["tokens"] else {}, "seconds": {},
            "worker_peak_rss_mb": 1.0}


def runtime(version: str) -> dict[str, Any]:
    return {"tokenizer": "t", "lemma_package": "p", "lemma_version": version, "lemma_sha256": f"sha-{version}",
            "wheel_sha256": f"w-{version}", "fallback": "backend", "units": True, "honeyeater_commit": "c",
            "honeyeater_dirty": False, "overrides_path": "o", "overrides_sha256": "x", "theta": 0.99}


def write(path: Path, body: dict[str, Any], n: int, version: str, **meta: Any) -> None:
    head = {"frequer": "0", "lang": "ja", "config_hash": "h", "runtime": runtime(version), "shard": path.name,
            "source": "web", "url_index": 0, "shard_index": 0, "closed_by": "eof", "raw_chars": 1, "lines": n,
            "hygiene_dropped": {}, "stats": stats(body, n), **meta}
    write_shard(path, head, body)


def test_split_docs_takes_matching_lines_and_their_documents_other_lines() -> None:
    rows = [(0, 1, "店は駅にある"), (0, 1, "旨い"), (1, 2, "店"), (2, 3, "x旨い")]
    assert patch.split_docs(rows, RX) == ([(0, 1, "旨い"), (2, 3, "x旨い")], [(0, 1, "店は駅にある")])


def test_can_hold_needs_every_token_of_a_form() -> None:
    assert patch.can_hold("字が上手い", [["上手い"]])
    assert not patch.can_hold("字が上手", [["上手い"]])
    assert patch.can_hold("について話す", [["に", "つい", "て"]])


@pytest.mark.parametrize("folded", [True, False], ids=["running-file", "shard-file"])
def test_swap_equals_counting_the_matching_lines_under_the_new_release(tmp_path: Path, folded: bool) -> None:
    rows = rows_of(DOCS)
    matching, rest = patch.split_docs(rows, RX)
    stored, stored_cooc, _ = count(rows, OLD)
    old, old_cooc, old_held = count(matching, OLD)
    new, new_cooc, new_held = count(matching, NEW)

    counts, pdir, out = tmp_path / "counts", tmp_path / "patch", tmp_path / "out"
    for d in (counts, *(pdir / t for t in ("old", "new", "rest", "rows", "restsel"))):
        d.mkdir(parents=True)
    write(counts / "web.00.00000.json.gz", stored, len(rows), "1.0")
    patch.write_rows(pdir / "rows" / "web.00.00000.tsv.gz", matching)
    patch.write_rows(pdir / "rest" / "web.00.00000.tsv.gz", rest)
    for tag, body, held, n in (("old", old, old_held, len(matching)), ("new", new, new_held, len(matching))):
        write(pdir / tag / "web.00.00000.json.gz", body, n, "1.0" if tag == "old" else "1.1")
        patch._dump_gz(pdir / tag / "web.00.00000.docs.json.gz", held)
    assert patch.rest_candidates(counts, pdir) == 2  # 字が上手い and 美味い: they hold a changed key
    candidates = patch.read_rows(pdir / "restsel" / "web.00.00000.tsv.gz")
    rest_body, _, rest_held = count(candidates, OLD)
    write(pdir / "rest" / "web.00.00000.json.gz", rest_body, len(candidates), "1.0")
    patch._dump_gz(pdir / "rest" / "web.00.00000.docs.json.gz", rest_held)
    cooc_name = ACC if folded else "web.00.00000.cooc.gz"  # folded by compact(), or not yet
    stored_cooc.write(counts / cooc_name, {"shard": "web.00.00000"})
    if folded:
        meta = read_meta(counts / ACC)
        meta["shards"] = ["web.00.00000"]
        items = list(read_items(counts / ACC))
        with gzip.open(counts / ACC, "wt", encoding="utf-8") as fp:
            fp.write(json.dumps(meta, ensure_ascii=False) + "\n")
            fp.writelines(f"{i}\t{f}\t{d}\n" for i, f, d in items)
    old_cooc.write(pdir / "old" / "web.00.00000.cooc.gz", {"shard": "web.00.00000"})
    new_cooc.write(pdir / "new" / "web.00.00000.cooc.gz", {"shard": "web.00.00000"})
    (pdir / "select.json").write_text(json.dumps(
        {"pattern": "旨", "shards": {"web.00.00000": {"from": "kept", "lines": len(matching)}}}))

    totals = patch.apply(counts, pdir, out)
    assert totals["lines"] == len(matching) and totals["other_lines_read"] == 2

    # The expected hybrid: every other line under the old release, every matching line under the new one.
    expect = ShardAccumulator(PARTS)
    for part, lines in DOCS:
        local: Counter[str] = Counter()
        for line in lines:
            for lemma, form in analyse(line, NEW if RX.search(line) else OLD):
                local[lemma] += 1
                expect.forms[(lemma, form)] += 1
        expect.add_document(part, local)
    got = merge_counts(out, PARTS, None)
    lemmas = got.merged.lemmas
    assert {k: (v.freq, v.df, dict(v.parts), dict(v.forms)) for k, v in lemmas.items()} == {
        k: (f, expect.df[k], {p: n for (lem, p), n in expect.part.items() if lem == k},
            {w: n for (lem, w), n in expect.forms.items() if lem == k})
        for k, f in expect.freq.items()}
    assert lemmas["上手い"].df == 1 and lemmas["美味い"].df == 3  # 上手い kept by its document's other line
    assert lemmas["美味い"].readings["うまい"] == 5
    assert got.merged.part_tokens == expect.part_tokens and got.merged.tokens == sum(expect.freq.values())
    assert got.runtime["lemma_version"] == "1.1"
    assert got.patched is not None and got.patched["base_runtime"]["lemma_version"] == "1.0"
    assert got.merged.units == {"phrase\t美味い話": [1, 1]}
    assert totals["cooc_files"] == 1
    cooc = {item: f for item, f, _d in read_items(out / cooc_name)}
    assert cooc["n\t美味い 話"] == 1 and "n\t上手い 話" not in cooc and cooc["u\t美味い"] == 5


def test_an_old_recount_outside_the_stored_counts_is_refused() -> None:
    stored, _, _ = count(rows_of(DOCS[2:3]), OLD)  # holds no 旨い line
    old, _, _ = count(rows_of(DOCS[:1]), OLD)
    new, _, _ = count(rows_of(DOCS[:1]), NEW)
    with pytest.raises(SystemExit, match="negative"):
        patch.patch_body(stored, old, new, "t")


def test_a_merge_of_patched_and_unpatched_shards_is_refused(tmp_path: Path) -> None:
    body, _, _ = count(rows_of(DOCS), NEW)
    p = {"base_runtime": runtime("1.0"), "pattern": "旨", "documents": 1, "lines": 1, "tokens_removed": 1,
         "tokens_added": 1}
    write(tmp_path / "web.00.00000.json.gz", body, 1, "1.1", patched=p)
    write(tmp_path / "web.00.00001.json.gz", body, 1, "1.1")
    with pytest.raises(SystemExit, match="patch every shard or none"):
        merge_counts(tmp_path, PARTS, None)


def test_the_old_recount_must_run_the_counted_release(tmp_path: Path) -> None:
    rows = rows_of(DOCS)
    matching, _rest = patch.split_docs(rows, RX)
    counts, pdir = tmp_path / "counts", tmp_path / "patch"
    for d in (counts, pdir / "old", pdir / "new", pdir / "rest"):
        d.mkdir(parents=True)
    write(counts / "web.00.00000.json.gz", count(rows, OLD)[0], len(rows), "1.0")
    write(pdir / "old" / "web.00.00000.json.gz", count(matching, OLD)[0], 1, "0.9")
    write(pdir / "new" / "web.00.00000.json.gz", count(matching, NEW)[0], 1, "1.1")
    write(pdir / "rest" / "web.00.00000.json.gz", count([], OLD)[0], 0, "0.9")
    (pdir / "select.json").write_text(json.dumps({"pattern": "旨", "shards": {"web.00.00000": {"from": "kept"}}}))
    with pytest.raises(SystemExit, match="old recount ran"):
        patch.apply(counts, pdir, tmp_path / "out")
