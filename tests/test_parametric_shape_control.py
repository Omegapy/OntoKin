"""C279 TASK-023 (REQ-011, REQ-012): the bounded joint of SPECIFICATION section 4.6.

The option is named on a knot and, by an optional fourth argument, on a section. These tests show its
diagnostics at each limit, the continuity of the first derivative at a bounded knot, the absence of
overshoot on a level run where the smooth rule overshoots, the sidecar contract of a source that names it
(0.3) and of one that does not (0.2, unchanged), the agreement of the product's stated bound with the
independent checker on a bounded loft, and the body section meeting every row of the shape evaluation.
"""
from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

from parametric_support import HEADER, SCENE, bundle, compile_source, validate

ROOT = Path(__file__).resolve().parents[1]
PAINT = 'material("paint", rgba(0.6, 0.1, 0.1, 1), 0.0, 0.45)'


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def panel(knot_joint="smooth", section_joint=None, extra_section_args=""):
    """A level top between lower neighbours, the case where the smooth rule overshoots."""
    def section(name, z, top):
        tail = f', "{section_joint}"' if section_joint else ""
        return (f'section("{name}", {z}[m], cubic_profile("open",\n'
                f'            knot("a", vec3(0[m], 0.8[m], 0[m]), "{knot_joint}"),\n'
                f'            knot("b", vec3(0.3[m], {top}[m], 0[m]), "{knot_joint}"),\n'
                f'            knot("c", vec3(0.6[m], {top}[m], 0[m]), "{knot_joint}"),\n'
                f'            knot("d", vec3(0.9[m], 0.8[m], 0[m]), "{knot_joint}")){tail}{extra_section_args})')
    sections = ",\n        ".join(section(n, z, t) for n, z, t in (("s0", 0, 0.9), ("s1", 0.3, 1.0), ("s2", 0.6, 1.0),
                                                                         ("s3", 0.9, 0.9)))
    geometry = f'section_loft("panel", "open_surface", "none", 8, 8, {PAINT},\n        {sections})'
    return (HEADER + '\npublic class Item @ "item" {\n    geometry = ' + geometry + ';\n'
            '    appearance = rgba(0.5, 0.5, 0.5, 1);\n}\n' + SCENE.format(y=0.0))


def sidecar_of(text: str) -> dict:
    from ontokin.bundle import load_bundle
    from ontokin.parametric.delivery import build_sidecar
    program = load_bundle(bundle(text))
    compiler = compile_source(text)
    return json.loads(build_sidecar(compiler, program_revision=program.program_revision, glb_sha256="0" * 64))


def highest_y(text: str) -> float:
    compiler = compile_source(text)
    mesh = next(iter(compiler.parametric_meshes.values()))
    return max(p[1] for region in mesh.regions for p in region.positions)


class Diagnostics(unittest.TestCase):
    def codes(self, text):
        return [d["code"] for d in validate(text, level="represented")["diagnostics"]]

    def test_a_knot_joint_outside_the_three_values_is_refused(self):
        self.assertIn("OKL-E-PARAMETRIC-KNOT", self.codes(panel(knot_joint="curly")))

    def test_a_section_joint_other_than_smooth_or_bounded_is_refused(self):
        self.assertIn("OKL-E-PARAMETRIC-SECTION", self.codes(panel(section_joint="sharp")))

    def test_a_section_with_a_non_string_or_a_fifth_argument_is_a_type_error(self):
        self.assertIn("OKL-E-TYPE", self.codes(panel(extra_section_args=", 1")))
        self.assertIn("OKL-E-TYPE", self.codes(panel(section_joint="bounded", extra_section_args=', "bounded"')))

    def test_the_named_options_are_accepted(self):
        self.assertEqual(self.codes(panel(knot_joint="bounded", section_joint="bounded")), [])
        self.assertEqual(self.codes(panel(knot_joint="bounded", section_joint="smooth")), [])


class Curves(unittest.TestCase):
    def test_a_bounded_knot_keeps_a_continuous_first_derivative(self):
        from ontokin.parametric.curves import segments
        points = [(0.0, 0.8, 0.0), (0.3, 1.0, 0.0), (0.6, 1.0, 0.0), (0.9, 0.8, 0.0)]
        for joint in ("smooth", "bounded"):
            segs = segments(points, [joint] * 4, False)
            for i in (1, 2):
                incoming = tuple(p - q for p, q in zip(segs[i - 1][3], segs[i - 1][2]))
                outgoing = tuple(p - q for p, q in zip(segs[i][1], segs[i][0]))
                for a, b in zip(incoming, outgoing):
                    self.assertAlmostEqual(a, b, places=15, msg=(joint, i))

    def test_a_bounded_segment_stays_within_its_end_points(self):
        from ontokin.parametric.curves import segments
        points = [(0.0, 0.8, 0.0), (0.3, 1.0, 0.0), (0.6, 1.0, 0.0), (0.9, 0.8, 0.0)]
        smooth = segments(points, ["smooth"] * 4, False)[1]
        bounded = segments(points, ["bounded"] * 4, False)[1]
        self.assertGreater(max(p[1] for p in smooth), 1.0)
        self.assertEqual(max(p[1] for p in bounded), 1.0)


class Surfaces(unittest.TestCase):
    def test_the_smooth_rule_overshoots_and_the_bounded_one_does_not(self):
        self.assertGreater(highest_y(panel()), 1.0 + 1e-3)
        self.assertLessEqual(highest_y(panel(knot_joint="bounded", section_joint="bounded")), 1.0 + 1e-12)

    def test_the_sidecar_contract_follows_the_option(self):
        plain = sidecar_of(panel())
        self.assertEqual(plain["contract"], "ontokin.semantic-export/0.2")
        self.assertNotIn("joint", json.dumps([s for o in plain["objects"] for s in (o.get("geometry") or {}).get("sections", [])
                                              if isinstance(s, dict) and "joint" in s]))
        named = sidecar_of(panel(knot_joint="bounded", section_joint="bounded"))
        self.assertEqual(named["contract"], "ontokin.semantic-export/0.3")
        loft = next(o["geometry"] for o in named["objects"] if (o.get("geometry") or {}).get("kind") == "parametric")
        self.assertEqual([s.get("joint") for s in loft["sections"]], ["bounded"] * 4)
        explicit_smooth = sidecar_of(panel(section_joint="smooth"))
        self.assertEqual(explicit_smooth["contract"], "ontokin.semantic-export/0.2")

    def test_the_independent_checkers_compute_the_option_themselves(self):
        text = panel(knot_joint="bounded", section_joint="bounded")
        side = sidecar_of(text)
        bound = tool("parametric_deviation_bound")
        compiler = compile_source(text)
        stated = {r.name: r.bound_m for r in next(iter(compiler.parametric_meshes.values())).regions}
        checker = {region: value for (_, region), value in bound.stated_bounds(side).items()}
        for region, value in stated.items():
            # Both state the bound with the quantization term of 1e-6 m (SPECIFICATION section 8).
            self.assertAlmostEqual(checker[region], value, places=12, msg=region)
        shape = tool("parametric_shape_check")
        result = shape.check(side, {"runs": [{"name": "top", "object": "item", "kind": "at_most", "axis": "y",
                                              "value_m": 1.0}]})
        self.assertTrue(result["passed"], result["rows"])
        overshoot = shape.check(sidecar_of(panel()), {"runs": [{"name": "top", "object": "item", "kind": "at_most",
                                                                 "axis": "y", "value_m": 1.0}]})
        self.assertFalse(overshoot["passed"])


class BodySection(unittest.TestCase):
    def test_the_body_section_meets_every_row_at_its_starting_dimensions(self):
        import sys
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        from ontokin.parametric.delivery import build_sidecar
        sys.path.insert(0, str(ROOT / "docs/engineering/stage3-first-shell-c279/checks"))
        import body_section_eval
        program = load_bundle(json.loads((ROOT / "examples/authoring/body-section/bundle.json").read_text(encoding="utf-8")))
        compiler = program_runtime.compile_program(program, profile="parametric-0.1")
        side = json.loads(build_sidecar(compiler, program_revision=program.program_revision, glb_sha256="0" * 64))
        result = tool("parametric_shape_check").check(side, body_section_eval.declaration(2.600, 1.450))
        self.assertTrue(result["passed"], [r for r in result["rows"] if not r["passed"]])


if __name__ == "__main__":
    unittest.main()
