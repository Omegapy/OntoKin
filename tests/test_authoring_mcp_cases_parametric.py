"""C277 TASK-024: executed protocol cases of ontokin.author/0.2 on the new geometry (REQ-019, REQ-022).

Each case starts ``python -m ontokin.authoring serve`` as a child process on a project of the wheel
and tire specimen (profile parametric-0.1) and talks to it with a scripted client (no model). When
the environment names ``C277_CASES_OUT``, each case appends its observed record to ``cases.jsonl``.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import tempfile
import time
import unittest

from authoring_support import ROOT, sha256
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

BUNDLE = ROOT / "examples/authoring/wheel-tire/bundle.json"
OUT = os.environ.get("C277_CASES_OUT")
ASPECT = "wheel_tire.tire_aspect_ratio"


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")


class Adapter:
    def __init__(self, *, fault_plan: dict | None = None, tool_timeout: float | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c277-mcp-")
        self.base = Path(self._dir.name)
        bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", "wheel-tire", bundle, outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        self.client = StdioClient.start(store=self.base / "store", project="wheel-tire", outputs=self.base / "out",
                                        extra=extra, env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"},
                                        cwd=ROOT)

    def __enter__(self):
        self.client.initialize()
        return self

    def __exit__(self, *_):
        self.client.close()
        self._dir.cleanup()

    def tool(self, name, arguments=None):
        return self.client.tool(name, arguments or {})["structured"]

    def accepted(self) -> str:
        return self.tool("state")["accepted_revision"]

    def edit(self, request_id, value, base=None):
        return self.tool("edit", {"request_id": request_id, "expected_revision": base or self.accepted(),
                                  "set": [{"path": ASPECT, "value": value}]})


class ParametricCases(unittest.TestCase):
    def test_card_state_and_discovery_name_the_profile(self):
        with Adapter() as adapter:
            state = adapter.tool("state")
            self.assertEqual((state["interface"], state["profile"], state["destination"]),
                             ("ontokin.author/0.3", "parametric-0.1", "ontokin.parametric-glb/0.1"))
            found = adapter.tool("discover", {"filter": "revolve", "limit": 5})
            self.assertIn("revolve", [item["name"] for item in found["items"]])
            record("state-and-discovery", profile=state["profile"], destination=state["destination"],
                   discovered=[item["name"] for item in found["items"]])

    def test_property_inspection_and_an_accepted_edit_with_its_artifacts(self):
        with Adapter() as adapter:
            item = adapter.tool("inspect", {"selector": {"path": "wheel_tire.tire.outer_radius"}, "fields": ["values"]})
            before = item["items"][0]["values"]["outer_radius"]["value"]
            result = adapter.edit("grow-ratio", "0.6")
            self.assertEqual(result["outcome"], "accepted", result)
            after = adapter.tool("inspect", {"selector": {"path": "wheel_tire.tire.outer_radius"},
                                             "fields": ["values"]})["items"][0]["values"]["outer_radius"]["value"]
            self.assertAlmostEqual(after - before, 0.205 * 0.05, delta=1e-12)
            handle = adapter.tool("artifact", {"kind": "glb"})["handle"]
            read = adapter.client.read_resource(handle["uri"])
            self.assertEqual(sha256(read["data"]), handle["sha256"].split(":")[1])
            length = int.from_bytes(read["data"][12:16], "little")
            meta = json.loads(read["data"][20:20 + length])["extras"]["ontokin"]
            self.assertEqual(meta["contract"], "ontokin.parametric-glb/0.1")
            semantic = adapter.tool("artifact", {"kind": "semantic"})["handle"]
            sidecar = json.loads(adapter.client.read_resource(semantic["uri"])["data"])
            self.assertEqual(sidecar["contract"], "ontokin.semantic-export/0.2")
            record("accepted-edit", outer_radius_before=before, outer_radius_after=after,
                   result_bytes=len(json.dumps(result)), glb_bytes=len(read["data"]), sidecar_contract=sidecar["contract"])

    def test_an_invalid_dimension_is_refused_and_changes_nothing(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            glb_before = adapter.tool("artifact", {"kind": "glb"})["handle"]["sha256"]
            result = adapter.edit("flat", "0")
            self.assertEqual((result["outcome"], result["reason"]), ("refused", "invalid_candidate"))
            self.assertEqual(result["accepted_revision"], start)
            self.assertEqual(adapter.accepted(), start)
            self.assertEqual(adapter.tool("artifact", {"kind": "glb"})["handle"]["sha256"], glb_before)
            codes = [d.get("code") for d in result["diagnostics"]["items"]]
            record("invalid-dimension", reason=result["reason"], codes=codes, accepted_unchanged=True)

    def test_a_stale_revision_is_refused_and_names_the_accepted_one(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            self.assertEqual(adapter.edit("first", "0.5")["outcome"], "accepted")
            late = adapter.edit("late", "0.6", base=start)
            self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"))
            self.assertEqual(late["accepted_revision"], adapter.accepted())
            record("stale-revision", reason=late["reason"])

    def test_a_lost_response_is_reconciled_by_identity(self):
        with Adapter(fault_plan={"lose": ["lost-1"]}) as adapter:
            start = adapter.accepted()
            first = adapter.edit("lost-1", "0.5", base=start)
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"))
            reconciled = adapter.tool("reconcile", {"request_id": "lost-1"})
            self.assertEqual(reconciled["outcome"], "accepted")
            again = adapter.edit("lost-1", "0.5", base=start)
            self.assertEqual(adapter.accepted(), reconciled["accepted_revision"])
            record("lost-response", first=first["outcome"], reconciled=reconciled["outcome"],
                   repeated_same_identity=again["outcome"])

    def test_a_call_past_its_time_limit_is_reconciled_by_identity(self):
        with Adapter(fault_plan={"delay": {"slow-1": 6}}, tool_timeout=4) as adapter:
            start = adapter.accepted()
            result = adapter.edit("slow-1", "0.5", base=start)
            self.assertEqual(result["outcome"], "unknown")
            time.sleep(8)
            reconciled = adapter.tool("reconcile", {"request_id": "slow-1"})
            self.assertEqual(reconciled["outcome"], "accepted")
            self.assertNotEqual(reconciled["accepted_revision"], start)
            record("timeout", first=result["outcome"], reconciled=reconciled["outcome"])


if __name__ == "__main__":
    unittest.main()
