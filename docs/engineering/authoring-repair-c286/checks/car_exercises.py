#!/usr/bin/env python3
"""C286 TASK-015: C283's five exercises on the car, replayed through ``ontokin.author/0.3`` (REQ-014).

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/car_exercises.py \
        --out ../OntoKin-local/c286/car-exercises-N --record docs/engineering/authoring-repair-c286/evidence/CAR-EXERCISES.json

A scripted client, which is no model, starts ``python -m ontokin.authoring serve`` in its default listing (0.3's
nine tools) on a new store holding the car's prepared project (``examples/authoring/closed-exterior``, the project
that C283's sessions started from) and sends, in one session:

0. the construction: one ``instantiate`` with ``parts``, the fourteen parts of C283's construction plan
   (``exterior_source.instantiate_plan()``), each component and parameter first checked in ``components``;
1. dependent dimension change: ``edit`` of ``car.wheelbase`` to ``2700[mm]``;
2. component replacement: four ``replace`` requests, each wheel set by ``WheelSetDished`` under the declared name
   ``<wheel>_dished``, with no ``set``;
3. localized appearance change: ``edit`` of ``car.paint``;
4. invalid edit and recovery: ``edit`` of ``car.overall_height`` to ``1500`` (no unit: refused), then ``1500[mm]``;
5. stale revision and recovery: ``edit`` of ``car.ground_clearance`` to ``150[mm]`` against the revision at which the
   exercises began (refused as stale), then the same edit against the accepted revision that the refusal names.

The requests are those of C283's declarations (``evidence/EXERCISE-DECLARATIONS.json``). A change whose answer says
that its outcome is not known is settled as 0.3's answer says: the same request is sent again under its request_id.

What of C283's judging is reused, read-only and unchanged: ``exercises.locate`` finds each exercise's requests by their
content in this session's calls; ``exercises.mapped`` and ``exercises.name_map`` map the declared names;
``compare_revisions.snapshot`` reads both revisions of an exercise from a copy of the store through the interface's
public ``inspect`` and the delivered GLB, and ``compare_revisions.judge`` compares them against the declaration;
``exercises.refusal`` and ``exercises.judge_refusal`` judge the refusals of exercises 4 and 5, with the store's
verification by C283's ``sessions/verify_session.verify_store``. What differs: the requests are this script's own, in
one session, so an exercise's base revision is the ``expected_revision`` that its first request sent (0.3's short
accepted result carries no ``base_revision``; section D6), and the calls between the stale refusal and its recovery
are read from this client's own log in place of a model's stream. No file of C283 changes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C283 = ROOT / "docs/engineering/stage3-geometry-repair-c283"
for path in (str(ROOT), str(C283 / "checks"), str(C283 / "sessions")):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402  (C283's, read only)
import exercises as X  # noqa: E402  (C283's, read only)
import exterior_source  # noqa: E402  (C283's, read only)
import verify_session  # noqa: E402  (C283's, read only)

from ontokin.authoring import INTERFACE_ID, interface_code_sha256  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface  # noqa: E402
from ontokin.authoring.mcp_client import StdioClient  # noqa: E402

PROJECT = ROOT / "examples/authoring/closed-exterior/bundle.json"
CHANGES = ("edit", "instantiate", "replace")
RESENDS = 40


class Session:
    """One adapter session in its default listing, with every call logged in C283's form."""

    def __init__(self, store: Path, outputs: Path):
        env = {"PATH": "/usr/bin:/bin", "PYTHONPATH": str(ROOT), "TMPDIR": os.environ.get("TMPDIR", "/tmp")}
        self.client = StdioClient.start(store=store, project="car", outputs=outputs, env=env, cwd=ROOT, tools=None,
                                        python=str(ROOT / ".venv/bin/python"))
        self.client.initialize()
        self.tools = [t["name"] for t in self.client.request("tools/list", {})[0]["result"]["tools"]]
        self.log: list[dict] = []
        self.ids = 0

    def call(self, tool: str, arguments: dict) -> dict:
        started = time.monotonic()
        reply = self.client.tool(tool, arguments)
        text = "".join(c.get("text", "") for c in reply.get("content", []) if c.get("type") == "text")
        answer = reply.get("structured") or {"rpc_error": reply.get("rpc_error")}
        self.log.append({"session": 1, "call": len(self.log) + 1, "tool": tool, "arguments": arguments,
                         "is_error": bool(reply.get("is_error")), "answer": answer,
                         "bytes": len(text.encode("utf-8")), "elapsed_s": round(time.monotonic() - started, 2)})
        return answer

    def change(self, tool: str, expected_revision: str, **arguments) -> dict:
        """One change; an outcome not known is settled by sending the same request again, as 0.3 says."""
        self.ids += 1
        request = {"request_id": f"c286-car-{self.ids}", "expected_revision": expected_revision, **arguments}
        answer = self.call(tool, request)
        for _ in range(RESENDS):
            if answer.get("outcome") != "unknown":
                break
            time.sleep(5)
            answer = self.call(tool, request)
        return answer

    def close(self) -> int:
        return self.client.close()


def construction(session: Session, revision: str) -> dict:
    """The fourteen parts of C283's plan in one instantiate, each checked against the component view first."""
    listed = {c["name"]: c for c in session.call("components", {})["components"]}
    plan = exterior_source.instantiate_plan()
    for action in plan:
        component = listed.get(action["component"])
        if component is None:
            raise RuntimeError(f"the component view does not list {action['component']}")
        missing = [s["param"] for s in action["set"] if s["param"] not in {p["name"] for p in component["params"]}]
        if missing:
            raise RuntimeError(f"{action['component']} lists no parameter {missing}")
    parts = [{k: a[k] for k in ("component", "name", "offset", "set")} for a in plan]
    return session.change("instantiate", revision, assembly="car", parts=parts)


def edit(session: Session, revision: str, path: str, value: str) -> dict:
    return session.change("edit", revision, set=[{"path": path, "value": value}])


def perform(session: Session, declarations: dict) -> dict:
    """The construction and the five exercises; returns the revisions at which each began and ended."""
    marks = {"start": session.call("design", {})["accepted_revision"]}
    built = construction(session, marks["start"])
    if built.get("outcome") != "accepted":
        raise RuntimeError(f"the construction was not accepted: {json.dumps(built)[:600]}")
    revision = marks["constructed"] = built["accepted_revision"]
    ex = {e["exercise"]: e for e in declarations["exercises"]}
    (item,) = ex[1]["request"]["set"]
    revision = edit(session, revision, item["path"], item["value"]).get("accepted_revision", revision)
    request = ex[2]["request"]
    for part, name in zip(request["parts"], request["names"]):
        answer = session.change("replace", revision, assembly="car", part=part, component=request["component"],
                                name=name)
        revision = answer.get("accepted_revision", revision)
    (item,) = ex[3]["request"]["set"]
    revision = edit(session, revision, item["path"], item["value"]).get("accepted_revision", revision)
    (invalid,), (valid,) = ex[4]["request"]["invalid"]["set"], ex[4]["request"]["recovery"]["set"]
    refused = edit(session, revision, invalid["path"], invalid["value"])
    revision = edit(session, refused.get("accepted_revision", revision), valid["path"],
                    valid["value"]).get("accepted_revision", revision)
    (item,) = ex[5]["request"]["stale"]["set"]
    stale = edit(session, marks["constructed"], item["path"], item["value"])
    revision = edit(session, stale.get("accepted_revision", revision), item["path"],
                    item["value"]).get("accepted_revision", revision)
    marks["end"] = revision
    return marks


def judged(session_log: list, declarations: dict, store: Path) -> tuple[list, dict]:
    """Each exercise judged as C283 judges it, from a copy of the store."""
    calls = [c for c in session_log if c["tool"] in CHANGES]
    located = X.locate(calls)
    names = X.name_map(calls)
    results, snaps = [], {}
    with tempfile.TemporaryDirectory(prefix="c286-car-judge-") as tmp:
        copy = Path(tmp) / "store"
        shutil.copytree(store, copy)
        db_path = copy / "program-agent.sqlite3"
        verify = {"projects": {"car": verify_session.verify_store(db_path)}}
        ui = AuthoringInterface(copy, "car", Path(tmp) / "outputs", call_timeout=600)
        try:
            for declaration in declarations["exercises"]:
                number = declaration["exercise"]
                where = located[number]
                counts = declaration.get("counts_toward_two_structural_successes")
                if isinstance(where, str):
                    results.append({"exercise": number, "name": declaration["name"], "passed": False,
                                    "not_found": where, "counts_toward_two_structural_successes": counts})
                    continue
                requests = where["requests"]
                before = requests[0]["arguments"]["expected_revision"]
                after = requests[-1]["answer"]["accepted_revision"]
                for revision in (before, after):
                    if revision not in snaps:
                        snaps[revision] = compare_revisions.snapshot(ui, revision)
                judged_declaration, differences = X.mapped(declaration, names, {})
                result = compare_revisions.judge(snaps[before], snaps[after], judged_declaration)
                result["requests"] = [{"call": r["call"], "tool": r["tool"], "request_id": r["arguments"]["request_id"],
                                       "arguments": r["arguments"], "expected_revision": r["arguments"]["expected_revision"],
                                       "edit_revision": r["answer"].get("edit_revision"),
                                       "accepted_revision": r["answer"]["accepted_revision"], "answer_bytes": r["bytes"],
                                       "answer_fields": sorted(r["answer"])} for r in requests]
                chained = all(a["answer"]["accepted_revision"] == b["arguments"]["expected_revision"]
                              for a, b in zip(requests, requests[1:]))
                result["requests_form_one_line"] = chained
                result["name_differences"] = differences
                if number == 2:
                    replaced = [r["arguments"].get("part") for r in requests]
                    result["request_differences"] = {
                        "parts_replaced": replaced, "four_wheel_sets_once_each": sorted(replaced) == sorted(X.WHEELS),
                        "names_as_declared": all(names.get(old) == change["name"][1] for old, change in
                                                 declaration["expected_to_change_by_structure"].items()),
                        "set_as_declared": all(not r["arguments"].get("set") for r in requests)}
                    result["passed"] = result["passed"] and result["request_differences"]["four_wheel_sets_once_each"]
                result["passed"] = result["passed"] and chained
                if "refused" in where:
                    refused = X.refusal(where["refused"], verify)
                    between = [{"call": c["call"], "tool": c["tool"]} for c in session_log
                               if where["refused"]["call"] < c["call"] < requests[0]["call"]]
                    result["refusal"] = X.judge_refusal(number, refused, before, requests[0], db_path, between)
                    result["refusal"]["answer_bytes"] = where["refused"]["bytes"]
                    result["recovery_passed"] = result["passed"]
                    result["passed"] = result["passed"] and result["refusal"]["passed"]
                result["counts_toward_two_structural_successes"] = counts
                results.append(result)
                print(number, declaration["name"], "passed" if result["passed"] else "FAILED",
                      [p for p, r in result["objects"].items() if not r["matches"]], flush=True)
        finally:
            ui.close()
    return results, {"verify": {k: v for k, v in verify["projects"]["car"].items() if k != "edits"},
                     "revisions": {rev: compare_revisions.strip_positions(s) for rev, s in snaps.items()}}


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, help="the record to write")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists() or str(out).startswith(str(ROOT) + os.sep):
        raise SystemExit("the output directory must be new and lie outside the checkout")
    out.mkdir(parents=True)
    store, outputs = out / "store", out / "outputs"
    declarations = json.loads((C283 / "evidence/EXERCISE-DECLARATIONS.json").read_text(encoding="utf-8"))
    bundle = json.loads(PROJECT.read_text(encoding="utf-8"))
    AuthoringInterface.create_project(store, "car", bundle, outputs=outputs).close()
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    began = time.monotonic()
    session = Session(store, outputs)
    try:
        marks = perform(session, declarations)
    finally:
        closed = session.close()
    session_seconds = round(time.monotonic() - began, 1)
    (out / "calls.json").write_text(json.dumps(session.log, indent=1) + "\n", encoding="utf-8")
    results, extra = judged(session.log, declarations, store)
    changes = [c for c in session.log if c["tool"] in CHANGES]
    structural = [r["exercise"] for r in results if r["counts_toward_two_structural_successes"] and r["passed"]]
    record = {
        "record": "C286 TASK-015: C283's five exercises on the car, replayed through ontokin.author/0.3",
        "note": "A scripted client, no model. Engineering figures of a replay, not of a model.",
        "code_revision": git("rev-parse", "HEAD"),
        "uncommitted_at_run": git("status", "--porcelain", "--", "ontokin", str(SCOPE)).splitlines(),
        "interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(),
        "listed_tools": session.tools, "adapter_exit": closed,
        "c283_tree": git("rev-parse", "HEAD:docs/engineering/stage3-geometry-repair-c283"),
        "starting_project": {"path": str(PROJECT.relative_to(ROOT)),
                             "bundle_sha256": hashlib.sha256(PROJECT.read_bytes()).hexdigest()},
        "declarations_sha256": hashlib.sha256((C283 / "evidence/EXERCISE-DECLARATIONS.json").read_bytes()).hexdigest(),
        "reused_from_c283": ["checks/exercises.py: locate, name_map, mapped, refusal, judge_refusal, source_row",
                             "checks/compare_revisions.py: snapshot, judge, strip_positions",
                             "checks/exterior_source.py: instantiate_plan", "sessions/verify_session.py: verify_store",
                             "evidence/EXERCISE-DECLARATIONS.json"],
        "differences_from_c283": [
            "the requests are this script's own, sent in one session through 0.3's default listing; C283's judge "
            "found a model's requests in its recorded sessions",
            "an exercise's base revision is the expected_revision its first request sent: 0.3's short accepted "
            "result carries no base_revision (section D6)",
            "the calls between the stale refusal and its recovery are read from this client's log",
            "the construction is one instantiate with the fourteen parts of C283's plan"],
        "files_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in (
            HERE / "car_exercises.py", C283 / "checks/exercises.py", C283 / "checks/compare_revisions.py",
            C283 / "checks/exterior_source.py", C283 / "sessions/verify_session.py")},
        "command": "TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/car_exercises.py "
                   "--out ../OntoKin-local/c286/car-exercises-N --record "
                   "docs/engineering/authoring-repair-c286/evidence/CAR-EXERCISES.json",
        "started_utc": started_utc, "ended_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "session_seconds": session_seconds, "revisions_marked": marks,
        "calls": [{k: c[k] for k in ("call", "tool", "is_error", "bytes", "elapsed_s")} |
                  {"request_id": c["arguments"].get("request_id"), "outcome": c["answer"].get("outcome"),
                   "reason": c["answer"].get("reason")} for c in session.log],
        "changes": len(changes), "resends": len(changes) - len({c["arguments"]["request_id"] for c in changes}),
        "construction": next(({"parts": len(c["arguments"]["parts"]), "outcome": c["answer"].get("outcome"),
                               "answer_bytes": c["bytes"], "changed_parts": (c["answer"].get("changed_parts") or {}).get("total")}
                              for c in reversed(changes) if c["tool"] == "instantiate"), None),
        "passed": {str(r["exercise"]): r["passed"] for r in results},
        "all_passed": all(r["passed"] for r in results), "structural_successes": structural,
        "exercises": results, **extra}
    text = json.dumps(record, indent=1, default=str, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    (out / "CAR-EXERCISES.json").write_text(text, encoding="utf-8")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("passed", "all_passed", "changes", "resends", "session_seconds")}, indent=1))
    return 0 if record["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
