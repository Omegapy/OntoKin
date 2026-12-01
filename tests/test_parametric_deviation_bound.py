"""Focused tests of the independent deviation-bound checker (C277, TASK-011).

The checker must share no code with the product: these tests build their inputs (sidecar
recipes and a GLB) themselves and never import ``ontokin``.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import math
import struct
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "parametric_deviation_bound.py"
STDLIB = {"__future__", "argparse", "json", "math", "struct", "sys", "pathlib"}


def load_tool():
    spec = importlib.util.spec_from_file_location("parametric_deviation_bound", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def knot(name, x, y, joint="sharp"):
    return {"name": name, "position_m": [x, y], "joint": joint}


def cylinder(radius, steps, divisions=1, half_height=0.1):
    return {"kind": "parametric", "operation": "revolve", "name": "tread", "declared_kind": "open_surface",
            "quality": {"angular_steps": steps, "segment_divisions": divisions},
            "profile": {"closure": "open", "knots": [knot("lower", radius, -half_height),
                                                      knot("upper", radius, half_height)]}}


def sidecar(*geometries):
    return {"contract": "ontokin.semantic-export/0.2",
            "objects": [{"path": f"part{i}", "geometry": g} for i, g in enumerate(geometries)]}


def cylinder_glb(radius, steps, half_height=0.1, displace=None):
    """A GLB of the cylinder's mesh at the specification's subdivision, built here."""
    positions = []
    for row, y in enumerate((-half_height, half_height)):
        for k in range(steps + 1):
            theta = 2 * math.pi * k / steps
            r = radius
            if displace is not None and (row, k) == displace:
                r += 0.002
            positions.append((r * math.cos(theta), y, -r * math.sin(theta)))
    indices = []
    width = steps + 1
    for k in range(steps):
        a, b, c, d = k, k + 1, width + k, width + k + 1
        indices += [a, b, d, a, d, c]
    pos_bytes = b"".join(struct.pack("<3f", *p) for p in positions)
    idx_bytes = b"".join(struct.pack("<I", i) for i in indices)
    binary = pos_bytes + idx_bytes
    document = {
        "asset": {"version": "2.0"},
        "buffers": [{"byteLength": len(binary)}],
        "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(pos_bytes)},
                        {"buffer": 0, "byteOffset": len(pos_bytes), "byteLength": len(idx_bytes)}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(positions), "type": "VEC3"},
                      {"bufferView": 1, "componentType": 5125, "count": len(indices), "type": "SCALAR"}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
        "nodes": [{"name": "part0", "mesh": 0}],
        "extras": {"ontokin": {"contract": "ontokin.parametric-glb/0.1",
                               "objects": [{"path": "part0", "regions": [{"name": "tread", "primitive": 0}]}]}},
    }
    text = json.dumps(document).encode()
    text += b" " * (-len(text) % 4)
    binary += b"\0" * (-len(binary) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


class Imports(unittest.TestCase):
    def test_checker_imports_only_the_standard_library(self):
        tree = ast.parse(TOOL.read_text(encoding="utf-8"))
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names |= {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom):
                names.add((node.module or "").split(".")[0])
        self.assertTrue(names <= STDLIB, names - STDLIB)
        self.assertNotIn("ontokin", names)


class KnownAnswer(unittest.TestCase):
    def setUp(self):
        self.tool = load_tool()

    def test_cylinder_bound_is_the_sagitta_rule(self):
        radius = 0.31595
        for steps in (40, 64):
            with self.subTest(steps=steps):
                bounds = self.tool.stated_bounds(sidecar(cylinder(radius, steps)))
                bound = bounds[("part0", "tread")] - self.tool.QUANTIZATION_M
                h = 2 * math.pi / steps
                self.assertAlmostEqual(bound, radius * h * h / 8, places=15)
                sagitta = radius * (1 - math.cos(h / 2))
                self.assertGreaterEqual(bound, sagitta)
                # bound / sagitta = 1 / (1 - h²/48 + h⁴/5760 - ...) = 1 + h²/48 + O(h⁴)
                self.assertLessEqual(bound / sagitta - 1, h * h / 48 + h ** 4 / 1000)

    def test_documented_values(self):
        bounds = self.tool.stated_bounds(sidecar(cylinder(0.31595, 40)))
        self.assertAlmostEqual((bounds[("part0", "tread")] - 1e-6) * 1000, 0.97447, places=5)

    def test_flat_ruled_loft_has_only_the_quantization_term(self):
        profile = {"closure": "open", "knots": [knot("left", -0.2, 0.0), knot("right", 0.2, 0.0)]}
        loft = {"kind": "parametric", "operation": "loft", "name": "plate", "declared_kind": "open_surface",
                "caps": "none", "quality": {"segment_divisions": 2, "section_divisions": 2},
                "sections": [{"name": "front", "station_m": 0.0, "profile": profile},
                             {"name": "back", "station_m": 0.5, "profile": profile}], "openings": []}
        bounds = self.tool.stated_bounds(sidecar(loft))
        self.assertAlmostEqual(bounds[("part0", "plate")], 1e-6, places=15)

    def test_an_opening_removes_its_patches_from_the_maximum(self):
        def section(name, z, bulge):
            return {"name": name, "station_m": z, "profile": {"closure": "open", "knots": [
                knot("a", -0.3, 0.0, "smooth"), knot("b", -0.1, bulge, "smooth"),
                knot("c", 0.1, bulge, "smooth"), knot("d", 0.3, 0.0, "smooth")]}}
        sections = [section("s0", 0.0, 0.02), section("s1", 0.2, 0.2), section("s2", 0.4, 0.02), section("s3", 0.6, 0.0)]
        loft = {"kind": "parametric", "operation": "loft", "name": "panel", "declared_kind": "open_surface",
                "caps": "none", "quality": {"segment_divisions": 8, "section_divisions": 8},
                "sections": sections, "openings": []}
        whole = self.tool.stated_bounds(sidecar(loft))[("part0", "panel")]
        loft["openings"] = [{"name": "window", "first_section": "s1", "last_section": "s2",
                             "first_knot": "b", "last_knot": "c"}]
        pierced = self.tool.stated_bounds(sidecar(loft))[("part0", "panel")]
        self.assertLessEqual(pierced, whole)


class Controls(unittest.TestCase):
    def setUp(self):
        self.tool = load_tool()

    def test_a_quality_too_coarse_for_one_millimetre_fails(self):
        result = self.tool.judge(sidecar(cylinder(0.31595, 16)))
        self.assertFalse(result["passed"])
        self.assertGreater(result["regions"][0]["bound_m"], 0.001)

    def test_the_delivered_mesh_is_observed_within_its_bound(self):
        result = self.tool.judge(sidecar(cylinder(0.31595, 64)), cylinder_glb(0.31595, 64))
        row = result["regions"][0]
        self.assertTrue(result["passed"], row)
        self.assertLessEqual(row["observed_max_m"], row["bound_m"])
        self.assertGreater(row["observed_max_m"], 0.0)

    def test_a_vertex_moved_by_two_millimetres_fails(self):
        result = self.tool.judge(sidecar(cylinder(0.31595, 64)), cylinder_glb(0.31595, 64, displace=(0, 5)))
        row = result["regions"][0]
        self.assertFalse(result["passed"])
        self.assertGreater(row["observed_max_m"], row["bound_m"])


if __name__ == "__main__":
    unittest.main()
