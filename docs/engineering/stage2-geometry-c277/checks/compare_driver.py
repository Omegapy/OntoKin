#!/usr/bin/env python3
"""Compare two routine-driver runs: base revision against candidate (C277, TASK-032, DEC-006).

    python3 docs/engineering/stage2-geometry-c277/checks/compare_driver.py \
        --base DIR --candidate DIR --changed-files FILE [--output FILE]

DIR is a `tools/check_local.py --output-dir` directory. FILE lists, one path per line, the files
that differ between the two revisions (`git diff --name-only BASE CANDIDATE`).

It reports three things and exits 0 only when all three hold:

1. **Steps.** Every step of the base run has the same status in the candidate run.
2. **Unit tests.** Every test that does not pass in the candidate (failure, error, skip, expected
   failure, unexpected success) does not pass in the base too, with the same kind and, for a skip,
   the same reason. Anything else is new or worsened.
3. **Historical routes.** Each route report (`reports/*.json`) gives the same answers in both runs
   once three kinds of field are set aside:
   * fields that change on every run of one revision (timestamps, durations, random run ids, the
     cursors that carry them): learned by comparing two runs of C276 whose route code was the
     same, and listed in VOLATILE;
   * the implementation identity (IDENTITY): reported with both values, since DEC-006 says it
     changes when a shared module changes;
   * the evidence-file inventory: a file's digest may differ, or a file be added or removed, only
     when that file is in the changed-files list; the inventory's own digest follows from that.
   Every other difference is reported by its JSON path and fails the comparison.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

VOLATILE = frozenset({"generated_at_utc", "generated_utc", "elapsed_seconds", "run_id", "cursor",
                      "next_cursor"})
IDENTITY = frozenset({"implementation", "implementation_after_run", "source_code_sha256"})
INVENTORY = "evidence_files"
INVENTORY_DIGEST = "evidence_inventory_sha256"
UNIT_LINE = re.compile(r"^(\w+) \(([\w.]+)\) \.\.\. (FAIL|ERROR|skipped|expected failure|unexpected success)(?: (.*))?$")


def unit_not_passing(log_text: str) -> dict:
    out = {}
    for line in log_text.splitlines():
        match = UNIT_LINE.match(line)
        if match:
            kind, reason = match.group(3), match.group(4)
            out[match.group(2)] = {"kind": kind, "reason": reason} if reason else {"kind": kind}
    return out


def classify_unit(base: dict, candidate: dict) -> dict:
    known, new = {}, {}
    for test, outcome in candidate.items():
        (known if base.get(test) == outcome else new)[test] = outcome
    fixed = {test: outcome for test, outcome in base.items() if test not in candidate}
    return {"known_baseline": known, "new_or_worsened": new, "passing_now": fixed}


def _diff(a, b, path: str, out: list, identity: dict) -> None:
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(set(a) | set(b)):
            sub = f"{path}/{key}"
            if key in VOLATILE:
                continue
            if key in IDENTITY:
                if a.get(key) != b.get(key):
                    identity[sub] = {"base": a.get(key), "candidate": b.get(key)}
                continue
            if key not in a or key not in b:
                out.append({"path": sub, "base_has": key in a, "candidate_has": key in b})
                continue
            _diff(a[key], b[key], sub, out, identity)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append({"path": path, "base_length": len(a), "candidate_length": len(b)})
            return
        for index, (x, y) in enumerate(zip(a, b)):
            _diff(x, y, f"{path}[{index}]", out, identity)
    elif a != b:
        out.append({"path": path, "base": a, "candidate": b})


def compare_report(base: dict, candidate: dict, changed: set) -> dict:
    base, candidate = dict(base), dict(candidate)
    inventory = {}
    if INVENTORY in base or INVENTORY in candidate:
        old = {e["path"]: e["sha256"] for e in base.pop(INVENTORY, [])}
        new = {e["path"]: e["sha256"] for e in candidate.pop(INVENTORY, [])}
        moved = sorted(p for p in set(old) | set(new) if old.get(p) != new.get(p))
        inventory = {"files_base": len(old), "files_candidate": len(new), "differing": moved,
                     "differing_outside_changed_files": [p for p in moved if p not in changed]}
        if INVENTORY_DIGEST in base or INVENTORY_DIGEST in candidate:
            digest_old, digest_new = base.pop(INVENTORY_DIGEST, None), candidate.pop(INVENTORY_DIGEST, None)
            inventory["digest_differs"] = digest_old != digest_new
            inventory["digest_consistent"] = (digest_old == digest_new) == (not moved)
    answers, identity = [], {}
    _diff(base, candidate, "", answers, identity)
    ok = not answers and not inventory.get("differing_outside_changed_files") and inventory.get("digest_consistent", True)
    return {"same_answers": ok, "answer_differences": answers, "identity_fields": identity,
            "evidence_inventory": inventory}


def compare_runs(base_dir: Path, candidate_dir: Path, changed: set) -> dict:
    base_summary = json.loads((base_dir / "summary.json").read_text(encoding="utf-8"))
    candidate_summary = json.loads((candidate_dir / "summary.json").read_text(encoding="utf-8"))
    base_steps = {s["id"]: s["status"] for s in base_summary["steps"]}
    candidate_steps = {s["id"]: s["status"] for s in candidate_summary["steps"]}
    steps = {step: {"base": status, "candidate": candidate_steps.get(step)} for step, status in base_steps.items()}
    steps_same = all(v["base"] == v["candidate"] for v in steps.values())
    unit = classify_unit(unit_not_passing((base_dir / "logs/unit-tests.log").read_text(encoding="utf-8")),
                         unit_not_passing((candidate_dir / "logs/unit-tests.log").read_text(encoding="utf-8")))
    routes = {}
    for path in sorted((base_dir / "reports").glob("*.json")):
        other = candidate_dir / "reports" / path.name
        if not other.exists():
            routes[path.stem] = {"same_answers": False, "missing_in_candidate": True}
            continue
        routes[path.stem] = compare_report(json.loads(path.read_text(encoding="utf-8")),
                                           json.loads(other.read_text(encoding="utf-8")), changed)
    passed = steps_same and not unit["new_or_worsened"] and all(r["same_answers"] for r in routes.values())
    return {"schema": "ontokin.c277.driver-comparison/1", "passed": passed,
            "base_revision": base_summary["git"].get("local_head"),
            "candidate_revision": candidate_summary["git"].get("local_head"),
            "masked_volatile_fields": sorted(VOLATILE), "identity_fields": sorted(IDENTITY),
            "steps": steps, "steps_same": steps_same, "unit": unit, "routes": routes}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--changed-files", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    changed = {line.strip() for line in args.changed_files.read_text(encoding="utf-8").splitlines() if line.strip()}
    report = compare_runs(args.base, args.candidate, changed)
    text = json.dumps(report, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text if len(text) < 20000 else text[:20000] + "\n...")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
