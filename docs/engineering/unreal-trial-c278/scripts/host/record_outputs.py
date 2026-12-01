"""Add the files of one run directory to evidence/OUTPUTS.json (TASK-025, REQ-024).

Runs in OntoKin's environment:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/record_outputs.py \
        --dir ../OntoKin-local/c278/runs/RUN --label OntoKin-local/c278/runs/RUN \
        --produced-by "the command" --source-revision "commit ..." --kind "what the files are" \
        [--build "..."] [--note "..."]

Every regular file under --dir is listed with its size and SHA-256, under its location label
(never a machine path). An entry whose location is already listed is replaced, so that a second
call after a file changed records the current bytes. The default build is the trial's pinned
engine and Xcode.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
OUTPUTS = ROOT / "docs" / "engineering" / "unreal-trial-c278" / "evidence" / "OUTPUTS.json"
BUILD = ("Unreal Engine 5.8.4, changelist 58902052; editor executable sha256 "
         "029ddb22b14b6d935716cb2efb5afa6befa5907b4ddf0a1d54654eddea70608b; Xcode 27.2 (27B52), Metal Toolchain 27B47")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dir", type=Path, required=True)
    parser.add_argument("--label", required=True, help="the location label of --dir, such as ../OntoKin-local/c278/runs/RUN")
    parser.add_argument("--produced-by", required=True)
    parser.add_argument("--source-revision", required=True)
    parser.add_argument("--kind", required=True)
    parser.add_argument("--build", default=BUILD)
    parser.add_argument("--note")
    args = parser.parse_args(argv)
    if not args.label.startswith("../OntoKin-local/"):
        raise SystemExit("--label must be a location label under ../OntoKin-local/")
    text = OUTPUTS.read_text(encoding="utf-8")
    record = json.loads(text)
    entries = []
    for path in sorted(p for p in args.dir.rglob("*") if p.is_file()):
        data = path.read_bytes()
        entry = {"location": f"{args.label.rstrip('/')}/{path.relative_to(args.dir).as_posix()}", "bytes": len(data),
                 "sha256": "sha256:" + hashlib.sha256(data).hexdigest(), "produced_by": args.produced_by,
                 "source_revision": args.source_revision, "kind": args.kind, "object": None, "build": args.build}
        if args.note:
            entry["note"] = args.note
        entries.append(entry)
    new_locations = {e["location"] for e in entries}
    record["outputs"] = [e for e in record["outputs"] if e["location"] not in new_locations] + entries
    OUTPUTS.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"added": len(entries), "total": len(record["outputs"])}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
