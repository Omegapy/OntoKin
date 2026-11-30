#!/usr/bin/env python3
"""Preserve the raw records of the C276 model sessions (REQ-033, TASK-034).

The records cannot be made again. This script inventories every file of the given session
directories (path, size, SHA-256), writes one gzip-compressed tar archive with the standard library,
verifies the archive by reading every member back against the inventory, copies the archive to the
second place, and verifies the copy from the copy itself. It writes nothing into a checkout and
nothing into the places that hold C275's records. The repository records only the archive's name,
size and SHA-256 and location labels.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tarfile


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def inventory(directories: list[Path]) -> list[dict]:
    items = []
    for directory in directories:
        for path in sorted(p for p in directory.rglob("*") if p.is_file()):
            raw = path.read_bytes()
            items.append({"path": f"{directory.name}/{path.relative_to(directory).as_posix()}", "bytes": len(raw),
                          "sha256": sha(raw)})
    return items


def verify_archive(archive: Path, items: list[dict]) -> bool:
    expected = {item["path"]: item for item in items}
    seen = set()
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            if not member.isfile():
                continue
            raw = tar.extractfile(member).read()
            item = expected.get(member.name)
            if item is None or len(raw) != item["bytes"] or sha(raw) != item["sha256"]:
                return False
            seen.add(member.name)
    return seen == set(expected)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--archive-dir", type=Path, required=True)
    parser.add_argument("--second-place", type=Path, required=True)
    parser.add_argument("--forbidden", type=Path, action="append", default=[], help="a place that must not be written")
    parser.add_argument("session_dirs", nargs="+", type=Path)
    args = parser.parse_args(argv)
    second = args.second_place.resolve()
    for forbidden in args.forbidden:
        if second == forbidden.resolve() or forbidden.resolve() in second.parents:
            parser.error("the second place lies inside a forbidden place")
    items = inventory([d.resolve() for d in args.session_dirs])
    args.archive_dir.mkdir(parents=True, exist_ok=True)
    archive = args.archive_dir / "c276-model-sessions-raw-records.tar.gz"
    if archive.exists():
        parser.error("the archive exists already; nothing was overwritten")
    (args.archive_dir / "c276-model-sessions-inventory.json").write_text(json.dumps(items, indent=1), encoding="utf-8")
    with tarfile.open(archive, "w:gz") as tar:
        for directory in args.session_dirs:
            directory = directory.resolve()
            for path in sorted(p for p in directory.rglob("*") if p.is_file()):
                tar.add(path, arcname=f"{directory.name}/{path.relative_to(directory).as_posix()}", recursive=False)
    archive_raw = archive.read_bytes()
    result = {"archive": archive.name, "bytes": len(archive_raw), "sha256": sha(archive_raw), "files": len(items),
              "files_bytes": sum(i["bytes"] for i in items),
              "inventory_sha256": sha((args.archive_dir / "c276-model-sessions-inventory.json").read_bytes()),
              "archive_verified_against_inventory": verify_archive(archive, items)}
    second.mkdir(parents=True, exist_ok=False)
    copy = second / archive.name
    shutil.copyfile(archive, copy)
    shutil.copyfile(args.archive_dir / "c276-model-sessions-inventory.json", second / "c276-model-sessions-inventory.json")
    copy_raw = copy.read_bytes()
    result["copy"] = {"location_label": "Mac internal disk", "bytes": len(copy_raw), "sha256": sha(copy_raw),
                      "verified_from_the_copy": sha(copy_raw) == result["sha256"] and verify_archive(copy, items)}
    (args.archive_dir / "c276-model-sessions-preservation.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps(result, indent=1))
    return 0 if result["archive_verified_against_inventory"] and result["copy"]["verified_from_the_copy"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
