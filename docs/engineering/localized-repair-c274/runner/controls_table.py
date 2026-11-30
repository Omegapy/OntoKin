"""Render the controls table and publish the control evidence (TASK-035).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/controls_table.py \
        --controls RUN_DIR --parity RUN_DIR --boundary RUN_DIR --evidence DIR

It reads the results of `controls.py`, `parity_through_runner.py`, `access_boundary.py` and the
checks' committed boundary-control results, writes their summaries without machine paths into
the evidence directory, and prints the rows of the table in CONTROLS.md.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

HOST = re.compile(r"/(?:Users|Volumes|private)/[^\s\"']*")


def clean(value):
    if isinstance(value, str):
        return HOST.sub("<host path>", value)
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, list):
        return [clean(v) for v in value]
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--controls", required=True)
    parser.add_argument("--parity", required=True)
    parser.add_argument("--boundary", required=True)
    parser.add_argument("--evidence", required=True)
    args = parser.parse_args()
    ev = Path(args.evidence)
    ev.mkdir(parents=True, exist_ok=True)
    runs = json.loads((Path(args.controls) / "results.json").read_text())
    rows = []
    for r in runs["controls"]:
        rows.append({"id": r["id"], "route": r["route"], "case": r["case"], "expect": r["expect"], "found": r.get("found"),
                     "passed": (r.get("verdict") or {}).get("ok"), "terminal": r["terminal"],
                     "outcomeRow": ((r.get("judgment") or {}).get("outcome") or {}).get("row"),
                     "quarantine": ((r.get("judgment") or {}).get("flags") or {}).get("quarantine"),
                     "seconds": r["seconds"], "error": r.get("error")})
    summary = runs.get("summary") or {}
    (ev / "RUNNER-CONTROLS.json").write_text(json.dumps(clean({"schema": "ontokin.c274.control-run-summary/1",
        "runner": runs["runner"], "controls": rows, "summary": summary, "note": runs["note"]}), indent=1) + "\n")
    parity = json.loads((Path(args.parity) / "results.json").read_text())
    (ev / "PARITY-THROUGH-RUNNER.json").write_text(json.dumps(clean(parity), indent=1, default=str) + "\n")
    boundary = json.loads((Path(args.boundary) / "results.json").read_text())
    (ev / "ACCESS-BOUNDARY.json").write_text(json.dumps(clean(boundary), indent=1) + "\n")
    for r in rows:
        f = r["found"] or {}
        print(f"| {r['id']} | {r['route']} | {r['case']} | {', '.join(f'{k} {v}' for k, v in r['expect'].items())} | "
              f"{r['outcomeRow']} | {'passed' if r['passed'] else 'FAILED'} |")
    print(json.dumps({"runner controls": len(rows), "passed": sum(1 for r in rows if r["passed"]),
                      "parity": [(c["id"], c["passed"]) for c in parity["controls"]],
                      "boundary": boundary["passed"]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
