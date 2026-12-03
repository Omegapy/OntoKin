"""C280 TASK-013, TASK-014 and TASK-016: the knotwise and square section joints of SPECIFICATION section 4.7.

The focused cases of ``tests/parametric_section_cases.py`` are compiled and delivered by the product and
judged by code that shares nothing with it: the independent shape evaluation
(``tools/parametric_shape_check.py``), the deviation checker (``tools/parametric_deviation_bound.py``), the
GLB checker (``tools/verify_parametric_glb.py``) and the scope's evaluation script of the candidate rules,
which keeps the known failing forms as controls. These tests also show the option's diagnostics and the
sidecar contract that follows it.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

from parametric_support import HEADER, SCENE, bundle, compile_source, validate

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
import parametric_section_cases as cases  # noqa: E402  (pure data)

CLAY = 'material("clay", rgba(0.62, 0.6, 0.57, 1), 0.0, 0.55)'
T6 = 0.00001       # local vertex limit, metres
T8 = 0.01          # degrees


def tool(name: str, path: Path | None = None):
    spec = importlib.util.spec_from_file_location(name, path or ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


shape = tool("parametric_shape_check")
deviation = tool("parametric_deviation_bound")
glb_check = tool("verify_parametric_glb")
candidates = tool("candidate_rules", ROOT / "docs/engineering/stage3-shell-correction-c280/checks/candidate_rules.py")


def geometry_text(recipe: dict, mirror: dict | None = None, quality=None) -> str:
    sections = []
    for s in recipe["sections"]:
        knots = ",\n            ".join(
            f'knot("{k["name"]}", vec3({k["position_m"][0]!r}[m], {k["position_m"][1]!r}[m], 0[m]), "{k["joint"]}")'
            for k in s["profile"]["knots"])
        tail = f', "{s["joint"]}"' if s.get("joint") else ""
        sections.append(f'section("{s["name"]}", {s["station_m"]!r}[m], cubic_profile("open",\n            {knots}){tail})')
    q = quality or (recipe["quality"]["segment_divisions"], recipe["quality"]["section_divisions"])
    loft = (f'section_loft("{recipe["name"]}", "open_surface", "none", {q[0]}, {q[1]}, {CLAY},\n        '
            + ",\n        ".join(sections) + ")")
    if mirror:
        return f'mirror("{recipe["name"]}-whole", {loft}, "{mirror["plane"]}", "{mirror["boundary"]}", "smooth")'
    return loft


def source_of(case: dict, **changes) -> str:
    recipe = copy.deepcopy(case["loft"])
    for name, joint in changes.get("section_joints", {}).items():
        section = next(s for s in recipe["sections"] if s["name"] == name)
        if joint is None:
            section.pop("joint", None)
        else:
            section["joint"] = joint
    geometry = geometry_text(recipe, case["judged"].get("mirror"), changes.get("quality"))
    return (HEADER + '\npublic class Item @ "item" {\n    geometry = ' + geometry + ';\n'
            '    appearance = rgba(0.5, 0.5, 0.5, 1);\n}\n' + SCENE.format(y=0.0))


def deliver(text: str):
    from ontokin.bundle import load_bundle
    from ontokin.parametric.delivery import build_glb, build_sidecar
    program = load_bundle(bundle(text))
    compiler = compile_source(text)
    glb, _ = build_glb(compiler, program_revision=program.program_revision, entry_sha256="0" * 64)
    side = json.loads(build_sidecar(compiler, program_revision=program.program_revision, glb_sha256="0" * 64))
    return compiler, glb, side


def case(name: str) -> dict:
    return next(c for c in cases.all_cases() if c["name"] == name)


DELIVERED = {}


def delivered(name: str):
    if name not in DELIVERED:
        DELIVERED[name] = deliver(source_of(case(name)))
    return DELIVERED[name]


def parametric(side: dict) -> dict:
    return next(o for o in side["objects"] if (o.get("geometry") or {}).get("kind") == "parametric")


class Diagnostics(unittest.TestCase):
    def codes(self, text):
        return [d["code"] for d in validate(text, level="represented")["diagnostics"]]

    def test_knotwise_and_square_are_accepted_where_they_may_be_named(self):
        self.assertEqual(self.codes(source_of(case("unequal-spacing-and-end"))), [])
        self.assertEqual(self.codes(source_of(case("non-car-cover"))), [])

    def test_an_unknown_section_joint_is_refused(self):
        text = source_of(case("non-car-cover"), section_joints={"s2": "curly"})
        self.assertIn("OKL-E-PARAMETRIC-SECTION", self.codes(text))

    def test_square_on_an_interior_section_is_refused(self):
        text = source_of(case("non-car-cover"), section_joints={"s2": "square"})
        self.assertIn("OKL-E-PARAMETRIC-SECTION", self.codes(text))

    def test_a_knot_cannot_name_a_section_joint(self):
        text = source_of(case("non-car-cover")).replace('"left-shoulder", vec3(-0.08[m], 0.05[m], 0[m]), "bounded"',
                                                        '"left-shoulder", vec3(-0.08[m], 0.05[m], 0[m]), "knotwise"', 1)
        self.assertIn("OKL-E-PARAMETRIC-KNOT", self.codes(text))


class SidecarContract(unittest.TestCase):
    def test_a_source_that_names_the_option_is_delivered_under_0_4(self):
        _, _, side = delivered("unequal-spacing-and-end")
        self.assertEqual(side["contract"], "ontokin.semantic-export/0.4")
        sections = parametric(side)["geometry"]["source"]["sections"]
        self.assertEqual([s.get("joint") for s in sections], ["square", "knotwise", "knotwise", "knotwise", None])

    def test_bounded_alone_stays_0_3_and_neither_stays_0_2(self):
        cover = case("non-car-cover")
        bounded = {s["name"]: "bounded" for s in cover["loft"]["sections"][1:-1]}
        _, _, side = deliver(source_of(cover, section_joints=bounded))
        self.assertEqual(side["contract"], "ontokin.semantic-export/0.3")
        plain = copy.deepcopy(cover)
        for s in plain["loft"]["sections"]:
            s.pop("joint", None)
            for k in s["profile"]["knots"]:
                k["joint"] = "smooth"
        _, _, side = deliver(source_of(plain))
        self.assertEqual(side["contract"], "ontokin.semantic-export/0.2")
        self.assertNotIn("joint", json.dumps(parametric(side)["geometry"]["sections"]).replace('"joint": "smooth"', ""))


class FocusedCases(unittest.TestCase):
    """TASK-014: each case delivered by the product and judged independently."""

    def test_the_delivered_vertices_are_the_independently_evaluated_surface(self):
        for item in cases.all_cases():
            with self.subTest(case=item["name"]):
                compiler, _, side = delivered(item["name"])
                obj = parametric(side)
                placed = shape.Placed(obj)
                loft = placed.loft
                mesh = next(iter(compiler.parametric_meshes.values()))
                q = loft.recipe["quality"]
                expected = []
                for seg in range(len(loft.curves[0])):
                    for span in range(len(loft.sections) - 1):
                        net = loft.patches[(span, seg)]
                        for a in range(q["segment_divisions"] + 1):
                            column = [shape.bezier(tuple(net[i][j] for i in range(4)), a / q["segment_divisions"])
                                      for j in range(4)]
                            for b in range(q["section_divisions"] + 1):
                                expected.append(shape.bezier(column, b / q["section_divisions"]))
                halves = [lambda p: p] + ([lambda p: shape.mirror_point(p, placed.mirror["plane"])] if placed.mirror else [])
                for region, reflect in zip(mesh.regions, halves):
                    self.assertEqual(len(region.positions), len(expected))
                    worst = max(shape.norm(shape.sub(p, reflect(e))) for p, e in zip(region.positions, expected))
                    self.assertLessEqual(worst, T6)

    def test_the_delivered_glb_passes_the_independent_checks_with_its_normals(self):
        for item in cases.all_cases():
            with self.subTest(case=item["name"]):
                _, glb, side = delivered(item["name"])
                document, binary = glb_check.read_glb(glb)
                self.assertTrue(glb_check.check(document, binary)["passed"])
                normals = glb_check.check_normals(document, binary, side)
                self.assertTrue(normals["passed"], normals)

    def test_rh4_example_keeps_its_vertical_tangent_and_bounded_does_not(self):
        from ontokin.parametric.curves import across, apply_section_joints, section_factors, segments
        recipe = case("rh4-example")["loft"]
        for joint, expected in (("knotwise", 1.0), ("bounded", 0.0)):
            secs = copy.deepcopy(recipe["sections"])
            secs[1]["joint"] = joint
            knot_joints = [k["joint"] for k in secs[0]["profile"]["knots"]]
            controls = [segments([(k["position_m"][0], k["position_m"][1], s["station_m"]) for k in s["profile"]["knots"]],
                                 knot_joints, False) for s in secs]
            columns = [[controls[s][0][i] for s in range(3)] for i in range(4)]
            factors = section_factors(columns, lambda j: secs[j].get("joint", "smooth"))
            tangents = [[across(col, factors) for col in columns]]
            apply_section_joints(controls, tangents, [s.get("joint", "smooth") for s in secs], knot_joints, False)
            self.assertEqual(tangents[0][0][1][1], expected, joint)

    def test_the_outline_rows_hold_on_the_cases_except_the_stated_limit(self):
        for item in cases.all_cases():
            with self.subTest(case=item["name"]):
                _, _, side = delivered(item["name"])
                obj = parametric(side)
                names = [s["name"] for s in (obj["geometry"].get("source") or obj["geometry"])["sections"]]
                result = shape.check(side, {"outline": {"regions": [
                    {"name": item["name"], "object": obj["path"], "sections": names[1:-1]}]}})
                failures = [(f["knot"], f.get("section")) for r in result["rows"] if r["row"] == "O1"
                            for f in r.get("failures", [])]
                if item["name"] == "adjoining-patches":
                    # Section 4.7's limit: both of mid's handles at an extreme at s1 and s2.
                    self.assertEqual(sorted(failures), [("mid", "s1"), ("mid", "s2")])
                else:
                    self.assertEqual(failures, [])
                self.assertTrue(all(r["passed"] for r in result["rows"] if r["row"] == "O2"))

    def test_level_runs_stay_level_and_the_mirror_stays_a_reflection(self):
        for item in cases.all_cases():
            runs = item["judged"].get("level_runs", [])
            if not runs:
                continue
            with self.subTest(case=item["name"]):
                _, _, side = delivered(item["name"])
                obj = parametric(side)
                result = shape.check(side, {"runs": [
                    {"name": f"{r['knot']} level", "object": obj["path"], "kind": "level", "axis": "y",
                     "value_m": r["y"], "knot": r["knot"], "first_section": r["first"], "last_section": r["last"]}
                    for r in runs]})
                self.assertTrue(result["passed"], result["rows"])
                for row in result["rows"]:
                    if row["row"] == "E2":
                        self.assertLessEqual(abs(row["departure"]), 1e-9)

    def test_the_square_end_closes_the_mirrored_case_on_its_plane(self):
        _, _, side = delivered("unequal-spacing-and-end")
        obj = parametric(side)
        result = shape.check(side, {"closures": [{"name": "end", "object": obj["path"], "section": "end",
                                                  "half_gap_m": cases.HALF_GAP}]})
        self.assertTrue(result["passed"], result["rows"])

    def test_the_known_failing_forms_stay_controls(self):
        flat = candidates.measure(case("sloping-beside-flat-run"), "bounded")
        self.assertIn(("top-centre", "y", "s2"), {(r["knot"], r["axis"], r["section"]) for r in flat["slopes"]
                                                   if r["ratio"] < 0.5})
        pointwise = candidates.measure(case("adjoining-patches"), "pointwise")
        self.assertGreater(max(r["normal_angle_deg"] for r in pointwise["common_knot"]), T8)
        knotwise = candidates.measure(case("adjoining-patches"), "constrained")
        self.assertLess(max(r["normal_angle_deg"] for r in knotwise["common_knot"]), T8)


class MeshBound(unittest.TestCase):
    """TASK-016: a loft of the option is still a bicubic patch net; the deviation bound applies."""

    def test_the_checker_reconstructs_the_net_of_the_specification(self):
        for item in cases.all_cases():
            with self.subTest(case=item["name"]):
                _, _, side = delivered(item["name"])
                recipe = parametric(side)["geometry"]
                recipe = recipe.get("source", recipe)
                _, nets = deviation.loft_nets(recipe)
                loft = shape.Loft(recipe)
                worst = 0.0
                for key, net in nets.items():
                    other = loft.patches[key]
                    for i in range(4):
                        for j in range(4):
                            worst = max(worst, shape.norm(shape.sub(net[i][j], other[i][j])))
                self.assertLessEqual(worst, 1e-12)

    def test_each_case_meets_the_bound_at_its_declared_quality_and_a_coarse_one_does_not(self):
        # The sampled observation against the GLB takes up to 40 s for a car-scale case; it is run here on
        # the cover and on every case by the scope's checks/focused_cases.py, whose record is committed.
        for item in cases.all_cases():
            with self.subTest(case=item["name"]):
                compiler, glb, side = delivered(item["name"])
                result = deviation.judge(side, glb if item["name"] == "non-car-cover" else None)
                self.assertTrue(result["passed"], result)
                stated = deviation.stated_bounds(side)
                product = {r.name: r.bound_m for m in compiler.parametric_meshes.values() for r in m.regions}
                for (_, region), value in stated.items():
                    self.assertAlmostEqual(value, product[region], places=12)
        coarse = deliver(source_of(case("adjoining-patches"), quality=(4, 4)))
        self.assertFalse(deviation.judge(coarse[2])["passed"])


if __name__ == "__main__":
    unittest.main()
