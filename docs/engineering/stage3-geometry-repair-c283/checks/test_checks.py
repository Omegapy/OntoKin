"""Tests of the scope's checks (C283's copy of C282's, which keeps its bytes; C283, TASK-016): pure functions on small
inputs, and one end-to-end delivery. C283 removes the tests of C282's modules that this scope does not carry
(``slot_visibility``, ``exercises``, ``noncar``), reads the configurations from CRITERIA.md section 7, and adds the
tests of ``readiness_sequence``'s pure functions (``SequenceRows``).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B -m unittest discover \
        -s docs/engineering/stage3-geometry-repair-c283/checks -p "test_checks.py" -v

No test skips: each one runs, and the verbose log shows it.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import re
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402
import configurations  # noqa: E402
import controls  # noqa: E402
import exterior_declaration  # noqa: E402
import exterior_source  # noqa: E402
import mesh_rows  # noqa: E402
import readiness_sequence  # noqa: E402

SCOPE = HERE.parent
START = {"wheelbase": 2.6, "front_overhang": 0.85, "rear_overhang": 0.85, "body_width": 1.8, "overall_height": 1.45,
         "ground_clearance": 0.14, "tire_radius": 0.31595, "arch_crown_clearance": 0.045, "arch_minimum_clearance": 0.02,
         "front_track": 1.55, "rear_track": 1.55, "hub_height": 0.31595, "front_axle_station": 3.45,
         "rear_axle_station": 0.85, "tire_section_width": 0.205, "closure_gap": 0.00025}


class ConfigurationsList(unittest.TestCase):
    def test_constant_is_the_table_of_criteria_section_7(self):
        text = (SCOPE / "CRITERIA.md").read_text(encoding="utf-8")
        text = text[text.index("## 7. The configurations"):text.index("## 8. ")]
        table = [line for line in text.splitlines() if re.match(r"^\| \d+ \|", line)]
        self.assertEqual(len(table), len(configurations.CONFIGURATIONS))
        for line, config in zip(table, configurations.CONFIGURATIONS):
            cells = [c.strip() for c in line.strip("|").split("|")]
            number = lambda s: int(s.replace(",", "").split()[0])  # noqa: E731
            self.assertEqual(cells[1], f"`{config['name']}`")
            self.assertEqual([number(c) for c in cells[2:6]], [config["wheelbase"], config["overall_height"],
                                                             config["ground_clearance"], config["arch_crown_clearance"]])
            self.assertEqual(cells[6], f"`{config['wheels']}`")
            self.assertEqual(cells[7].replace("’", "'"), {"starting": "starting", "exercise 3": "exercise 3's"}[config["paint"]])

    def test_edits_from_start(self):
        self.assertEqual(configurations.set_values(configurations.by_name("ex1")),
                         [{"path": "car.wheelbase", "value": "2700[mm]"}])
        self.assertEqual([e["path"] for e in configurations.set_values(configurations.by_name("low"))],
                         ["car.wheelbase", "car.overall_height", "car.ground_clearance"])
        self.assertEqual(configurations.set_values(configurations.by_name("ex3"), configurations.by_name("ex2")),
                         [{"path": "car.paint", "value": "rgba(0.55, 0.08, 0.06, 1)"}])
        self.assertEqual(configurations.set_values(configurations.by_name("start")), [])

    def test_line_and_branches(self):
        self.assertIn("crown60", configurations.BRANCHES)
        self.assertEqual(set(configurations.LINE) | set(configurations.BRANCHES) | {"start"},
                         {c["name"] for c in configurations.CONFIGURATIONS})


def fake_sidecar():
    """A sidecar with one parametric object of each panel class and the two strips, as the declaration finds them."""
    objects = [{"path": f"car.{k.replace('-', '_')}", "class": f"entry/x/definitions/{k}", "geometry": {"kind": "parametric"}}
               for k in exterior_declaration.PANELS.values()]
    objects += [{"path": f"car.{b}.closure_strip", "class": "entry/x/definitions/closure-strip",
                 "geometry": {"kind": "parametric"}} for b in ("front_bumper", "rear_bumper")]
    return {"objects": objects}


class Declaration(unittest.TestCase):
    def test_values_follow_the_dimensions(self):
        dims = dict(START, wheelbase=2.75, overall_height=1.52, ground_clearance=0.16)
        decl = exterior_declaration.declaration(fake_sidecar(), dims)
        self.assertAlmostEqual(decl["envelope"]["overall_length_m"], 2.75 + 0.85 + 0.85)
        self.assertEqual(decl["envelope"]["overall_height_m"], 1.52)
        self.assertEqual(len(decl["envelope"]["objects"]), 5)
        front, rear = decl["arches"]
        self.assertAlmostEqual(front["axle_m"][0], 0.85 + 2.75)
        self.assertEqual(rear["axle_m"], [0.85, START["tire_radius"]])
        self.assertEqual([c["half_gap_m"] for c in decl["closures"]], [0.000125, 0.000125])
        self.assertEqual(len(decl["symmetry"]["objects"]), 7)
        roof = [r for r in decl["runs"] if r["name"].startswith("the roof's centre line")]
        self.assertTrue(all(r["value_m"] == 1.52 for r in roof))

    def test_regions_cover_every_interior_section_once(self):
        by_class = {}
        for name, role, sections in exterior_declaration.REGIONS:
            by_class.setdefault(exterior_declaration.PANELS[role], []).extend(sections)
        for key, (names, _, _) in exterior_source.PANELS.items():
            self.assertEqual(sorted(by_class.get(key, [])), sorted(names[1:-1]), key)

    def test_paired_boundaries_have_equal_knots(self):
        for _, (a, section_a), (b, section_b) in exterior_declaration.PAIRED:
            ka = exterior_source.PANELS[exterior_declaration.PANELS[a]][1]
            kb = exterior_source.PANELS[exterior_declaration.PANELS[b]][1]
            self.assertEqual(ka, kb)
            self.assertEqual(section_a, section_b)

    def test_missing_panel_is_refused(self):
        sidecar = fake_sidecar()
        sidecar["objects"] = sidecar["objects"][1:]
        with self.assertRaises(ValueError):
            exterior_declaration.declaration(sidecar, START)


def triangle_mesh(points, triangles, normals=None):
    mesh = mesh_rows.Mesh([])
    mesh.points = list(points)
    mesh.normals = normals or [None] * len(points)
    mesh.triangles = list(triangles)
    for t, tri in enumerate(mesh.triangles):
        ps = [mesh.points[i] for i in tri]
        lo = [math.floor(min(p[k] for p in ps) / mesh.cell) for k in range(3)]
        hi = [math.floor(max(p[k] for p in ps) / mesh.cell) for k in range(3)]
        for i in range(lo[0], hi[0] + 1):
            for j in range(lo[1], hi[1] + 1):
                for k in range(lo[2], hi[2] + 1):
                    mesh.grid.setdefault((i, j, k), []).append(t)
    return mesh


class MeshRows(unittest.TestCase):
    def test_line_meets_triangle(self):
        mesh = triangle_mesh([(0, 0, 0), (0.01, 0, 0), (0, 0, 0.01)], [(0, 1, 2)])
        hits = mesh.line_hits((0.002, 0.003, 0.002), (0.0, 1.0, 0.0))
        self.assertEqual(len(hits), 1)
        self.assertAlmostEqual(hits[0][0], -0.003)
        self.assertEqual(mesh.line_hits((0.02, 0.003, 0.02), (0.0, 1.0, 0.0)), [])
        self.assertEqual(mesh.line_hits((0.002, 0.03, 0.002), (0.0, 1.0, 0.0)), [])   # beyond the reach

    def test_free_edges_and_end_boundary(self):
        mesh = triangle_mesh([(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1)],
                             [(0, 1, 2), (1, 3, 2), (0, 1, 4), (1, 5, 4)])
        self.assertEqual(len(mesh.free_edges()), 6)
        z, on, edges = mesh_rows._end_boundary(mesh, "last")
        self.assertEqual((z, on, edges), (1, [4, 5], [(4, 5)]))
        z, on, _ = mesh_rows._end_boundary(mesh, "first")
        self.assertEqual(on, [0, 1, 2, 3])

    def test_point_to_polyline(self):
        line = [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 1.0, 0.0)]
        self.assertAlmostEqual(mesh_rows.polyline_distance([(0.5, 0.002, 0.0), (1.003, 0.5, 0.0)], line), 0.003)
        self.assertEqual(mesh_rows.polyline_distance([(0.25, 0.0, 0.0)], line), 0.0)
        self.assertAlmostEqual(mesh_rows.point_segment((2.0, 0.0, 0.0), (0, 0, 0), (1, 0, 0)), 1.0)

    def test_expressions_and_lamp_places(self):
        self.assertAlmostEqual(mesh_rows.evaluate("self.half_width - 350[mm]", {"half_width": 0.9}), 0.55)
        self.assertEqual(mesh_rows.lamp_place("head", 1, START), (0.55, 0.62, 4.27))   # 30 mm inside the 4.30 m front
        x, y, z = mesh_rows.lamp_place("tail", -1, dict(START, body_width=1.9))
        self.assertAlmostEqual(x, -(0.95 - 0.33))
        self.assertEqual((y, z), (0.7, 0.03))
        with self.assertRaises(ValueError):
            mesh_rows.evaluate("__import__('os')", {})

    def test_rotation(self):
        q = (0.0, 0.0, math.sin(math.pi / 4), math.cos(math.pi / 4))   # 90 degrees about z
        p = mesh_rows.rotate_xyzw(q, (1.0, 0.0, 0.0))
        self.assertAlmostEqual(p[0], 0.0)
        self.assertAlmostEqual(p[1], 1.0)

    def test_outward(self):
        self.assertEqual(mesh_rows.outward((0.0, 1.4, 2.0), (0.0, -1.0, 0.0)), (-0.0, 1.0, -0.0))
        self.assertEqual(mesh_rows.outward((0.8, 1.0, 2.0), (1.0, 0.0, 0.0)), (1.0, 0.0, 0.0))


def snap(values, objects, mesh):
    return {"store": {"revision": "r", "objects": objects, "values": values}, "mesh": mesh}


class ComparePR(unittest.TestCase):
    def setUp(self):
        self.objects = {"car": {"element_id": ["car"], "class": "x/car-exterior"},
                        "car.hood": {"element_id": ["car", "hood"], "class": "x/hood"},
                        "car.rear_bumper": {"element_id": ["car", "rear-bumper"], "class": "x/rear-bumper"}}
        self.values = {"car": {"wheelbase": 2.6}, "car.hood": {"front_axle_station": 3.45},
                       "car.rear_bumper": {"half_width": 0.9}}
        material = [{"base_color": [0.1, 0.22, 0.42, 1.0], "metallic": 0.0, "roughness": 0.35}]
        self.mesh = {"car.hood": {"positions": [(0.0, 0.0, 3.0)], "materials": material},
                     "car.rear_bumper": {"positions": [(0.0, 0.0, 0.1)], "materials": material}}
        self.declaration = {"exercise": 1, "car_changed": {"wheelbase": [2600.0, 2700.0]},
                            "expected_to_change": {"hood": {"front_axle_station": [3450.0, 3550.0]}},
                            "must_stay": ["rear_bumper"]}

    def after(self, rear_move=0.0):
        values = json.loads(json.dumps(self.values))
        values["car"]["wheelbase"] = 2.7
        values["car.hood"]["front_axle_station"] = 3.55
        mesh = json.loads(json.dumps(self.mesh))
        mesh["car.hood"]["positions"] = [(0.0, 0.0, 3.1)]
        mesh["car.rear_bumper"]["positions"] = [(0.0, 0.0, 0.1 + rear_move)]
        return snap(values, self.objects, mesh)

    def test_declared_change_passes(self):
        result = compare_revisions.judge(snap(self.values, self.objects, self.mesh), self.after(), self.declaration)
        self.assertTrue(result["passed"], result)
        self.assertEqual(result["summary"]["rear_bumper"], "unchanged (as declared)")

    def test_must_stay_change_fails(self):
        result = compare_revisions.judge(snap(self.values, self.objects, self.mesh), self.after(0.001), self.declaration)
        self.assertFalse(result["passed"])
        self.assertEqual(result["summary"]["rear_bumper"], "changed (NOT as declared)")
        within = compare_revisions.judge(snap(self.values, self.objects, self.mesh), self.after(0.000005), self.declaration)
        self.assertTrue(within["passed"])        # within T6

    def test_missing_expected_change_fails(self):
        after = self.after()
        after["store"]["values"]["car.hood"]["front_axle_station"] = 3.45
        self.assertFalse(compare_revisions.judge(snap(self.values, self.objects, self.mesh), after, self.declaration)["passed"])

    def test_parse_value(self):
        self.assertEqual(compare_revisions.parse_value(3450.0), 3.45)
        self.assertEqual(compare_revisions.parse_value("rgba(0.55, 0.08, 0.06, 1)"), [0.55, 0.08, 0.06, 1.0])


class Controls(unittest.TestCase):
    def test_each_violation_changes_its_class_only(self):
        text = exterior_source.engineering()
        for row, (cls, pattern, replacement, count) in controls.VIOLATIONS.items():
            violated = controls.violate(text, cls, pattern, replacement, count)
            self.assertNotEqual(violated, text, row)
            self.assertEqual(len(violated.splitlines()), len(text.splitlines()), row)
        with self.assertRaises(ValueError):
            controls.violate(text, "Hood", "no such text", "x", 1)


class SequenceRows(unittest.TestCase):
    """``readiness_sequence``'s pure functions."""

    def test_res(self):
        self.assertEqual(readiness_sequence.res(True)["result"], "passed")
        self.assertEqual(readiness_sequence.res(False)["result"], "failed")
        self.assertEqual(readiness_sequence.res(None)["result"], "inconclusive")

    def test_t1_reads_authored_and_derived_values(self):
        dims = {"wheelbase": 2.7, "front_axle_station": 3.55, "rear_axle_station": 0.85, "overall_height": 1.45,
                "paint": "rgba(0.1, 0.22, 0.42, 1)", "tire_radius": 0.31595, "hub_height": 0.31595, "unknown": 1.0}
        ok = readiness_sequence.t1_row(configurations.by_name("ex1"), dims)
        self.assertEqual(ok["result"], "passed", ok)
        self.assertEqual(ok["compared"], 7)
        bad = readiness_sequence.t1_row(configurations.by_name("ex1"), dict(dims, front_axle_station=3.45))
        self.assertEqual(bad["result"], "failed")
        self.assertEqual(bad["failed"][0]["name"], "front_axle_station")
        self.assertEqual(readiness_sequence.t1_row(configurations.by_name("start"), {})["result"], "failed")

    def test_the_variants_remove_the_closing_parts(self):
        for text in (exterior_source.engineering(), exterior_source.starting()):
            c282, floors = readiness_sequence.FLOOR_PART.subn("", text)
            opened, strips = readiness_sequence.STRIP_PART.subn("", c282)
            self.assertEqual((floors, strips), (2, 2))
            self.assertNotIn("public part floor_closure", c282)
            self.assertIn("public part closure_strip", c282)
            self.assertNotIn("public part closure_strip", opened)

    def test_shape_row_without_rows_is_inconclusive(self):
        record = {"shape": {"rows": [{"row": "E2", "passed": True}, {"row": "B1", "passed": False}]}}
        self.assertEqual(readiness_sequence.shape_row(record, "E2")["result"], "passed")
        self.assertEqual(readiness_sequence.shape_row(record, "B1")["result"], "failed")
        self.assertEqual(readiness_sequence.shape_row(record, "SI")["result"], "inconclusive")

    def test_normal_rows(self):
        delivery = {"verdicts": {"normals": True}, "normals": {"objects": [
            {"smooth_max_deg": 0.004, "sharp_min_deg": 30.0}, {"smooth_max_deg": None, "sharp_min_deg": None}]}}
        t8, t9 = readiness_sequence.normal_rows(delivery)
        self.assertEqual((t8["result"], t9["result"]), ("passed", "passed"))
        delivery["normals"]["objects"][0]["smooth_max_deg"] = 0.02
        self.assertEqual(readiness_sequence.normal_rows(delivery)[0]["result"], "failed")
        delivery["verdicts"]["normals"] = False
        self.assertEqual(readiness_sequence.normal_rows(delivery)[1]["result"], "failed")


class EndToEnd(unittest.TestCase):
    """One fresh delivery of the assembled copy through the interface, and the rows that read it."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="c283-test-checks-")
        _, bundle = exterior_source.bundle(exterior_source.engineering())
        cls.d = configurations.deliver(bundle, Path(cls.tmp.name) / "delivery")
        cls.d["values"]["closure_gap"] = cls.d["gaps"]["front_bumper"]
        cls.sidecar = json.loads(cls.d["sidecar"])
        cls.nodes = mesh_rows.nodes(cls.d["glb"])

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_dimensions_read_back(self):
        self.assertEqual(self.d["values"]["wheelbase"], 2.6)
        self.assertEqual(self.d["gaps"], {"front_bumper": 0.00025, "rear_bumper": 0.00025})
        self.assertTrue(all(a["within_ceiling"] for a in self.d["actions"]))

    def test_delivered_rows(self):
        values, glb = self.d["values"], self.d["glb"]
        self.assertTrue(mesh_rows.envelope_rows(glb, values, self.nodes)["passed"])
        self.assertTrue(all(r["passed"] for r in mesh_rows.wheel_rows(glb, values, self.nodes)))
        self.assertTrue(all(r["passed"] for r in mesh_rows.lamp_rows(glb, values, self.nodes)))
        self.assertTrue(all(r["passed"] for r in mesh_rows.shared_boundary_rows(glb, self.nodes)))
        self.assertTrue(mesh_rows.identity_rows(glb, self.sidecar, self.nodes)["passed"])
        self.assertTrue(mesh_rows.arch_mesh_probe(glb, values, self.nodes)["passed"])
        windshield = [r for r in mesh_rows.glazing_rows(glb, self.sidecar, exterior_source.OUTSET, self.nodes)
                      if r["name"].startswith("windshield")]
        self.assertTrue(windshield[0]["passed"], windshield)
        self.assertTrue(configurations.material_rows(glb, exterior_source.PAINT_DEFAULT)["passed"])

    def test_shape_rows(self):
        shape = configurations.tool("parametric_shape_check").check(
            self.sidecar, exterior_declaration.declaration(self.sidecar, self.d["values"]))
        for row in shape["rows"]:
            if row["row"] in ("E1", "E2", "B1", "B2", "S1", "G1", "G2", "SI"):
                self.assertTrue(row["passed"], row["name"])


if __name__ == "__main__":
    unittest.main()
