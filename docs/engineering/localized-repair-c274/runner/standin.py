"""A stand-in for a route's tools, for the runner's own tests (never used by the trial).

It keeps an accepted text per file in memory, accepts a submission whose working copy holds no
word 'kg', and refuses one that does with a route-style diagnostic; it can stall to exercise the
limit for one tool call.
"""
from __future__ import annotations

import time

from tools_common import ToolRun


class StandInTools:
    route = "blender_python"
    submission_tool = "submit"

    def __init__(self, attempt_dir, workspace, stall_s: float = 0.0):
        self.workspace, self.stall_s, self.n = workspace, stall_s, 0
        self.revision = "standin-0000"
        self.store = self

    def setup(self):
        return {"acceptedRevision": self.revision, "sourceRevision": "standin", "files": self.workspace.files(),
                "artifacts": {}, "exchanges": []}

    def accepted_revision(self):
        return self.revision

    def dispatch(self, name, args, timeout):
        if name == "read_file":
            return ToolRun(self.workspace.read(args["path"]).decode())
        if name == "edit_file":
            text = self.workspace.read(args["path"]).decode()
            if text.count(args["old_text"]) != 1:
                return ToolRun("error: not exactly once", True)
            self.workspace.write(args["path"], text.replace(args["old_text"], args["new_text"], 1).encode())
            return ToolRun("replaced")
        if name == "build":
            if self.stall_s:
                time.sleep(min(self.stall_s, timeout))
                if self.stall_s > timeout:
                    return ToolRun("error: ended at the limit", True, timed_out=True)
            return ToolRun("status: built")
        if name == "submit":
            self.n += 1
            files = self.workspace.files()
            refused = any(b"kg" in raw for raw in files.values())
            parent = self.revision
            run = ToolRun("decision: rejected" if refused else "decision: accepted")
            if not refused:
                self.revision = f"standin-{self.n:04d}"
                run.accepted = {"acceptedRevision": self.revision, "sourceRevision": "standin", "parent": parent,
                                "candidateId": f"c{self.n}", "files": files, "artifacts": {}}
            run.candidate = {"candidateId": f"c{self.n}", "parentAcceptedRevision": parent, "files": files,
                             "decision": {"status": "rejected" if refused else "accepted",
                                          "reason": "route-refused" if refused else "route-accepted",
                                          "acceptedRevisionAfter": self.revision, "routeDiagnostic": None,
                                          "diagnostic": None, "decidedBy": {"route": "stand-in"}}}
            return run
        raise KeyError(name)

    def retrieve(self, revision):
        return self.workspace.files(), {}
