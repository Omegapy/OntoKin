"""C279 TASK-019 and C280 TASK-012: focused tests of tools/parametric_shape_check.py.

C279 (REQ-010, REQ-011): the rows E1, E2, B1, B2 and S1. C280 (REQ-009, REQ-011): the rows O1, O2, G1 and
G2, the closing span's absence of self-intersection, and the knotwise and square section joints of the
specification's section 4.7, which the tool computes with its own code.

The tool evaluates the source-defined surface without the product's tessellation. These tests show
it failing on a surface with a known departure (C277's curved panel, whose surface rises about 14 mm
above its highest knot) and passing on surfaces without one, and they exercise each row it judges.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
import parametric_check_controls as controls  # noqa: E402  (pure data)
import parametric_section_cases as cases  # noqa: E402  (pure data)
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


def rows_of(result, row):
    return [r for r in result["rows"] if r["row"] == row]


class OutlineAndClosureTest(unittest.TestCase):
    """C280 TASK-012: the rows O1, O2, G1 and G2 on their declared controls."""

    def test_the_tool_reads_the_three_contracts_and_refuses_another(self):
        self.assertEqual(shape.SIDECAR_CONTRACTS, ("ontokin.semantic-export/0.2", "ontokin.semantic-export/0.3",
                                                   "ontokin.semantic-export/0.4"))
        data, decl = controls.straight_slope()
        data["contract"] = "ontokin.semantic-export/0.5"
        with self.assertRaises(ValueError):
            shape.check(data, decl)

    def test_every_control_passes_or_fails_as_declared(self):
        for name, (build, must_pass, must_fail) in controls.CONTROLS.items():
            with self.subTest(control=name):
                result = shape.check(*build())
                for row in must_pass:
                    judged = rows_of(result, row)
                    self.assertTrue(judged and all(r["passed"] for r in judged), (row, judged))
                for row in must_fail:
                    self.assertFalse(all(r["passed"] for r in rows_of(result, row)), row)

    def test_a_tangent_of_a_tenth_of_the_chord_fails_although_it_is_not_zero(self):
        result = shape.check(*controls.tenth_of_the_chord())
        o1 = next(r for r in rows_of(result, "O1") if r.get("region"))
        top = next(f for f in o1["failures"] if f["knot"] == "top-centre")
        self.assertAlmostEqual(top["ratio"], 0.1, places=9)
        source = (ROOT / "tools/parametric_shape_check.py").read_text(encoding="utf-8")
        self.assertNotIn("!= 0.0 for", source)   # no rule that every tangent must be nonzero

    def test_bounded_flattens_the_sloping_top_beside_a_flat_run_and_knotwise_does_not(self):
        case = next(c for c in cases.all_cases() if c["name"] == "sloping-beside-flat-run")
        regions = {"regions": [{"name": "body", "object": "body", "sections": ["s1", "s2", "s3"]}]}
        knotwise = shape.check(controls.sidecar(("body", case["loft"])), {"outline": regions})
        self.assertTrue(all(r["passed"] for r in rows_of(knotwise, "O1")))
        bounded_loft = copy.deepcopy(case["loft"])
        for s in bounded_loft["sections"][1:-1]:
            s["joint"] = "bounded"
        bounded = shape.check(controls.sidecar(("body", bounded_loft)), {"outline": regions})
        failures = [f for r in rows_of(bounded, "O1") for f in r.get("failures", [])]
        self.assertIn(("top-centre", "y", "s2"), {(f["knot"], f["axis"], f["section"]) for f in failures})

    def test_rh4_example_keeps_its_vertical_tangent_under_knotwise_only(self):
        case = next(c for c in cases.all_cases() if c["name"] == "rh4-example")
        knotwise = shape.Loft(case["loft"])
        self.assertAlmostEqual(knotwise.tangents[knotwise.knot_key("upper")][1][1], 1.0, places=12)
        bounded = copy.deepcopy(case["loft"])
        bounded["sections"][1]["joint"] = "bounded"
        loft_b = shape.Loft(bounded)
        self.assertEqual(loft_b.tangents[loft_b.knot_key("upper")][1][1], 0.0)

    def test_knotwise_keeps_the_patches_continuous_along_a_knot_and_pointwise_limits_would_not(self):
        case = next(c for c in cases.all_cases() if c["name"] == "adjoining-patches")
        loft_ = shape.Loft(case["loft"])
        k = loft_.knot_names.index("mid")
        for span in range(len(loft_.sections) - 1):
            for step in range(9):
                v = step / 8
                left = shape.patch_derivatives(loft_.patches[(span, k - 1)], 1.0, v)
                right = shape.patch_derivatives(loft_.patches[(span, k)], 0.0, v)
                n_left, n_right = shape.cross(*left), shape.cross(*right)
                self.assertLess(shape.angle_deg(n_left, n_right), 0.01)

    def test_a_square_end_excludes_its_end_parameter_from_o2_and_lists_it(self):
        result = shape.check(*controls.closure("square"))
        self.assertTrue(result["exclusions"])
        self.assertTrue(all(e["row"] == "O2" and "square end" in e["reason"] for e in result["exclusions"]))
        g2 = rows_of(result, "G2")[0]
        self.assertEqual(g2["undefined_normals"], [])
        self.assertLessEqual(g2["largest_angle_deg"], 0.01)

    def test_the_one_sided_end_shows_its_ridge_along_the_whole_end(self):
        g2 = rows_of(shape.check(*controls.closure("one-sided")), "G2")[0]
        self.assertFalse(g2["passed"])
        self.assertAlmostEqual(g2["largest_angle_deg"], 27.0, delta=0.1)
        self.assertEqual(len(g2["by_segment"]), 3)

    def test_g1_fails_for_a_knot_off_the_half_gap_and_without_a_declared_gap(self):
        data, decl = controls.closure("square")
        end = data["objects"][0]["geometry"]["source"]["sections"][0]["profile"]["knots"]
        next(k for k in end if k["name"] == "floor")["position_m"][0] += 0.00002
        self.assertFalse(rows_of(shape.check(data, decl), "G1")[0]["passed"])
        data, decl = controls.closure("square")
        decl["closures"][0]["half_gap_m"] = None
        g1 = rows_of(shape.check(data, decl), "G1")[0]
        self.assertFalse(g1["passed"])
        self.assertEqual(g1["reason"], "the source declares no gap")

    def test_every_interior_section_must_belong_to_one_region(self):
        data, decl = controls.straight_slope()
        decl["outline"]["regions"][0]["sections"].remove("s2")
        coverage = rows_of(shape.check(data, decl), "O1")[0]
        self.assertFalse(coverage["passed"])
        self.assertEqual(coverage["sections_not_covered_once"], ["s2"])


if __name__ == "__main__":
    unittest.main()
