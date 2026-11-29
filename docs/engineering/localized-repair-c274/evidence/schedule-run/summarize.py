"""Publish the summary of one run of the launch command (TASK-043), without machine paths.

    .venv/bin/python -I -B docs/engineering/localized-repair-c274/evidence/schedule-run/summarize.py RUN_DIR OUT_JSON

It reads the run's results.json, labels.json, preflight.json and every attempt's record and
judgment, and writes what the evidence needs: the order of the attempts against RP's frozen
order, the configuration of every attempt, the plan in force, each attempt's outcome, and the
result tables. The run itself stays outside every checkout. It changes nothing in the run.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
HOST = re.compile(r"/(?:Users|Volumes|private|tmp)/[^\s\"']*")


def clean(value):
    if isinstance(value, str):
        return HOST.sub("<host path>", value)
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, list):
        return [clean(v) for v in value]
    return value


def frozen_order() -> list[dict]:
    design = json.loads((REPO / "docs/engineering/localized-repair-c253/RUN-PLAN.json").read_bytes())["design"]
    rows = []
    for rep, (cases, routes) in enumerate(zip(design["taskOrderByRepetition"], design["routeOrderByRepetition"]), start=1):
        for case in cases:
            for route in routes:
                rows.append({"routeId": route, "caseId": case, "repetition": rep})
    return rows


def first(entries, kind):
    return next((e["body"] for e in entries if e["kind"] == kind), None)


def main() -> int:
    run, out = Path(sys.argv[1]), Path(sys.argv[2])
    results_raw = (run / "results.json").read_bytes()
    results = json.loads(results_raw)
    preflight = json.loads((run / "preflight.json").read_bytes())
    attempts = []
    for row in results["attempts"]:
        adir = run / "attempts" / row["opaqueId"]
        entries = [json.loads(line) for line in (adir / "attempt.jsonl").read_text().splitlines() if line.strip()]
        start, terminal = first(entries, "attempt-start"), first(entries, "terminal")
        judgment = json.loads((adir / "judgment.json").read_bytes())
        o = judgment["outcome"]
        attempts.append({
            "n": row["n"], "routeId": row["routeId"], "caseId": row["caseId"], "repetition": row["repetition"],
            "opaqueId": row["opaqueId"], "attemptIdInRecord": start["attemptId"],
            "modelMethod": start["model"]["method"], "configurationSha256": start["model"]["configurationSha256"],
            "plan": start["plan"], "limits": start["limits"], "runner": start["runner"],
            "inputs": {k: start["inputs"][k] for k in ("taskSheetSha256", "packSha256", "toolDefinitionsSha256", "requestSection")},
            "terminal": {k: terminal[k] for k in ("cause", "limit", "incidentKind", "submissions", "repairs", "elapsedS")},
            "chainOk": row["chainOk"], "seconds": row["seconds"],
            "state": row.get("state"), "checks": row.get("checks"),
            "judgment": {"row": o["row"], "denominator": o.get("denominator"), "finalPassed": judgment["final"]["passed"],
                         "firstPassPassed": judgment["firstPass"]["passed"], "n1Passed": judgment["n1"]["passed"],
                         "n1Mechanism": judgment["n1"]["mechanism"], "tokens": judgment["tokens"],
                         "toolCalls": o.get("toolCalls"), "repairs": o.get("repairs"), "elapsedS": o.get("elapsedS"),
                         "quarantine": judgment["flags"]["quarantine"], "quarantineReasons": judgment["flags"]["quarantineReasons"]}})
    order = frozen_order()
    found = [{k: a[k] for k in ("routeId", "caseId", "repetition")} for a in attempts]
    configurations = sorted({a["configurationSha256"] for a in attempts})
    doc = {
        "schema": "ontokin.c274.schedule-run-summary/1",
        "kind": results["kind"],
        "statement": ("A test of the launch command over the complete schedule with the fake provider, whose stand-in author "
                      "makes each case's frozen edit. It is not a measured run: no model worked on any case, and nothing here "
                      "describes how a model performs on either route."),
        "commands": [".venv/bin/python -I -B docs/engineering/localized-repair-c274/runner/qualify_trial.py draft-admission --out <OntoKin-local>/c274/schedule/draft-REV.json",
                     ".venv/bin/python -I -B docs/engineering/localized-repair-c274/runner/qualify_trial.py run --admission <OntoKin-local>/c274/schedule/draft-REV.json --provider fake --out <OntoKin-local>/c274/schedule/run-REV"],
        "runner": results["runner"], "admission": clean(results["admission"]),
        "preflight": results.get("preflight"),
        "preflightDetail": {"problems": preflight["problems"], "boundaryPassed": preflight["boundaryPassed"],
                            "seconds": results["preflightSeconds"], "measured": clean(preflight["measured"])},
        "byRouteAndCase": results.get("byRouteAndCase"),
        "resultsSha256": hashlib.sha256(results_raw).hexdigest(),
        "counts": {"attempts": len(attempts), "valid": sum(1 for a in attempts if a["caseId"] in ("V1", "V2")),
                   "invalid": sum(1 for a in attempts if a["caseId"] == "N1")},
        "orderMatchesRunPlan": found == order,
        "configurations": configurations, "oneConfiguration": len(configurations) == 1,
        "attempts": attempts,
        "summary": clean(results["summary"]),
        "populationInterval": results["populationInterval"], "populationIntervalReason": results["populationIntervalReason"],
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({"out": str(out.name), "attempts": len(attempts), "order": doc["orderMatchesRunPlan"],
                      "oneConfiguration": doc["oneConfiguration"], "rows": sorted({(a["caseId"], a["judgment"]["row"]) for a in attempts})}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
