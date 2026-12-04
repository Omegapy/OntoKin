"""C282 TASK-009, TASK-010, TASK-012: executed protocol cases of the comparable pair and the focused
inspection through the production adapter.

Each case starts ``python -m ontokin.authoring serve`` as a child process on a store of the instrument
housing with a second placeable component (a small fixture, not the car exterior) and drives it with a
scripted client over standard input and output. The pair's cases need the pinned Blender 5.2.5 and are
skipped, with that reason, where it is absent; tools/check_authoring.py runs them with the renderer. When
``C282_CASES_OUT`` names a directory, each case appends its observed record to ``exterior-cases.jsonl``
there and keeps the pair's compact sheets.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

from authoring_support import ROOT, variant_housing_bundle
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient
from ontokin.authoring.preview_settings import RENDERER, settings_sha256


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local" / "tools" / "blender-5.2.5-macos-arm64" / "Blender.app" / "Contents" / "MacOS" / "Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
AVAILABLE = BLENDER.is_file() and hashlib.sha256(BLENDER.read_bytes()).hexdigest() == RENDERER["executable_sha256"]
OUT = os.environ.get("C282_CASES_OUT")
MISSING = "sha256:" + "0" * 64


def record(case: str, keep: dict | None = None, **observed) -> None:
    if OUT:
        with (Path(OUT) / "exterior-cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")
        for name, raw in (keep or {}).items():
            (Path(OUT) / name).write_bytes(raw)


class Adapter:
    def __init__(self, *, blender: bool):
        self._dir = tempfile.TemporaryDirectory(prefix="c282-mcp-exterior-")
        self.base = Path(self._dir.name)
        AuthoringInterface.create_project(self.base / "store", "housing", variant_housing_bundle(),
                                          outputs=self.base / "out").close()
        extra = ["--blender", str(BLENDER)] if blender else []
        self.client = StdioClient.start(store=self.base / "store", project="housing", outputs=self.base / "out",
                                        extra=extra, env={"PATH": "/usr/bin:/bin"}, cwd=ROOT)
        self.client.initialize()

    def close(self):
        self.client.close()
        self._dir.cleanup()

    def call(self, name, arguments=None) -> dict:
        return self.client.tool(name, arguments or {})

    def tool(self, name, arguments=None) -> dict:
        return self.call(name, arguments)["structured"]

    def accepted(self) -> str:
        return self.tool("state")["accepted_revision"]

    def previews(self) -> dict:
        root = self.base / "out" / "previews"
        index = (root / "index.jsonl").read_text(encoding="utf-8") if (root / "index.jsonl").is_file() else ""
        images = sorted(p.name for p in (self.base / "out" / "artifacts").glob("*.png"))
        framing = (root / "framing.json").read_bytes() if (root / "framing.json").is_file() else None
        return {"index": index, "images": images, "framing": framing}

    def binding(self, handle: dict) -> dict:
        digest = handle["sha256"].split(":", 1)[1]
        return json.loads((self.base / "out" / "previews" / f"{digest}.binding.json").read_text(encoding="utf-8"))

    def deeper(self) -> tuple[str, str]:
        start = self.accepted()
        edited = self.tool("edit", {"request_id": "deeper", "expected_revision": start,
                                    "set": [{"path": "housing.depth", "value": "220[mm]"}]})
        assert edited["outcome"] == "accepted", edited
        return start, edited["edit_revision"]


class Protocol(unittest.TestCase):
    """The cases that need no renderer."""

    def setUp(self):
        self.adapter = Adapter(blender=False)
        self.addCleanup(self.adapter.close)

    def test_the_tool_list_names_replace_compare_with_and_parameters(self):
        reply, _ = self.adapter.client.request("tools/list")
        tools = {tool["name"]: tool for tool in reply["result"]["tools"]}
        self.assertEqual(sorted(tools["replace"]["inputSchema"]["required"]),
                         ["assembly", "component", "expected_revision", "name", "part", "request_id"])
        self.assertIn("compare_with", tools["preview"]["inputSchema"]["properties"])
        card = self.adapter.tool("card")["card"]
        for word in ("| replace |", "compare_with", "\"parameters\""):
            self.assertIn(word, card)
        self.assertIn("replace", self.adapter.tool("help", {"topic": "replace"})["text"])
        record("tool-list", tools=sorted(tools), replace_schema=tools["replace"]["inputSchema"]["required"])

    def test_focused_inspection_through_the_adapter(self):
        reply = self.adapter.call("inspect", {"selector": {"path": "housing.bezel"}, "fields": ["parameters"]})
        self.assertFalse(reply["is_error"], reply["structured"])
        parameters = reply["structured"]["items"][0]["parameters"]
        self.assertEqual([p["name"] for p in parameters][:3], ["parent_frame", "offset", "inner_radius"])
        self.assertNotIn("knots", reply["content"][0]["text"])
        refused = self.adapter.call("inspect", {"selector": {"path": "housing.bezel"}, "fields": ["parameters", "values"]})
        self.assertTrue(refused["is_error"])
        self.assertEqual(refused["structured"]["error"]["code"], "invalid_arguments")
        record("parameters", count=len(parameters), result_bytes=len(reply["content"][0]["text"]),
               combined_refusal=refused["structured"]["error"]["code"])

    def test_compare_with_and_fresh_framing_are_refused_together(self):
        start = self.adapter.accepted()
        reply = self.adapter.call("preview", {"compare_with": start, "fresh_framing": True})
        self.assertTrue(reply["is_error"])
        self.assertEqual((reply["structured"]["error"]["code"], reply["structured"]["error"]["argument"]),
                         ("invalid_arguments", "arguments.fresh_framing"))
        malformed = self.adapter.call("preview", {"compare_with": "sha256:abc"})
        self.assertEqual(malformed["structured"]["error"]["argument"], "arguments.compare_with")
        self.assertIn("a string matching", malformed["structured"]["error"]["expected"])
        # Without a renderer the adapter names it; the argument itself was accepted.
        unavailable = self.adapter.call("preview", {"compare_with": start})
        self.assertEqual(unavailable["structured"]["error"]["code"], "renderer_unavailable")
        record("pair-arguments", combined=reply["structured"]["error"]["argument"],
               malformed=malformed["structured"]["error"]["expected"])


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER} (or its hash differs); pair cases not run")
class PairCases(unittest.TestCase):
    def setUp(self):
        self.adapter = Adapter(blender=True)
        self.addCleanup(self.adapter.close)

    def assert_pair(self, reply, before, after):
        self.assertFalse(reply["is_error"], reply["structured"])
        result = reply["structured"]
        pair = result["pair"]
        self.assertEqual((pair["before"]["revision"], pair["after"]["revision"]), (before, after))
        images = [item for item in reply["content"] if item["type"] == "image"]
        self.assertEqual(len(images), 2)
        raws = [base64.b64decode(item["data"]) for item in images]
        for raw, role in zip(raws, ("before", "after")):  # the before image first
            self.assertEqual(hashlib.sha256(raw).hexdigest(), pair[role]["image"]["sha256"].split(":", 1)[1])
            self.assertLessEqual(len(raw), 524288)
        bindings = {role: self.adapter.binding(pair[role]["image"]) for role in ("before", "after")}
        self.assertEqual(bindings["before"]["camera"], bindings["after"]["camera"])
        self.assertEqual(bindings["before"]["camera_sha256"], bindings["after"]["camera_sha256"])
        self.assertEqual(bindings["after"]["camera_sha256"], pair["camera_sha256"])
        self.assertTrue(pair["same_camera"])
        for role, other in (("before", after), ("after", before)):
            self.assertEqual(bindings[role]["pair"]["other_revision"], other)
            self.assertEqual(bindings[role]["settings_sha256"], settings_sha256())
            self.assertTrue(bindings[role]["import_check"]["passed"])
            self.assertTrue(all(v["inside"] for v in pair["frame_report"][role]), pair["frame_report"][role])
        self.assertLess(len(reply["content"][0]["text"].encode("utf-8")), 16384)
        return result, raws, bindings

    def test_an_accepted_pair_returns_two_images_under_one_camera(self):
        start, after = self.adapter.deeper()
        stored = self.adapter.previews()
        reply = self.adapter.call("preview", {"compare_with": start})
        result, raws, bindings = self.assert_pair(reply, start, after)
        self.assertEqual(result["revision"], after)
        self.assertFalse(result["reused"])
        self.assertEqual(self.adapter.previews()["framing"], stored["framing"])  # the stored framing is unchanged
        self.assertTrue(bindings["after"]["camera"]["source"].startswith("union of the bounding boxes"))
        record("pair-accepted", before=start, after=after, camera_sha256=result["pair"]["camera_sha256"],
               frame_report=result["pair"]["frame_report"], seconds=bindings["after"]["seconds"],
               result_bytes=len(reply["content"][0]["text"]), image_bytes=[len(r) for r in raws],
               keep={"pair-before.png": raws[0], "pair-after.png": raws[1]})

    def test_a_revision_the_project_does_not_hold_is_refused_and_a_retry_succeeds(self):
        start, after = self.adapter.deeper()
        stored = self.adapter.previews()
        refused = self.adapter.call("preview", {"compare_with": MISSING})
        self.assertTrue(refused["is_error"])
        self.assertEqual(refused["structured"]["error"]["code"], "not_found", refused["structured"])
        self.assertEqual(refused["structured"]["error"]["accepted_revision"], after)
        self.assertEqual([item["type"] for item in refused["content"]], ["text"])
        self.assertEqual(self.adapter.previews(), stored)  # nothing registered
        retry = self.adapter.call("preview", {"compare_with": start})
        result, _, _ = self.assert_pair(retry, start, after)
        self.assertFalse(result["reused"])
        index = self.adapter.previews()["index"]
        again = self.adapter.call("preview", {"compare_with": start})
        self.assertTrue(again["structured"]["reused"])
        self.assertEqual(self.adapter.previews()["index"], index)  # the repeat registered nothing new
        self.assertEqual(again["structured"]["pair"]["before"]["image"], result["pair"]["before"]["image"])
        record("pair-refused-and-retry", refusal=refused["structured"]["error"]["code"], registered_on_refusal=False,
               retry_reused=result["reused"], repeat_reused=again["structured"]["reused"])


if __name__ == "__main__":
    unittest.main()
