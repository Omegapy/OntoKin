"""Compare two package runs at one revision (TASK-026's second run).

    .venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/compare_runs.py RUN_A RUN_B --out REPLAY.json

It compares, for both routes and each case, the outcomes and checks, and for the Blender route
also the decision, the mechanism, the start, retained and rebuilt GLB digests, every row of the
per-property table and the controls; for the OntoKin route C272's case results and controls.
Elapsed times and run-specific locations are not compared. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

CASES = ("V1", "V2", "N1")


def blender_case(run: Path, case: str) -> dict:
    base = run / "blender" / "cases" / case
    judgment = json.loads((base / "judgment.json").read_text(encoding="utf-8"))
    files = base / "record" / "files"
    glb = lambda name: hashlib.sha256((files / name / "assembly.glb").read_bytes()).hexdigest()  # noqa: E731
    rebuilt = base / "rebuild" / "retained" / "rebuilt" / "assembly.glb"
    decision = json.loads((base / "record" / "decision.json").read_text(encoding="utf-8"))
    return {"pass": judgment["pass"], "faults": judgment["faults"],
            "table": [(row["property"], row["outcome"]) for row in judgment["table"]],
            "rows": [(row.get("part"), row.get("check"), row.get("outcome")) for row in judgment["rows"]],
            "decision": decision["status"], "reason": decision["reason"],
            "startGlb": glb("start-artifacts"), "retainedGlb": glb("retained-artifacts"),
            "rebuiltGlb": hashlib.sha256(rebuilt.read_bytes()).hexdigest() if rebuilt.is_file() else None}


def summary(run: Path) -> dict:
    results = json.loads((run / "RESULTS.json").read_text(encoding="utf-8"))
    blender = results["routes"]["blender-python"]
    ontokin = results["routes"]["ontokin"]
    return {
        "revision": results["revision"], "passed": results["passed"],
        "blender": {"cases": {c: blender_case(run, c) for c in CASES},
                    "protocol": {k: blender["protocol"][k] for k in ("stale", "acceptedUnchangedAfterFailure", "retry")},
                    "endToEnd": [(r["id"], r["passed"]) for r in blender["controls"]["endToEnd"]],
                    "readerPassed": blender["controls"]["readerPassed"]},
        "ontokin": {"cases": {c: {k: v for k, v in (ontokin["cases"][c] or {}).items() if k != "identities"} for c in CASES},
                    "identities": {c: (ontokin["cases"][c] or {}).get("identities") for c in CASES},
                    "controls": ontokin["controls"]},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_a", type=Path)
    parser.add_argument("run_b", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    a, b = summary(args.run_a.resolve()), summary(args.run_b.resolve())
    differences = []

    def compare(path, x, y):
        if x != y:
            differences.append(path)
    compare("revision", a["revision"], b["revision"])
    compare("passed", a["passed"], b["passed"])
    for c in CASES:
        for k in a["blender"]["cases"][c]:
            compare(f"blender.{c}.{k}", a["blender"]["cases"][c][k], b["blender"]["cases"][c][k])
        for k in a["ontokin"]["cases"][c]:
            compare(f"ontokin.{c}.{k}", a["ontokin"]["cases"][c][k], b["ontokin"]["cases"][c][k])
    for k in ("protocol", "endToEnd", "readerPassed"):
        compare(f"blender.{k}", a["blender"][k], b["blender"][k])
    compare("ontokin.controls", a["ontokin"]["controls"], b["ontokin"]["controls"])
    compare("ontokin.identities", a["ontokin"]["identities"], b["ontokin"]["identities"])
    record = {"schema": "ontokin.c273.replay/1", "revision": a["revision"], "runs": ["first", "second"],
              "compared": "for each route and case the outcome and checks; for the Blender route the decision, the start, retained and rebuilt GLB digests, every per-property row, the judgment's rows and faults, the protocol exercise and the controls; for the OntoKin route C272's case results, identities and controls. Elapsed times and locations are not compared.",
              "equal": not differences, "differences": differences,
              "blenderGlbs": {c: {k: a["blender"]["cases"][c][k] for k in ("startGlb", "retainedGlb", "rebuiltGlb")} for c in CASES},
              "tableRows": {c: len(a["blender"]["cases"][c]["table"]) for c in CASES}}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"equal": record["equal"], "differences": differences[:10]}))
    return 0 if record["equal"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
