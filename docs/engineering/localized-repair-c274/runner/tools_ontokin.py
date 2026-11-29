"""The OntoKin route's tools over the existing Agent/0.2 service (TASK-020, contract 3.1, 3.4).

Each `inspect`, `validate` and `edit` is one Agent/0.2 request that the thread's arguments
carry unchanged, sent through `ontokin_call.py` as a child process that the runner ends at the
limit for one tool call. The store is the attempt's accepted state, outside the workspace. The
service's ceilings for one invocation stay in force. Nothing under the product is changed.
"""
from __future__ import annotations

import base64
import json
import time
from pathlib import Path
import re
import subprocess
import sys

from common import C272, RUNNER, load, sha256
from tools_common import ToolRun

PROTOCOL = "ontokin.agent/0.2"
DEFAULT_INSPECT_LIMIT = 20
HOUSEKEEPING_TIMEOUT_S = 120.0   # setup, reconciliation and the collector, outside any tool call
IMPORT = re.compile(rb'import\s+\w+\s+@\s+"[^"]*"\s+from\s+"([^"]+)"\s+version\s+"([^"]+)"')


class ServiceTimeout(RuntimeError):
    pass


class OntoKinTools:
    route = "ontokin"
    submission_tool = "edit"

    def __init__(self, attempt_dir: Path, workspace, project: str, python: str | None = None):
        self.dir, self.workspace, self.project = Path(attempt_dir), workspace, project
        self.store = self.dir / "store"
        self.requests_dir = self.dir / "scratch" / "requests"
        self.requests_dir.mkdir(parents=True, exist_ok=True)
        self.python = python or sys.executable
        self.serial = 0
        self.accepted: str | None = None
        self.c272 = load("c272_runner", C272 / "runner.py")

    # -- the child process ------------------------------------------------------------------------
    def _call(self, operation: str, timeout: float, **options) -> dict:
        argv = [self.python, "-I", "-B", str(RUNNER / "ontokin_call.py"), operation,
                "--store", str(self.store), "--project", self.project]
        for name, value in options.items():
            argv += [f"--{name}", str(value)]
        try:
            proc = subprocess.run(argv, capture_output=True, text=True, timeout=max(0.001, timeout),
                                  env={"PATH": "/usr/bin:/bin", "HOME": str(self.dir / "scratch")})
        except subprocess.TimeoutExpired as error:
            raise ServiceTimeout(f"the service request did not finish within {timeout:.1f} s") from error
        if proc.returncode != 0:
            raise RuntimeError(f"the service helper failed ({proc.returncode}): {proc.stderr[-800:]}")
        return json.loads(proc.stdout)

    def _request(self, operation: str, fields: dict, timeout: float) -> tuple[dict, dict, dict]:
        self.serial += 1
        request = {"schema_version": PROTOCOL, "project_id": self.project,
                   "request_id": f"{self.project}-{self.serial:03d}-{operation}", "operation": operation, **fields}
        path = self.requests_dir / f"{self.serial:03d}-{operation}.json"
        path.write_text(json.dumps(request, ensure_ascii=False), encoding="utf-8")
        result = self._call("request", timeout, request=path)
        return request, result["response"], result

    def program_files(self, revision: str, timeout: float = HOUSEKEEPING_TIMEOUT_S) -> dict[str, bytes]:
        files = self._call("program", timeout, revision=revision)["files"]
        return {name: base64.b64decode(data) for name, data in files.items()}

    def accepted_revision(self, timeout: float = HOUSEKEEPING_TIMEOUT_S) -> str | None:
        return self._call("accepted", timeout)["accepted"]

    def implementation(self) -> dict:
        return self._call("implementation", 60.0)["implementation"]

    # -- setup, before the attempt's clock ---------------------------------------------------------
    def setup(self) -> dict:
        files = self.workspace.files()
        match = IMPORT.search(files["main.ok"])
        if not match:
            raise RuntimeError("the entry names no imported package")
        bundle = {"schema_version": "ontokin.bundle/0.1",
                  "entry": {"filename": "main.ok", "source": files["main.ok"].decode("utf-8")},
                  "modules": [{"package_id": match.group(1).decode(), "version": match.group(2).decode(),
                               "filename": "hinges.ok", "source": files["hinges.ok"].decode("utf-8")}]}
        request, response, result = self._request("create", {"bundle": bundle, "expected_program_revision": None,
                                                              "requested_level": "evaluated"}, 120.0)
        if response.get("status") != "succeeded" or result["accepted"] != response.get("program_revision"):
            raise RuntimeError(f"the starting design was not accepted: {self.c272.summarize(response)}")
        self.accepted = result["accepted"]
        held = self.program_files(self.accepted, 60.0)
        if held != files:
            raise RuntimeError("the service holds other bytes than the starting design")
        return {"acceptedRevision": self.accepted, "sourceRevision": self.accepted, "files": files, "artifacts": {},
                "exchanges": [{"operation": "create", "request": request, "response": response}]}

    # -- the tools ------------------------------------------------------------------------------
    def read_file(self, args: dict, timeout: float) -> ToolRun:
        raw = self.workspace.read(args["path"])
        offset = args.get("offset", 0)
        return ToolRun(raw[offset:].decode("utf-8", errors="replace"))

    def _service_tool(self, operation: str, fields: dict, timeout: float) -> tuple[ToolRun, dict | None]:
        try:
            request, response, result = self._request(operation, fields, timeout)
        except ServiceTimeout as error:
            return ToolRun(f"error: {error}; the request was ended", is_error=True, timed_out=True,
                           exchanges=[{"operation": operation, "request": fields, "response": None, "status": "timed_out"}],
                           uncertain=operation == "edit"), None
        text = json.dumps(response, ensure_ascii=False, separators=(",", ":"))
        run = ToolRun(text, exchanges=[{"operation": operation, "request": request, "response": response,
                                        "status": response.get("status")}])
        return run, {"response": response, "accepted": result["accepted"]}

    def inspect(self, args: dict, timeout: float) -> ToolRun:
        fields = {"program_revision": args.get("program_revision") or self.accepted, "selector": args["selector"],
                  "fields": args["fields"], "limit": args.get("limit", DEFAULT_INSPECT_LIMIT)}
        if "cursor" in args:
            fields["cursor"] = args["cursor"]
        return self._service_tool("inspect", fields, timeout)[0]

    def validate(self, args: dict, timeout: float) -> ToolRun:
        return self._service_tool("validate", {"program_revision": args["program_revision"],
                                               "requested_level": "evaluated"}, timeout)[0]

    def edit(self, args: dict, timeout: float) -> ToolRun:
        started = time.monotonic()
        fields = {"expected_program_revision": args["expected_program_revision"],
                  "patches": args.get("patches", []), "requested_level": "evaluated"}
        if "module_changes" in args:
            fields["module_changes"] = args["module_changes"]
        before = self.accepted
        run, seen = self._service_tool("edit", fields, timeout)
        if seen is None:   # timed out: the decision is reconciled from the store (contract section 11)
            return self._outcome_unknown(run, args, before)
        try:
            response, accepted = seen["response"], seen["accepted"]
            candidate = response.get("program_revision")
            formed = candidate is not None and candidate != before
            status = "accepted" if response.get("status") == "succeeded" and accepted == candidate and formed else "rejected"
            diagnostics = response.get("diagnostics") or []
            diagnostic, translation = self.c272.translate_diagnostic(diagnostics)
            stale = args.get("expected_program_revision") != before
            reason = "route-accepted" if status == "accepted" else (
                "stale-parent" if stale else ("route-refused" if formed else "no-candidate"))
            # The candidate's files are read with what remains of the call's limit (review 1, N1).
            remaining = timeout - (time.monotonic() - started)
            if formed and remaining <= 0:
                raise TimeoutError("the call's limit was reached before the candidate's files were read")
            files = self.program_files(candidate, remaining) if formed else {}
            run.candidate = {"candidateId": candidate if formed else None,
                             "parentAcceptedRevision": args.get("expected_program_revision"), "files": files,
                             "decision": {"status": status, "reason": reason, "acceptedRevisionAfter": accepted,
                                          "routeDiagnostic": json.dumps(diagnostics, ensure_ascii=False) if diagnostics else None,
                                          "diagnostic": diagnostic if status == "rejected" and formed else None,
                                          "decidedBy": {"route": "the Agent/0.2 service's own validation and acceptance",
                                                        "translation": {k: v for k, v in translation.items() if k != "service_diagnostics"}}}}
            if status == "accepted":
                self._accept(accepted, before, candidate, run, files)
            return run
        except Exception as failure:
            # A failure after the service decided: what the service holds is reconciled, never assumed (N1).
            run.candidate, run.accepted = None, None
            return self._outcome_unknown(run, args, before, f"{type(failure).__name__}: {failure}")

    def _outcome_unknown(self, run: ToolRun, args: dict, before: str | None, failure: str | None = None) -> ToolRun:
        found = self._reconcile(timeout=HOUSEKEEPING_TIMEOUT_S)
        if failure:
            found = dict(found, failure=failure)
        run.reconciliation = found
        run.candidate = {"candidateId": None, "parentAcceptedRevision": args.get("expected_program_revision"),
                         "files": {}, "decision": {"status": "unknown" if found["acceptedRevision"] == before else "accepted",
                                                   "reason": "outcome-unknown", "acceptedRevisionAfter": found["acceptedRevision"],
                                                   "routeDiagnostic": None, "diagnostic": None,
                                                   "decidedBy": {"reconciliation": found["concluded"]}}}
        if found["acceptedRevision"] != before:
            self._accept(found["acceptedRevision"], before, None, run)
        return run

    def _accept(self, revision: str, parent: str | None, candidate: str | None, run: ToolRun, files: dict | None = None) -> None:
        files = files if files is not None else self.program_files(revision)
        for name, raw in files.items():
            if name in self.workspace.known:
                self.workspace.write(name, raw)
        self.accepted = revision
        run.accepted = {"acceptedRevision": revision, "sourceRevision": revision, "parent": parent,
                        "candidateId": candidate, "files": files, "artifacts": {}}

    def _reconcile(self, timeout: float) -> dict:
        found = self.accepted_revision(timeout)
        concluded = ("the accepted pointer is unchanged: the candidate was not accepted" if found == self.accepted
                     else "the accepted pointer moved: the candidate was accepted")
        return {"point": "during-decision", "found": {"acceptedProgramRevision": found},
                "concluded": concluded, "acceptedRevision": found}

    def dispatch(self, name: str, args: dict, timeout: float) -> ToolRun:
        return {"read_file": self.read_file, "inspect": self.inspect, "validate": self.validate,
                "edit": self.edit}[name](args, timeout)
