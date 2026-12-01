"""Recompute the size and SHA-256 of every output listed in evidence/OUTPUTS.json (TASK-025).

Runs in OntoKin's environment:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/verify_outputs.py --base DIR

--base is the directory that holds OntoKin-local, so that the location label
"../OntoKin-local/..." resolves to DIR/OntoKin-local/.... A second copy is checked with
--second-copy DIR2 --second-copy-prefix ../OntoKin-local/c278/runs/, which resolves each entry
under that prefix to DIR2/runs/.... Every listed file of a run named in the manifest's
second_copy.runs must exist in the second copy; a missing copy is a problem (review 1, O8). Exit 0
if every listed file exists with its recorded size and SHA-256, and so does every expected copy.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

OUTPUTS = Path(__file__).resolve().parents[2] / "evidence" / "OUTPUTS.json"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--second-copy", type=Path)
    parser.add_argument("--second-copy-prefix", default="../OntoKin-local/c278/runs/")
    args = parser.parse_args(argv)
    record = json.loads(OUTPUTS.read_text(encoding="utf-8"))
    checked, bad, copy_checked, copy_bad = 0, [], 0, []
    copied_runs = record.get("second_copy", {}).get("runs", [])
    copied_prefixes = tuple(f"{args.second_copy_prefix}{run}/" for run in copied_runs)
    for entry in record["outputs"]:
        location = entry["location"]
        if not location.startswith("../OntoKin-local/"):
            bad.append({"location": location, "problem": "not a location label"})
            continue
        path = args.base / location[len("../"):]
        if not path.is_file():
            bad.append({"location": location, "problem": "missing"})
            continue
        data = path.read_bytes()
        digest = "sha256:" + hashlib.sha256(data).hexdigest()
        checked += 1
        if len(data) != entry["bytes"] or digest != entry["sha256"]:
            bad.append({"location": location, "problem": "changed", "bytes": len(data), "sha256": digest})
        if args.second_copy and location.startswith(args.second_copy_prefix):
            copy = args.second_copy / "runs" / location[len(args.second_copy_prefix):]
            if copy.is_file():
                copy_checked += 1
                if "sha256:" + hashlib.sha256(copy.read_bytes()).hexdigest() != entry["sha256"]:
                    copy_bad.append({"location": location, "problem": "changed"})
            elif location.startswith(copied_prefixes):
                copy_bad.append({"location": location, "problem": "missing from the second copy"})
    result = {"listed": len(record["outputs"]), "checked": checked, "problems": bad, "second_copy_checked": copy_checked,
              "second_copy_problems": copy_bad}
    print(json.dumps(result, indent=1))
    return 0 if not bad and not copy_bad else 1


if __name__ == "__main__":
    sys.exit(main())
