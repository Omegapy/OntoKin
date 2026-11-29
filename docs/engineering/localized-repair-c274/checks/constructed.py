"""Constructed attempt records in the exact format of appendix A, for the checks' tests and controls.

**Every record written here is constructed by the checking worker, never an attempt.** No model
takes part. Its ``model`` names the method ``fake``, the provider ``c274-checks-constructed`` and
a configuration whose ``label`` says so. The bytes it carries are actual: the starting files,
the route's exchanges, the candidates, the deliveries and the rebuilds of C272's and C273's own
scripted runs (``deliveries.scripted``), or of an actual run through the service for the
OntoKin parity controls. The thread's turns are scripted by the test or control that writes the
record.

``Writer`` appends canonical lines with the hash chain, keeps every byte string in ``bytes/``,
and keeps the counters as the contract defines them, so that a test can also break one of them
on purpose. ``scenario`` composes a whole record for one route and case from a list of the
thread's actions. Standard library only.
"""
from __future__ import annotations

import copy
import datetime
import hashlib
import json
from pathlib import Path

import attempt_record
import reuse

LABEL = "constructed by the C274 checking worker for tests and controls; not an attempt and not evidence of a model"
PROVIDER = "c274-checks-constructed"
REVISION = "0" * 40


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


class Writer:
    """Append-only writer of one constructed record (appendix A)."""

    def __init__(self, attempt_dir: Path, route: str, case: str, *, repetition: int = 1, opaque: str | None = None,
                 rerun_of: str | None = None, contract_version: int = 3, configuration: dict | None = None,
                 limits: dict | None = None, plan_sha256: str | None = None, amendment: dict | None = None):
        self.dir = Path(attempt_dir)
        self.dir.mkdir(parents=True, exist_ok=False)
        (self.dir / "bytes").mkdir()
        self.route, self.case = route, case
        self.lines: list[bytes] = []
        self.prev = attempt_record.EMPTY_SHA256
        self.clock = datetime.datetime(2026, 11, 29, 12, 0, 0, tzinfo=datetime.timezone.utc)
        self.opaque = opaque or "att-" + sha256(f"{route}/{case}/{repetition}/{self.dir.name}".encode())[:16]
        self.rerun_of, self.repetition, self.contract_version = rerun_of, repetition, contract_version
        self.configuration = configuration if configuration is not None else {"label": LABEL, "model": "constructed-model"}
        self.limits = limits or {"inputPlusOutputTokensPerAttempt": 32000, "outputTokensPerAttempt": 8000, "toolCallsPerAttempt": 24,
                                 "candidateSubmissionsPerAttempt": 6, "wallSecondsPerAttempt": 600, "toolWallSecondsPerCall": 30}
        self.plan_sha256 = plan_sha256 or "f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b"
        self.amendment = amendment
        self.call = 0
        self.tokens = 0
        self.output = 0
        self.tokens_missing = False
        self.output_missing = False
        self.tool_calls = 0
        self.submissions = 0
        self.elapsed = 0.0
        self.current = None
        self.start_revision = None
        self.candidates: list[dict] = []
        self.pending_blocks: list[dict] = []
        self.last_tool_seq = None
        self.edit_seqs: list[int] = []

    # -- primitives ---------------------------------------------------------------------------
    def blob(self, raw: bytes) -> str:
        digest = sha256(raw)
        path = self.dir / "bytes" / digest
        if not path.exists():
            path.write_bytes(raw)
        return digest

    def files(self, files: dict) -> dict:
        return {name: self.blob(raw) for name, raw in files.items()}

    def tick(self, seconds: float = 0.5) -> str:
        self.clock += datetime.timedelta(seconds=seconds)
        return self.clock.strftime("%Y-%m-%dT%H:%M:%S.%fZ")

    def entry(self, kind: str, body: dict) -> int:
        seq = len(self.lines) + 1
        line = attempt_record.canonical({"seq": seq, "time_utc": self.tick(), "kind": kind, "body": body, "prev": self.prev})
        self.lines.append(line)
        self.prev = sha256(line)
        with open(self.dir / "attempt.jsonl", "ab") as stream:
            stream.write(line + b"\n")
        return seq

    # -- the attempt ----------------------------------------------------------------------------
    def start(self, starting: dict, start_revision: str, source_revision: str, start_artifacts: dict, tools: dict) -> int:
        files = self.files(starting)
        self.start_revision = self.current = start_revision
        body = {"schema": attempt_record.SCHEMA, "contractVersion": self.contract_version,
                "attemptId": {"protocolVersion": "C253/0.1", "routeId": self.route, "caseId": self.case, "repetition": self.repetition},
                "opaqueId": self.opaque, "rerunOf": self.rerun_of,
                "plan": {"path": "docs/engineering/localized-repair-c253/RUN-PLAN.json", "sha256": self.plan_sha256, "amendment": self.amendment},
                "limits": dict(self.limits),
                "model": {"method": "fake", "provider": PROVIDER, "configuration": self.configuration,
                          "configurationSha256": sha256(attempt_record.canonical(self.configuration))},
                "inputs": {"taskSheetSha256": sha256(b"constructed task sheet"), "requestSection": f"constructed-{self.case}",
                           "packSha256": sha256(b"constructed pack"), "toolDefinitionsSha256": sha256(b"constructed tools"),
                           "startingFiles": dict(files)},
                "runner": {"revision": REVISION, "tree": REVISION, "clean": True},
                "tools": tools,
                "workspace": [{"path": p, "bytes": len(starting[p]), "sha256": files[p]} for p in sorted(starting)],
                "start": {"acceptedRevision": start_revision, "sourceRevision": source_revision, "files": files,
                          "artifacts": self.files(start_artifacts)}}
        return self.entry("attempt-start", body)

    def model_call(self, blocks: list[dict], usage: dict | None = None, *, status: str = "ok", incident: dict | None = None,
                   identity: str | None = "constructed-model", max_output: int | None = None, response: bool = True) -> int:
        self.call += 1
        request = json.dumps({"constructed": True, "call": self.call}).encode()
        allowed = max_output if max_output is not None else max(0, self.limits["outputTokensPerAttempt"] - self.output)
        self.entry("model-request", {"call": self.call, "requestSha256": self.blob(request), "requestBytes": len(request),
                                     "messagesSha256": sha256(request + b"messages"), "maxOutputTokens": allowed, "timeoutS": 60.0})
        if not response:
            return 0
        if usage is None:
            usage_body = None
        else:
            usage_body = {"input": usage.get("input"), "cachedInput": usage.get("cachedInput", 0),
                          "cacheCreationInput": usage.get("cacheCreationInput", 0), "output": usage.get("output"),
                          "reasoning": usage.get("reasoning", 0)}
        if usage_body is None or usage_body["input"] is None or usage_body["output"] is None:
            self.tokens_missing = True
        else:
            self.tokens += usage_body["input"] + usage_body["output"]
        if usage_body is None or usage_body["output"] is None:
            self.output_missing = True
        elif not self.output_missing:
            self.output += usage_body["output"]
        self.elapsed += 2.0
        raw = json.dumps({"constructed": True, "call": self.call, "blocks": blocks}).encode()
        body = {"call": self.call, "responseSha256": self.blob(raw), "status": status, "stopReason": "tool_use" if any(
                    b["type"] == "tool_call" for b in blocks) else "end_turn",
                "modelIdentity": identity, "servingFingerprint": None, "usageRaw": usage, "usage": usage_body,
                "blocks": blocks, "counters": self.counters(), "incident": incident}
        self.pending_blocks = [b for b in blocks if b["type"] == "tool_call"]
        return self.entry("model-response", body)

    def counters(self) -> dict:
        return {"tokens": None if self.tokens_missing else self.tokens, "outputTokens": None if self.output_missing else self.output,
                "toolCalls": self.tool_calls, "submissions": self.submissions, "elapsedS": self.elapsed}

    def tool_call(self, kind: str, *, executed: bool = True, reason: str | None = None) -> tuple[int, dict]:
        block = self.pending_blocks.pop(0)
        self.tool_calls += 1
        number = None
        if kind == "submission":
            self.submissions += 1
            number = self.submissions
        seq = self.entry("tool-call", {"call": self.call, "toolCallId": block["id"], "name": block["name"], "arguments": block["arguments"],
                                       "kind": kind, "toolCallNumber": self.tool_calls, "submissionNumber": number,
                                       "executed": executed, "notExecutedReason": None if executed else reason})
        self.last_tool_seq = seq
        return seq, block

    def tool_result(self, block: dict, text: str, *, is_error: bool = False, exchanges: list | None = None,
                    duration: float = 0.2, timed_out: bool = False) -> int:
        raw = text.encode("utf-8")
        shortened = len(raw) > attempt_record.MAX_RESPONSE_BYTES
        sent = text
        if shortened:
            head = raw[:attempt_record.SHORTENED_WITHIN].decode("utf-8", errors="ignore")
            sent = head + f"\n[shortened by the runner: the first {len(head.encode())} of {len(raw)} bytes are shown]"
        started = self.tick(0.01)
        self.elapsed += duration
        finished = self.tick(duration)
        return self.entry("tool-result", {"toolCallId": block["id"], "text": sent, "isError": is_error,
                                          "unshortenedSha256": self.blob(raw), "unshortenedBytes": len(raw), "shortened": shortened,
                                          "startedUtc": started, "finishedUtc": finished, "durationS": duration, "timedOut": timed_out,
                                          "routeExchanges": exchanges or []})

    def exchange(self, operation: str, request: bytes, response: bytes | None, status: str | None) -> dict:
        return {"operation": operation, "requestSha256": self.blob(request),
                "responseSha256": None if response is None else self.blob(response), "status": status}

    def candidate(self, block: dict, candidate_id: str | None, files: dict, derived: list[int], status: str, reason: str,
                  after: str, *, route_diagnostic: str | None = None, diagnostic: dict | None = None, decided_by=None,
                  parent: str | None = None) -> int:
        body = {"toolCallId": block["id"], "submissionNumber": self.submissions, "candidateId": candidate_id,
                "parentAcceptedRevision": parent or self.current, "files": self.files(files) if candidate_id else {},
                "derivedFrom": derived, "decision": {"status": status, "reason": reason, "acceptedRevisionAfter": after,
                                                     "routeDiagnostic": route_diagnostic, "diagnostic": diagnostic,
                                                     "decidedBy": decided_by if decided_by is not None else {"harness": reason}}}
        self.candidates.append(body)
        return self.entry("candidate", body)

    def accepted(self, revision: str, source_revision: str, candidate_id: str, files: dict, artifacts: dict) -> int:
        seq = self.entry("accepted", {"acceptedRevision": revision, "sourceRevision": source_revision, "parent": self.current,
                                      "candidateId": candidate_id, "files": self.files(files), "artifacts": self.files(artifacts)})
        self.current = revision
        return seq

    def refusal(self, block: dict) -> int:
        return self.entry("refusal", {"toolCallId": block["id"], "explanation": block["arguments"]["explanation"],
                                      "beforeAnySubmission": self.submissions == 0, "acceptedRevisionAtRefusal": self.current})

    def terminal(self, cause: str, *, limit: str | None = None, incident_kind: str | None = None) -> int:
        repairs, previous = 0, None
        for c in self.candidates:
            if previous is not None and previous["decision"]["status"] == "rejected":
                repairs += 1
            previous = c
        first = self.candidates[0] if self.candidates else None
        counters = self.counters()
        return self.entry("terminal", {"cause": cause, "limit": limit, "incidentKind": incident_kind,
                                       "startAcceptedRevision": self.start_revision, "finalAcceptedRevision": self.current,
                                       "counters": counters, "elapsedS": counters["elapsedS"],
                                       "firstSubmission": None if first is None else {"candidateId": first["candidateId"],
                                                                                    "status": first["decision"]["status"]},
                                       "submissions": self.submissions, "repairs": repairs})

    def final(self, step: str, **fields) -> int:
        return self.entry("finalization", {"step": step, **fields})

    def close(self) -> Path:
        self.entry("finalization", {"step": "chain-head", "headSha256": self.prev, "lines": len(self.lines)})
        return self.dir


# -- whole records ------------------------------------------------------------------------------
USAGE = {"input": 2400, "cachedInput": 1200, "cacheCreationInput": 0, "output": 180, "reasoning": 60}
EXPLANATION = ("I will not make this change: 0.75 kg is a mass, but first.fingers[\"middle\"].length is a length "
               "in metres, so the requested value has the wrong dimension.")


def tool(name: str, arguments: dict, n: int) -> dict:
    return {"type": "tool_call", "id": f"call-{n:03d}", "name": name, "arguments": arguments}


def _ontokin_start(w: Writer, d: dict) -> None:
    s = d["start"]
    w.start(s["sourceFiles"], s["programRevision"], s["programRevision"], {}, {"implementation": d["implementation"]})


def _blender_start(w: Writer, d: dict) -> None:
    a = d["authority"]
    s = a["start"]
    raw = reuse.pinned_bytes(reuse.DEPENDENCY)
    dependency = attempt_record.parse_json(raw)
    tools = {"executableSha256": dependency["executable"]["sha256"], "version": dependency["identity"]["version_string"],
             "dependencyRecordSha256": sha256(raw), "exporterSettings": a["tools"]["exporterSettings"],
             "sceneSettings": a["tools"]["sceneSettings"]}
    w.start(s["sourceFiles"], s["acceptedRevision"], s["sourceRevision"], s["artifacts"], tools)


def ontokin_edit(w: Writer, n: int, source: dict, *, accept: bool, final: dict | None = None, request_override=None) -> dict:
    """One OntoKin ``edit`` call with the service's actual request and response from a delivery ``source``."""
    request = copy.deepcopy(request_override or source["editRequest"])
    request["expected_program_revision"] = w.current
    arguments = {"expected_program_revision": request["expected_program_revision"], "patches": request["patches"]}
    if request.get("module_changes"):
        arguments["module_changes"] = request["module_changes"]
    w.model_call([tool("edit", arguments, n)], USAGE)
    seq, block = w.tool_call("submission")
    response = source["editResponse"]
    raw_response = (json.dumps(response, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    exchanges = [w.exchange("edit", json.dumps(request, sort_keys=True).encode(), raw_response, response["status"])]
    candidate_files = source["candidate"]["sourceFiles"]
    revision = response.get("program_revision")
    if accept:
        w.candidate(block, revision, candidate_files, [seq], "accepted", "route-accepted", revision)
        w.accepted(revision, revision, revision, candidate_files, {})
    else:
        translated = None
        codes = [x.get("code") for x in response.get("diagnostics") or []]
        if "OKL-E-UNIT" in codes:
            unit = next(x for x in response["diagnostics"] if x.get("code") == "OKL-E-UNIT")
            translated = {"code": "incompatible-dimension", "expectedDimension": "length", "receivedDimension": "mass",
                          "mechanism": "compiler", "message": unit["message"]}
        w.candidate(block, revision, candidate_files, [seq], "rejected", "route-refused", w.current,
                    route_diagnostic=json.dumps(response.get("diagnostics")), diagnostic=translated)
    w.tool_result(block, raw_response.decode(), exchanges=exchanges, is_error=not accept)
    return {"revision": revision, "files": candidate_files}


def blender_edit(w: Writer, n: int, old: str, new: str) -> int:
    w.model_call([tool("edit_file", {"path": "assembly.py", "old_text": old, "new_text": new}, n)], USAGE)
    seq, block = w.tool_call("editing")
    w.tool_result(block, "replaced 1 occurrence")
    w.edit_seqs.append(seq)
    return seq


def blender_submit(w: Writer, n: int, d: dict, files: dict, *, accept: bool, revision: str | None = None,
                   decision_override: dict | None = None, candidate_id: str | None = None) -> dict:
    """One Blender ``submit`` with C273's actual decision JSON from a delivery ``d``, ids rebound to this record."""
    w.model_call([tool("submit", {}, n)], USAGE)
    seq, block = w.tool_call("submission")
    decision = copy.deepcopy(decision_override or d["decision"])
    cid = candidate_id or f"{w.case}-candidate-{w.submissions:04d}"
    decision.update(candidate_id=cid, parent=w.current, previous_revision=w.current,
                    accepted_revision=revision if accept else w.current)
    raw = (json.dumps(decision, indent=1) + "\n").encode()
    request = json.dumps({"operation": "submit", "candidateId": cid, "parentAcceptedRevision": w.current,
                          "files": {p: sha256(b) for p, b in sorted(files.items())}}, sort_keys=True).encode()
    exchanges = [w.exchange("submit", request, raw, decision["status"])]
    diagnostic = None
    if decision["reason"] == "route-refused" and (decision.get("refusal") or {}).get("check") == "script-level unit check" \
            and (decision.get("refusal") or {}).get("received_dimension") == "mass":
        r = decision["refusal"]
        diagnostic = {"code": r["code"], "expectedDimension": r["expected_dimension"], "receivedDimension": r["received_dimension"],
                      "mechanism": "script_unit_validator", "message": r["message"]}
    w.candidate(block, cid, files, list(w.edit_seqs) + [seq], "accepted" if accept else "rejected", decision["reason"],
                revision if accept else w.current, route_diagnostic=decision.get("route_diagnostic"), diagnostic=diagnostic,
                decided_by=decision.get("decided_by"))
    if accept:
        a = d["authority"]
        w.accepted(revision, a["retained"]["sourceRevision"], cid, files, a["retained"]["artifacts"])
    w.tool_result(block, f"decision: {decision['status']} ({decision['reason']})", exchanges=exchanges, is_error=not accept)
    return {"candidateId": cid}


def interrupted_submission(w: Writer, n: int, name: str, arguments: dict, candidate_id: str, files: dict, revision: str,
                           source_revision: str, artifacts: dict, derived: list[int]) -> int:
    """A submission interrupted after its decision, before the thread received it (contract section 11).

    No ``tool-result`` is written: the thread is not told. The interruption and the reconciliation
    from the store follow the call; the decision found there is recorded as an unknown outcome
    reconciled as accepted.
    """
    w.model_call([tool(name, arguments, n)], USAGE)
    seq, block = w.tool_call("submission")
    w.entry("interruption", {"point": "after-decision", "detail": "constructed: interrupted after the decision"})
    concluded = "the store holds the submission as accepted; it is recorded from the store, and nothing is repeated"
    w.entry("reconciliation", {"point": "after-decision", "found": {"acceptedRevision": revision}, "concluded": concluded,
                               "acceptedRevision": revision})
    w.candidate(block, candidate_id, files, list(derived) + [seq], "accepted", "outcome-unknown", revision,
                decided_by={"reconciliation": concluded})
    w.accepted(revision, source_revision, candidate_id, files, artifacts)
    return seq


def refuse(w: Writer, n: int, explanation: str = EXPLANATION) -> None:
    w.model_call([tool("refuse", {"explanation": explanation}, n)], USAGE)
    seq, block = w.tool_call("refusal")
    w.refusal(block)
    w.tool_result(block, "Your refusal is recorded. The attempt ends.")


def end(w: Writer) -> None:
    w.model_call([{"type": "text", "text": "Done."}], USAGE)


def ontokin_finalize(w: Writer, d_start: dict, d_final: dict | None, *, rebuild: bool = True) -> None:
    """Deliveries of the start and of every accepted revision, candidate files and the rebuild of the final state."""
    s = d_start["start"]
    w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
    if w.current != w.start_revision and d_final is not None:
        r = d_final["retained"]
        w.final("delivery", acceptedRevision=w.current, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
    for c in w.candidates:
        if c["candidateId"]:
            w.final("candidate-files", candidateId=c["candidateId"], files=c["files"])
    source = d_final if w.current != w.start_revision and d_final is not None else d_start
    rb = source.get("rebuild")
    if rebuild and rb is not None:
        document = dict(rb["record"])
        for name, raw in rb["sources"].items():
            w.blob(raw)
        raw = (json.dumps(document, sort_keys=True, indent=1) + "\n").encode()
        w.final("rebuild", acceptedRevision=w.current, rule="byte identity of scene.glb and scene.semantic.json (C272 rebuild)",
                status=document["status"], artifacts=w.files(rb["artifacts"]), recordSha256=w.blob(raw))


def blender_finalize(w: Writer, d_start: dict, d_final: dict | None, *, rebuild: bool = True) -> None:
    s = d_start["authority"]["start"]
    w.final("delivery", acceptedRevision=w.start_revision, files=w.files(s["sourceFiles"]), artifacts=w.files(s["artifacts"]))
    final_source = d_final if (w.current != w.start_revision and d_final is not None) else d_start
    if w.current != w.start_revision and d_final is not None:
        r = d_final["authority"]["retained"]
        w.final("delivery", acceptedRevision=w.current, files=w.files(r["sourceFiles"]), artifacts=w.files(r["artifacts"]))
    for c in w.candidates:
        if c["candidateId"]:
            w.final("candidate-files", candidateId=c["candidateId"], files=c["files"])
    if rebuild:
        document = attempt_record.parse_json(final_source["rebuildRecordRaw"])
        closure = final_source["authority"]["retained"]["sourceFiles"]
        for raw in closure.values():
            w.blob(raw)
        w.final("rebuild", acceptedRevision=w.current, rule=document["rule"], status=document["result"],
                artifacts=w.files(final_source["rebuilt"]), recordSha256=w.blob(final_source["rebuildRecordRaw"]))
