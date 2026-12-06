#!/usr/bin/env python3
"""Compare a practice run of C284's scripted references with C284's recorded practice rows (C285 TASK-005, REQ-005).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/checks/compare_references.py \
        --run ../../OntoKin-local/c285/requalification/references-practice \
        --record docs/engineering/measured-pilot-c285/evidence/requalification/REFERENCES-PRACTICE.json

The run is the output directory of ``references/run_references.py --set practice``. Each delivered GLB under
``ROUTE/TASK/states/NNN/delivery.glb`` is hashed here from its bytes, and compared with the state's SHA-256 that
C284's ``evidence/REFERENCES.json`` records for the same practice case and route; the verdicts, the success, the
recovery mechanism, the number of accepted states and the sequence of (tool, outcome) of each request are compared
too. C284's record also holds the rows of the scored variants: this script keeps only the rows whose ``set`` is
``practice``, prints nothing of any row, and refuses a run directory that holds a case that is not a practice case.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
C284 = ROOT / "docs/engineering/route-comparison-c284"


def sha(p: Path) -> str:
    """In the form that the runner records: ``sha256:`` and the hex digest."""
    return "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--record", type=Path, required=True)
    a = ap.parse_args(argv)
    recorded = json.loads((C284 / "evidence/REFERENCES.json").read_text(encoding="utf-8"))
    practice = {(r["task"], r["route"]): r for r in recorded["rows"] if r["set"] == "practice"}
    run = json.loads((a.run / "REFERENCES.json").read_text(encoding="utf-8"))
    if run["set"] != "practice" or any(r["set"] != "practice" for r in run["rows"]):
        raise SystemExit("the run holds a case that is not a practice case")
    rows, differences = [], []
    for r in run["rows"]:
        key = (r["task"], r["route"])
        c = practice.get(key)
        state_dirs = sorted((a.run / r["route"] / r["task"] / "states").iterdir())
        on_disk = [sha(d / "delivery.glb") for d in state_dirs]
        row = {"task": r["task"], "route": r["route"], "kind": r["kind"],
               "glb_sha256_on_disk": on_disk,
               "glb_sha256_recorded_by_c284": [s["glb_sha256"] for s in c["states"]] if c else None,
               "verdicts": r["verdicts"], "verdicts_recorded_by_c284": c["verdicts"] if c else None,
               "passed": r["passed"], "mechanism": r["mechanism"], "accepted_states": r["accepted_states"],
               "requests": [(q["tool"], q["outcome"]) for q in r["requests"]], "seconds": r["seconds"]}
        diff = []
        if c is None:
            diff.append("no recorded practice row")
        else:
            if on_disk != row["glb_sha256_recorded_by_c284"]:
                diff.append("delivered GLB SHA-256")
            if [s["glb_sha256"] for s in r["states"]] != on_disk:
                diff.append("the run's own state hashes differ from the bytes on disk")
            for f in ("verdicts", "passed", "mechanism", "accepted_states"):
                if r[f] != c[f]:
                    diff.append(f)
            if row["requests"] != [(q["tool"], q["outcome"]) for q in c["requests"]]:
                diff.append("requests (tool, outcome)")
        row["equal"] = not diff
        row["differences"] = diff
        rows.append(row)
        if diff:
            differences.append({"task": r["task"], "route": r["route"], "what": diff})
    missing = sorted(set(practice) - {(r["task"], r["route"]) for r in run["rows"]})
    out = {"schema": "ontokin.c285.references-practice/1", "task": "TASK-005", "requirements": ["REQ-005", "REQ-006"],
           "run": {"code_revision": run["code_revision"], "uncommitted_at_run": run["uncommitted_at_run"],
                   "started_utc": run["started_utc"], "ended_utc": run["ended_utc"], "set": run["set"],
                   "files_sha256": run["files_sha256"]},
           "recorded": {"record": "docs/engineering/route-comparison-c284/evidence/REFERENCES.json",
                        "code_revision": recorded["code_revision"], "practice_rows": len(practice),
                        "files_sha256_equal": run["files_sha256"] == recorded["files_sha256"],
                        "files_that_differ": sorted(k for k in run["files_sha256"] if run["files_sha256"][k] != recorded["files_sha256"].get(k))},
           "cases": len(rows), "missing_cases": missing, "all_equal": not differences and not missing,
           "differences": differences, "rows": rows}
    a.record.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("cases", "missing_cases", "all_equal", "differences")}
                     | {"files_sha256_equal": out["recorded"]["files_sha256_equal"]}, indent=1))
    return 0 if out["all_equal"] else 1


if __name__ == "__main__":
    sys.exit(main())
