"""C286 TASK-013: executed protocol cases of every operation that changes a design, in 0.3's default listing (REQ-014).

Each case starts ``python -m ontokin.authoring serve`` with its default listing (the model's nine operations) as a
child process and talks to it with a scripted client: no model. For ``edit``, ``instantiate`` with ``parts`` and
``replace`` on the workbench of C284 it shows: the refusal of a request against a stale revision, naming the
accepted revision; the whole refusal of an invalid candidate, with the accepted revision and every stored artifact
keeping their bytes and no part of the request applied; a request whose answer is lost, applied once and settled by
sending it again under the same ``request_id``; and a request whose answer arrives after the time limit, settled the
same way. A settled request sent again returns the same revision and applies nothing twice.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import time
import unittest

from authoring_support import ROOT
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

C284 = ROOT / "docs/engineering/route-comparison-c284"
STARTS = C284 / "routes/ontokin/starts"
for path in (str(C284 / "assemblies"), str(C284 / "routes/ontokin")):
    if path not in sys.path:
        sys.path.insert(0, path)
import reference  # noqa: E402  (C284's scripted reference, read only)

EMPTY = ROOT / "examples/authoring/workbench/bundle.json"
ASSEMBLED = STARTS / "workbench-assembled.json"
OPERATIONS = ("edit", "instantiate", "replace")


def leg(role: str) -> dict:
    arguments = reference.instantiate("workbench", role)["arguments"]
    return {key: arguments[key] for key in ("component", "name", "offset", "set")}


def arguments(operation: str, invalid: bool = False) -> dict:
    """The operation's request on the workbench; ``invalid`` gives a candidate that the service refuses whole."""
    if operation == "edit":
        return {"set": [{"path": "workbench.top_thickness", "value": "45[kg]" if invalid else "45[mm]"}]}
    if operation == "instantiate":
        legs = [leg("leg_front_left"), leg("leg_front_right")]
        if invalid:
            legs[1]["set"] = [{**e, "value": "40[kg]"} if e["param"] == "size" else e for e in legs[1]["set"]]
        return {"assembly": "workbench", "parts": legs}
    return {"assembly": "workbench", "part": "leg_front_left", "component": "LegTapered",
            "name": "leg_front_left_tapered", "set": [{"param": "foot", "value": "40[kg]" if invalid else "40[mm]"}]}


class Adapter:
    def __init__(self, operation: str, fault_plan: dict | None = None, tool_timeout: float | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-changes-")
        self.base = Path(self._dir.name)
        bundle = json.loads((EMPTY if operation == "instantiate" else ASSEMBLED).read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", "workbench", bundle, outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        self.client = StdioClient.start(store=self.base / "store", project="workbench", outputs=self.base / "out",
                                        extra=extra, env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"},
                                        cwd=ROOT, tools=None)

    def __enter__(self):
        self.client.initialize()
        reply, _ = self.client.request("tools/list")
        assert [t["name"] for t in reply["result"]["tools"]] == registry.operations("model")
        return self

    def __exit__(self, *_):
        self.client.close()
        self._dir.cleanup()

    def tool(self, name: str, args: dict | None = None) -> dict:
        return self.client.tool(name, args or {})["structured"]

    def design(self) -> dict:
        return self.tool("design")

    def artifacts(self) -> list:
        """Every stored artifact's id and recorded SHA-256, each checked against its bytes."""
        db = sqlite3.connect(f"file:{self.base / 'store' / 'program-agent.sqlite3'}?mode=ro", uri=True)
        try:
            rows = list(db.execute("SELECT id, data, sha256 FROM artifacts ORDER BY id"))
        finally:
            db.close()
        for _, data, digest in rows:
            assert "sha256:" + hashlib.sha256(bytes(data)).hexdigest() == digest
        return [(row[0], row[2]) for row in rows]


class ChangeCases(unittest.TestCase):
    def test_a_request_against_a_stale_revision_is_refused_and_names_the_accepted_revision(self):
        for operation in OPERATIONS:
            with self.subTest(operation=operation), Adapter(operation) as adapter:
                old = adapter.design()["accepted_revision"]
                moved = adapter.tool("edit", {"request_id": f"{operation}-move", "expected_revision": old,
                                              "set": [{"path": "workbench.length", "value": "1500[mm]"}]})
                self.assertEqual(moved["outcome"], "accepted", moved)
                current = adapter.design()["accepted_revision"]
                stale = adapter.tool(operation, {"request_id": f"{operation}-stale", "expected_revision": old,
                                                 **arguments(operation)})
                self.assertEqual((stale["outcome"], stale["reason"], stale["accepted_revision"]),
                                 ("refused", "stale_revision", current), stale)
                self.assertNotIn("reconcile", json.dumps(stale))
                self.assertEqual(adapter.design()["accepted_revision"], current)

    def test_an_invalid_candidate_is_refused_whole_and_changes_nothing(self):
        for operation in OPERATIONS:
            with self.subTest(operation=operation), Adapter(operation) as adapter:
                before = adapter.design()
                stored = adapter.artifacts()
                refused = adapter.tool(operation, {"request_id": f"{operation}-invalid",
                                                   "expected_revision": before["accepted_revision"],
                                                   **arguments(operation, invalid=True)})
                self.assertEqual((refused["outcome"], refused["reason"]), ("refused", "invalid_candidate"), refused)
                self.assertEqual(refused["accepted_revision"], before["accepted_revision"])
                self.assertTrue(refused["diagnostics"]["items"], refused)
                after = adapter.design()
                self.assertEqual((after["accepted_revision"], after["parts_total"]),
                                 (before["accepted_revision"], before["parts_total"]))
                self.assertEqual(adapter.artifacts(), stored)

    def test_a_lost_answer_is_settled_by_the_same_request_and_applied_once(self):
        for operation in OPERATIONS:
            with self.subTest(operation=operation), Adapter(operation, {"lose_once": [f"{operation}-lost"]}) as adapter:
                self._settled(adapter, operation, f"{operation}-lost", "lost")

    def test_an_answer_past_the_time_limit_is_settled_by_the_same_request_and_applied_once(self):
        for operation in OPERATIONS:
            plan = {"delay_once": {f"{operation}-late": 4}}
            with self.subTest(operation=operation), Adapter(operation, plan, tool_timeout=3) as adapter:
                self._settled(adapter, operation, f"{operation}-late", "timeout")

    def _settled(self, adapter: Adapter, operation: str, request_id: str, why: str):
        before = adapter.design()
        request = {"request_id": request_id, "expected_revision": before["accepted_revision"], **arguments(operation)}
        first = adapter.tool(operation, request)
        self.assertEqual((first["outcome"], first["reason"]), ("unknown", why), first)
        self.assertIn("same request again", first["next"])
        self.assertNotIn("reconcile", first["next"])
        settled = first
        for _ in range(20):
            settled = adapter.tool(operation, request)
            if settled["outcome"] != "unknown":
                break
            time.sleep(0.5)
        self.assertEqual(settled["outcome"], "accepted", settled)
        current = adapter.design()
        self.assertEqual(settled["edit_revision"], current["accepted_revision"])
        again = adapter.tool(operation, request)
        self.assertEqual((again["outcome"], again["edit_revision"]), ("accepted", settled["edit_revision"]))
        final = adapter.design()
        self.assertEqual(final["accepted_revision"], current["accepted_revision"])  # nothing applied twice
        added = {"edit": 0, "instantiate": 2, "replace": 0}[operation]
        self.assertEqual(final["parts_total"], before["parts_total"] + added)


if __name__ == "__main__":
    unittest.main()
