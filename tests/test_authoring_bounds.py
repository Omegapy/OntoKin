"""C286 TASK-005: each part's bounds from the delivered GLB (the specification's section D8; REQ-004, REQ-008).

The reader of ``ontokin/authoring/bounds.py`` is compared, on the GLBs that the interface exports for the
assembled workbench and lamp post of C284, with C284's scorer reader within 0.5 mm, and on a small GLB with a
rotated parent node, where it transforms every vertex. A revision whose GLB does not arrive within the wait has
no bounds, and the bounds of another revision are never given for it.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import unittest

from ontokin.authoring import bounds
from ontokin.authoring.interface import AuthoringInterface, LostResponse

ROOT = Path(__file__).resolve().parents[1]
C284 = ROOT / "docs/engineering/route-comparison-c284"
STARTS = C284 / "routes/ontokin/starts"
if str(C284 / "scorer") not in sys.path:
    sys.path.insert(0, str(C284 / "scorer"))
import glb_reader  # noqa: E402  (C284's scorer reader, read only)

TOLERANCE_MM = 0.5
PARTS = {"workbench": 10, "lamp-post": 6}


def assembled(base: Path, name: str, **options) -> AuthoringInterface:
    bundle = json.loads((STARTS / f"{name}-assembled.json").read_text(encoding="utf-8"))
    return AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out", **options)


def tiny_glb(rotated: bool) -> bytes:
    """A unit cube mesh under a parent node, rotated 30 degrees about Y when asked, as a GLB."""
    corners = [(x, y, z) for x in (-0.05, 0.05) for y in (0.0, 0.1) for z in (-0.02, 0.02)]
    binary = b"".join(struct.pack("<fff", *c) for c in corners)
    half = math.radians(30) / 2
    parent = {"name": "frame", "children": [1], "translation": [0.2, 0.0, 0.0]}
    if rotated:
        parent["rotation"] = [0.0, math.sin(half), 0.0, math.cos(half)]
    document = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}],
                "nodes": [parent, {"name": "box.part", "mesh": 0, "translation": [0.0, 0.5, 0.0],
                                   "extras": {"ontokin": {"element_id": ["m", "s", "box", "part"]}}}],
                "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
                "accessors": [{"bufferView": 0, "componentType": 5126, "count": 8, "type": "VEC3",
                               "min": [-0.05, 0.0, -0.02], "max": [0.05, 0.1, 0.02]}],
                "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(binary)}],
                "buffers": [{"byteLength": len(binary)}]}
    text = json.dumps(document).encode("utf-8")
    text += b" " * (-len(text) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body


class LossyExport:
    """A transport that loses the service's answer to every export while ``block`` is set."""

    def __init__(self, service):
        self.service, self.block = service, False

    def __call__(self, request):
        if self.block and request["operation"] == "export":
            raise LostResponse()
        return self.service.handle(request)


class BoundsReaderTests(unittest.TestCase):
    def test_reader_agrees_with_the_scorer_on_both_assembled_states(self):
        for name, count in PARTS.items():
            with self.subTest(assembly=name), tempfile.TemporaryDirectory() as temporary:
                with assembled(Path(temporary), name) as interface:
                    revision = interface.accepted()
                    state, nodes = interface._bounds_nodes(revision)
                    self.assertEqual(state, "ready")
                    raw, _ = interface.glb_bytes(revision)
                scored = glb_reader.read(raw)["parts"]
                self.assertEqual(len(scored), count)
                for part in scored:
                    ours = bounds.part_bounds(nodes, part["name"])
                    self.assertEqual(len(ours), 6, part["name"])
                    theirs = part["bounds"][0] + part["bounds"][1]
                    for a, b in zip(ours, theirs):
                        self.assertLessEqual(abs(a - b), TOLERANCE_MM, part["name"])
                    self.assertTrue(all(round(v, 1) == v for v in ours))

    def test_a_rotated_parent_is_followed_vertex_by_vertex(self):
        for rotated in (False, True):
            with self.subTest(rotated=rotated):
                raw = tiny_glb(rotated)
                nodes = bounds.read_nodes(raw)
                self.assertEqual([n["name"] for n in nodes], ["box.part"])
                self.assertEqual(nodes[0]["element_id"], ["m", "s", "box", "part"])
                scored = glb_reader.read(raw)["parts"][0]["bounds"]
                for a, b in zip(nodes[0]["bounds"], scored[0] + scored[1]):
                    self.assertAlmostEqual(a, b, places=3)
                self.assertEqual(bounds.part_bounds(nodes, "box"), bounds.part_bounds(nodes, "box.part"))
                self.assertIsNone(bounds.part_bounds(nodes, "bo"))
        unrotated = bounds.part_bounds(bounds.read_nodes(tiny_glb(False)), "box")
        self.assertEqual(unrotated, [150.0, 500.0, -20.0, 250.0, 600.0, 20.0])

    def test_no_bounds_when_the_revisions_own_glb_is_not_available(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            assembled(base, "workbench").close()
            interface = AuthoringInterface(base / "store", "workbench", base / "out")
            lossy = LossyExport(interface.service)
            interface._transport = lossy
            try:
                first = interface.accepted()
                self.assertEqual(interface._bounds_nodes(first)[0], "ready")
                lossy.block = True
                result = interface.call("edit", {"request_id": "c286-bounds-1", "expected_revision": first,
                                                 "set": [{"path": "workbench.length", "value": "1500[mm]"}]})
                self.assertEqual(result["outcome"], "accepted", result)
                second = interface.accepted()
                self.assertNotEqual(second, first)
                self.assertEqual(interface._bounds_nodes(second, wait=0.5), ("not_ready", None))
                lossy.block = False
                state, nodes = interface._bounds_nodes(second)
                self.assertEqual(state, "ready")
                top = bounds.part_bounds(nodes, "workbench.top")
                self.assertEqual(top[3] - top[0], 1500.0)
                self.assertEqual(bounds.part_bounds(interface._bounds_nodes(first)[1], "workbench.top")[3]
                                 - bounds.part_bounds(interface._bounds_nodes(first)[1], "workbench.top")[0], 1600.0)
            finally:
                interface.close()


if __name__ == "__main__":
    unittest.main()
