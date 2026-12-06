#!/usr/bin/env python3
"""The archive of C285's attempt directories and the manifest of kept outputs (TASK-016; REQ-014, REQ-017).

    .venv/bin/python -B docs/engineering/measured-pilot-c285/records/archive.py --ledger LEDGER --attempts DIR \
        --archive DIR --archive-second DIR --record docs/engineering/measured-pilot-c285/evidence/ARCHIVE.json \
        --outputs docs/engineering/measured-pilot-c285/evidence/OUTPUTS.json [--extra FILE=COMMAND ...]

One deterministic archive (the account's ``deterministic_tar``: sorted entries, no times or owners) of every attempt
directory that the ledger names, whatever its use (the measured attempts, the launch check's practice attempts and
any launch that started no attempt), with the driver's two logs of each launch (``ID.out``, ``ID.err``), written to
both places of DEC-010 with one SHA-256. The manifest lists every kept output: each attempt directory with its number
of files, its bytes, the SHA-256 of its sorted list of (path, SHA-256) pairs, its command (the ledger's argv), its
revision (the attempt record's) and its second copy; each driver log; the archive; and each ``--extra`` file with the
command that wrote it. Places are written as labels, never as machine paths.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]


def account_module():
    spec = importlib.util.spec_from_file_location("c285_account", SCOPE / "checks/account.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tree(directory: Path) -> dict:
    pairs, size = [], 0
    for p in sorted(directory.rglob("*")):
        if p.is_file() and not p.is_symlink():
            data = p.read_bytes()
            size += len(data)
            pairs.append(f"{p.relative_to(directory).as_posix()}\0{sha(data)}")
    return {"files": len(pairs), "bytes": size, "tree_sha256": sha("\n".join(pairs).encode("utf-8"))}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--archive-second", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--outputs", type=Path, required=True)
    parser.add_argument("--extra", action="append", default=[], help="FILE=COMMAND")
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    attempts = args.attempts.resolve()
    entries = [e for e in ledger["launches"] if (attempts / e["output"]).is_dir()]
    missing = [e["id"] for e in ledger["launches"] if not (attempts / e["output"]).is_dir()]
    logs = sorted(p for e in ledger["launches"] for p in (attempts / f"{e['id']}.out", attempts / f"{e['id']}.err")
                  if p.is_file())
    data = account_module().deterministic_tar([attempts / e["output"] for e in entries] + logs, attempts)
    name = f"c285-attempts-{len(entries)}.tar"
    places = [args.archive / name, args.archive_second / name]
    for place in places:
        if place.exists():
            raise SystemExit(f"the archive {name} exists already in one of its places")
        place.parent.mkdir(parents=True, exist_ok=True)
        place.write_bytes(data)
    digests = [sha(p.read_bytes()) for p in places]
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    archive = {"schema": "ontokin.c285.archive/1", "task": "TASK-016", "requirements": ["REQ-014", "REQ-017"],
               "name": name, "bytes": len(data), "sha256": sha(data),
               "places": ["OntoKin-local/c285/archive", "the internal disk's OntoKin-c285-attempt-archive"],
               "sha256_in_each_place": digests, "same_in_both": all(d == sha(data) for d in digests),
               "attempt_directories": [e["id"] for e in entries], "driver_logs": [p.name for p in logs],
               "launches_without_directory": missing, "written_at_revision": revision,
               "how": "records/archive.py: the account's deterministic_tar (sorted entries; no times, owners or groups)"}
    outputs = []
    for e in entries:
        record_path = attempts / e["output"] / "ATTEMPT-RECORD.json"
        record = json.loads(record_path.read_text(encoding="utf-8")) if record_path.is_file() else {}
        outputs.append({"kind": "attempt directory", "id": e["id"], "use": e["use"], "name": e["output"],
                        "place": "OntoKin-local/c285/attempts", **tree(attempts / e["output"]),
                        "command": e.get("argv"), "revision": record.get("repository_revision"),
                        "tracked_changes": record.get("tracked_changes"),
                        "second_copy": {"place": "the internal disk's OntoKin-c285-attempt-records",
                                        "name": e.get("second_copy"), "agrees": e.get("second_copy_agrees")}})
    for p in logs:
        d = p.read_bytes()
        outputs.append({"kind": "driver log", "name": p.name, "place": "OntoKin-local/c285/attempts", "bytes": len(d),
                        "sha256": sha(d), "command": "driver/run_sequence.py (the launch's stdout or stderr)",
                        "revision": None})
    outputs.append({"kind": "archive", "name": name, "place": archive["places"], "bytes": len(data),
                    "sha256": sha(data), "command": "records/archive.py", "revision": revision})
    for item in args.extra:
        path, command = item.split("=", 1)
        d = Path(path).read_bytes()
        outputs.append({"kind": "kept output", "name": Path(path).name, "bytes": len(d), "sha256": sha(d),
                        "command": command, "revision": revision})
    args.record.write_text(json.dumps(archive, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    args.outputs.write_text(json.dumps({"schema": "ontokin.c285.outputs/1", "task": "TASK-016",
                                        "requirements": ["REQ-014", "REQ-017"], "outputs": outputs},
                                       indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"archive": name, "bytes": len(data), "sha256": sha(data), "same_in_both": archive["same_in_both"],
                      "attempt_directories": len(entries), "driver_logs": len(logs), "outputs": len(outputs)}))
    return 0 if archive["same_in_both"] and not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
