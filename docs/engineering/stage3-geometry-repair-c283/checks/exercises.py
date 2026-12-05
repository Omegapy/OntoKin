#!/usr/bin/env python3
"""The five edit exercises, judged from the store against their declarations (C283, TASK-032; REQ-021).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/exercises.py \
        --sessions ../OntoKin-local/c283/sessions \
        --output docs/engineering/stage3-geometry-repair-c283/evidence/EXERCISES.json

C283's adaptation of C282's ``checks/exercises.py`` (which keeps its bytes), for the frozen criteria record's section 5.
The judging is C282's: each exercise's two revisions are read from a copy of the car's store through the concise
interface's public ``inspect`` and its delivered GLB, and compared by ``compare_revisions.judge`` against the exercise's
declaration in ``evidence/EXERCISE-DECLARATIONS.json``; a refusal is judged from its answer, the session's verification
of the store (``VERIFY.json``, written by ``sessions/verify_session.py``) and the store's own rows.

What differs from C282's: C282's script named the model's request ids, read after its sessions. This one is frozen
before the judged sessions, so it finds each exercise's requests by their content, in every car session in the order
the sessions started (a contingency session included), never by the model's report:

1. dependent dimension change: the first accepted ``edit`` that sets ``car.wheelbase`` to 2,700 mm;
2. component replacement: the accepted ``replace`` actions of the car that put ``WheelSetDished`` in place of a wheel
   set, from the first one's base revision to the last one's revision (four are declared);
3. localized appearance change: the first accepted ``edit`` that sets ``car.paint``;
4. invalid edit and recovery: the first refused ``edit`` that sets ``car.overall_height``, then the first accepted
   ``edit`` after it that sets ``car.overall_height`` to 1,500 mm;
5. stale revision and recovery: the first ``edit`` refused as stale that sets ``car.ground_clearance``, then the first
   accepted ``edit`` after it that sets ``car.ground_clearance`` to 150 mm.

An exercise whose requests are not found fails, with the reason. The successors' names are those the model's
``replace`` requests gave (C282's mapping, kept; a difference from the declared ``<wheel>_dished`` is a finding of its
own, apart from the structural result).

**Changed after the sessions** (the owner's decision of 2026-12-05, OWNER-DECISIONS.md, "The exercise judge's part
names"): the instructions name no part, so the model chooses each part's name. ``placed_names`` maps each declared part
to the model's only accepted ``instantiate`` of the same component, where the names differ (session 2 named the
``SideGlazing`` part ``glazing``); the wheel sets, four of one component, keep the name mapping above. The frozen judge's
record is kept as ``evidence/EXERCISES-FROZEN-JUDGE.json``.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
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
SCHEMA = "ontokin.c283.exercises/1"
WHEELS = ("wheel_front_left", "wheel_front_right", "wheel_rear_left", "wheel_rear_right")
LENGTH = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*(?:\[\s*(mm|m)\s*\]|(mm|m))?\s*$")


# -- the session's calls ----------------------------------------------------------------------------------------------
def session_calls(session_dir: Path) -> list:
    """Every mutating call of a session, in order: tool, arguments and the interface's answer (C282's reading)."""
    calls, out = {}, []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            for c in event["message"]["content"]:
                if c.get("type") == "tool_use":
                    calls[c["id"]] = (len(calls) + 1, c)
        elif event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for c in event["message"]["content"]:
                if not (isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in calls):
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
                            "answer": body if isinstance(body, dict) else {"unparsed": str(body)[:500]}})
    return out


def every_call(session_dir: Path) -> list:
    """Every tool call of a session, in order, by number and tool (the path between a refusal and its recovery)."""
    out = []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            out.extend({"call": len(out) + 1, "tool": c["name"].split("__")[-1]}
                       for c in event["message"]["content"] if c.get("type") == "tool_use")
    return out


# -- finding the exercises by their content ---------------------------------------------------------------------------
def length_mm(value) -> float | None:
    """A length as the model wrote it (``2700[mm]``, ``2.7[m]``, ``2700 mm``); None without a unit or unreadable."""
    match = LENGTH.match(str(value))
    if not match or not (match.group(2) or match.group(3)):
        return None
    return float(match.group(1)) * (1.0 if (match.group(2) or match.group(3)) == "mm" else 1000.0)


def sets(call: dict, key: str) -> list:
    """The values the call's ``edit`` sets on the car's parameter ``key``."""
    if call["tool"] != "edit":
        return []
    return [i.get("value") for i in call["arguments"].get("set") or []
            if isinstance(i, dict) and (i.get("path") or "").removeprefix("car.") == key and
            (i.get("path") or "").startswith("car.")]


def accepted(call: dict) -> bool:
    return call["answer"].get("outcome") == "accepted"


def first(calls: list, test, after: tuple | None = None):
    """The first call (in session order, then call order) that passes ``test``, after the position ``after``."""
    for c in calls:
        if after is not None and (c["session"], c["call"]) <= after:
            continue
        if test(c):
            return c
    return None


def wants(key: str, mm: float):
    return lambda c: accepted(c) and any(length_mm(v) is not None and abs(length_mm(v) - mm) < 1e-6 for v in sets(c, key))


def locate(calls: list) -> dict:
    """Each exercise's requests, found by content: {exercise: {"requests": [...], "refused": call or None} or reason}."""
    found = {}
    ex1 = first(calls, wants("wheelbase", 2700.0))
    found[1] = {"requests": [ex1]} if ex1 else "no accepted edit sets car.wheelbase to 2,700 mm"
    replaced = [c for c in calls if c["tool"] == "replace" and accepted(c) and c["arguments"].get("assembly") == "car"
                and c["arguments"].get("component") == "WheelSetDished"]
    found[2] = ({"requests": replaced} if replaced else
                "no accepted replace puts WheelSetDished in place of a wheel set of the car")
    ex3 = first(calls, lambda c: accepted(c) and bool(sets(c, "paint")))
    found[3] = {"requests": [ex3]} if ex3 else "no accepted edit sets car.paint"
    refused4 = first(calls, lambda c: bool(sets(c, "overall_height")) and c["answer"].get("outcome") == "refused")
    if refused4 is None:
        found[4] = "no refused edit sets car.overall_height"
    else:
        rec = first(calls, wants("overall_height", 1500.0), after=(refused4["session"], refused4["call"]))
        found[4] = ({"requests": [rec], "refused": refused4} if rec else
                    "no accepted edit sets car.overall_height to 1,500 mm after the refusal")
    refused5 = first(calls, lambda c: bool(sets(c, "ground_clearance")) and c["answer"].get("outcome") == "refused"
                     and c["answer"].get("reason") == "stale_revision")
    if refused5 is None:
        found[5] = "no edit of car.ground_clearance was refused as stale"
    else:
        rec = first(calls, wants("ground_clearance", 150.0), after=(refused5["session"], refused5["call"]))
        found[5] = ({"requests": [rec], "refused": refused5} if rec else
                    "no accepted edit sets car.ground_clearance to 150 mm after the stale refusal")
    return found


# -- C282's judging, kept -----------------------------------------------------------------------------------------------
def name_map(calls: list) -> dict:
    """Old part -> the name the model's accepted replace gave its successor."""
    return {c["arguments"].get("part"): c["arguments"].get("name") for c in calls
            if c["tool"] == "replace" and accepted(c)}


def placed_names(calls: list) -> dict:
    """Declared part -> the name that the model's accepted instantiate gave the part of the same component, where the
    two differ. The instructions name no part, so the model chooses each name; the declarations name each part as
    ``exterior_source.instantiate_plan()`` does, and a part is the same part when its component is the same and it is
    the only part of that component (the wheel sets, four of one component, are matched by their names only)."""
    import exterior_source
    plan = {a["component"]: a["name"] for a in exterior_source.instantiate_plan()}
    unique = {c for c in plan if sum(1 for a in exterior_source.instantiate_plan() if a["component"] == c) == 1}
    placed = [c for c in calls if c["tool"] == "instantiate" and accepted(c) and c["arguments"].get("assembly", "car") == "car"]
    out = {}
    for component in unique:
        mine = [c["arguments"].get("name") for c in placed if c["arguments"].get("component") == component]
        if len(mine) == 1 and mine[0] != plan[component]:
            out[plan[component]] = mine[0]
    return out


def mapped(declaration: dict, names: dict, placed: dict | None = None) -> tuple:
    """The declaration with each declared successor name and each declared part name replaced by the model's, and the
    list of differences."""
    out = copy.deepcopy(declaration)
    declared = {old: change["name"][1] for old, change in declaration.get("expected_to_change_by_structure", {}).items()}
    for old, change in declared.items():
        if old in names:
            out["expected_to_change_by_structure"][old]["name"][1] = names[old]
    by_declared = {declared[old]: names[old] for old in declared if old in names}
    by_declared.update({f"{old}_dished": new for old, new in names.items()})
    by_declared.update(placed or {})
    out["must_stay"] = [by_declared.get(p, p) for p in declaration.get("must_stay", [])]
    out["expected_to_change"] = {by_declared.get(p, p): v for p, v in declaration.get("expected_to_change", {}).items()}
    differences = [{"declared": d, "model": m} for d, m in sorted(by_declared.items()) if d != m
                   and (d in declaration.get("must_stay", []) or d in declared.values()
                        or d in declaration.get("expected_to_change", {}))]
    return out, differences


def refusal(call: dict, verify: dict) -> dict:
    """A refused request: its answer as the client received it, and the session's verification of the store."""
    answer = call["answer"]
    record = next((e for e in verify["projects"]["car"]["edits"]
                   if e.get("request_id") == call["arguments"].get("request_id")), {})
    return {"session": call["session"], "call": call["call"], "request": dict(call["arguments"]),
            "outcome": answer.get("outcome"), "reason": answer.get("reason"),
            "base_revision": answer.get("base_revision"), "accepted_revision_named": answer.get("accepted_revision"),
            "candidate_revision": answer.get("candidate_revision"),
            "diagnostic_codes": [d.get("code") for d in (answer.get("diagnostics") or {}).get("items", [])],
            "diagnostics": (answer.get("diagnostics") or {}).get("items", []), "next": answer.get("next"),
            "verified": {k: record.get(k) for k in ("sequence", "state", "accepted_before", "accepted_after",
                                                    "accepted_unchanged", "candidate_never_accepted", "diagnostic_codes")}}


def source_row(db_path: Path, revision: str | None) -> dict | None:
    if revision is None:
        return None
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


def car_sessions(base: Path) -> list:
    """The car's session directories, in the order they started, with the store each used."""
    found = []
    for directory in sorted(p for p in base.iterdir() if (p / "SESSION-RECORD.json").is_file()):
        record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8"))
        if "car" not in record.get("projects", {}):
            continue
        given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
        found.append({"dir": directory, "session": record["session"], "started_utc": record["started_utc"],
                      "store": Path(given["store_dirs"]["car"])})
    return sorted(found, key=lambda s: s["started_utc"])


def judge_refusal(number: int, refused: dict, before: str, first_request: dict, db_path: Path, between: list) -> dict:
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
        refused["calls_between"] = between
        refused["recovered_against_named_revision"] = (
            first_request["arguments"].get("expected_revision") == refused["accepted_revision_named"])
        refused["passed"] = (refused["outcome"] == "refused" and refused["reason"] == "stale_revision"
                             and "OKL-E-REVISION" in refused["diagnostic_codes"]
                             and refused["accepted_revision_named"] == before
                             and refused["verified"]["accepted_unchanged"] is True
                             and refused["recovered_against_named_revision"])
    return refused


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    from ontokin.authoring.interface import AuthoringInterface
    declarations = json.loads(DECLARATIONS.read_text(encoding="utf-8"))
    found_sessions = car_sessions(args.sessions)
    calls = [{**c, "session": s["session"]} for s in found_sessions for c in session_calls(s["dir"])]
    verify = {s["session"]: json.loads((s["dir"] / "VERIFY.json").read_text(encoding="utf-8")) for s in found_sessions}
    dirs = {s["session"]: s["dir"] for s in found_sessions}
    located = locate(calls)
    names = name_map(calls)
    placed = placed_names(calls)
    began = time.time()
    results, snaps = [], {}
    with tempfile.TemporaryDirectory(prefix="c283-exercises-") as tmp:
        store = Path(tmp) / "store"
        # the last car session's store: a continuing session works in the same store, a contingency in a copy of it
        shutil.copytree(found_sessions[-1]["store"], store)
        db_path = store / "program-agent.sqlite3"
        ui = AuthoringInterface(store, "car", Path(tmp) / "outputs", call_timeout=600)
        try:
            for declaration in declarations["exercises"]:
                number = declaration["exercise"]
                where = located[number]
                counts = declaration.get("counts_toward_two_structural_successes")
                if isinstance(where, str):
                    results.append({"exercise": number, "name": declaration["name"], "passed": False,
                                    "not_found": where, "counts_toward_two_structural_successes": counts})
                    print(number, declaration["name"], "NOT FOUND:", where, flush=True)
                    continue
                requests = where["requests"]
                before, after = requests[0]["answer"]["base_revision"], requests[-1]["answer"]["accepted_revision"]
                for revision in (before, after):
                    if revision not in snaps:
                        snaps[revision] = compare_revisions.snapshot(ui, revision)
                judged_declaration, differences = mapped(declaration, names, placed)
                result = compare_revisions.judge(snaps[before], snaps[after], judged_declaration)
                result["sessions"] = sorted({r["session"] for r in requests})
                result["requests"] = [{"session": r["session"], "call": r["call"], "tool": r["tool"],
                                       "request_id": r["arguments"].get("request_id"), "arguments": r["arguments"],
                                       "base_revision": r["answer"]["base_revision"],
                                       "accepted_revision": r["answer"]["accepted_revision"]} for r in requests]
                chained = all(a["answer"]["accepted_revision"] == b["answer"]["base_revision"]
                              for a, b in zip(requests, requests[1:]))
                result["requests_form_one_line"] = chained
                if differences:
                    result["names"] = {"mapping": names, "placed": placed, "differences": differences,
                                       "finding": ("the declaration names each part as the starting design does and "
                                                   "the successors <wheel>_dished; the model chose other names for "
                                                   "some; the parts are judged under the model's names")}
                if number == 2:
                    replaced = [r["arguments"].get("part") for r in requests]
                    result["request_differences"] = {
                        "parts_replaced": replaced, "four_wheel_sets_once_each": sorted(replaced) == sorted(WHEELS),
                        "names_as_declared": all(names.get(old) == change["name"][1] for old, change in
                                                 declaration["expected_to_change_by_structure"].items()),
                        "set_as_declared": all(not r["arguments"].get("set") for r in requests),
                        "set_sent": {r["arguments"].get("part"): len(r["arguments"].get("set") or []) for r in requests},
                        "note": ("the declared request sends no set (replace carries the bound values); a set sent "
                                 "again is recorded; the values carried are judged from the store either way")}
                    result["passed"] = result["passed"] and result["request_differences"]["four_wheel_sets_once_each"]
                result["passed"] = result["passed"] and chained
                if "refused" in where:
                    refused = refusal(where["refused"], verify[where["refused"]["session"]])
                    between = []
                    if number == 5:
                        r0, rec = where["refused"], requests[0]
                        for s in sorted({r0["session"], rec["session"]}):
                            between += [{"session": s, **c} for c in every_call(dirs[s])
                                        if (s, c["call"]) > (r0["session"], r0["call"])
                                        and (s, c["call"]) < (rec["session"], rec["call"])]
                    result["refusal"] = judge_refusal(number, refused, before, requests[0], db_path, between)
                    result["recovery_passed"] = result["passed"]
                    result["passed"] = result["passed"] and result["refusal"]["passed"]
                result["counts_toward_two_structural_successes"] = counts
                results.append(result)
                print(number, declaration["name"], "passed" if result["passed"] else "FAILED",
                      [p for p, r in result["objects"].items() if not r["matches"]], flush=True)
        finally:
            ui.close()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "docs/engineering/stage3-geometry-repair-c283/checks"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    structural = [r["exercise"] for r in results if r["counts_toward_two_structural_successes"] and r["passed"]]
    record = {"schema": SCHEMA, "task": "TASK-032", "code_revision": head, "tree_clean": dirty == "",
              "store": "the store of the last car session, read from a copy",
              "sessions": [{"session": s["session"], "location_label": f"OntoKin-local/c283/sessions/{s['dir'].name}/"}
                           for s in found_sessions],
              "declarations": "evidence/EXERCISE-DECLARATIONS.json",
              "declarations_sha256": hashlib.sha256(DECLARATIONS.read_bytes()).hexdigest(),
              "tolerances": {"T6_m": compare_revisions.T6_M, "value_relative": compare_revisions.VALUE_REL},
              "wall_seconds": round(time.time() - began, 1),
              "passed": {str(r["exercise"]): r["passed"] for r in results},
              "structural_successes": structural, "two_structural_successes": len(structural) >= 2,
              "exercises": results,
              "revisions": {rev: compare_revisions.strip_positions(s) for rev, s in snaps.items()}}
    text = json.dumps(record, indent=1, default=str) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "structural_successes": structural}, indent=1))
    return 0 if all(r["passed"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
