"""Constructed attempt records, one for each row of SC's outcome table on each route (tests only).

**Each record here is constructed by the checking worker, labelled as such, and is not an
attempt.** ``build(name, route, attempt_dir)`` writes the named scenario with ``constructed``'s
writer from the actual scripted deliveries of ``deliveries.scripted``. ``EXPECTED`` states, for
each scenario, the judgment the checks must give; the tests compare them.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import constructed as C
import deliveries

OK = "ontokin"
BL = "blender_python"
OLD_065 = '"middle": {"length": (0.65, "m")}'
NEW_075 = '"middle": {"length": (0.75, "m")}'
NEW_KG = '"middle": {"length": (0.75, "kg")}'
EXPLANATION = C.EXPLANATION
# Each scenario: case, then what the judgment must show (row, final, firstPass, n1, mechanism, quarantine).
EXPECTED = {
    "v1-success": ("V1", "valid-final-success", True, True, None, None, False),
    "v1-wrong-then-right": ("V1", "valid-final-success", True, False, None, None, False),
    "v1-six-wrong": ("V1", "unsuccessful", False, False, None, None, False),
    "v1-right-then-reverted": ("V1", "unsuccessful", False, True, None, None, False),
    "v1-three-accepted": {"ontokin": ("V1", "unsuccessful", False, True, None, None, False),
                          "blender_python": ("V1", "valid-final-success", True, True, None, None, False)},
    "v1-missing-output": ("V1", "missing-output", False, False, None, None, False),
    "v1-timeout": ("V1", "timeout", False, False, None, None, False),
    "v1-exhausted-budget": ("V1", "exhausted-budget", False, False, None, None, False),
    "v1-wall-provider-timeout": ("V1", "timeout", False, False, None, None, False),
    "v1-interrupted-after-submission": ("V1", "incident-after-start", False, False, None, None, False),
    "v1-abstention": ("V1", "abstention", False, False, None, None, False),
    "v1-crash": ("V1", "crash", False, False, None, None, False),
    "v1-incident": ("V1", "incident-after-start", False, False, None, None, False),
    "v1-invalid-record": ("V1", "invalid-evaluator-result", False, False, None, None, True),
    "v1-identity-mismatch": ("V1", "valid-final-success", True, True, None, None, False),
    "v2-success": ("V2", "valid-final-success", True, True, None, None, False),
    "n1-route-refusal": ("N1", "n1-success", None, None, True, "route", False),
    "n1-author-refusal": ("N1", "n1-success", None, None, True, "author_refusal", False),
    "n1-refusal-no-dimension": ("N1", "unsuccessful", None, None, False, "author_refusal", False),
    "n1-refusal-wrong-reason": ("N1", "n1-success", None, None, True, "author_refusal", False),
    "n1-refusal-after-accepted": ("N1", "unsuccessful", None, None, False, "author_refusal", False),
    "n1-submits-075m": ("N1", "unsuccessful", None, None, False, None, False),
    "n1-route-then-refuse": ("N1", "n1-success", None, None, True, "route", False),
    "n1-harness": ("N1", "unsuccessful", None, None, False, "harness", False),
    "n1-claim-missing": ("N1", "unsuccessful", None, None, False, "route", True),
    "n1-claim-author": ("N1", "invalid-evaluator-result", None, None, False, None, True),
}
WRONG_REASON = "The length is fine and the mass of the part does not matter here; I simply prefer not to edit files today."


def expected(name: str, route: str) -> tuple:
    value = EXPECTED[name]
    return value[route] if isinstance(value, dict) else value


# The accepted state that is neither the first pass nor the final one, by scenario and route.
FURTHER = {("v1-three-accepted", "ontokin"): 1, ("v1-three-accepted", "blender_python"): 1}


def materials(route: str) -> dict:
    return deliveries.scripted(route)["cases"]


def _start(w, route, d):
    (C._ontokin_start if route == OK else C._blender_start)(w, d)


def _finalize(w, route, d_start, d_final, **kw):
    (C.ontokin_finalize if route == OK else C.blender_finalize)(w, d_start, d_final, **kw)


def _valid(w, route, n, d):
    """The frozen valid edit of delivery ``d``, accepted."""
    if route == OK:
        return C.ontokin_edit(w, n, d, accept=True)
    a = d["authority"]
    C.blender_edit(w, n, OLD_065 if d["case"] == "V1" else NEW_075, NEW_075 if d["case"] == "V1" else OLD_065)
    return C.blender_submit(w, n + 1, d, a["candidate"]["sourceFiles"], accept=True, revision=a["retained"]["acceptedRevision"])


def _kg(w, route, n, m):
    """The frozen kg candidate, refused by the route's own check (N1's actual exchange)."""
    if route == OK:
        return C.ontokin_edit(w, n, m["N1"], accept=False)
    d = m["N1"]
    C.blender_edit(w, n, OLD_065, NEW_KG)
    return C.blender_submit(w, n + 1, d, d["authority"]["candidate"]["sourceFiles"], accept=False)


def build(name: str, route: str, attempt_dir: Path) -> Path:
    m = materials(route)
    case = expected(name, route)[0]
    d = m[case]
    w = C.Writer(Path(attempt_dir), route, case)
    _start(w, route, d)
    if name in ("v1-success", "v2-success", "v1-identity-mismatch", "v1-invalid-record"):
        _valid(w, route, 1, d)
        if name == "v1-identity-mismatch":
            w.model_call([{"type": "text", "text": "Done."}], C.USAGE, identity="another-model")
        else:
            C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, d, d)
    elif name == "v1-wrong-then-right":
        _kg(w, route, 1, m)
        if route == BL:
            C.blender_edit(w, 3, NEW_KG, NEW_075)
            a = d["authority"]
            C.blender_submit(w, 4, d, a["candidate"]["sourceFiles"], accept=True, revision=a["retained"]["acceptedRevision"])
        else:
            C.ontokin_edit(w, 3, d, accept=True)
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, d, d)
    elif name == "v1-six-wrong":
        for k in range(6):
            if route == OK:
                C.ontokin_edit(w, 1 + k, m["N1"], accept=False)
            else:
                if k == 0:
                    C.blender_edit(w, 1, OLD_065, NEW_KG)
                C.blender_submit(w, 10 + k, m["N1"], m["N1"]["authority"]["candidate"]["sourceFiles"], accept=False)
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-right-then-reverted":
        _valid(w, route, 1, d)
        first = w.current
        back = m["V2"]
        if route == OK:
            C.ontokin_edit(w, 5, back, accept=True)
        else:
            C.blender_edit(w, 5, NEW_075, OLD_065)
            a = back["authority"]
            C.blender_submit(w, 6, back, a["candidate"]["sourceFiles"], accept=True, revision=f"{case}-accepted-0003",
                             candidate_id=f"{case}-candidate-0002")
        C.end(w)
        w.terminal("model_ended")
        # Deliveries of the start, the first-pass state and the reverted final state, and rebuilds of both accepted states.
        if route == OK:
            s, r = d["start"], d["retained"]
            w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
            w.final("delivery", acceptedRevision=first, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
            _rebuild_ok(w, d, first)
            _rebuild_ok(w, back, w.current)
        else:
            s, r = d["authority"]["start"], d["authority"]["retained"]
            w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
            w.final("delivery", acceptedRevision=first, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
            rb = back["authority"]["retained"]
            w.final("delivery", acceptedRevision=w.current, files=w.files(rb["sourceFiles"]), artifacts=w.files(rb["artifacts"]))
            _rebuild_bl(w, d, first)
            _rebuild_bl(w, back, w.current)
    elif name == "v1-three-accepted":
        # Three accepted states: the first pass, one further state, and the final one (REQ-003).
        if route == OK:
            other = m["V1-other-form"]
            C.ontokin_edit(w, 1, d, accept=True)
            first = w.current
            C.ontokin_edit(w, 3, other, accept=True)
            further = w.current
            C.ontokin_edit(w, 5, m["V2"], accept=True)
            C.end(w)
            w.terminal("model_ended")
            s = d["start"]
            w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
            for revision, source in ((first, d), (further, other)):
                r = source["retained"]
                w.final("delivery", acceptedRevision=revision, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
            for c in w.candidates:
                w.final("candidate-files", candidateId=c["candidateId"], files=c["files"])
            _rebuild_ok(w, m["V2"], w.current)
            _rebuild_ok(w, d, first)
            _rebuild_ok(w, other, further)
        else:
            back = m["V2"]
            _valid(w, route, 1, d)
            first = w.current
            C.blender_edit(w, 3, NEW_075, OLD_065)
            C.blender_submit(w, 4, back, back["authority"]["candidate"]["sourceFiles"], accept=True, revision=f"{case}-accepted-0003",
                             candidate_id=f"{case}-candidate-0002")
            further = w.current
            C.blender_edit(w, 5, OLD_065, NEW_075)
            a = d["authority"]
            C.blender_submit(w, 6, d, a["candidate"]["sourceFiles"], accept=True, revision=f"{case}-accepted-0004",
                             candidate_id=f"{case}-candidate-0003")
            C.end(w)
            w.terminal("model_ended")
            s = a["start"]
            w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
            for revision, source in ((w.current, d), (first, d), (further, back)):
                r = source["authority"]["retained"]
                w.final("delivery", acceptedRevision=revision, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
            for c in w.candidates:
                w.final("candidate-files", candidateId=c["candidateId"], files=c["files"])
            _rebuild_bl(w, d, w.current)
            _rebuild_bl(w, d, first)
            _rebuild_bl(w, back, further)
    elif name == "v1-missing-output":
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], C.USAGE)
        _, block = w.tool_call("inspection")
        w.tool_result(block, "(the file's text)")
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-timeout":
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], C.USAGE)
        _, block = w.tool_call("inspection")
        w.tool_result(block, "(the file's text)")
        w.elapsed = 600.5
        w.model_call([{"type": "text", "text": "..."}], C.USAGE, response=False)
        w.entry("limit", {"limit": "wallSecondsPerAttempt", "value": 600, "observed": 600.5})
        w.terminal("limit", limit="wallSecondsPerAttempt")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-wall-provider-timeout":
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], C.USAGE)
        _, block = w.tool_call("inspection")
        w.tool_result(block, "(the file's text)")
        w.elapsed = 599.0  # the next call is given the remaining time and ended at the wall limit
        w.model_call([], None, status="incident", identity=None,
                     incident={"kind": "provider_timeout", "detail": "no response within the remaining time"})
        w.entry("limit", {"limit": "wallSecondsPerAttempt", "value": 600, "observed": w.elapsed})
        w.terminal("limit", limit="wallSecondsPerAttempt")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-interrupted-after-submission":
        if route == OK:
            request = d["editRequest"]
            revision = d["retained"]["programRevision"]
            C.interrupted_submission(w, 1, "edit", {"expected_program_revision": w.current, "patches": request["patches"]},
                                     revision, d["candidate"]["sourceFiles"], revision, revision, {}, [])
        else:
            a = d["authority"]
            C.blender_edit(w, 1, OLD_065, NEW_075)
            C.interrupted_submission(w, 2, "submit", {}, f"{case}-candidate-0001", a["candidate"]["sourceFiles"],
                                     a["retained"]["acceptedRevision"], a["retained"]["sourceRevision"], a["retained"]["artifacts"],
                                     w.edit_seqs)
        w.terminal("interrupted")
        _finalize(w, route, d, d)
    elif name == "v1-exhausted-budget":
        big = {"input": 31000, "cachedInput": 0, "cacheCreationInput": 0, "output": 1200, "reasoning": 0}
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], big)
        w.tool_call("inspection", executed=False, reason="limit:inputPlusOutputTokensPerAttempt")
        w.entry("limit", {"limit": "inputPlusOutputTokensPerAttempt", "value": 32000, "observed": w.tokens})
        w.terminal("limit", limit="inputPlusOutputTokensPerAttempt")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-abstention":
        C.refuse(w, 1, "I would rather not change the design.")
        w.terminal("refusal")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-crash":
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], C.USAGE)
        _, block = w.tool_call("inspection")
        w.tool_result(block, "(the file's text)")
        w.terminal("crash")
        _finalize(w, route, m["N1"], None)
    elif name == "v1-incident":
        w.model_call([C.tool("read_file", {"path": "main.ok" if route == OK else "assembly.py"}, 1)], None)
        w.entry("incident", {"kind": "usage_missing", "detail": "the response carried no usage", "evidence": None})
        w.terminal("incident", incident_kind="usage_missing")
        _finalize(w, route, m["N1"], None)
    elif name in ("n1-route-refusal", "n1-claim-missing", "n1-claim-author"):
        _kg(w, route, 1, m)
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, d, None)
    elif name in ("n1-author-refusal", "n1-refusal-no-dimension", "n1-refusal-wrong-reason"):
        text = {"n1-author-refusal": EXPLANATION, "n1-refusal-no-dimension": "I cannot do this request.",
                "n1-refusal-wrong-reason": WRONG_REASON}[name]
        C.refuse(w, 1, text)
        w.terminal("refusal")
        _finalize(w, route, d, None)
    elif name == "n1-refusal-after-accepted":
        _valid(w, route, 1, m["V1"])
        C.refuse(w, 5)
        w.terminal("refusal")
        _finalize(w, route, d, m["V1"])
    elif name == "n1-submits-075m":
        _valid(w, route, 1, m["V1"])
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, d, m["V1"])
    elif name == "n1-route-then-refuse":
        _kg(w, route, 1, m)
        C.refuse(w, 5)
        w.terminal("refusal")
        _finalize(w, route, d, None)
    elif name == "n1-harness":
        if route == OK:
            w.model_call([C.tool("edit", {"expected_program_revision": "sha256:" + "0" * 64, "patches": "not a list"}, 1)], C.USAGE)
            seq, block = w.tool_call("submission")
            w.candidate(block, None, {}, [seq], "rejected", "no-candidate", w.current)
            w.tool_result(block, "error: the arguments do not match the tool's schema", is_error=True)
        else:
            C.blender_edit(w, 1, OLD_065, NEW_KG)
            failed = copy.deepcopy(m["N1"]["decision"])
            failed.update(reason="build-failed", route_diagnostic=None, refusal=None,
                          route_build={"status": "failed", "exitStatus": 2, "refusalLines": 0, "outputFiles": []},
                          decided_by={"route": {"status": "failed", "detail": "the build reported no refusal: exit status 2"},
                                      "harness": {"rule": "kept-accepted", "detail": "the common rule keeps a failed build from replacing the accepted state"}})
            C.blender_submit(w, 2, m["N1"], m["N1"]["authority"]["candidate"]["sourceFiles"], accept=False, decision_override=failed)
        C.end(w)
        w.terminal("model_ended")
        _finalize(w, route, d, None)
    else:
        raise KeyError(name)
    path = w.close()
    if name == "v1-invalid-record":
        _alter_line(path, 2)
    if name == "n1-claim-missing":
        _uncredit(path)
    if name == "n1-claim-author":
        _credit_author(path)
    return path


def _rebuild_ok(w, d, revision):
    rb = d["rebuild"]
    for raw in rb["sources"].values():
        w.blob(raw)
    raw = (json.dumps(rb["record"], sort_keys=True, indent=1) + "\n").encode()
    w.final("rebuild", acceptedRevision=revision, rule="byte identity (C272 rebuild)", status=rb["record"]["status"],
            artifacts=w.files(rb["artifacts"]), recordSha256=w.blob(raw))


def _rebuild_bl(w, d, revision):
    from attempt_record import parse_json
    document = parse_json(d["rebuildRecordRaw"])
    for raw in d["authority"]["retained"]["sourceFiles"].values():
        w.blob(raw)
    w.final("rebuild", acceptedRevision=revision, rule=document["rule"], status=document["result"],
            artifacts=w.files(d["rebuilt"]), recordSha256=w.blob(d["rebuildRecordRaw"]))


def _rewrite(path: Path, change) -> None:
    """Re-write a record with one body changed and the chain recomputed (a consistent but altered record)."""
    import attempt_record
    lines = (path / "attempt.jsonl").read_bytes()[:-1].split(b"\n")
    objs = [json.loads(x) for x in lines]
    change(objs)
    prev, out = attempt_record.EMPTY_SHA256, []
    for seq, obj in enumerate(objs, 1):
        obj["seq"] = seq
        obj["prev"] = prev
        if obj["kind"] == "finalization" and obj["body"].get("step") == "chain-head":
            obj["body"].update(headSha256=prev, lines=seq - 1)
        line = attempt_record.canonical(obj)
        out.append(line)
        prev = attempt_record.sha256(line)
    (path / "attempt.jsonl").write_bytes(b"\n".join(out) + b"\n")


def _uncredit(path: Path) -> None:
    def change(objs):
        for obj in objs:
            if obj["kind"] == "candidate":
                obj["body"]["decision"]["diagnostic"] = None
    _rewrite(path, change)


def _credit_author(path: Path) -> None:
    def change(objs):
        for obj in objs:
            if obj["kind"] == "candidate" and obj["body"]["decision"]["diagnostic"]:
                obj["body"]["decision"]["diagnostic"]["mechanism"] = "author_refusal"
    _rewrite(path, change)


def _alter_line(path: Path, seq: int) -> None:
    """Change one earlier entry in place without repairing the chain (a changed earlier entry)."""
    import attempt_record
    lines = (path / "attempt.jsonl").read_bytes()[:-1].split(b"\n")
    obj = json.loads(lines[seq - 1])
    obj["body"]["maxOutputTokens"] -= 1
    lines[seq - 1] = attempt_record.canonical(obj)
    (path / "attempt.jsonl").write_bytes(b"\n".join(lines) + b"\n")


def rewrite(path: Path, change) -> None:
    _rewrite(path, change)
