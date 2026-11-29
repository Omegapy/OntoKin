"""The Blender/Python route's tools over C273's unchanged route build and store (TASK-019).

`read_file` and `edit_file` act on the working copy in the workspace; `build` runs the route's
own build with its unit check on a copy of it; `submit` stages the working copy as a candidate
under C273's common rule, whose parent the runner names. The route build is constructed with the
admitted limit for one tool call, never its 600-s default.
"""
from __future__ import annotations

import json
from pathlib import Path

from common import C273, c273_harness, scrub, sha256
from tools_common import ToolRun


class BlenderTools:
    route = "blender_python"
    submission_tool = "submit"

    def __init__(self, attempt_dir: Path, workspace, case_id: str, blender: Path, tool_limit_s: float):
        self.dir, self.workspace, self.case = Path(attempt_dir), workspace, case_id
        self.staging = c273_harness("staging")
        from confined_blender import ConfinedBlenderRoute
        self.route_build = ConfinedBlenderRoute(blender, timeout=float(tool_limit_s))   # review 1, M1
        self.store = self.staging.AcceptedStore(self.dir / "store", case_id)
        self.log = self.staging.ExchangeLog(self.dir / "store-exchanges.jsonl", case_id)
        self.scratch = self.dir / "scratch"
        self.builds = self.submits = 0
        self.labels = {str(self.dir.resolve()): "<attempt>", str(Path(blender).resolve()): "<blender>"}

    def setup(self) -> dict:
        closure = self.workspace.files()
        revision, result = self.store.initialize(closure, self.route_build, self.log, self.scratch / "start")
        files, artifacts = self.store.retrieve(revision)
        return {"acceptedRevision": revision, "sourceRevision": self.staging.source_revision(closure),
                "files": files, "artifacts": artifacts, "exchanges": [{"operation": "build-start", "result": result.summary()}]}

    def accepted_revision(self) -> str | None:
        return self.store.current()

    def read_file(self, args: dict, timeout: float) -> ToolRun:
        raw = self.workspace.read(args["path"])
        return ToolRun(raw[args.get("offset", 0):].decode("utf-8", errors="replace"))

    def edit_file(self, args: dict, timeout: float) -> ToolRun:
        raw = self.workspace.read(args["path"])
        text = raw.decode("utf-8")
        count = text.count(args["old_text"])
        if count != 1:
            return ToolRun(f"error: old_text occurs {count} times in the file; it must occur exactly once",
                           is_error=True)
        new = text.replace(args["old_text"], args["new_text"], 1).encode("utf-8")
        self.workspace.write(args["path"], new)
        return ToolRun(f"replaced one occurrence in {args['path']}; the file now has {len(new)} bytes")

    def _neutral(self, text: str) -> str:
        """The store names revisions and candidates after the case (C273); the thread never sees the case label."""
        return (text.replace(f"{self.case}-accepted-", "accepted-")
                    .replace(f"{self.case}-candidate-", "candidate-"))

    def _describe(self, result) -> str:
        lines = [f"status: {result.status}", f"exit status: {result.exit_status}"]
        if result.route_diagnostic:
            lines.append(f"refusal: {result.route_diagnostic}")
        for name, raw in sorted(result.artifacts.items()):
            lines.append(f"wrote {name} ({len(raw)} bytes)")
        tail = [scrub(line, self.labels) for line in (result.stdout_tail or []) + (result.stderr_tail or [])]
        if tail:
            lines.append("last lines of the build's output:")
            lines.extend(tail)
        return self._neutral("\n".join(lines))

    def build(self, args: dict, timeout: float) -> ToolRun:
        self.builds += 1
        base = self.scratch / f"build-{self.builds:02d}"
        self.staging.write_tree(base / "closure", self.workspace.files())
        self.route_build.timeout = max(0.001, timeout)
        result = self.route_build.build(base / "closure", base / "output", base)
        timed_out = result.exit_status is None and "Timeout" in " ".join(result.stderr_tail or [])
        request = {"operation": "build", "closure": {p: sha256(b) for p, b in sorted(self.workspace.files().items())}}
        return ToolRun(self._describe(result), is_error=result.status == "failed", timed_out=timed_out,
                       exchanges=[{"operation": "build", "request": request, "result": result.summary(),
                                   "status": result.status}])

    def submit(self, args: dict, timeout: float) -> ToolRun:
        self.submits += 1
        closure = self.workspace.files()
        parent = self.store.current()
        candidate_id = f"{self.case}-candidate-{self.submits:02d}"
        self.route_build.timeout = max(0.001, timeout)
        decision = self.store.submit(candidate_id, parent, closure, self.route_build, self.log,
                                     self.scratch / f"submit-{self.submits:02d}")
        records = c273_harness("records")
        diagnostic = records.diagnostic(decision) if decision.reason == "route-refused" else None
        if decision.status == "accepted":
            text = f"decision: accepted; the accepted revision is now {self._neutral(decision.accepted_revision)}"
        elif decision.reason == "route-refused":
            text = f"decision: rejected; the route refused the candidate: {decision.route_diagnostic}"
        else:
            build = decision.build or {}
            tail = [scrub(line, self.labels) for line in (build.get("stdout_tail") or []) + (build.get("stderr_tail") or [])]
            text = "decision: rejected; " + scrub(decision.decided_by["route"]["detail"], self.labels)
            if tail:
                text += "\nlast lines of the build's output:\n" + "\n".join(tail)
        request = {"operation": "submit", "candidateId": candidate_id, "parentAcceptedRevision": parent,
                   "files": {p: sha256(b) for p, b in sorted(closure.items())}}
        run = ToolRun(self._neutral(text), exchanges=[{"operation": "submit", "request": request, "decision": decision.as_dict(),
                                        "status": decision.status}])
        timed_out = (decision.build or {}).get("exit_status") is None and decision.reason == "build-failed"
        run.timed_out = timed_out
        run.candidate = {"candidateId": candidate_id, "parentAcceptedRevision": parent, "files": closure,
                         "decision": {"status": decision.status, "reason": decision.reason,
                                      "acceptedRevisionAfter": decision.accepted_revision,
                                      "routeDiagnostic": decision.route_diagnostic,
                                      "diagnostic": diagnostic if diagnostic and diagnostic.get("code") == "incompatible-dimension" else None,
                                      "decidedBy": decision.decided_by}}
        if decision.status == "accepted":
            files, artifacts = self.store.retrieve(decision.accepted_revision)
            run.accepted = {"acceptedRevision": decision.accepted_revision,
                            "sourceRevision": self.staging.source_revision(files), "parent": parent,
                            "candidateId": candidate_id, "files": files, "artifacts": artifacts}
        return run

    def dispatch(self, name: str, args: dict, timeout: float) -> ToolRun:
        return {"read_file": self.read_file, "edit_file": self.edit_file, "build": self.build,
                "submit": self.submit}[name](args, timeout)
