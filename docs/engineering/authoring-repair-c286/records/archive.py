#!/usr/bin/env python3
"""C286 TASK-020: the archive of the scope's attempt directories, and the ledger's copy (REQ-012).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/records/archive.py --ledger ../OntoKin-local/c286/run/LEDGER.json \
        --attempts ../OntoKin-local/c286/attempts --archive ../OntoKin-local/c286/archive \
        --archive-second "$HOME/OntoKin-c286-attempt-archive" \
        --record docs/engineering/authoring-repair-c286/evidence/ARCHIVE.json \
        --ledger-copy docs/engineering/authoring-repair-c286/evidence/LEDGER.json

One deterministic archive (C285's method, ``checks/account.py`` ``deterministic_tar``: sorted entries, no times,
owners or groups) of every attempt directory that the ledger names, whatever its use, with the sequence script's two
logs of each launch (``ID.out``, ``ID.err``), written to both places with one SHA-256 and read back from each. The
record names the places as labels, never as machine paths, and lists for each attempt directory its number of files,
its bytes and the SHA-256 of its sorted list of (path, SHA-256) pairs. The ledger is copied byte for byte. The second
place is a new directory on the internal disk; an archive already there is not overwritten.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
PLACES = ("OntoKin-local/c286/archive (beside the clone, on the external disk)",
          "the internal disk's OntoKin-c286-attempt-archive")


def deterministic_tar(paths: list[Path], base: Path) -> bytes:
    """C285's deterministic_tar (docs/engineering/measured-pilot-c285/checks/account.py), for files and directories."""
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for top in paths:
            for path in sorted([top, *top.rglob("*")]) if top.is_dir() else [top]:
                info = tar.gettarinfo(str(path), arcname=path.relative_to(base).as_posix())
                info.mtime, info.uid, info.gid, info.uname, info.gname = 0, 0, 0, "", ""
                info.pax_headers = {}
                if path.is_file() and not path.is_symlink():
                    with path.open("rb") as handle:
                        tar.addfile(info, handle)
                else:
                    tar.addfile(info)
    return buffer.getvalue()


def directory_digest(directory: Path) -> dict:
    pairs, size = [], 0
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and not p.is_symlink()):
        data = path.read_bytes()
        size += len(data)
        pairs.append(f"{path.relative_to(directory).as_posix()}\t{hashlib.sha256(data).hexdigest()}")
    return {"files": len(pairs), "bytes": size,
            "list_sha256": hashlib.sha256("\n".join(pairs).encode("utf-8")).hexdigest()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--archive-second", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--ledger-copy", type=Path)
    args = parser.parse_args(argv)
    ledger_bytes = args.ledger.read_bytes()
    ledger = json.loads(ledger_bytes)
    outputs = [launch.get("output") for launch in ledger["launches"]]
    directories, logs, missing = [], [], []
    for launch, output in zip(ledger["launches"], outputs):
        if output and (args.attempts / output).is_dir():
            directories.append(args.attempts / output)
        elif launch.get("started"):
            missing.append(launch["id"])
        for suffix in (".err", ".out"):
            log = args.attempts / f"{launch['id']}{suffix}"
            if log.is_file():
                logs.append(log)
    data = deterministic_tar(sorted(directories) + sorted(logs), args.attempts)
    digest = hashlib.sha256(data).hexdigest()
    name = f"c286-attempts-{len(directories)}.tar"
    found = []
    for place in (args.archive, args.archive_second):
        place.mkdir(parents=True, exist_ok=True)
        target = place / name
        if target.exists():
            if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
                raise SystemExit(f"an archive of another content is already in place {PLACES[len(found)]}")
        else:
            target.write_bytes(data)
        found.append(hashlib.sha256(target.read_bytes()).hexdigest())
    if args.ledger_copy:
        args.ledger_copy.write_bytes(ledger_bytes)
    record = {
        "schema": "ontokin.c286.archive/1", "task": "TASK-020", "requirements": ["REQ-012"],
        "name": name, "bytes": len(data), "sha256": digest,
        "places": list(PLACES), "sha256_in_each_place": found, "same_in_both": len(set(found)) == 1 and found[0] == digest,
        "attempt_directories": {d.name: directory_digest(d) for d in sorted(directories)},
        "sequence_logs": [log.name for log in sorted(logs)],
        "launches_without_directory": missing,
        "ledger": {"copy": f"evidence/{args.ledger_copy.name}" if args.ledger_copy else None,
                   "sha256": hashlib.sha256(ledger_bytes).hexdigest(),
                   "attempts": len(ledger["attempts"]), "launches": len(ledger["launches"]),
                   "counts": ledger.get("counts")},
        "written_at_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                              text=True).stdout.strip(),
        "how": "records/archive.py: C285's deterministic_tar (sorted entries; no times, owners or groups)",
    }
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("name", "bytes", "sha256", "same_in_both", "launches_without_directory")},
                     indent=1))
    return 0 if record["same_in_both"] and not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
