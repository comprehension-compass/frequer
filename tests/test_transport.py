"""Shard counts through a shared folder: nothing half-copied is received, and a part's end is seen after its files."""

from __future__ import annotations

import gzip
import json
from pathlib import Path

from frequer import transport
from frequer.counts import FORMAT


def shard(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as fp:
        json.dump({"format": FORMAT, "lemmas": {}}, fp)


def test_a_part_ships_and_the_coordinator_receives(tmp_path: Path) -> None:
    folder, part, home = tmp_path / "share", tmp_path / "p1", tmp_path / "home"
    shard(part / "a.json.gz")
    assert transport.ship_to_folder(part, folder, 1, done=False) == 1
    assert transport.ship_to_folder(part, folder, 1, done=False) == 0
    assert transport.receive_from_folder(home, folder) == (1, set())
    shard(part / "b.json.gz")
    transport.ship_to_folder(part, folder, 1, done=True)
    whole = (folder / "shards" / "b.json.gz").read_bytes()
    (folder / "shards" / "b.json.gz").write_bytes(whole[:-9])  # not synced yet: the part is not done either
    assert transport.receive_from_folder(home, folder) == (0, set())
    (folder / "shards" / "b.json.gz").write_bytes(whole)
    assert transport.receive_from_folder(home, folder) == (1, {"p1"})
    assert sorted(p.name for p in home.iterdir()) == ["a.json.gz", "b.json.gz"]
