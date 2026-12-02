"""C279 TASK-019: focused tests of tools/parametric_shape_check.py (REQ-010, REQ-011).

The tool evaluates the source-defined surface without the product's tessellation. These tests show
it failing on a surface with a known departure (C277's curved panel, whose surface rises about 14 mm
above its highest knot) and passing on surfaces without one, and they exercise each row it judges.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("parametric_shape_check", ROOT / "tools/parametric_shape_check.py")
shape = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shape)


def knot(name, x, y, joint="smooth"):
    return {"name": name, "position_m": [x, y], "joint": joint}


def section(name, z, knots, closure="open"):
    return {"name": name, "station_m": z, "profile": {"closure": closure, "knots": knots}}


def loft(sections, openings=(), name="body"):
    return {"kind": "parametric", "operation": "loft", "name": name, "declared_kind": "open_surface", "caps": "none",
            "quality": {"segment_divisions": 8, "section_divisions": 8}, "sections": sections,
            "openings": list(openings), "material": {"name": "clay", "base_color": [0.6, 0.6, 0.6, 1.0],
                                                     "metallic": 0.0, "roughness": 0.6}}


def mirrored(source, boundary):
    return {"kind": "parametric", "operation": "mirror", "name": source["name"] + "-whole", "plane": "yz",
            "boundary": boundary, "join": "smooth", "declared_kind": "open_surface", "source": source}


def sidecar(*objects):
    return {"contract": shape.SIDECAR_CONTRACT, "program_revision": "sha256:test", "objects": [
        {"path": path, "geometry": geometry,
         "placement": {"frame": "world", "orientation_wxyz": [1.0, 0.0, 0.0, 0.0], "position_m": list(offset)}}
        for path, geometry, offset in objects]}


def flat_half(z0=0.0, z1=1.0, width=0.9, top=1.0, bottom=0.2):
    """A half body: a flat top from the centre line, then straight down: no departure anywhere."""
    knots = [knot("top-centre", 0.0, top), knot("top-edge", width, top, "sharp"), knot("bottom", width, bottom)]
    return [section("rear", z0, knots), section("front", z1, copy.deepcopy(knots))]


def curved_panel_sidecar() -> dict:
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_sidecar
    program = load_bundle(json.loads((ROOT / "examples/authoring/curved-panel/bundle.json").read_text(encoding="utf-8")))
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    return json.loads(build_sidecar(compiler, program_revision=program.program_revision, glb_sha256="0" * 64))


class ShapeCheckTest(unittest.TestCase):
    def test_the_tool_imports_nothing_of_the_product(self):
        text = (ROOT / "tools/parametric_shape_check.py").read_text(encoding="utf-8")
        self.assertNotIn("import ontokin", text)
        self.assertNotIn("from ontokin", text)

    def test_a_known_departure_fails_on_the_curved_panel(self):
        data = curved_panel_sidecar()
        panel = next(o for o in data["objects"] if (o.get("geometry") or {}).get("kind") == "parametric")
        highest = max(k["position_m"][1] for s in panel["geometry"]["source"]["sections"] for k in s["profile"]["knots"])
        top = highest + panel["placement"]["position_m"][1]
        result = shape.check(data, {"runs": [{"name": "panel at or below its highest knot", "object": panel["path"],
                                              "kind": "at_most", "axis": "y", "value_m": top}]})
        row = result["rows"][0]
        self.assertFalse(row["passed"])
        self.assertAlmostEqual(row["departure"], 0.014, delta=0.001)   # C277 recorded about 14 mm

    def test_a_surface_without_departure_passes_its_envelope_and_runs(self):
        half = loft(flat_half())
        result = shape.check(sidecar(("body", mirrored(half, "top-centre"), (0.0, 0.0, 0.0))), {
            "envelope": {"overall_length_m": 1.0, "body_width_m": 1.8, "overall_height_m": 1.0, "ground_clearance_m": 0.2},
            "runs": [{"name": "roof level", "object": "body", "kind": "level", "axis": "y", "value_m": 1.0,
                      "knot": "top-centre"}],
            "symmetry": {"objects": ["body"], "plane": "yz"}})
        self.assertTrue(result["passed"], result["rows"])
        self.assertAlmostEqual(result["extents_m"]["width"]["max"], 0.9, places=9)

    def test_the_envelope_reports_a_wrong_extent(self):
        result = shape.check(sidecar(("body", mirrored(loft(flat_half()), "top-centre"), (0.0, 0.0, 0.0))), {
            "envelope": {"body_width_m": 1.81, "overall_height_m": 1.0}})
        width = next(r for r in result["rows"] if r["name"] == "body_width_m")
        self.assertFalse(width["passed"])
        self.assertAlmostEqual(width["departure"], -0.01, places=9)

    def test_an_overshooting_level_run_fails(self):
        # Level top knots between lower neighbours: the smooth rule's tangent overshoots the level.
        knots = [knot("a", 0.0, 0.8), knot("b", 0.3, 1.0), knot("c", 0.6, 1.0), knot("d", 0.9, 0.8)]
        body = loft([section("rear", 0.0, knots), section("front", 1.0, copy.deepcopy(knots))])
        result = shape.check(sidecar(("body", body, (0.0, 0.0, 0.0))), {
            "runs": [{"name": "the top stays at its level", "object": "body", "kind": "at_most", "axis": "y",
                      "value_m": 1.0}]})
        self.assertFalse(result["rows"][0]["passed"])
        # b -> c has inner controls 0.2 / 6 above the level; the midpoint rises 3/4 of that: 0.025 m.
        self.assertAlmostEqual(result["rows"][0]["departure"], 0.025, places=6)

    def test_a_shared_boundary_agrees_and_a_displaced_one_fails(self):
        rear, front = loft(flat_half(0.0, 1.0), name="rear"), loft(flat_half(1.0, 2.0), name="front")
        ok = shape.check(sidecar(("rear", rear, (0, 0, 0)), ("front", front, (0, 0, 0))), {
            "shared_boundaries": [{"name": "joint", "a": {"object": "rear", "section": "front"},
                                   "b": {"object": "front", "section": "rear"}}]})
        self.assertTrue(ok["rows"][0]["passed"])
        moved = shape.check(sidecar(("rear", rear, (0, 0, 0)), ("front", front, (0, 0.0001, 0))), {
            "shared_boundaries": [{"name": "joint", "a": {"object": "rear", "section": "front"},
                                   "b": {"object": "front", "section": "rear"}}]})
        self.assertFalse(moved["rows"][0]["passed"])
        self.assertAlmostEqual(moved["rows"][0]["max_distance_m"], 0.0001, places=9)

    def test_a_wheel_arch_opening_is_judged_against_its_axle(self):
        # Sections straddle an axle at z = 1.0, y = 0.3; the arch knot rises to 0.65 at the axle.
        def knots(arch_y):
            return [knot("top-centre", 0.0, 1.0), knot("top-edge", 0.9, 1.0, "sharp"), knot("arch", 0.9, arch_y),
                    knot("rocker", 0.9, 0.15, "sharp"), knot("floor-outer", 0.6, 0.15), knot("floor-centre", 0.0, 0.15)]
        stations = [("s0", 0.4, 0.3), ("a0", 0.65, 0.45), ("a1", 1.0, 0.65), ("a2", 1.35, 0.45), ("s1", 1.6, 0.3)]
        body = loft([section(n, z, knots(y)) for n, z, y in stations],
                    openings=[{"name": "arch", "first_section": "a0", "last_section": "a2", "first_knot": "arch",
                               "last_knot": "floor-outer"}])
        declared = {"name": "front arch", "object": "body", "opening": "arch", "axle_m": [1.0, 0.3],
                    "tire_radius_m": 0.3, "crown_clearance_m": 0.05, "minimum_clearance_m": 0.03}
        result = shape.check(sidecar(("body", body, (0, 0, 0))), {"arches": [declared]})
        rows = {r["name"].split(": ", 1)[1]: r for r in result["rows"]}
        self.assertTrue(rows["centre (leg midpoint) at the axle station"]["passed"])
        self.assertTrue(rows["clearance at the crown"]["passed"], rows["clearance at the crown"])
        displaced = shape.check(sidecar(("body", body, (0, 0, 0))), {"arches": [dict(declared, axle_m=[1.002, 0.3])]})
        self.assertFalse(next(r for r in displaced["rows"] if "centre" in r["name"])["passed"])


if __name__ == "__main__":
    unittest.main()
