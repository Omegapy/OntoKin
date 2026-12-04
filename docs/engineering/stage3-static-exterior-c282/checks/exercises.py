#!/usr/bin/env python3
"""The five edit exercises, judged from the store against their declarations (C282, TASK-034; REQ-014 to REQ-020).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/exercises.py \
        --sessions ../OntoKin-local/c282/sessions \
        --output docs/engineering/stage3-static-exterior-c282/evidence/EXERCISES.json

Each exercise's revisions come from the raw records of the sessions that made them (each session's ``stream.jsonl``:
the accepted ``edit`` and ``replace`` answers, never the model's report). The two revisions of each exercise are read
from a copy of the store of sessions 1 to 4 through the concise interface's public ``inspect`` and its delivered GLB,
and compared by ``compare_revisions.judge`` against the exercise's declaration in ``evidence/EXERCISE-DECLARATIONS.json``:

1. dependent dimension change: the revision before the wheelbase edit and the one it produced;
2. component replacement: the revision before the first ``replace`` and the one after the fourth;
3. localized appearance change: the revision before the paint edit and the one it produced (the judged revision);
4. invalid edit and recovery: the refusal of the unitless value (its answer, the session's verification record, the
   store's rejected candidate, never accepted, and the accepted source, which still gives back its own revision when
   loaded: the revision is the content's address, so its bytes are those that were accepted), then the revision before the valid height edit and the one it produced;
5. stale revision and recovery: the refusal naming the current accepted revision, then the revision before the
   valid clearance edit and the one it produced. The calls between the refusal and the recovery are listed
   (``calls_between``): the criteria record describes the recovery as ``reconcile`` (or ``state``) and then the edit.

The declaration names the new wheel sets ``<wheel>_dished``. Session 3's instructions asked only for the replacement
"keeping each one's place and dimensions" and named no part, and the model chose its own names (``dished_front_left``
and so on). The judge therefore reads each new part under the name the model's ``replace`` request gave it: the names
in the declaration's ``expected_to_change_by_structure`` and ``must_stay`` are mapped to the names the store holds, the
mapping is written to the record (``names``), and the difference of names is reported as a finding of its own, apart
from the structural result. Nothing else in the declaration is changed.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402

DECLARATIONS = HERE.parent / "evidence" / "EXERCISE-DECLARATIONS.json"


def session_calls(session_dir: Path) -> list:
    """Every mutating call of a session, in order: tool, arguments and the interface's answer."""
    calls, out = {}, []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        if event.get("type") == "assistant":
            for c in event["message"]["content"]:
                if c.get("type") == "tool_use":
                    calls[c["id"]] = (len(calls) + 1, c)
        elif event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for c in event["message"]["content"]:
                if not (isinstance(c, dict) and c.get("type") == "tool_result" and c["tool_use_id"] in calls):
                    continue
                number, call = calls[c["tool_use_id"]]
                tool = call["name"].split("__")[-1]
                if tool not in ("instantiate", "replace", "edit", "reconcile"):
                    continue
                content = c["content"]
                text = content if isinstance(content, str) else "".join(x.get("text", "") for x in content)
                try:
                    body = json.loads(text)
                except ValueError:
                    body = {"unparsed": text[:500]}
                out.append({"call": number, "tool": tool, "arguments": call["input"], "is_error": bool(c.get("is_error")),
                            "answer": body})
    return out


def every_call(session_dir: Path) -> list:
    """Every tool call of a session, in order, by number and tool: the path between a refusal and its recovery
    (review finding R2: the mutating calls alone leave out an ``inspect`` or a ``state``)."""
    out = []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        if event.get("type") == "assistant":
            out.extend({"call": len(out) + 1, "tool": c["name"].split("__")[-1]}
                       for c in event["message"]["content"] if c.get("type") == "tool_use")
    return out


def find(calls: list, request_id: str) -> dict:
    return next(c for c in calls if c["arguments"].get("request_id") == request_id)


def name_map(calls: list) -> dict:
    """Old part -> the name the model's accepted replace gave its successor."""
    return {c["arguments"]["part"]: c["arguments"]["name"] for c in calls
            if c["tool"] == "replace" and c["answer"].get("outcome") == "accepted"}


def mapped(declaration: dict, names: dict) -> tuple:
    """The declaration with each declared successor name replaced by the model's, and the list of differences."""
    out = copy.deepcopy(declaration)
    declared = {old: change["name"][1] for old, change in declaration.get("expected_to_change_by_structure", {}).items()}
    for old, change in declared.items():
        if old in names:
            out["expected_to_change_by_structure"][old]["name"][1] = names[old]
    by_declared = {declared[old]: names[old] for old in declared if old in names}
    by_declared.update({f"{old}_dished": new for old, new in names.items()})
    out["must_stay"] = [by_declared.get(p, p) for p in declaration.get("must_stay", [])]
    out["expected_to_change"] = {by_declared.get(p, p): v for p, v in declaration.get("expected_to_change", {}).items()}
    differences = [{"declared": d, "model": m} for d, m in sorted(by_declared.items()) if d != m
                   and (d in declaration.get("must_stay", []) or d in declared.values())]
    return out, differences


def refusal(call: dict, verify: dict) -> dict:
    """A refused request: its answer as the client received it, and the session's verification of the store."""
    answer = call["answer"]
    record = next((e for e in verify["projects"]["car"]["edits"] if e.get("request_id") == call["arguments"]["request_id"]), {})
    return {"call": call["call"], "request": {k: v for k, v in call["arguments"].items()},
            "outcome": answer.get("outcome"), "reason": answer.get("reason"),
            "base_revision": answer.get("base_revision"), "accepted_revision_named": answer.get("accepted_revision"),
            "candidate_revision": answer.get("candidate_revision"),
            "diagnostic_codes": [d.get("code") for d in (answer.get("diagnostics") or {}).get("items", [])],
            "diagnostics": (answer.get("diagnostics") or {}).get("items", []), "next": answer.get("next"),
            "verified": {k: record.get(k) for k in ("sequence", "state", "accepted_before", "accepted_after",
                                                    "accepted_unchanged", "candidate_never_accepted", "diagnostic_codes")}}


def source_row(db_path: Path, revision: str) -> dict | None:
    db = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        row = db.execute("SELECT raw, accepted_once FROM sources WHERE project_id='car' AND revision=?", (revision,)).fetchone()
    finally:
        db.close()
    if row is None:
        return None
    raw = row[0] if isinstance(row[0], bytes) else row[0].encode("utf-8")
    from ontokin.bundle import load_bundle
    # the revision is the content's address: the stored source, loaded, must give back the revision it is stored under
    return {"source_sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "accepted_once": bool(row[1]),
            "source_gives_its_revision": load_bundle(json.loads(raw)).program_revision == revision}


def accepted_pair(calls: list, request_ids: list) -> tuple:
    first, last = find(calls, request_ids[0]), find(calls, request_ids[-1])
    for rid in request_ids:
        if find(calls, rid)["answer"].get("outcome") != "accepted":
            raise RuntimeError(f"{rid} was not accepted")
    return first["answer"]["base_revision"], last["answer"]["accepted_revision"]


EXERCISES = [  # exercise: (session, the accepted request ids whose first base and last result are compared)
    (1, 3, ["wheelbase-2700"]),
    (2, 3, ["replace-wfl-dished", "replace-wfr-dished", "replace-wrl-dished", "replace-wrr-dished"]),
    (3, 3, ["paint-red-055"]),
    (4, 4, ["height-1500mm"]),
    (5, 4, ["clearance-150"]),
]
REFUSED = {4: "height-1500-nounit", 5: "clearance-150-stale"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    from ontokin.authoring.interface import AuthoringInterface
    declarations = json.loads(DECLARATIONS.read_text(encoding="utf-8"))
    calls = {s: session_calls(args.sessions / f"session-{s}") for s in (3, 4)}
    verify = {s: json.loads((args.sessions / f"session-{s}" / "VERIFY.json").read_text(encoding="utf-8")) for s in (3, 4)}
    names = name_map(calls[3])
    began = time.time()
    results, snaps = [], {}
    with tempfile.TemporaryDirectory(prefix="c282-exercises-") as tmp:
        store = Path(tmp) / "store"
        shutil.copytree(args.sessions / "session-1" / "car" / "store", store)
        db_path = store / "program-agent.sqlite3"
        ui = AuthoringInterface(store, "car", Path(tmp) / "outputs", call_timeout=600)
        try:
            for number, session, request_ids in EXERCISES:
                declaration = next(e for e in declarations["exercises"] if e["exercise"] == number)
                before, after = accepted_pair(calls[session], request_ids)
                for revision in (before, after):
                    if revision not in snaps:
                        snaps[revision] = compare_revisions.snapshot(ui, revision)
                judged_declaration, differences = mapped(declaration, names)
                result = compare_revisions.judge(snaps[before], snaps[after], judged_declaration)
                result["session"] = session
                result["requests"] = [{"call": find(calls[session], rid)["call"], "request_id": rid,
                                       "arguments": find(calls[session], rid)["arguments"],
                                       "base_revision": find(calls[session], rid)["answer"]["base_revision"],
                                       "accepted_revision": find(calls[session], rid)["answer"]["accepted_revision"]}
                                      for rid in request_ids]
                if differences:
                    result["names"] = {"mapping": names, "differences": differences,
                                       "finding": ("the declaration names the successors <wheel>_dished; the session's "
                                                   "instructions named none and the model chose dished_<place>; the "
                                                   "parts are judged under the model's names")}
                if number == 2:
                    sets = {rid: find(calls[3], rid)["arguments"].get("set") for rid in request_ids}
                    result["request_differences"] = {
                        "names_as_declared": all(names.get(old) == change["name"][1] for old, change in
                                                 declaration["expected_to_change_by_structure"].items()),
                        "set_as_declared": all(not s for s in sets.values()),
                        "set_sent": {rid: len(s or []) for rid, s in sets.items()},
                        "note": ("the declared request sends no set (replace carries the bound values); the model "
                                 "sent each wheel's bindings again in set; the values carried are judged from the "
                                 "store either way")}
                if number in REFUSED:
                    refused = refusal(find(calls[session], REFUSED[number]), verify[session])
                    if number == 4:
                        refused["rejected_candidate_in_store"] = source_row(db_path, refused["candidate_revision"])
                        refused["accepted_source"] = source_row(db_path, refused["base_revision"])
                        refused["passed"] = (refused["outcome"] == "refused" and "OKL-E-UNIT" in refused["diagnostic_codes"]
                                             and refused["accepted_revision_named"] == refused["base_revision"]
                                             and refused["verified"]["accepted_unchanged"] is True
                                             and refused["verified"]["candidate_never_accepted"] is True
                                             and (refused["rejected_candidate_in_store"] or {}).get("accepted_once") is False
                                             and (refused["accepted_source"] or {}).get("source_gives_its_revision") is True
                                             and refused["base_revision"] == before)
                    else:
                        between = [c for c in every_call(args.sessions / f"session-{session}")
                                   if find(calls[session], REFUSED[number])["call"] < c["call"]
                                   < find(calls[session], request_ids[0])["call"]]
                        refused["calls_between"] = between
                        refused["recovered_against_named_revision"] = (
                            find(calls[session], request_ids[0])["arguments"]["expected_revision"] == refused["accepted_revision_named"])
                        refused["passed"] = (refused["outcome"] == "refused" and refused["reason"] == "stale_revision"
                                             and "OKL-E-REVISION" in refused["diagnostic_codes"]
                                             and refused["accepted_revision_named"] == before
                                             and refused["verified"]["accepted_unchanged"] is True
                                             and refused["recovered_against_named_revision"])
                    result["refusal"] = refused
                    result["recovery_passed"] = result["passed"]
                    result["passed"] = result["passed"] and refused["passed"]
                result["counts_toward_two_structural_successes"] = declaration.get("counts_toward_two_structural_successes")
                results.append(result)
                print(number, declaration["name"], "passed" if result["passed"] else "FAILED",
                      [p for p, r in result["objects"].items() if not r["matches"]], flush=True)
        finally:
            ui.close()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "docs/engineering/stage3-static-exterior-c282/checks"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    structural = [r["exercise"] for r in results if r["counts_toward_two_structural_successes"] and r["passed"]]
    record = {"schema": "ontokin.c282.exercises/1", "task": "TASK-034", "code_revision": head, "tree_clean": dirty == "",
              "store": "the store of sessions 1 to 4 (OntoKin-local/c282/sessions/session-1/car/store), read from a copy",
              "declarations": "evidence/EXERCISE-DECLARATIONS.json",
              "declarations_sha256": hashlib.sha256(DECLARATIONS.read_bytes()).hexdigest(),
              "tolerances": {"T6_m": compare_revisions.T6_M, "value_relative": compare_revisions.VALUE_REL},
              "wall_seconds": round(time.time() - began, 1),
              "passed": {str(r["exercise"]): r["passed"] for r in results},
              "structural_successes": structural, "two_structural_successes": len(structural) >= 2,
              "exercises": results,
              "revisions": {rev: compare_revisions.strip_positions(s) for rev, s in snaps.items()}}
    args.output.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "structural_successes": structural}, indent=1))
    return 0 if all(r["passed"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
