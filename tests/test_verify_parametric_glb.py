"""Focused tests of the independent GLB checker (C277, TASK-018), one control for each property.

The GLBs come from the product (the checker under test imports nothing of it); each control
changes one property of a valid file with this test's own byte editing.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import struct
import unittest

from parametric_support import ROOT, bundle, panel_geometry, ring_geometry, source

TOOL = ROOT / "tools" / "verify_parametric_glb.py"
STDLIB = {"__future__", "argparse", "json", "math", "struct", "sys", "pathlib"}
WINDOW = 'opening("window", "mid-front", "mid-back", "inner-left", "inner-right")'


def load_tool():
    spec = importlib.util.spec_from_file_location("verify_parametric_glb", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def product_glb(text):
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb
    b = load_bundle(bundle(text))
    compiler = program_runtime.compile_program(b, profile="parametric-0.1")
    return build_glb(compiler, program_revision=b.program_revision, entry_sha256=b.entry.revision)[0]


def encode(document, binary):
    text = json.dumps(document, sort_keys=True, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 4)
    binary = bytes(binary) + b"\0" * (-len(binary) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


class Checker(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tool = load_tool()
        cls.ring = product_glb(source(ring_geometry()))
        cls.panel = product_glb(source(panel_geometry(WINDOW)))

    def result(self, data):
        document, binary = self.tool.read_glb(data)
        return self.tool.check(document, binary)

    def edit(self, data, change):
        document, binary = self.tool.read_glb(data)
        binary = bytearray(binary)
        change(document, binary)
        return encode(document, binary)

    @staticmethod
    def accessor_offset(document, index, element=0, component=0):
        acc = document["accessors"][index]
        view = document["bufferViews"][acc["bufferView"]]
        width = 3 if acc["type"] == "VEC3" else 1
        return view.get("byteOffset", 0) + acc.get("byteOffset", 0) + 4 * (width * element + component)

    def first_primitive(self, document):
        return document["meshes"][0]["primitives"][0]

    def test_checker_imports_only_the_standard_library(self):
        tree = ast.parse(TOOL.read_text(encoding="utf-8"))
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                names.add((node.module or "").split(".")[0])
        self.assertTrue(names <= STDLIB, names - STDLIB)

    def test_valid_closed_solid_and_open_surface_pass(self):
        ring, panel = self.result(self.ring), self.result(self.panel)
        self.assertTrue(ring["passed"], ring)
        self.assertTrue(panel["passed"], panel)
        self.assertEqual(ring["objects"][0]["free_edges"], 0)
        self.assertGreater(ring["objects"][0]["signed_volume_m3"], 0)
        self.assertGreater(panel["objects"][0]["free_edges"], 0)

    def test_control_non_finite_coordinate(self):
        def change(document, binary):
            offset = self.accessor_offset(document, self.first_primitive(document)["attributes"]["POSITION"], 5, 1)
            struct.pack_into("<f", binary, offset, float("nan"))
        result = self.result(self.edit(self.ring, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("not finite" in p for p in result["objects"][0]["problems"]), result)

    def test_control_zero_area_triangle(self):
        def change(document, binary):
            prim = self.first_primitive(document)
            offset = self.accessor_offset(document, prim["indices"], 1)
            first = struct.unpack_from("<I", binary, self.accessor_offset(document, prim["indices"], 0))[0]
            struct.pack_into("<I", binary, offset, first)
        result = self.result(self.edit(self.ring, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("area" in p for p in result["objects"][0]["problems"]), result)

    def test_control_inverted_winding(self):
        def change(document, binary):
            prim = self.first_primitive(document)
            a, b = (self.accessor_offset(document, prim["indices"], k) for k in (1, 2))
            ia, ib = struct.unpack_from("<I", binary, a)[0], struct.unpack_from("<I", binary, b)[0]
            struct.pack_into("<I", binary, a, ib)
            struct.pack_into("<I", binary, b, ia)
        result = self.result(self.edit(self.ring, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("winding" in p or "open" in p for p in result["objects"][0]["problems"]), result)

    def test_control_whole_mesh_inverted_faces_inward(self):
        def change(document, binary):
            prim = self.first_primitive(document)
            count = document["accessors"][prim["indices"]]["count"]
            for k in range(0, count, 3):
                a, b = (self.accessor_offset(document, prim["indices"], k + m) for m in (1, 2))
                ia, ib = struct.unpack_from("<I", binary, a)[0], struct.unpack_from("<I", binary, b)[0]
                struct.pack_into("<I", binary, a, ib)
                struct.pack_into("<I", binary, b, ia)
        result = self.result(self.edit(self.ring, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("volume" in p for p in result["objects"][0]["problems"]), result)

    def test_control_unmatched_edge_of_a_closed_solid(self):
        def change(document, binary):
            prim = self.first_primitive(document)
            acc = document["accessors"][prim["indices"]]
            acc["count"] -= 3                     # drop the last triangle
        result = self.result(self.edit(self.ring, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("open" in p for p in result["objects"][0]["problems"]), result)

    def test_control_free_edge_that_is_no_declared_boundary(self):
        def change(document, binary):
            meta = document["extras"]["ontokin"]["objects"][0]
            meta["curves"] = [c for c in meta["curves"] if not c["name"].startswith("window:")]
        result = self.result(self.edit(self.panel, change))
        self.assertFalse(result["passed"])
        self.assertTrue(any("no declared boundary" in p for p in result["objects"][0]["problems"]), result)

    def test_unreadable_input(self):
        with self.assertRaises(self.tool.Unreadable):
            self.tool.read_glb(b"not a glb at all")


if __name__ == "__main__":
    unittest.main()
