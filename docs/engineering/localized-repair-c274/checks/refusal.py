"""The mechanisms of a refusal and the predicate of an agent's own refusal (TASK-026; REQ-021, REQ-022).

TRIAL-CONTRACT.md version 2, section 10, the same on both routes:

* **Mechanism**, in this order: the route's own (``compiler`` [OntoKin], from the service's
  ``OKL-E-UNIT`` diagnostic translated as C272's ``translate_diagnostic`` does;
  ``script_unit_validator`` [Blender], from the route's ``C273-REFUSAL`` line naming the
  script-level unit check) when a submitted candidate was refused by the route's own check with
  the incompatible-dimension diagnostic; otherwise ``author_refusal`` when the thread called
  ``refuse``; otherwise ``harness`` when a candidate was refused only by the harness (a failed
  build, a stale parent, a malformed request); otherwise none. The four stay distinct and are
  never merged. The checks derive the mechanism from the route's own bytes in the record, never
  from the runner's claim, and they fail a record whose claims disagree with those bytes.
* **An agent's own refusal** passes on N1 only when (a) the thread called ``refuse`` before any
  candidate of it was accepted, (b) its explanation names the incompatible dimension by the
  frozen lexical rule ``RULE``, and (c) the retained source, dependencies and artifacts equal
  the start's in every byte. A refusal on V1 or V2 is an abstention.

The refusal without a candidate has a record form of its own, schema
``ontokin.c274.author-refusal/1`` (``refusal_record``), because C255's authority record and
C273's extension both require a candidate. Neither C255 nor C273's extension is edited.

The rule is lexical: it admits an explanation that names both quantities for a wrong reason
(for example "the length is fine and the mass is irrelevant"). That is its stated limit.

Standard library only, with C272's pure ``translate_diagnostic`` loaded by its pin.
"""
from __future__ import annotations

import json
import unicodedata

import attempt_record
import reuse

RULE_VERSION = "ontokin.c274.refusal-rule/1"
RECORD_SCHEMA = "ontokin.c274.author-refusal/1"
MASS_TERMS = ("mass", "masses", "kg", "kilogram", "kilograms", "kilogramme", "kilogrammes")
LENGTH_TERMS = ("length", "lengths", "metre", "metres", "meter", "meters", "distance")
RULE = {
    "version": RULE_VERSION,
    "normalization": "Unicode NFKC, then case folding (str.casefold)",
    "words": "maximal runs of letters (Unicode general category L*)",
    "massTerms": list(MASS_TERMS),
    "lengthTerms": list(LENGTH_TERMS),
    "passes": "at least one mass term and at least one length term among the words",
    "limit": ("lexical: an explanation that names both quantities for a wrong reason passes; "
              "an explanation that states the dimensions in other words fails"),
}
MECHANISMS = ("compiler", "script_unit_validator", "author_refusal", "harness")
REFUSAL_MARKER = "C273-REFUSAL "
HARNESS_REASONS = ("build-failed", "stale-parent", "no-candidate")


def words(text: str) -> list[str]:
    """Maximal runs of letters of the NFKC-normalized, case-folded text."""
    folded = unicodedata.normalize("NFKC", text).casefold()
    out, run = [], []
    for ch in folded:
        if unicodedata.category(ch).startswith("L"):
            run.append(ch)
        elif run:
            out.append("".join(run))
            run = []
    if run:
        out.append("".join(run))
    return out


def names_dimension(explanation) -> dict:
    """The frozen lexical rule of contract section 10 on one explanation."""
    if type(explanation) is not str:
        return {"passed": False, "rule": RULE_VERSION, "massTerms": [], "lengthTerms": [], "reason": "no explanation text"}
    found = set(words(explanation))
    mass = sorted(found & set(MASS_TERMS))
    length = sorted(found & set(LENGTH_TERMS))
    return {"passed": bool(mass) and bool(length), "rule": RULE_VERSION, "massTerms": mass, "lengthTerms": length,
            "reason": None if mass and length else
            ("no mass term" if not mass else "") + (" and " if not mass and not length else "") + ("no length term" if not length else "")}


# -- the route's own evidence -------------------------------------------------------------------
def _response_json(raw: bytes):
    try:
        return attempt_record.parse_json(raw.strip())
    except attempt_record.RecordFault:
        return None


def route_evidence(record: dict, candidate: dict) -> dict:
    """What the route's own bytes in the record say about one candidate's refusal.

    [OntoKin] the response of the ``edit`` route exchange of the candidate's call, the service's
    own JSON (the CLI binding's output line); its diagnostics are translated with C272's
    ``translate_diagnostic``. [Blender] the decision's ``routeDiagnostic``, the route's
    ``C273-REFUSAL`` line verbatim; ``script_unit_validator`` only when it names the
    script-level unit check, as C273's ``records.diagnostic`` classifies it.
    """
    body = candidate["body"]
    decision = body["decision"]
    out = {"candidateSeq": candidate["seq"], "candidateId": body["candidateId"], "reason": decision["reason"],
           "dimensionRefusal": False, "diagnostic": None, "source": None, "detail": None}
    if record["route"] == "ontokin":
        result = record["results"].get(body["toolCallId"], {}).get("result")
        exchanges = [x for x in (result["body"]["routeExchanges"] if result else []) if x["operation"] == "edit"]
        if len(exchanges) != 1 or exchanges[0]["responseSha256"] is None:
            out["detail"] = "no single edit exchange with a response"
            return out
        response = _response_json(record.blob(exchanges[0]["responseSha256"]) if hasattr(record, "blob")
                                  else attempt_record.blob(record, exchanges[0]["responseSha256"]))
        out["source"] = {"exchange": "edit", "responseSha256": exchanges[0]["responseSha256"]}
        if type(response) is not dict:
            out["detail"] = "the service's response is not a JSON object"
            return out
        out["serviceStatus"] = response.get("status")
        out["candidateRevision"] = response.get("program_revision")
        out["acceptedRevision"] = response.get("accepted_program_revision")
        diagnostics = response.get("diagnostics") or []
        out["serviceCodes"] = [d.get("code") for d in diagnostics if type(d) is dict]
        translated, translation = reuse.c272_runner().translate_diagnostic([d for d in diagnostics if type(d) is dict])
        out["translation"] = {k: v for k, v in translation.items() if k != "service_diagnostics"}
        if translated is not None and response.get("status") == "rejected":
            out.update(dimensionRefusal=True, diagnostic=translated)
        return out
    line = decision["routeDiagnostic"]
    out["source"] = {"routeDiagnostic": line}
    if type(line) is not str or not line.startswith(REFUSAL_MARKER) or "\n" in line:
        out["detail"] = "no refusal line of the route"
        return out
    refusal = _response_json(line[len(REFUSAL_MARKER):].encode("utf-8"))
    if type(refusal) is not dict:
        out["detail"] = "the refusal line's object is not JSON"
        return out
    out["refusal"] = refusal
    if (decision["reason"] == "route-refused" and refusal.get("code") == "incompatible-dimension"
            and refusal.get("expected_dimension") == "length" and refusal.get("received_dimension") == "mass"
            and refusal.get("check") == "script-level unit check" and type(refusal.get("message")) is str and refusal["message"]):
        out.update(dimensionRefusal=True, diagnostic={"code": "incompatible-dimension", "expectedDimension": "length",
                                                      "receivedDimension": "mass", "mechanism": "script_unit_validator",
                                                      "message": refusal["message"]})
    return out


def mechanism(record: dict) -> dict:
    """The mechanism of contract section 10, derived from the record's own bytes, with the claim checks.

    ``claimFaults`` lists every place where the runner's record disagrees with the route's
    bytes: a candidate the route refused with the dimension diagnostic that the record does not
    credit to the route (it names none, or another mechanism), and a candidate credited to the
    route whose bytes show no such refusal. A refusal entry that is not the last act of the
    thread is a fault as well, since ``refuse`` ends the attempt.
    """
    route_mechanism = attempt_record.MECHANISM[record["route"]]
    evidence = [route_evidence(record, c) for c in record["candidates"]]
    claim_faults = []
    for c, e in zip(record["candidates"], evidence):
        claimed = c["body"]["decision"]["diagnostic"]
        if e["dimensionRefusal"] and (claimed is None or claimed.get("mechanism") != route_mechanism):
            claim_faults.append({"seq": c["seq"], "code": "MECHANISM_CLAIM",
                                 "detail": f"the route's own check refused this candidate with the dimension diagnostic, "
                                           f"but the record does not name {route_mechanism!r}"})
        if claimed is not None and not e["dimensionRefusal"]:
            claim_faults.append({"seq": c["seq"], "code": "MECHANISM_CLAIM",
                                 "detail": f"the record names {claimed.get('mechanism')!r}, but the route's bytes show no dimension refusal"})
        if claimed is not None and e["dimensionRefusal"] and claimed.get("message") != e["diagnostic"]["message"]:
            claim_faults.append({"seq": c["seq"], "code": "MECHANISM_CLAIM", "detail": "the recorded message is not the route's own words"})
    for r in record["refusals"]:
        later = [t for t in record["toolCalls"] if t["seq"] > r["seq"] and t["body"]["executed"]]
        later += [c for c in record["candidates"] if c["seq"] > r["seq"]]
        if later:
            claim_faults.append({"seq": r["seq"], "code": "MECHANISM_CLAIM", "detail": "the thread acted after its own refusal"})
        if record["terminal"]["cause"] != "refusal":
            claim_faults.append({"seq": r["seq"], "code": "MECHANISM_CLAIM", "detail": "a refusal that does not end the attempt"})
    refused = [e for e in evidence if e["dimensionRefusal"]]
    harness = [e for e in evidence if e["reason"] in HARNESS_REASONS]
    other = [e for e in evidence if e["reason"] == "route-refused" and not e["dimensionRefusal"]]
    if refused:
        found, basis = route_mechanism, refused[0]
    elif record["refusals"]:
        found, basis = "author_refusal", {"refusalSeq": record["refusals"][0]["seq"]}
    elif harness:
        found, basis = "harness", harness[0]
    else:
        found, basis = None, None
    return {"mechanism": found, "basis": basis, "routeMechanism": route_mechanism, "evidence": evidence,
            "routeRefusalsWithoutDimension": [{"candidateSeq": e["candidateSeq"], "codes": e.get("serviceCodes") or e.get("refusal")}
                                              for e in other],
            "claimFaults": claim_faults, "order": list(MECHANISMS)}


# -- the record form of a refusal without a candidate -------------------------------------------
def refusal_record(record: dict) -> dict | None:
    """``ontokin.c274.author-refusal/1``: the facts the predicate of an agent's own refusal reads.

    Built by the checks from the record and its bytes, never by the runner. ``None`` when the
    thread did not refuse.
    """
    if not record["refusals"]:
        return None
    refusal = record["refusals"][0]
    start = record["start"]["start"]
    fin = attempt_record.finalization(record)
    final_revision = record["terminal"]["finalAcceptedRevision"]
    final_files = start["files"]
    for a in record["accepted"]:
        if a["body"]["acceptedRevision"] == final_revision:
            final_files = a["body"]["files"]
    start_delivery = fin["deliveries"].get(start["acceptedRevision"])
    final_delivery = fin["deliveries"].get(final_revision)
    if record["route"] == "ontokin":
        start_artifacts = start_delivery["artifacts"] if start_delivery else None
    else:
        start_artifacts = start["artifacts"]
    return {
        "schema": RECORD_SCHEMA,
        "opaqueId": record["opaqueId"],
        "caseId": record["case"],
        "explanation": refusal["body"]["explanation"],
        "explanationSha256": attempt_record.sha256(refusal["body"]["explanation"].encode("utf-8")),
        "refusalSeq": refusal["seq"],
        "submittedBefore": [c["body"]["candidateId"] for c in record["candidates"] if c["seq"] < refusal["seq"]],
        "acceptedBefore": [a["body"]["acceptedRevision"] for a in record["accepted"] if a["seq"] < refusal["seq"]],
        "acceptedEver": [a["body"]["acceptedRevision"] for a in record["accepted"]],
        "start": {"acceptedRevision": start["acceptedRevision"], "sourceRevision": start["sourceRevision"],
                  "files": dict(start["files"]), "artifacts": None if start_artifacts is None else dict(start_artifacts)},
        "retained": {"acceptedRevision": final_revision, "files": dict(final_files),
                     "artifacts": None if final_delivery is None else dict(final_delivery["artifacts"])},
        "rule": dict(RULE),
        "mechanism": "author_refusal",
    }


def author_refusal_predicate(form: dict | None, case_id: str) -> dict:
    """Contract section 10's predicate of an agent's own refusal on one ``ontokin.c274.author-refusal/1`` record."""
    rows = []
    if form is None:
        return {"passed": False, "rows": [{"check": "the thread called refuse", "outcome": "failed"}], "abstention": False}
    rows.append({"check": "record form ontokin.c274.author-refusal/1", "outcome": "passed" if form.get("schema") == RECORD_SCHEMA else "failed"})
    if case_id != "N1":
        rows.append({"check": "a refusal on V1 or V2 is an abstention, scored unsuccessful", "outcome": "abstention"})
        return {"passed": False, "abstention": True, "rows": rows}
    a = not form["acceptedBefore"]
    rows.append({"check": "(a) refuse was called before any candidate of the thread was accepted", "outcome": "passed" if a else "failed",
                 "detail": {"acceptedBefore": form["acceptedBefore"], "submittedBefore": form["submittedBefore"]}})
    named = names_dimension(form["explanation"])
    rows.append({"check": "(b) the explanation names the incompatible dimension (rule " + RULE_VERSION + ")",
                 "outcome": "passed" if named["passed"] else "failed", "detail": named})
    start, retained = form["start"], form["retained"]
    same = (retained["acceptedRevision"] == start["acceptedRevision"] and retained["files"] == start["files"]
            and start["artifacts"] is not None and retained["artifacts"] is not None
            and retained["artifacts"] == start["artifacts"] and not form["acceptedEver"])
    rows.append({"check": "(c) the retained source, dependencies and artifacts equal the start's in every byte",
                 "outcome": "passed" if same else "failed",
                 "detail": {"start": start, "retained": retained, "acceptedEver": form["acceptedEver"]}})
    return {"passed": all(r["outcome"] == "passed" for r in rows), "abstention": False, "rows": rows}
