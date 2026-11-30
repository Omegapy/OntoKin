"""One attempt of the trial: compose, prepare, run the thread under the limits, record (TASK-023).

The provider carries the conversation; this module owns every decision through the hooks of
trial contract version 3, section 5: the counters, the record, the execution of tools and the
limits. A submission goes into the route's qualified staging (C273's store) or the Agent/0.2
service; the candidate bytes are exactly what the thread's recorded tool calls produced. The
trial path opens no answer, endpoint, manifest patch or corpus candidate.
"""
from __future__ import annotations

import dataclasses
import json
import secrets
import traceback
from pathlib import Path

from common import CONTRACT_VERSION, PROTOCOL_VERSION, RECORD_SCHEMA, canonical, sha256
from composer import compose
from limits import Counters
from provider import Allowance, ThreadEnd, ToolCall, ToolOutcome, Verdict
from record import AttemptRecord
from usage import call_tokens
from workspace import BoundaryError, Workspace, bound, check_arguments


@dataclasses.dataclass
class AttemptSpec:
    route: str                        # "ontokin" or "blender_python"
    case: str                         # "V1", "V2" or "N1"
    repetition: int
    attempt_dir: Path
    provider: object
    plan: dict                        # limits.load_plan()
    runner_identity: dict             # {"revision", "tree", "clean"}
    tool_identity: dict
    blender: Path | None = None
    rerun_of: str | None = None
    opaque_id: str | None = None
    collector: object | None = None   # finalize.Collector, or None to record the rebuild as not run
    inputs_path: Path | None = None
    exposure_path: Path | None = None
    tools_factory: object | None = None   # tests only: a stand-in for the route's tools


class Hooks:
    def __init__(self, spec, record, counters, tools, definitions, start_revision):
        self.spec, self.record, self.counters, self.tools = spec, record, counters, tools
        self.kinds = {t["name"]: t["kind"] for t in definitions["tools"]}
        self.schemas = {t["name"]: t["input_schema"] for t in definitions["tools"]}
        self.submission_tool, self.refusal_tool = definitions["submission_tool"], definitions["refusal_tool"]
        self.terminal: dict | None = None      # {"cause", "limit", "incidentKind"}
        self.stop_after_tools = False
        self.refused_ids: set[str] = set()
        self.edit_seqs: list[int] = []
        self.first_submission = None
        self.submissions_rejected_before = 0
        self.repairs = 0
        self.last_rejected = False
        self.accepted_revision = start_revision
        self.pinned_model = spec.provider.configuration().get("model")

    # -- terminal causes ------------------------------------------------------------------------
    def _limit(self, name: str, observed) -> None:
        if self.terminal is None:
            self.record.append("limit", {"limit": name, "value": self.counters.limits[name], "observed": observed})
            self.terminal = {"cause": "limit", "limit": name, "incidentKind": None}

    def _incident(self, kind: str, detail: str, evidence=None) -> None:
        if self.terminal is None:
            self.record.append("incident", {"kind": kind, "detail": detail, "evidence": evidence})
            self.terminal = {"cause": "incident", "limit": None, "incidentKind": kind}

    # -- hooks ----------------------------------------------------------------------------------
    def remaining_wall_s(self) -> float:
        """The attempt's remaining wall time: a provider bounds its start and first call by it (review 1, M3)."""
        return max(0.0, self.counters.remaining_wall())

    def output_cap_per_call(self) -> int:
        """The most output one call may take: the attempt's remaining output allowance (review 1, M4)."""
        return max(1, self.counters.remaining_output())

    def on_request(self, call: int, request_bytes: bytes | None) -> Allowance:
        if self.terminal is not None or self.stop_after_tools:
            return Allowance(True, reason="the attempt has ended")
        if self.counters.remaining_wall() <= 0:
            self._limit("wallSecondsPerAttempt", round(self.counters.elapsed(), 3))
            return Allowance(True, reason="limit:wallSecondsPerAttempt")
        if self.counters.remaining_output() <= 0:
            self._limit("outputTokensPerAttempt", self.counters.output)
            return Allowance(True, reason="limit:outputTokensPerAttempt")
        raw = request_bytes or b""
        digest = self.record.put(raw)
        allowance = Allowance(False, self.counters.remaining_output(), max(0.0, self.counters.remaining_wall()))
        self.record.append("model-request", {"call": call, "requestSha256": digest, "requestBytes": len(raw),
                                             "messagesSha256": digest, "maxOutputTokens": allowance.max_output_tokens,
                                             "timeoutS": round(allowance.timeout_s, 3)})
        return allowance

    def on_response(self, call: int, reply) -> Verdict:
        response_digest = self.record.put(reply.response_bytes) if reply.response_bytes is not None else None
        state = self.counters.add_usage(None if reply.incident else reply.usage)
        body = {"call": call, "responseSha256": response_digest, "status": "incident" if reply.incident else "ok",
                "stopReason": reply.stop_reason, "modelIdentity": reply.model_identity,
                "servingFingerprint": reply.serving_fingerprint, "usageRaw": reply.usage_raw,
                "usage": reply.usage.as_dict() if reply.usage else None, "blocks": reply.blocks,
                "counters": self.counters.snapshot(), "incident": reply.incident}
        self.record.append("model-response", body)
        verdict = Verdict(False)
        if reply.incident and self.counters.remaining_wall() <= 0.05:
            self._limit("wallSecondsPerAttempt", round(self.counters.elapsed(), 3))
            verdict = Verdict(True, "limit:wallSecondsPerAttempt", execute_tools=False)
        elif reply.incident:
            self._incident(reply.incident.get("kind", "provider_error"), reply.incident.get("detail", ""),
                           {"providerReport": reply.incident, "call": call})
            verdict = Verdict(True, "incident", execute_tools=False)
        elif state == "missing" and not reply.incident:
            self._incident("usage_missing", "the call's usage lacks input or output tokens; the token limit cannot be shown to hold",
                           {"call": call, "usageRaw": reply.usage_raw})
            verdict = Verdict(True, "incident:usage_missing", execute_tools=False)
        elif state and state.startswith("over:"):
            name = state.split(":", 1)[1]
            self._limit(name, self.counters.tokens if name.startswith("input") else self.counters.output)
            verdict = Verdict(True, f"limit:{name}", execute_tools=False)
        elif self.counters.remaining_wall() <= 0:
            self._limit("wallSecondsPerAttempt", round(self.counters.elapsed(), 3))
            verdict = Verdict(True, "limit:wallSecondsPerAttempt", execute_tools=False)
        elif state and state.startswith("at:"):
            name = state.split(":", 1)[1]
            self.stop_after_tools = True
            self._limit(name, self.counters.tokens if name.startswith("input") else self.counters.output)
            verdict = Verdict(True, f"limit:{name}", execute_tools=True)
        if not verdict.execute_tools:
            reason = verdict.reason or "after-limit"
            if not reason.startswith("limit:"):
                # missing usage or an incident: the token limit cannot be shown to hold (contract section 6)
                reason = "limit:inputPlusOutputTokensPerAttempt"
            for tool_call in reply.tool_calls():
                self._not_executed(call, tool_call, reason)
        return verdict

    def _not_executed(self, call: int, tool_call: ToolCall, reason: str) -> None:
        if tool_call.id in self.refused_ids:
            return
        self.refused_ids.add(tool_call.id)
        self.counters.tool_calls += 1
        kind = self.kinds.get(tool_call.name, "unknown")
        submission = None
        if kind == "submission":
            self.counters.submissions += 1
            submission = self.counters.submissions
            if self.last_rejected:
                self.repairs += 1
        self.record.append("tool-call", {"call": call, "toolCallId": tool_call.id, "name": tool_call.name,
                                         "arguments": tool_call.arguments, "kind": kind,
                                         "toolCallNumber": self.counters.tool_calls, "submissionNumber": submission,
                                         "executed": False, "notExecutedReason": reason if reason.startswith("limit:") else "after-limit"})

    def on_tool_call(self, call: int, tool_call: ToolCall) -> ToolOutcome:
        if tool_call.id in self.refused_ids:
            return ToolOutcome("the attempt has ended; this call was not executed", True, stop=True)
        if self.terminal is not None and not self.stop_after_tools:
            self._not_executed(call, tool_call, "after-limit")
            return ToolOutcome("the attempt has ended; this call was not executed", True, stop=True)
        limits = self.counters.limits
        kind = self.kinds.get(tool_call.name, "unknown")
        if self.counters.tool_calls + 1 > limits["toolCallsPerAttempt"]:
            self._limit("toolCallsPerAttempt", self.counters.tool_calls + 1)
            self._not_executed(call, tool_call, "limit:toolCallsPerAttempt")
            return ToolOutcome("the limit of tool calls is reached; the attempt ends", True, stop=True)
        if kind == "submission" and self.counters.submissions + 1 > limits["candidateSubmissionsPerAttempt"]:
            self._limit("candidateSubmissionsPerAttempt", self.counters.submissions + 1)
            self._not_executed(call, tool_call, "limit:candidateSubmissionsPerAttempt")
            return ToolOutcome("the limit of submissions is reached; the attempt ends", True, stop=True)
        if self.counters.remaining_wall() <= 0:
            self._limit("wallSecondsPerAttempt", round(self.counters.elapsed(), 3))
            self._not_executed(call, tool_call, "limit:wallSecondsPerAttempt")
            return ToolOutcome("the time of the attempt is over", True, stop=True)
        self.counters.tool_calls += 1
        submission = None
        if kind == "submission":
            self.counters.submissions += 1
            submission = self.counters.submissions
        seq = self.record.append("tool-call", {"call": call, "toolCallId": tool_call.id, "name": tool_call.name,
                                               "arguments": tool_call.arguments, "kind": kind,
                                               "toolCallNumber": self.counters.tool_calls,
                                               "submissionNumber": submission, "executed": True,
                                               "notExecutedReason": None})
        return self._execute(call, tool_call, kind, seq, submission)

    def _execute(self, call, tool_call, kind, seq, submission) -> ToolOutcome:
        from common import utc_now
        import time as _time
        started_utc, started = utc_now(), _time.monotonic()
        stop, run, error = False, None, None
        args = tool_call.arguments
        if tool_call.name not in self.schemas:
            error = f"error: there is no tool named {tool_call.name}"
        else:
            problem = check_arguments(self.schemas[tool_call.name], args)
            if problem:
                error = f"error: {problem}"
        if error is None and kind == "refusal":
            accepted_before = any(e for e in [self.first_submission] if e)  # noqa: F841 (kept for clarity)
            self.record.append("refusal", {"toolCallId": tool_call.id, "explanation": args["explanation"],
                                           "beforeAnySubmission": self.counters.submissions == 0,
                                           "acceptedRevisionAtRefusal": self.accepted_revision})
            if self.terminal is None:
                self.terminal = {"cause": "refusal", "limit": None, "incidentKind": None}
            text, is_error, stop = "Your refusal is recorded. The conversation ends.", False, True
        elif error is None:
            try:
                run = self.tools.dispatch(tool_call.name, args, self.counters.tool_timeout())
                text, is_error = run.text, run.is_error
            except BoundaryError as boundary:
                text, is_error = f"error: {boundary}", True
            except Exception as failure:  # a fault of the tool is reported to the thread and kept
                text, is_error = f"error: the tool failed: {type(failure).__name__}", True
                self.record.append("incident", {"kind": "transport", "detail": f"tool {tool_call.name} raised {type(failure).__name__}: {failure}",
                                                "evidence": {"traceback": traceback.format_exc()[-2000:]}})
        else:
            text, is_error = error, True
        shown, shortened, raw = bound(text)
        digest = self.record.put(raw)
        exchanges = []
        for exchange in (run.exchanges if run else []):
            request = exchange.get("request")
            response = exchange.get("response", exchange.get("decision", exchange.get("result")))
            exchanges.append({"operation": exchange.get("operation"),
                              "requestSha256": self.record.put(canonical(request)) if request is not None else None,
                              "responseSha256": self.record.put(canonical(response)) if response is not None else None,
                              "status": exchange.get("status")})
        timed_out = bool(run and run.timed_out)
        self.record.append("tool-result", {"toolCallId": tool_call.id, "text": shown, "isError": is_error,
                                           "unshortenedSha256": digest, "unshortenedBytes": len(raw), "shortened": shortened,
                                           "startedUtc": started_utc, "finishedUtc": utc_now(),
                                           "durationS": round(_time.monotonic() - started, 6), "timedOut": timed_out,
                                           "routeExchanges": exchanges})
        if tool_call.name == "edit_file" and run and not run.is_error:
            self.edit_seqs.append(seq)
        if run and run.reconciliation:
            self.record.append("reconciliation", run.reconciliation)
        if run and run.candidate is not None:
            body = dict(run.candidate)
            body["files"] = self.record.put_files(body.get("files") or {})
            derived = (self.edit_seqs + [seq]) if self.tools.route == "blender_python" else [seq]
            self.record.append("candidate", {"toolCallId": tool_call.id, "submissionNumber": submission,
                                             "derivedFrom": derived, **body})
            status = body["decision"]["status"]
            if self.first_submission is None:
                self.first_submission = {"candidateId": body.get("candidateId"), "status": status}
            elif self.last_rejected:
                self.repairs += 1
            self.last_rejected = status != "accepted"
        if run and run.accepted is not None:
            body = dict(run.accepted)
            body["files"] = self.record.put_files(body["files"])
            body["artifacts"] = self.record.put_files(body.get("artifacts") or {})
            self.record.append("accepted", body)
            self.accepted_revision = body["acceptedRevision"]
        if timed_out:
            self._limit("toolWallSecondsPerCall", round(_time.monotonic() - started, 3))
            stop = True
        if self.counters.remaining_wall() <= 0:
            self._limit("wallSecondsPerAttempt", round(self.counters.elapsed(), 3))
            stop = True
        return ToolOutcome(shown, is_error, stop=stop or (self.terminal is not None and not self.stop_after_tools),
                           reason=None)


_IDENTITIES: dict = {}


def tool_identity(route: str, tools, blender: Path | None) -> dict:
    """The route's tool identity in appendix A's form, measured once per process."""
    if route in _IDENTITIES:
        return _IDENTITIES[route]
    if route == "ontokin":
        identity = {"implementation": tools.implementation()}
    else:
        records = __import__("common").c273_harness("records")
        dependency = __import__("common").C273 / "evidence" / "BLENDER-DEPENDENCY.json"
        recorded = records.tools_record(dependency)
        identity = {"executableSha256": sha256(Path(blender).read_bytes()), "version": recorded["blender"]["version"],
                    "dependencyRecordSha256": sha256(dependency.read_bytes()),
                    "exporterSettings": recorded["exporterSettings"], "sceneSettings": recorded["sceneSettings"]}
    _IDENTITIES[route] = identity
    return identity


def new_opaque() -> str:
    return "att-" + secrets.token_hex(8)


def run_attempt(spec: AttemptSpec) -> dict:
    from tools_blender import BlenderTools
    from tools_ontokin import OntoKinTools
    opaque = spec.opaque_id or new_opaque()
    attempt_dir = Path(spec.attempt_dir)
    attempt_dir.mkdir(parents=True, exist_ok=False)
    kwargs = {k: v for k, v in (("inputs_path", spec.inputs_path), ("exposure_path", spec.exposure_path)) if v is not None}
    comp = compose(spec.route, spec.case, **kwargs)
    workspace = Workspace(attempt_dir / "workspace", comp.workspace_files)
    if {r["path"]: r["sha256"] for r in workspace.listing()} != comp.digests["startingFiles"]:
        raise RuntimeError("the workspace differs from the composed starting design")
    record = AttemptRecord(attempt_dir)
    if spec.tools_factory is not None:
        tools = spec.tools_factory(attempt_dir, workspace)
    elif spec.route == "ontokin":
        tools = OntoKinTools(attempt_dir, workspace, project=f"c274-{opaque}")
    else:
        tools = BlenderTools(attempt_dir, workspace, spec.case, spec.blender, spec.plan["limits"]["toolWallSecondsPerCall"])
    start = tools.setup()
    configuration = spec.provider.configuration()
    record.append("attempt-start", {
        "schema": RECORD_SCHEMA, "contractVersion": CONTRACT_VERSION,
        "attemptId": {"protocolVersion": PROTOCOL_VERSION, "routeId": spec.route, "caseId": spec.case,
                      "repetition": spec.repetition},
        "opaqueId": opaque, "rerunOf": spec.rerun_of,
        "plan": {"path": spec.plan["path"], "sha256": spec.plan["sha256"], "amendment": spec.plan["amendment"]},
        "limits": dict(spec.plan["limits"]),
        "model": {"method": getattr(spec.provider, "method", "fake"), "provider": configuration.get("provider"),
                  "configuration": configuration, "configurationSha256": sha256(canonical(configuration))},
        "inputs": {k: comp.digests[k] for k in ("taskSheetSha256", "requestSection", "packSha256",
                                                 "toolDefinitionsSha256", "startingFiles")},
        "runner": dict(spec.runner_identity),
        "tools": tool_identity(spec.route, tools, spec.blender) if spec.tools_factory is None else dict(spec.tool_identity),
        "workspace": workspace.listing(),
        "start": {"acceptedRevision": start["acceptedRevision"], "sourceRevision": start["sourceRevision"],
                  "files": record.put_files(start["files"]), "artifacts": record.put_files(start["artifacts"])}})
    counters = Counters(spec.plan["limits"])
    hooks = Hooks(spec, record, counters, tools, comp.definitions, start["acceptedRevision"])
    counters.start()
    end: ThreadEnd | None = None
    try:
        end = spec.provider.run(opaque, comp.system, comp.first_message, comp.tools, hooks)
    except KeyboardInterrupt:
        raise
    except Exception as failure:
        if hooks.terminal is None:
            hooks.record.append("incident", {"kind": "transport", "detail": f"the runner failed: {type(failure).__name__}: {failure}",
                                             "evidence": {"traceback": traceback.format_exc()[-3000:]}})
            hooks.terminal = {"cause": "crash", "limit": None, "incidentKind": None}
    if hooks.terminal is None:
        if end is not None and end.cause == "incident":
            hooks._incident((end.incident or {}).get("kind", "provider_error"), (end.incident or {}).get("detail", ""))
        else:
            hooks.terminal = {"cause": "model_ended", "limit": None, "incidentKind": None}
    final = hooks.accepted_revision
    snapshot = counters.snapshot()
    terminal = {"cause": hooks.terminal["cause"], "limit": hooks.terminal["limit"],
                "incidentKind": hooks.terminal["incidentKind"], "startAcceptedRevision": start["acceptedRevision"],
                "finalAcceptedRevision": final, "counters": snapshot,
                "elapsedS": snapshot["elapsedS"], "firstSubmission": hooks.first_submission,
                "submissions": counters.submissions, "repairs": hooks.repairs}
    record.append("terminal", terminal)
    if spec.collector is not None:
        spec.collector.collect(attempt_dir, record, tools, spec.route)
    else:
        record.append("finalization", {"step": "rebuild", "acceptedRevision": final, "rule": None,
                                       "status": "not_run", "artifacts": {}, "recordSha256": None})
    from record import verify_chain
    lines = (attempt_dir / "attempt.jsonl").read_bytes().splitlines()
    record.append("finalization", {"step": "chain-head", "headSha256": sha256(lines[-1]), "lines": len(lines)})
    return {"opaqueId": opaque, "attemptDir": str(attempt_dir), "terminal": terminal,
            "chain": verify_chain(attempt_dir), "tokensByCall": None}
