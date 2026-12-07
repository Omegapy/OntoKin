"""C286 TASK-009: executed protocol cases of the lean tool set (the specification's section D1; REQ-001).

Each case starts ``python -m ontokin.authoring serve`` with its default listing (the model's nine operations) as a
child process and talks to it with a scripted client: no model. They show that what serves each unlisted
operation's purpose works through the listed ones: a lost answer is settled by sending the same request again
under the same ``request_id`` (in place of ``reconcile``); a running change is cancelled by the client's
``notifications/cancelled`` (in place of ``cancel``); ``design`` gives the accepted revision (in place of
``state``) and, with ``detail``, the GLB handle, whose bytes are read as a resource (in place of ``artifact``);
``preview`` renders with the pinned Blender.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import unittest

from authoring_support import ROOT, TARGET, V1_VALUE, frozen_bundle
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient
from ontokin.authoring.preview_settings import RENDERER

STARTS = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local" / "tools" / "blender-5.2.5-macos-arm64" / "Blender.app" / "Contents" / "MacOS" / "Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
AVAILABLE = BLENDER.is_file() and hashlib.sha256(BLENDER.read_bytes()).hexdigest() == RENDERER["executable_sha256"]


class Adapter:
    """The adapter in its default listing, on the rack of C276 or on an assembled state of C284."""

    def __init__(self, *, project="rack", bundle=None, fault_plan=None, tool_timeout=None, blender=False):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-lean-")
        self.base = Path(self._dir.name)
        AuthoringInterface.create_project(self.base / "store", project, bundle or frozen_bundle(),
                                          outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        if blender:
            extra += ["--blender", str(BLENDER)]
        self.client = StdioClient.start(store=self.base / "store", project=project, outputs=self.base / "out",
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

    def tool(self, name, arguments=None):
        return self.client.tool(name, arguments or {})

    def accepted(self) -> str:
        return self.tool("design")["structured"]["accepted_revision"]


class LeanToolSetCases(unittest.TestCase):
    def test_a_lost_answer_is_settled_by_the_same_request_under_the_same_identity(self):
        with Adapter(fault_plan={"lose_once": ["lean-lost-1"]}) as adapter:
            accepted = adapter.accepted()
            request = {"request_id": "lean-lost-1", "expected_revision": accepted,
                       "set": [{"path": TARGET, "value": V1_VALUE}]}
            first = adapter.tool("edit", request)["structured"]
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"))
            self.assertNotIn("reconcile", first["next"])  # the model's listing has no reconcile (section D1)
            self.assertIn("same request again", first["next"])
            settled = adapter.tool("edit", request)["structured"]
            self.assertEqual(settled["outcome"], "accepted", settled)
            current = adapter.accepted()
            self.assertEqual(settled["edit_revision"], current)
            again = adapter.tool("edit", request)["structured"]
            self.assertEqual((again["outcome"], again["edit_revision"]), ("accepted", current))
            self.assertEqual(adapter.accepted(), current)  # nothing applied twice
            other = adapter.tool("edit", {**request, "set": [{"path": TARGET, "value": "0.7[m]"}]})["structured"]
            self.assertEqual((other["outcome"], other["reason"]), ("refused", "request_id_reused"))

    def test_a_bound_left_out_of_the_lean_schema_is_still_checked(self):
        with Adapter() as adapter:
            reply, _ = adapter.client.request("tools/list")
            edit = next(t for t in reply["result"]["tools"] if t["name"] == "edit")["inputSchema"]
            self.assertNotIn("pattern", edit["properties"]["request_id"])
            self.assertNotIn("maxItems", edit["properties"]["set"])
            accepted = adapter.accepted()
            refused = [adapter.tool("edit", {"request_id": "has space", "expected_revision": accepted,
                                             "set": [{"path": TARGET, "value": V1_VALUE}]}),
                       adapter.tool("edit", {"request_id": "lean-many", "expected_revision": accepted,
                                             "set": [{"path": TARGET, "value": V1_VALUE}] * 21}),
                       adapter.tool("edit", {"request_id": "lean-extra", "expected_revision": accepted,
                                             "set": [{"path": TARGET, "value": V1_VALUE}], "unknown": 1}),
                       adapter.tool("design", {"revision": "sha256:abc"})]
            for answer in refused:
                self.assertTrue(answer["is_error"], answer)
                self.assertEqual(answer["structured"]["error"]["code"], "invalid_arguments", answer)
            self.assertEqual(adapter.accepted(), accepted)

    def test_a_cancelled_change_is_settled_by_sending_it_again(self):
        with Adapter(fault_plan={"delay": {"lean-cancel-1": 3}}, tool_timeout=10) as adapter:
            accepted = adapter.accepted()
            request = {"request_id": "lean-cancel-1", "expected_revision": accepted,
                       "set": [{"path": TARGET, "value": V1_VALUE}]}
            adapter.client.send({"jsonrpc": "2.0", "id": 700, "method": "tools/call",
                                 "params": {"name": "edit", "arguments": request}})
            time.sleep(0.3)
            adapter.client.send({"jsonrpc": "2.0", "method": "notifications/cancelled",
                                 "params": {"requestId": 700, "reason": "lean case"}})
            time.sleep(4)
            ping, _ = adapter.client.request("ping")
            self.assertEqual(ping["result"], {})
            self.assertFalse(any(m.get("id") == 700 for m in adapter.client.unsolicited))
            settled = adapter.tool("edit", request)["structured"]
            self.assertIn(settled["outcome"], ("accepted", "cancelled"), settled)
            current = adapter.accepted()
            self.assertEqual(current != accepted, settled["outcome"] == "accepted")
            again = adapter.tool("edit", request)["structured"]
            self.assertEqual((again["outcome"], again.get("edit_revision")), (settled["outcome"], settled.get("edit_revision")))
            self.assertEqual(adapter.accepted(), current)

    def test_design_with_detail_gives_the_glb_handle_read_as_a_resource(self):
        bundle = json.loads((STARTS / "lamp-post-assembled.json").read_text(encoding="utf-8"))
        with Adapter(project="lamp-post", bundle=bundle) as adapter:
            plain = adapter.tool("design")["structured"]
            self.assertNotIn("handles", plain)
            detailed = adapter.tool("design", {"detail": True})["structured"]
            handle = detailed["handles"]["glb"]
            self.assertEqual((handle["state"], handle["revision"]), ("ready", plain["accepted_revision"]))
            read = adapter.client.read_resource(handle["uri"])
            self.assertEqual(read["mime_type"], "model/gltf-binary")
            self.assertEqual("sha256:" + hashlib.sha256(read["data"]).hexdigest(), handle["sha256"])
            self.assertEqual(read["data"][:4], b"glTF")

    @unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER} (or its hash differs)")
    def test_preview_renders_through_the_default_listing(self):
        bundle = json.loads((STARTS / "lamp-post-assembled.json").read_text(encoding="utf-8"))
        with Adapter(project="lamp-post", bundle=bundle, blender=True) as adapter:
            answer = adapter.tool("preview")
            self.assertFalse(answer["is_error"], answer["structured"])
            self.assertEqual(answer["structured"]["revision"], adapter.accepted())
            self.assertTrue(any(block.get("type") == "image" for block in answer["content"]))


if __name__ == "__main__":
    unittest.main()
