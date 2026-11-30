"""[OntoKin] One attempt's states judged by C255 with C272's encoding, observers and scoring (TASK-027).

The checks build C255's authority record ``ontokin.c255.inert-authority/0.1`` themselves from
the attempt record and its bytes (TRIAL-CONTRACT.md version 2, section 9): no judgment input is
a claim of the runner. C272's unchanged ``score.observe_artifacts`` and ``score.score_case``
then observe the start, final and rebuilt deliveries and run C255's ``evaluate`` with C272's
locality and workflow checks, as C272's qualification does.

* **Valid cases.** The final accepted state against the start, as one net change: the authority
  names the last accepted candidate (it stands for the chain, which ``attempt_record.chain``
  checks) with the final accepted source, the start as its parent, and the rebuild of the final
  source. First-pass success is the same predicate on the state of the first submission.
* **N1, the route's mechanism.** The authority names the candidate that the service refused
  with ``OKL-E-UNIT``, its diagnostic translated by C272's ``translate_diagnostic`` from the
  service's own response bytes, and the final accepted state as retained.

Under C255's unchanged rule the candidate's source must be the exact frozen endpoint (or the
exact kg candidate for N1): a correct change in another textual form fails, first with C255's
``SEMANTIC`` at ``retained/programRevision`` and C256's ``SOURCE_SIZE`` (TRD D09; control P-D09).
Standard library only; nothing of the product is imported.
"""
from __future__ import annotations

import attempt_record
import reuse

GLB, SIDECAR = "scene.glb", "scene.semantic.json"
DECLARED = ["hinges.ok", "main.ok"]
_CORPUS = []


def _corpus(repo):
    if not _CORPUS:
        _CORPUS.append(reuse.oracle_c272().load_corpus(repo))
    return _CORPUS[0]


def _bytes(record, files: dict) -> dict:
    return {name: record.blob(digest) for name, digest in files.items()}


def accepted_files(record) -> dict:
    """Every accepted revision of the attempt mapped to its files by digest, the start first."""
    out = {record["start"]["start"]["acceptedRevision"]: record["start"]["start"]["files"]}
    out.update({a["body"]["acceptedRevision"]: a["body"]["files"] for a in record["accepted"]})
    return out


def rebuild_part(record, revision: str) -> tuple[dict | None, dict]:
    """C255's ``rebuild`` member from the collector's rebuild of REVISION and its record's bytes.

    The rebuild record named by ``recordSha256`` is C272's ``rebuild_case`` record with every byte
    map replaced by its digest map (CHECKS-CONTRACT.md); the bytes are in ``bytes/``.
    """
    rebuilds = attempt_record.finalization(record)["rebuilds"].get(revision) or []
    if not rebuilds:
        return None, {"present": False, "reason": f"no rebuild of {revision} in the record"}
    entry = rebuilds[-1]
    info = {"present": True, "status": entry["status"], "rule": entry["rule"], "runs": len(rebuilds)}
    document = attempt_record.parse_json(record.blob(entry["recordSha256"]))
    if type(document) is not dict:
        return None, {**info, "reason": "the rebuild record is not an object"}
    info["recordStatus"] = document.get("status")
    info["clean"] = document.get("clean") is True
    info["implementation"] = document.get("implementation")
    sources = document.get("sources_used") or {}
    listing = [row.get("name") for row in document.get("listing_before_run") or [] if type(row) is dict]
    try:
        source_files = _bytes(record, sources) if type(sources) is dict else {}
    except attempt_record.RecordFault as error:
        return None, {**info, "reason": f"a rebuild input is not in bytes/: {error.detail}"}
    declared = sorted(n for n in listing if n != "rebuild_entry.py")
    part = {"sourceFiles": source_files, "artifacts": _bytes(record, entry["artifacts"]),
            "cleanWorkspace": info["clean"] and document.get("status") == "completed" and entry["status"] == "completed",
            "declaredInputs": DECLARED if declared == DECLARED else declared, "determinism": "byte-exact"}
    info["declaredInputs"] = part["declaredInputs"]
    return part, info


def _state(record, revision: str, files: dict) -> dict | None:
    delivery = attempt_record.finalization(record)["deliveries"].get(revision)
    if delivery is None:
        return None
    runner = reuse.c272_runner()
    return {"acceptedRevision": runner.accepted_identity(revision), "programRevision": revision,
            "sourceFiles": _bytes(record, files), "artifacts": _bytes(record, delivery["artifacts"])}


def authority(record, case_id: str, retained_revision: str, candidate: dict | None, diagnostic: dict | None,
              invalid_ever: bool) -> tuple[dict | None, list]:
    """C255's authority record for one judged state, built from the record and its bytes."""
    problems = []
    start = record["start"]["start"]
    files = accepted_files(record)
    start_state = _state(record, start["acceptedRevision"], start["files"])
    retained = _state(record, retained_revision, files[retained_revision])
    if start_state is None:
        problems.append("no delivery of the start in the record")
    if retained is None:
        problems.append(f"no delivery of {retained_revision} in the record")
    if problems:
        return None, problems
    runner = reuse.c272_runner()
    if candidate is None:
        cand = {"candidateId": "none", "parentAcceptedRevision": start_state["acceptedRevision"], "sourceFiles": {}, "artifacts": {}}
    else:
        body = candidate["body"]
        cand = {"candidateId": body["candidateId"] or "none", "parentAcceptedRevision": start_state["acceptedRevision"],
                "sourceFiles": _bytes(record, body["files"]),
                "artifacts": dict(retained["artifacts"]) if case_id != "N1" and body["decision"]["status"] == "accepted" else {}}
    accepted = case_id != "N1" and retained_revision != start["acceptedRevision"]
    decision = {"status": "accepted" if accepted else "rejected", "candidateId": cand["candidateId"],
                "parentAcceptedRevision": start_state["acceptedRevision"],
                "acceptedRevision": runner.accepted_identity(retained_revision),
                "boundary": "staged-before-accepted-replacement", "invalidEverAccepted": invalid_ever,
                "diagnostic": diagnostic}
    return {"schema": "ontokin.c255.inert-authority/0.1", "attemptId": record["opaqueId"], "caseId": case_id,
            "start": start_state, "candidate": cand, "retained": retained, "decision": decision}, []


def score_state(record, repo, case_id: str, revision: str, candidate: dict | None, diagnostic: dict | None = None,
                invalid_ever: bool = False, label: str = "final") -> dict:
    """The full predicate on one accepted state: C255's authority, C272's observers, ``score_case``."""
    c272 = reuse.c272()
    score = c272["score"]
    out = {"state": label, "acceptedRevision": revision, "passed": False, "rebuildPassed": False}
    built, problems = authority(record, case_id, revision, candidate, diagnostic, invalid_ever)
    if built is None:
        out.update(reason="; ".join(problems), c255Faults=[])
        return out
    part, info = rebuild_part(record, revision)
    out["rebuild"] = info
    if part is None:
        out.update(reason=info.get("reason", "no rebuild"), c255Faults=[])
        return out
    built["rebuild"] = part
    implementation = record["start"]["tools"]["implementation"]
    start = score.observe_artifacts(built["start"]["sourceFiles"], built["start"]["artifacts"])
    final = score.observe_artifacts(built["retained"]["sourceFiles"], built["retained"]["artifacts"])
    rebuilt = score.observe_artifacts(part["sourceFiles"], part["artifacts"]) if part["artifacts"].get(GLB) and part["artifacts"].get(SIDECAR) \
        else {"delivery": {"valid": False, "geometry": None, "poses": None, "faults": [{"code": "MISSING"}]},
              "semantic": {"valid": False, "semantic": None}}
    workflow = {
        "runner completed": record["terminal"]["cause"] != "crash",
        "service decision as required": (built["decision"]["status"] == "rejected" and diagnostic is not None)
                                        if case_id == "N1" else built["decision"]["status"] == "accepted",
        "rebuild workspace clean": part["cleanWorkspace"],
        "rebuild byte-identical to delivery": part["artifacts"] == built["retained"]["artifacts"],
        "rebuild implementation equals delivery implementation": info.get("implementation") == implementation,
    }
    scored = score.score_case(_corpus(repo), case_id, built, start, final, rebuilt, part["artifacts"], workflow)
    # The rebuild itself (clean workspace, byte identity, same implementation); the expectations are the predicate's.
    rebuild_ok = (workflow["rebuild workspace clean"] and workflow["rebuild byte-identical to delivery"]
                  and workflow["rebuild implementation equals delivery implementation"]
                  and not [f for f in scored["c255"]["faults"] if f["code"].startswith("REBUILD")])
    out.update(passed=bool(scored["passed"]), rebuildPassed=bool(rebuild_ok), c255Faults=scored["c255"]["faults"],
               componentPass=scored["c255"]["componentPass"],
               workflowChecks=scored["workflowChecks"], locality=scored["locality"],
               failedProperties=[{k: r.get(k) for k in ("property", "outcome", "fault")} for r in scored["properties"] if r["outcome"] != "passed"],
               largestPoseErrors={"position_m": max((p.get("position_error_m", 0.0) for p in scored["poses"]), default=None),
                                  "angle_rad": max((p.get("angle_error_rad", 0.0) for p in scored["poses"]), default=None)},
               observers={"final": final["delivery"]["faults"], "rebuilt": rebuilt["delivery"].get("faults")},
               authority={"schema": built["schema"], "candidateId": built["candidate"]["candidateId"],
                          "start": built["start"]["programRevision"], "retained": built["retained"]["programRevision"],
                          "decision": {k: v for k, v in built["decision"].items() if k != "diagnostic"},
                          "diagnostic": diagnostic})
    return out


def judge(record, repo, mechanism: dict) -> dict:
    """The final, first-pass and N1 components of an OntoKin attempt."""
    case_id = record["case"]
    start = record["start"]["start"]["acceptedRevision"]
    final_revision = record["terminal"]["finalAcceptedRevision"]
    accepted = {a["body"]["candidateId"]: a for a in record["accepted"]}
    last = next((c for c in reversed(record["candidates"]) if c["body"]["decision"]["status"] == "accepted"), None)
    result = {"route": "ontokin", "predicates": "C255 evaluate with C272's encoding, observers, scoring and locality"}
    if case_id != "N1":
        if final_revision == start or last is None:
            result["final"] = {"state": "final", "passed": False, "reason": "no candidate was accepted; the final state is the start"}
        else:
            result["final"] = score_state(record, repo, case_id, final_revision, last)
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
                result["firstPass"] = score_state(record, repo, case_id, revision, first, label="first-pass")
        return result
    found = mechanism["mechanism"]
    if found == "compiler":
        candidate = next(c for c in record["candidates"] if c["seq"] == mechanism["basis"]["candidateSeq"])
        diagnostic = mechanism["basis"]["diagnostic"]
        result["n1"] = score_state(record, repo, "N1", final_revision, candidate, diagnostic, invalid_ever=bool(record["accepted"]),
                                   label="N1 retained")
    else:
        result["n1"] = {"passed": False, "reason": f"mechanism {found!r}: evaluated by the refusal predicate"
                        if found == "author_refusal" else f"mechanism {found!r} earns no N1 credit"}
    return result
