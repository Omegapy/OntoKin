"""The scripted reference of every task on both routes (C284, TASK-018; REQ-006, REQ-015).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/references/run_references.py \
        --out ../OntoKin-local/c284/references-N --record docs/engineering/route-comparison-c284/evidence/REFERENCES.json

A scripted client, which is no model, solves each task on each route through the tools that an agent has. The
attempt is prepared by the runner's own preparation (``run_attempt.prepare``), the route's server is started from the
attempt's ``mcp.json`` and spoken to over JSON-RPC, the accepted states are collected by the runner's
``collect_states``, and the scorer judges the result from those files (``scorer.score_attempt``). The client and its
steps are those of the scorer's practice examples (``scorer/practice_examples.py``), imported unchanged. The steps
come from each task's declaration alone:

| Kind | Steps |
| --- | --- |
| construction | each part to add, under its role's name |
| local edit, dependent change | the named dimension set to the requested value, which must be accepted |
| replacement | the occurrence replaced by the new component, with the new component's own values |
| recovery | the preferred value, which the route must refuse; then the fallback, which it must accept |

``--set practice`` runs the practice cases only. The one execution that is permitted on a scored variant is this
run's (REQ-006): a development run uses ``--set practice``. The results lie in ``--out``, outside every checkout and
every attempt's workspace; the record holds each request, the scorer's verdicts and the states' SHA-256.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
sys.path.insert(0, str(SCOPE / "scorer"))
import practice_examples as P  # noqa: E402  (its client and steps, unchanged)

R, scorer = P.R, P.scorer

STEPS = {"construction": [{"op": "construct", "names": "roles"}],
         "local-edit": [{"op": "set", "value": "preferred", "expect": "accepted"}],
         "dependent-change": [{"op": "set", "value": "preferred", "expect": "accepted"}],
         "replacement": [{"op": "replace"}],
         "recovery": [{"op": "set", "value": "preferred", "expect": "refused"},
                      {"op": "set", "value": "fallback", "expect": "accepted"}]}


class TimedClient(P.Client):
    def call(self, tool: str, arguments: dict) -> tuple[str, bool]:
        started = time.monotonic()
        text, error = super().call(tool, arguments)
        self.calls[-1]["elapsed_s"] = round(time.monotonic() - started, 3)
        return text, error


def outcome(route: str, call: dict) -> str:
    """What the route answered: accepted, refused, built, or an error."""
    if route == "ontokin":
        try:
            answer = json.loads(call["result"])
        except ValueError:
            return "error"
        if "error" in answer:
            return "error: " + str(answer["error"].get("code"))
        return answer.get("outcome") or ("answered" if not call["is_error"] else "error")
    first = call["result"].splitlines()[0] if call["result"] else ""
    if call["tool"] == "submit":
        return "accepted" if first.startswith("decision: accepted") else "refused"
    if call["tool"] == "build":
        return "built" if "status: built" in call["result"] else "refused"
    return "error" if call["is_error"] else "done"


def run_reference(entry: dict, route: str, out: Path) -> dict:
    declaration = scorer.declaration_of(entry["id"])
    inputs = R.verify_inputs(route, entry["id"])
    out.mkdir(parents=True)
    R.prepare(route, inputs, out, R.pinned_blender(), str(R.ROOT / ".venv/bin/python"), "REFR")
    started = time.monotonic()
    client = TimedClient(out)
    try:
        steps = (P.OntoKinSteps if route == "ontokin" else P.BlenderSteps)(client, declaration)
        for step in STEPS[declaration["kind"]]:
            getattr(steps, step["op"])(step)
    finally:
        client.close()
    seconds = round(time.monotonic() - started, 2)
    R.write_json(out / "calls.json", client.calls)
    states = R.collect_states(route, out)
    result = scorer.score_attempt(out, entry["id"])
    verdicts = dict(result["verdicts"])
    if declaration["kind"] != "recovery":
        verdicts["recovery"] = "not applicable"
    mechanism = (result.get("mechanism") or {}).get("mechanism")
    passed = result["passed"] and (declaration["kind"] != "recovery" or mechanism == "route")
    return {"task": entry["id"], "set": entry["set"], "assembly": entry["assembly"], "kind": declaration["kind"],
            "route": route, "passed": passed, "verdicts": verdicts, "mechanism": mechanism,
            "findings": result.get("findings", {}), "missing_or_inconclusive": result.get("missing_or_inconclusive", {}),
            "siblings": result.get("siblings"), "largest_bounds_difference_mm": result.get("largest_bounds_difference_mm"),
            "requests": [{"tool": c["tool"], "arguments": c["arguments"], "is_error": c["is_error"],
                          "outcome": outcome(route, c), "elapsed_s": c["elapsed_s"]} for c in client.calls],
            "accepted_states": len(states), "states": [{"index": s["index"], "glb_sha256": s["glb_sha256"]} for s in states],
            "seconds": seconds, "output": f"{route}/{entry['id']}"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, help="the record to write (only for --set all)")
    parser.add_argument("--set", choices=("practice", "all"), default="all")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists() or not R.outside(out):
        raise SystemExit("the output directory must be new and lie outside the checkout")
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    tasks = [t for t in manifest["tasks"] if args.set == "all" or t["set"] == "practice"]
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rows = []
    for entry in tasks:
        for route in R.ROUTES:
            row = run_reference(entry, route, out / route / entry["id"])
            rows.append(row)
            print(json.dumps({k: row[k] for k in ("task", "route", "passed", "verdicts", "mechanism", "seconds")}), flush=True)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=R.ROOT, capture_output=True, text=True).stdout.strip()
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    record = {"schema": "ontokin.c284.references/1", "task": "TASK-018", "requirements": ["REQ-006", "REQ-015"],
              "code_revision": revision,
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", str(SCOPE)], cwd=R.ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "started_utc": started_utc, "ended_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "set": args.set, "scorer": scorer.SCORER_VERSION,
              "files_sha256": {str(p.relative_to(SCOPE)): sha(p) for p in (
                  HERE / "run_references.py", SCOPE / "scorer/practice_examples.py", SCOPE / "scorer/scorer.py",
                  SCOPE / "scorer/glb_reader.py", SCOPE / "routes/ontokin/reference.py", SCOPE / "routes/blender/designs.py",
                  SCOPE / "runner/run_attempt.py", SCOPE / "MANIFEST.json")},
              "results": "outside every checkout and every attempt's workspace, under the run's --out directory",
              "tasks": len(tasks), "cases": len(rows), "all_passed": all(r["passed"] for r in rows),
              "failed": [(r["task"], r["route"]) for r in rows if not r["passed"]], "rows": rows}
    text = P.label(json.dumps(record, indent=1, ensure_ascii=False)) + "\n"
    (out / "REFERENCES.json").write_text(text, encoding="utf-8")
    if args.record and args.set == "all":
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("tasks", "cases", "all_passed", "failed")}, indent=1))
    return 0 if record["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
