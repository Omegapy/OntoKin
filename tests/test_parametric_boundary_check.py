"""The independent boundary check, tools/parametric_boundary_check.py (C283, TASK-012; REQ-009, DEC-007).

Synthetic deliveries of two flat parts that meet, or leave a gap, along a declared curve. The check must report the
gap's width, pass a shared edge, honour the stated range and the nodes' placements, measure an open boundary without
judging it, and never pass over a boundary whose object or curve is absent.
"""
from __future__ import annotations

import importlib.util
import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "parametric_boundary_check.py"
spec = importlib.util.spec_from_file_location("parametric_boundary_check", TOOL)
CHECK = importlib.util.module_from_spec(spec)
spec.loader.exec_module(CHECK)


def strip(x0, x1, z0=0.0, z1=0.1, n=4):
    """A flat strip in y = 0 from x0 to x1 and z0 to z1, n cells along z: positions, triangles, right-edge vertices."""
    positions, triangles = [], []
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n
        positions += [(x0, 0.0, z), (x1, 0.0, z)]
    for k in range(n):
        a, b, c, d = 2 * k, 2 * k + 1, 2 * k + 2, 2 * k + 3
        triangles += [(a, c, b), (b, c, d)]
    return positions, triangles, [2 * k + 1 for k in range(n + 1)], [2 * k for k in range(n + 1)]


def glb(parts, contract="ontokin.parametric-glb/0.1") -> bytes:
    """parts: [(path, region, positions, triangles, curves {name: vertices}, translation)]."""
    binary = bytearray()
    accessors, views, meshes, nodes, objects = [], [], [], [], []
    for index, (path, region, positions, triangles, curves, translation) in enumerate(parts):
        offset = len(binary)
        binary += b"".join(struct.pack("<3f", *p) for p in positions)
        views.append({"buffer": 0, "byteOffset": offset, "byteLength": 12 * len(positions)})
        accessors.append({"bufferView": len(views) - 1, "componentType": 5126, "count": len(positions), "type": "VEC3",
                          "min": [min(p[k] for p in positions) for k in range(3)],
                          "max": [max(p[k] for p in positions) for k in range(3)]})
        offset = len(binary)
        flat = [i for t in triangles for i in t]
        binary += struct.pack(f"<{len(flat)}I", *flat)
        views.append({"buffer": 0, "byteOffset": offset, "byteLength": 4 * len(flat)})
        accessors.append({"bufferView": len(views) - 1, "componentType": 5125, "count": len(flat), "type": "SCALAR"})
        meshes.append({"primitives": [{"attributes": {"POSITION": len(accessors) - 2}, "indices": len(accessors) - 1}]})
        nodes.append({"name": path, "mesh": index, "translation": list(translation)})
        objects.append({"path": path, "declared_kind": "open_surface", "regions": [{"name": region, "primitive": 0}],
                        "curves": [{"name": n, "kind": "boundary", "on": [{"region": region, "vertices": v}]}
                                   for n, v in curves.items()]})
    document = {"asset": {"version": "2.0"}, "buffers": [{"byteLength": len(binary)}], "bufferViews": views,
                "accessors": accessors, "meshes": meshes, "nodes": nodes,
                "extras": {"ontokin": {"contract": contract, "objects": objects}}}
    text = json.dumps(document).encode()
    text += b" " * (-len(text) % 4)
    binary += b"\0" * (-len(binary) % 4)
    total = 12 + 8 + len(text) + 8 + len(binary)
    return (struct.pack("<4sII", b"glTF", 2, total) + struct.pack("<II", len(text), 0x4E4F534A) + text
            + struct.pack("<II", len(binary), 0x004E4942) + bytes(binary))


def declaration(*boundaries, threshold=0.00001):
    return {"schema": "ontokin.boundary-declaration/1", "threshold_m": threshold, "boundaries": list(boundaries)}


def closed(obj="left", curve="right-edge", within=None, intent="closed"):
    entry = {"name": f"{obj} {curve}", "intent": intent, "object": obj, "curve": curve}
    if within:
        entry["within"] = within
    return entry


def run(data, decl):
    document, binary = CHECK.read_glb(data)
    return CHECK.check(document, binary, decl)


def pair(gap, right_z=(0.0, 0.1), translation=(0.0, 0.0, 0.0)):
    lp, lt, l_right, _ = strip(-0.05, 0.0)
    rp, rt, _, r_left = strip(gap, 0.05, *right_z)
    return glb([("left", "left", lp, lt, {"right-edge": l_right}, (0, 0, 0)),
                ("right", "right", rp, rt, {"left-edge": r_left}, translation)])


class BoundaryCheck(unittest.TestCase):
    def test_a_gap_is_measured_and_fails(self):
        result = run(pair(0.0006), declaration(closed()))
        self.assertFalse(result["passed"])
        self.assertAlmostEqual(result["boundaries"][0]["widest_opening_m"], 0.0006, places=7)

    def test_a_shared_edge_passes(self):
        result = run(pair(0.0), declaration(closed()))
        self.assertTrue(result["passed"], result)
        self.assertLessEqual(result["boundaries"][0]["widest_opening_m"], 1e-9)

    def test_the_threshold_decides(self):
        self.assertTrue(run(pair(0.000005), declaration(closed()))["passed"])
        self.assertFalse(run(pair(0.00002), declaration(closed()))["passed"])

    def test_the_stated_range_limits_the_samples(self):
        data = pair(0.0, right_z=(0.0, 0.05))              # the right part covers only the first half
        self.assertFalse(run(data, declaration(closed()))["passed"])
        within = {"axis": "z", "min": 0.0, "max": 0.05}
        self.assertTrue(run(data, declaration(closed(within=within)))["passed"])

    def test_a_range_that_keeps_no_edge_is_a_problem(self):
        result = run(pair(0.0), declaration(closed(within={"axis": "z", "min": 1.0, "max": 2.0})))
        self.assertFalse(result["passed"])
        self.assertTrue(result["problems"])

    def test_node_placement_is_applied(self):
        # the right part is written 1 mm away but placed back onto the edge by its node
        data = pair(0.001, translation=(-0.001, 0.0, 0.0))
        self.assertTrue(run(data, declaration(closed()))["passed"])

    def test_an_open_boundary_is_measured_not_judged(self):
        result = run(pair(0.0006), declaration(closed(intent="open")))
        self.assertTrue(result["passed"])
        self.assertIsNone(result["boundaries"][0]["passed"])
        self.assertAlmostEqual(result["boundaries"][0]["widest_opening_m"], 0.0006, places=7)

    def test_an_absent_object_or_curve_never_passes(self):
        for entry in (closed(obj="nowhere"), closed(curve="nothing")):
            with self.subTest(entry=entry["name"]):
                result = run(pair(0.0), declaration(entry))
                self.assertFalse(result["passed"])
                self.assertTrue(result["problems"])

    def test_a_far_opening_is_reported_beyond_the_search_radius(self):
        result = run(pair(0.02), declaration(closed()))
        self.assertFalse(result["passed"])
        self.assertGreater(result["boundaries"][0]["samples_beyond_search_radius"], 0)

    def test_a_foreign_contract_is_unreadable(self):
        with self.assertRaises(CHECK.Unreadable):
            run(glb([("left", "left", *strip(0, 1)[:2], {}, (0, 0, 0))], contract="other/1"), declaration(closed()))

    def test_command_line_exit_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            path, decl = Path(tmp) / "m.glb", Path(tmp) / "d.json"
            path.write_bytes(pair(0.0006))
            decl.write_text(json.dumps(declaration(closed())))
            run_ = subprocess.run([sys.executable, "-I", "-B", str(TOOL), str(path), "--declaration", str(decl)],
                                  capture_output=True, text=True)
            self.assertEqual(run_.returncode, 1)
            path.write_bytes(pair(0.0))
            run_ = subprocess.run([sys.executable, "-I", "-B", str(TOOL), str(path), "--declaration", str(decl)],
                                  capture_output=True, text=True)
            self.assertEqual(run_.returncode, 0, run_.stderr)

    def test_the_tool_names_no_project(self):
        text = TOOL.read_text(encoding="utf-8").lower()
        for word in ("bumper", "enclosure", "car.", "nose", "tail", "cabin"):
            self.assertNotIn(word, text, word)


if __name__ == "__main__":
    unittest.main(verbosity=2)
