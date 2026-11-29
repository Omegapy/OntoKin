"""[Blender] The trial extension of the Python route and its case judgment (TASK-027; REQ-002, REQ-021).

A new record form, schema ``ontokin.c274.python-route-trial-authority/1``, beside C273's
``ontokin.c273.python-route-authority/1``, which stays the scripted package's form and is read
only by C273's unchanged checks. The checks build it themselves from the attempt record and its
bytes (TRIAL-CONTRACT.md version 2, section 9). It differs from C273's form in four points, each
because an actual agent needs it and none changing a predicate:

1. ``model`` holds the real model fields of the attempt (method, provider, configuration
   identity, the identities returned) where C273's record holds ``notApplicable``;
2. ``chain`` states that the record's candidate stands for the chain of accepted candidates,
   judged start to final as one net change after ``attempt_record.chain`` checked it;
3. the candidate is not required to have been made by applying the route manifest's patch (the
   trial never applies it, REQ-017): its bytes are the thread's, re-derived from the recorded
   edits by ``attempt_record.derivations``; the final entry is still bound to the frozen endpoint
   (TRD D09) and C273's token locality still compares the start and the final entries at the
   manifest's patch range;
4. ``tools`` holds the measured Blender identity of the attempt record, compared with the
   committed ``BLENDER-DEPENDENCY.json``.

``author_refusal`` is judged by ``refusal.author_refusal_predicate`` on its own record form;
``script_unit_validator`` keeps C273's full route-refusal predicate; ``harness`` earns nothing.

Every other row is C273's own function, imported and called unchanged: the manifest's form, the
closures bound to the manifest, the definitions, no undeclared file, the recomputed source
revisions, the token locality, the parent, the decision forms, the route-refusal predicate, the
byte-identity rebuild rule and the closure's source scan; then C273's scoring (``score_route``),
provenance join and locality gate (``judge``). Standard library only.
"""
from __future__ import annotations

import attempt_record
import reuse

SCHEMA = "ontokin.c274.python-route-trial-authority/1"
RESULT_SCHEMA = "ontokin.c274.python-route-trial-result/1"
JUDGMENT_SCHEMA = "ontokin.c274.python-route-trial-judgment/1"
ARTIFACT = "assembly.glb"
CHAIN = ("the record's candidate stands for the chain of accepted candidates from the start to the final accepted "
         "state, judged as one net change after the chain was checked (TRIAL-CONTRACT.md section 10)")


def _c273():
    return reuse.c273()


def manifest() -> tuple[dict, bytes]:
    raw = reuse.pinned_bytes(reuse.ROUTE_MANIFEST)
    return _c273()["route_extension"].parse_manifest(raw), raw


def dependency() -> tuple[dict, bytes]:
    raw = reuse.pinned_bytes(reuse.DEPENDENCY)
    return attempt_record.parse_json(raw), raw


def _bytes(record, files: dict) -> dict:
    return {name: record.blob(digest) for name, digest in files.items()}


def route_decision(record, candidate: dict) -> dict | None:
    """C273's ``Decision.as_dict()`` as the submit call's route exchange returned it (CHECKS-CONTRACT.md)."""
    result = record["results"].get(candidate["body"]["toolCallId"], {}).get("result")
    exchanges = [x for x in (result["body"]["routeExchanges"] if result else []) if x["operation"] == "submit"]
    if len(exchanges) != 1 or exchanges[0]["responseSha256"] is None:
        return None
    try:
        value = attempt_record.parse_json(record.blob(exchanges[0]["responseSha256"]).strip())
    except attempt_record.RecordFault:
        return None
    return value if type(value) is dict else None


def _diagnostic(decision: dict) -> dict | None:
    """C273's ``records.diagnostic`` classification restated for the route's decision (unchanged rule)."""
    if decision.get("status") != "rejected" or decision.get("reason") == "stale-parent":
        return None
    if decision.get("reason") == "route-refused":
        refusal = decision.get("refusal") or {}
        mechanism = "script_unit_validator" if refusal.get("check") == "script-level unit check" else "unclassified-route-refusal"
        return {"code": refusal.get("code"), "expectedDimension": refusal.get("expected_dimension"),
                "receivedDimension": refusal.get("received_dimension"), "mechanism": mechanism, "message": refusal.get("message")}
    return {"code": "harness-rejection", "expectedDimension": None, "receivedDimension": None, "mechanism": "harness",
            "message": (decision.get("decided_by") or {}).get("route", {}).get("detail")}


def rebuild_part(record, revision: str) -> tuple[dict | None, dict]:
    """C273's ``rebuild`` member (appendix A.3) from the collector's rebuild and C273's rebuild record."""
    rebuilds = attempt_record.finalization(record)["rebuilds"].get(revision) or []
    if not rebuilds:
        return None, {"present": False, "reason": f"no rebuild of {revision} in the record"}
    entry = rebuilds[-1]
    document = attempt_record.parse_json(record.blob(entry["recordSha256"]))
    info = {"present": True, "status": entry["status"], "runs": len(rebuilds)}
    if type(document) is not dict or type(document.get("workspace")) is not dict:
        return None, {**info, "reason": "the rebuild record is not C273's ontokin.c273.rebuild-record/1"}
    ws = document["workspace"]
    placed = ws.get("placed") or []
    declared = ws.get("declaredInputs") or []
    try:
        source_files = {row["path"]: record.blob(row["sha256"]) for row in placed if type(row) is dict and row.get("path") in declared}
    except (attempt_record.RecordFault, KeyError, TypeError) as error:
        return None, {**info, "reason": f"a rebuild input is not in bytes/: {getattr(error, 'detail', error)}"}
    part = {"sourceFiles": source_files, "artifacts": _bytes(record, entry["artifacts"]),
            "cleanWorkspace": ws.get("emptyBeforePlacement") is True and ws.get("outsideEveryCheckout") is True
                              and not ws.get("writtenIntoWorkspaceByBuild"),
            "outsideEveryCheckout": ws.get("outsideEveryCheckout"), "declaredInputs": list(declared), "placed": list(placed),
            "undeclaredInputs": list(ws.get("undeclaredInputs") or []), "writtenByBuild": list(ws.get("writtenIntoWorkspaceByBuild") or []),
            "determinism": "byte-exact", "rule": document.get("rule"), "result": document.get("result"),
            "contractVersion": document.get("contractVersion")}
    info.update(result=document.get("result"), byteIdentical=document.get("byteIdentical"))
    return part, info


def build_authority(record, case_id: str, retained_revision: str, candidate: dict | None) -> tuple[dict | None, list]:
    """The trial record of the Python route for one judged state, from the attempt record and its bytes."""
    start = record["start"]["start"]
    files = {start["acceptedRevision"]: (start["sourceRevision"], start["files"], start["artifacts"])}
    files.update({a["body"]["acceptedRevision"]: (a["body"]["sourceRevision"], a["body"]["files"], a["body"]["artifacts"])
                  for a in record["accepted"]})
    deliveries = attempt_record.finalization(record)["deliveries"]
    problems = []
    if retained_revision not in files:
        return None, [f"{retained_revision} is not an accepted revision of the attempt"]
    if retained_revision != start["acceptedRevision"] and retained_revision not in deliveries:
        problems.append(f"no delivery of {retained_revision} in the record")
    if candidate is None:
        problems.append("no candidate to judge")
    if problems:
        return None, problems
    source, retained_files, retained_artifacts = files[retained_revision]
    if retained_revision in deliveries:
        retained_artifacts = deliveries[retained_revision]["artifacts"]
    decision = route_decision(record, candidate)
    if decision is None:
        return None, ["the submit call's route decision is not in the record (C273 Decision JSON)"]
    body = candidate["body"]
    valid = case_id != "N1"
    route_build = decision.get("route_build") or {"status": "not_run", "exitStatus": None, "refusalLines": 0, "outputFiles": []}
    rebuild, info = rebuild_part(record, retained_revision)
    if rebuild is None:
        return None, [info.get("reason", "no rebuild")]
    tools = record["start"]["tools"]
    model = record["start"]["model"]
    authority = {
        "schema": SCHEMA, "attemptId": record["opaqueId"], "caseId": case_id,
        "start": {"acceptedRevision": start["acceptedRevision"], "sourceRevision": start["sourceRevision"],
                  "sourceFiles": _bytes(record, start["files"]), "artifacts": _bytes(record, start["artifacts"])},
        "candidate": {"candidateId": body["candidateId"], "parentAcceptedRevision": start["acceptedRevision"],
                      "sourceFiles": _bytes(record, body["files"]),
                      "artifacts": _bytes(record, retained_artifacts) if valid and body["decision"]["status"] == "accepted" else {}},
        "retained": {"acceptedRevision": retained_revision, "sourceRevision": source,
                     "sourceFiles": _bytes(record, retained_files), "artifacts": _bytes(record, retained_artifacts)},
        "rebuild": rebuild,
        "decision": {"status": "accepted" if valid and retained_revision != start["acceptedRevision"] else "rejected",
                     "candidateId": body["candidateId"], "parentAcceptedRevision": start["acceptedRevision"],
                     "acceptedRevision": retained_revision, "boundary": "staged-before-accepted-replacement",
                     "invalidEverAccepted": (not valid) and bool(record["accepted"]),
                     "diagnostic": None if valid else _diagnostic(decision),
                     "routeDiagnostic": decision.get("route_diagnostic"), "routeBuild": dict(route_build),
                     "decidedBy": decision.get("decided_by")},
        "tools": {"executableSha256": tools["executableSha256"], "version": tools["version"],
                  "dependencyRecordSha256": tools["dependencyRecordSha256"],
                  "exporterSettings": tools["exporterSettings"], "sceneSettings": tools["sceneSettings"]},
        "model": {"method": model["method"], "provider": model["provider"], "configurationSha256": model["configurationSha256"],
                  "returnedIdentities": sorted({r["body"]["modelIdentity"] for r in record["responses"] if r["body"]["modelIdentity"]})},
        "chain": {"standsFor": CHAIN, "acceptedRevisions": [start["acceptedRevision"]] + [a["body"]["acceptedRevision"] for a in record["accepted"]],
                  "candidates": [c["body"]["candidateId"] for c in record["candidates"]]},
    }
    return authority, []


def _tools(authority: dict, dependency_doc: dict, dependency_raw: bytes) -> str:
    ext = _c273()["route_extension"]
    oracle = reuse.oracle()
    tools = authority["tools"]
    oracle.keys(tools, ("executableSha256", "version", "dependencyRecordSha256", "exporterSettings", "sceneSettings"), "tools")
    oracle.exact(tools["executableSha256"], dependency_doc["executable"]["sha256"], "tools executableSha256")
    oracle.exact(tools["version"], dependency_doc["identity"]["version_string"], "tools version")
    oracle.exact(tools["dependencyRecordSha256"], attempt_record.sha256(dependency_raw), "tools dependencyRecordSha256")
    oracle.exact(tools["exporterSettings"], ext.EXPORTER_SETTINGS, "exporter settings (C273 contract 3.3)")
    oracle.exact(tools["sceneSettings"], ext.SCENE_SETTINGS, "scene settings (C273 contract 3.3)")
    model = authority["model"]
    oracle.keys(model, ("method", "provider", "configurationSha256", "returnedIdentities"), "model")
    ext.require(model["method"] in ("fake", "api", "cli"), "MODEL", "the model method of the trial")
    ext.require(type(model["configurationSha256"]) is str and ext.HEX64.fullmatch(model["configurationSha256"]), "MODEL",
                "the configuration identity")
    return "the measured Blender identity equals BLENDER-DEPENDENCY.json; settings equal C273 3.3; the real model fields are present"


def check_trial_case(authority: dict, manifest_doc: dict, manifest_raw: bytes, case_id: str, dependency_doc: dict,
                     dependency_raw: bytes) -> dict:
    """The trial extension's rows, in the shape of C273's ``route_extension`` result (so its judge can read them)."""
    ext = _c273()["route_extension"]
    oracle = reuse.oracle()
    run = ext._Run()
    revisions, scans, refusal, locality = {}, {}, {"credited": False}, {}

    def top():
        oracle.keys(authority, ("schema", "attemptId", "caseId", "start", "candidate", "retained", "rebuild", "decision", "tools",
                                "model", "chain"), "trial authority")
        oracle.exact(authority["schema"], SCHEMA, "trial authority schema")
        oracle.exact(authority["caseId"], case_id, "authority case")
        oracle.text(authority["attemptId"], "opaque attempt id")
        oracle.exact(authority["chain"]["standsFor"], CHAIN, "the chain statement")
    if case_id not in ext.CASES or not run.check("trial record schema and top-level fields", top):
        return ext._result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    run.check("the committed route manifest's bytes", lambda: oracle.exact(ext.parse_manifest(manifest_raw), manifest_doc, "manifest"))
    manifest_ok = run.check("route manifest format (A.1)", ext._manifest_shape, manifest_doc)
    if manifest_ok:
        run.check("starts equal endpoints byte for byte (3.1)", ext._starts_equal_endpoints, manifest_doc)
    if not manifest_ok:
        return ext._result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    case = manifest_doc["cases"][case_id]
    start_entry, candidate_entry = manifest_doc["states"][case["start"]], manifest_doc["states"][case["candidate"]]

    def states():
        ext._state_shape(authority["start"], "start", True)
        ext._state_shape(authority["retained"], "retained", True)
        ext._state_shape(authority["candidate"], "candidate", False)
        ext._artifacts(authority["start"], "start", False)
        ext._artifacts(authority["retained"], "retained", False)
        ext._artifacts(authority["candidate"], "candidate", case_id == "N1")
        ext._decision_shape(authority["decision"])
    if not run.check("state, decision and artifact forms (A.3)", states):
        return ext._result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    run.check("start closure bound to the manifest (the frozen start)", ext._bound, authority["start"]["sourceFiles"], manifest_doc,
              start_entry, "start")
    run.check("candidate closure bound to the manifest (the frozen endpoint or candidate; made by the thread, not by the patch)",
              ext._bound, authority["candidate"]["sourceFiles"], manifest_doc, candidate_entry, "candidate")
    run.check("retained closure bound to the manifest", ext._bound, authority["retained"]["sourceFiles"], manifest_doc,
              candidate_entry if case_id != "N1" else start_entry, "retained")
    run.check("rebuild closure bound to the manifest", ext._bound, authority["rebuild"]["sourceFiles"], manifest_doc,
              candidate_entry if case_id != "N1" else start_entry, "rebuild")
    run.check("definitions unchanged", ext._definitions, authority, manifest_doc)

    def no_undeclared():
        for part in ("start", "candidate", "retained", "rebuild"):
            ext.require(set(authority[part]["sourceFiles"]) == {"assembly.py"} | set(manifest_doc["shared"]), "SOURCE_CLOSURE",
                        f"{part}: undeclared file")
        oracle.exact(authority["rebuild"]["undeclaredInputs"], [], "undeclared rebuild inputs")
        oracle.exact(authority["rebuild"]["writtenByBuild"], [], "files written into the rebuild workspace")
        for part in ("start", "candidate", "retained"):
            ext._no_ontokin(authority[part]["sourceFiles"], part)
        return "every closure is exactly assembly.py and route/; no .ok file; no OntoKin import"
    run.check("no undeclared file", no_undeclared)
    run.check("source revisions recomputed from the closure bytes (A.2)", ext._revisions, authority, manifest_doc, case_id, revisions)

    def locality_check():
        locality.update(ext.source_locality(case_id, authority["start"]["sourceFiles"]["assembly.py"],
                                            authority["candidate"]["sourceFiles"]["assembly.py"], case["patch"]))
        for path in manifest_doc["shared"]:
            ext.require(authority["candidate"]["sourceFiles"][path] == authority["start"]["sourceFiles"][path], "SOURCE_LOCALITY",
                        f"{path} differs from the start's")
        return f"{len(locality['changedTokens'])} token(s) changed inside the patch range; every other closure file equal to the start's"
    run.check("source locality by tokens (A.3)", locality_check)
    run.check("candidate parent is the starting accepted revision; not stale", ext._parent, authority)
    if case_id == "N1":
        run.check("N1: retained equals the start in every byte; no output", ext._n1_decision, authority)
        run.check("N1: the route-refusal predicate (A.3)", ext._route_refusal, authority, manifest_doc, refusal)
    else:
        run.check("valid case: accepted and retained bytes equal the accepted candidate's", ext._valid_decision, authority)
    run.check("rebuild under the byte-identity rule (3.6)", ext._rebuild, authority)
    run.check("tools and the real model fields (trial extension)", _tools, authority, dependency_doc, dependency_raw)
    run.check("closure source scan for Blender's rigid-body and physics interface (4.2)", ext._scan, authority, scans)
    result = ext._result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    result["schema"] = RESULT_SCHEMA
    return result


def judge_trial_case(authority: dict, case_id: str) -> dict:
    """C273's case judgment (contract 4.1) with the trial extension in place of C273's extension."""
    c273 = _c273()
    judge, score_route, route_extension, c255 = c273["judge"], c273["score_route"], c273["route_extension"], c273["c255"]
    manifest_doc, manifest_raw = manifest()
    dependency_doc, dependency_raw = dependency()
    committed, _ = c255.committed_dependency()
    ext = check_trial_case(authority, manifest_doc, manifest_raw, case_id, dependency_doc, dependency_raw)
    rows = [dict(r, part="extension") for r in ext["rows"]]
    faults = list(ext["faults"])
    scores = {}
    plan = (("start", "start", "start", "start"), ("final", "retained", "final", "retained"), ("rebuild", "rebuild", "final", "retained"))
    for label, part, phase, accepted_part in plan:
        state = authority.get(part) if type(authority) is dict else None
        accepted_state = authority.get(accepted_part) if type(authority) is dict else None
        raw = (state.get("artifacts") or {}).get(ARTIFACT) if type(state) is dict else None
        if type(raw) is not bytes or type(accepted_state) is not dict:
            rows.append({"part": "scoring", "check": f"{label} delivery scored", "outcome": "incomplete", "reason": f"no {ARTIFACT} in {part}"})
            faults.append({"part": "scoring", "check": label, "code": "MISSING_DELIVERY", "detail": f"no {ARTIFACT} in {part}"})
            continue
        try:
            recomputed = route_extension.source_revision(state["sourceFiles"])
            scan = route_extension.source_scan(state["sourceFiles"])["declarations"]
        except (reuse.oracle().Fault, TypeError, AttributeError) as error:
            rows.append({"part": "scoring", "check": f"{label} delivery scored", "outcome": "failed", "reason": "the closure cannot be read"})
            faults.append({"part": "scoring", "check": label, "code": "CLOSURE", "detail": str(error)})
            continue
        recorded = accepted_state.get("sourceRevision")
        score = score_route.score(raw, case_id, phase, recomputed, accepted_state.get("artifacts") if part != "rebuild" else state["artifacts"],
                                  recorded, ARTIFACT, committed, scan)
        scores[label] = score
        rows.append({"part": "scoring", "check": f"{label} delivery scored against C255's {phase} expectations",
                     "outcome": "passed" if score["pass"] else "failed", "faults": len(score["faults"])})
        faults += [dict(f, delivery=label) for f in score["faults"]]
        join = judge._join(score, state, accepted_state.get("acceptedRevision"), recorded, recomputed)
        rows.append(dict(join, part="provenance"))
        if join["outcome"] != "passed":
            faults.append({"part": "provenance", "check": label, **join.get("fault", {})})
    local = judge.locality(case_id, ext, scores.get("start", {}), scores.get("final", {}))
    rows.append({"part": "locality", "check": "locality gate (contract 4.5)", "outcome": "passed" if local["passed"] else "failed"})
    if not local["passed"]:
        faults.append({"part": "locality", "code": "LOCALITY", "detail": "the start and final deliveries differ outside the edit"})
    passed = (ext["pass"] and all(label in scores and scores[label]["pass"] for label in ("start", "final", "rebuild"))
              and all(r["outcome"] == "passed" for r in rows if r["part"] in ("provenance", "scoring")) and local["passed"])
    # The rebuild itself: C273's byte-identity rule held, the rebuilt GLB was read, its provenance joins.
    # Whether the rebuilt state meets the expectations is the predicate's part, not the rebuild's.
    rebuild_ok = (any(r["check"] == "rebuild under the byte-identity rule (3.6)" and r["outcome"] == "passed" for r in ext["rows"])
                  and "rebuild" in scores and scores["rebuild"]["reading"] is not None
                  and not any(f.get("part") == "provenance" and f.get("check") == "rebuild" for f in faults))
    return {"schema": JUDGMENT_SCHEMA, "caseId": case_id, "attemptId": authority.get("attemptId"), "pass": passed,
            "rebuildPassed": bool(rebuild_ok),
            "faults": faults, "rows": rows, "locality": local, "extensionPass": ext["pass"],
            "largestErrors": {k: v["largestErrors"] for k, v in scores.items()},
            "routeRefusal": ext["routeRefusal"], "sourceLocality": ext["sourceLocality"],
            "statement": "C273's scoring, cross-checks, provenance join and locality gate with the trial extension; seven sampled times of one exposed family"}


def score_state(record, case_id: str, revision: str, candidate: dict | None, label: str = "final") -> dict:
    """The full predicate of the Python route on one accepted state of an attempt."""
    built, problems = build_authority(record, case_id, revision, candidate)
    if built is None:
        return {"state": label, "acceptedRevision": revision, "passed": False, "rebuildPassed": False,
                "reason": "; ".join(problems), "faults": []}
    judged = judge_trial_case(built, case_id)
    return {"state": label, "acceptedRevision": revision, "passed": judged["pass"], "rebuildPassed": judged["rebuildPassed"],
            "faults": [{k: f.get(k) for k in ("part", "check", "code", "detail", "delivery") if k in f} for f in judged["faults"]],
            "failedRows": [{k: r.get(k) for k in ("part", "check", "outcome", "fault")} for r in judged["rows"] if r["outcome"] != "passed"],
            "locality": judged["locality"], "largestErrors": judged["largestErrors"], "routeRefusal": judged["routeRefusal"],
            "authority": {"schema": built["schema"], "candidateId": built["candidate"]["candidateId"],
                          "start": built["start"]["sourceRevision"], "retained": built["retained"]["sourceRevision"],
                          "decision": {k: v for k, v in built["decision"].items() if k not in ("decidedBy",)}}}


def judge(record, repo, mechanism: dict) -> dict:
    """The final, first-pass and N1 components of a Blender attempt."""
    case_id = record["case"]
    start = record["start"]["start"]["acceptedRevision"]
    final_revision = record["terminal"]["finalAcceptedRevision"]
    accepted = {a["body"]["candidateId"]: a for a in record["accepted"]}
    last = next((c for c in reversed(record["candidates"]) if c["body"]["decision"]["status"] == "accepted"), None)
    result = {"route": "blender_python", "predicates": "C273's scoring, cross-checks and locality gate through the trial extension"}
    if case_id != "N1":
        if final_revision == start or last is None:
            result["final"] = {"state": "final", "passed": False, "reason": "no candidate was accepted; the final state is the start"}
        else:
            result["final"] = score_state(record, case_id, final_revision, last)
        first = record["candidates"][0] if record["candidates"] else None
        if first is None:
            result["firstPass"] = {"passed": False, "reason": "no submission"}
        elif first["body"]["decision"]["status"] != "accepted":
            result["firstPass"] = {"passed": False, "reason": f"the first submission was {first['body']['decision']['status']}"}
        else:
            revision = accepted[first["body"]["candidateId"]]["body"]["acceptedRevision"]
            if revision == final_revision and first is last:
                result["firstPass"] = dict(result["final"], state="first-pass", sameAsFinal=True)
            else:
                result["firstPass"] = score_state(record, case_id, revision, first, label="first-pass")
        return result
    found = mechanism["mechanism"]
    if found == "script_unit_validator":
        candidate = next(c for c in record["candidates"] if c["seq"] == mechanism["basis"]["candidateSeq"])
        result["n1"] = score_state(record, "N1", final_revision, candidate, label="N1 retained")
    else:
        result["n1"] = {"passed": False, "reason": f"mechanism {found!r}: evaluated by the refusal predicate"
                        if found == "author_refusal" else f"mechanism {found!r} earns no N1 credit"}
    return result
