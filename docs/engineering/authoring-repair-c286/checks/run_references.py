#!/usr/bin/env python3
"""C286 TASK-014: the scripted references of the twenty development cases through ``ontokin.author/0.3``.

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/run_references.py \
        --out ../OntoKin-local/c286/references-N --record docs/engineering/authoring-repair-c286/evidence/REFERENCES.json

For each of C284's twenty cases (MANIFEST.json), from its frozen starting state, the attempt is prepared by C284's
runner (``run_attempt.verify_inputs`` and ``prepare``: the server is ``python -m ontokin.authoring serve`` in its
default listing, 0.3's nine tools), a scripted client (C284's ``practice_examples.Client``, unchanged) carries out the
steps of ``checks/reference.py``, the accepted states are collected by C284's ``collect_states`` and C284's scorer
judges the case from those files (``scorer.score_attempt``). Every file of C284 is imported read-only.

The record gives for each case its calls that read and that change, the lengths of its answers, and the scorer's
verdicts. One further case (``displaced``) adds the workbench's top 100 mm above its declared place on WB-P1's
starting state, and reads the displacement from the change result's bounds, without a preview. Output lies under
``--out``, outside every checkout.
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
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
for p in (str(C284 / "scorer"), str(C284 / "runner"), str(C284 / "assemblies"), str(C284 / "routes/ontokin")):
    if p not in sys.path:
        sys.path.insert(0, p)
import practice_examples as P  # noqa: E402  (C284's scripted client, unchanged)

R, scorer = P.R, P.scorer
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("c286_reference", HERE / "reference.py")
REF = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(REF)


class TimedClient(P.Client):
    def call(self, tool: str, arguments: dict) -> tuple[str, bool]:
        started = time.monotonic()
        text, error = super().call(tool, arguments)
        self.calls[-1]["elapsed_s"] = round(time.monotonic() - started, 3)
        return text, error


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepared(task: str, out: Path) -> TimedClient:
    inputs = R.verify_inputs("ontokin", task)
    out.mkdir(parents=True)
    R.prepare("ontokin", inputs, out, R.pinned_blender(), str(ROOT / ".venv/bin/python"), "REFR")
    return TimedClient(out)


def count(calls: list) -> dict:
    reads = [c for c in calls if c["tool"] in REF.READS]
    changes = [c for c in calls if c["tool"] in REF.CHANGES]
    return {"calls": len(calls), "reads": len(reads), "changes": len(changes),
            "other": len(calls) - len(reads) - len(changes), "discover": sum(c["tool"] == "discover" for c in calls),
            "preview": sum(c["tool"] == "preview" for c in calls)}


def run_case(entry: dict, out: Path) -> dict:
    declaration = scorer.declaration_of(entry["id"])
    started = time.monotonic()
    client = prepared(entry["id"], out)
    try:
        steps = REF.Steps(client, declaration)
        outcomes = steps.run()
    finally:
        client.close()
    seconds = round(time.monotonic() - started, 2)
    R.write_json(out / "calls.json", client.calls)
    states = R.collect_states("ontokin", out)
    result = scorer.score_attempt(out, entry["id"])
    verdicts = dict(result["verdicts"])
    if declaration["kind"] != "recovery":
        verdicts["recovery"] = "not applicable"
    mechanism = (result.get("mechanism") or {}).get("mechanism")
    passed = (result["passed"] and all(o["as_expected"] for o in outcomes)
              and (declaration["kind"] != "recovery" or mechanism == "route"))
    accepted = [a for a in steps.answers if a["answer"].get("outcome") == "accepted"]
    return {"task": entry["id"], "set": entry["set"], "assembly": entry["assembly"], "kind": declaration["kind"],
            "passed": passed, "verdicts": verdicts, "mechanism": mechanism, "outcomes": outcomes, **count(client.calls),
            "requests": [{"tool": c["tool"], "is_error": c["is_error"], "result_bytes": len(c["result"].encode("utf-8")),
                          "elapsed_s": c["elapsed_s"]} for c in client.calls],
            "accepted_change_results": [{"tool": a["tool"], "bytes": a["bytes"],
                                         "changed_parts": a["answer"]["changed_parts"]["total"]} for a in accepted],
            "findings": result.get("findings", {}), "missing_or_inconclusive": result.get("missing_or_inconclusive", {}),
            "largest_bounds_difference_mm": result.get("largest_bounds_difference_mm"),
            "accepted_states": len(states), "seconds": seconds, "output": f"ontokin/{entry['id']}"}


def run_displaced(out: Path) -> dict:
    """The workbench's top added 100 mm above its declared place: the change result's bounds show it."""
    declaration = scorer.declaration_of("WB-P1")
    client = prepared("WB-P1", out)
    try:
        steps = REF.Steps(client, declaration)
        components = steps.components()
        answer = steps.change("instantiate", {"assembly": steps.obj,
                                              "parts": [steps.part("top", components, offset=(0, 0.1, 0))]})
    finally:
        client.close()
    expected = G_expected("workbench")["top"]
    (part,) = answer["changed_parts"]["items"]
    shift = [round(a - b, 1) for a, b in zip(part["bounds"], expected["bounds"])]
    return {"case": "displaced", "start": "WB-P1", "outcome": answer["outcome"], "part": part["part"],
            "bounds_in_result_mm": part["bounds"], "declared_bounds_mm": expected["bounds"],
            "difference_mm": shift, "shown_without_preview": [c["tool"] for c in client.calls].count("preview") == 0,
            "passed": answer["outcome"] == "accepted" and shift == [0.0, 100.0, 0.0, 0.0, 100.0, 0.0],
            "calls": [c["tool"] for c in client.calls]}


def G_expected(assembly: str) -> dict:
    """The declared bounds of each occurrence of the assembled state, from C284's geometry module (millimetres)."""
    import geometry as G
    expected = G.state(assembly, G.NAMED[assembly], G.assembled_roles(assembly))
    return {role: {"bounds": [round(v, 1) for v in (*p["bounds"][0], *p["bounds"][1])]} for role, p in expected.items()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, help="the record to write")
    parser.add_argument("--only", nargs="*", help="run only these cases (a development run; no record)")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists() or not R.outside(out):
        raise SystemExit("the output directory must be new and lie outside the checkout")
    manifest = json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))
    tasks = [t for t in manifest["tasks"] if not args.only or t["id"] in args.only]
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rows = []
    for entry in tasks:
        row = run_case(entry, out / "ontokin" / entry["id"])
        rows.append(row)
        print(json.dumps({k: row[k] for k in ("task", "passed", "reads", "changes", "verdicts", "seconds")}), flush=True)
    displaced = run_displaced(out / "ontokin" / "displaced")
    print(json.dumps({k: displaced[k] for k in ("case", "passed", "difference_mm")}), flush=True)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    c284_tree = subprocess.run(["git", "rev-parse", "HEAD:docs/engineering/route-comparison-c284"], cwd=ROOT,
                               capture_output=True, text=True).stdout.strip()
    from ontokin.authoring import INTERFACE_ID, interface_code_sha256
    record = {"record": "C286 TASK-014: scripted references of the twenty development cases through ontokin.author/0.3",
              "note": "A scripted client, no model. Engineering figures of a reference, not of a model.",
              "code_revision": revision,
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", "ontokin", str(SCOPE)], cwd=ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(),
              "c284_tree": c284_tree, "started_utc": started_utc,
              "ended_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "scorer": scorer.SCORER_VERSION,
              "files_sha256": {str(p.relative_to(ROOT)): sha256(p) for p in (
                  HERE / "run_references.py", HERE / "reference.py", C284 / "scorer/practice_examples.py",
                  C284 / "scorer/scorer.py", C284 / "scorer/glb_reader.py", C284 / "runner/run_attempt.py",
                  C284 / "routes/ontokin/reference.py", C284 / "assemblies/geometry.py", C284 / "MANIFEST.json")},
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/run_references.py "
                         "--out ../OntoKin-local/c286/references-N --record "
                         "docs/engineering/authoring-repair-c286/evidence/REFERENCES.json",
              "results": "outside every checkout, under the run's --out directory",
              "cases": len(rows), "all_passed": all(r["passed"] for r in rows) and displaced["passed"],
              "failed": [r["task"] for r in rows if not r["passed"]] + ([] if displaced["passed"] else ["displaced"]),
              "rows": rows, "displaced": displaced}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    (out / "REFERENCES.json").write_text(text, encoding="utf-8")
    if args.record and not args.only:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("cases", "all_passed", "failed")}, indent=1))
    return 0 if record["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
