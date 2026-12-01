"""The entry boundary and the constructors of parametric-0.1 (C277, TASK-015)."""
from __future__ import annotations

import hashlib
import json
import unittest

from parametric_support import (PAINT, ROOT, RUBBER, compile_source, diagnostic_codes, panel_geometry, ring_geometry,
                                source, validate)

# GLB SHA-256 of the two existing fixtures at the base revision 95892ba5 (probe of TASK-009).
BASE_GLB = {"examples/construction/program.bundle.json": "05ebe856d3fdb96dce4b6aa55906be5ae67501bcaede9112abc30b703905b5d8",
            "examples/authoring/second-object/bundle.json": "692fc782b82d2b0432a53c1a6e2d45fb850a22ab95b9812e12d0e6b1736034ce"}


class EntryBoundary(unittest.TestCase):
    def test_a_source_that_names_the_profile_enters_it(self):
        result = validate(source(ring_geometry()))
        self.assertEqual(result["outcome"], "valid", result["diagnostics"])

    def test_existing_fixtures_export_the_same_bytes_as_at_the_base(self):
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        from ontokin.gltf import export_glb
        from ontokin.scene import ExportOptions
        for path, expected in BASE_GLB.items():
            with self.subTest(path=path):
                bundle = load_bundle(json.loads((ROOT / path).read_text(encoding="utf-8")))
                compiler = program_runtime.compile_program(bundle)
                artifact = export_glb(compiler.model, options=ExportOptions(helpers=False), source_uri=bundle.entry.filename,
                                      source_sha256=bundle.entry.revision, target_contract="ontokin.glb/0.2")
                self.assertEqual(hashlib.sha256(artifact.data).hexdigest(), expected)

    def test_the_construction_binding_refuses_a_parametric_source(self):
        result = validate(source(ring_geometry()), level="represented", profile="construction-0.1")
        self.assertEqual(diagnostic_codes(result), ["OKL-E-CAPABILITY-UNSUPPORTED"])

    def test_a_construction_source_cannot_use_a_constructor(self):
        text = source(ring_geometry()).replace('profile "parametric-0.1";', 'profile "construction-0.1";')
        result = validate(text, profile="construction-0.1")
        self.assertEqual(result["outcome"], "invalid")
        self.assertNotIn("OKL-E-PARAMETRIC-REVOLVE", diagnostic_codes(result))

    def test_a_construction_entry_reaching_a_parametric_module_is_refused(self):
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        module = ('ontokin "0.2";\nmodule Rings @ "rings";\nprofile "parametric-0.1";\n\npublic class Ring @ "ring" {\n'
                  "    geometry = " + ring_geometry() + ";\n}\n")
        pin = "sha256:" + hashlib.sha256(module.encode()).hexdigest()
        entry = ('ontokin "0.2";\nmodule Main @ "main";\nprofile "construction-0.1";\n'
                 f'import lib @ "rings" from "test.rings" version "1.0.0"\n    digest "{pin}";\n'
                 '\nscene S @ "s" {\n    duration = 1[s];\n    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);\n'
                 '    object item @ "item": lib.Ring {\n        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));\n    }\n}\n')
        bundle = {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": entry},
                  "modules": [{"package_id": "test.rings", "version": "1.0.0", "filename": "rings.ok", "source": module}]}
        result = program_runtime.validate_revision(load_bundle(bundle), level="constructed")
        self.assertIn("OKL-E-CAPABILITY-UNSUPPORTED", diagnostic_codes(result), result["diagnostics"])
        self.assertNotIn("valid", [result["outcome"]])


class Limits(unittest.TestCase):
    def assertRefused(self, text, code, parameter=None):
        result = validate(text)
        self.assertEqual(result["outcome"], "invalid", result)
        self.assertIn(code, diagnostic_codes(result), result["diagnostics"])
        if parameter is not None:
            details = [d.get("details", {}) for d in result["diagnostics"] if d["code"] == code]
            self.assertTrue(any(d.get("parameter") == parameter for d in details), details)

    def test_angular_steps_bounds(self):
        self.assertRefused(source(ring_geometry(steps=7)), "OKL-E-PARAMETRIC-QUALITY", "angular_steps")
        self.assertRefused(source(ring_geometry(steps=513)), "OKL-E-PARAMETRIC-QUALITY", "angular_steps")

    def test_segment_division_bounds(self):
        self.assertRefused(source(ring_geometry(divisions=0)), "OKL-E-PARAMETRIC-QUALITY", "segment_divisions")
        self.assertRefused(source(ring_geometry(divisions=65)), "OKL-E-PARAMETRIC-QUALITY", "segment_divisions")

    def test_revolved_profile_must_stay_off_the_axis(self):
        self.assertRefused(source(ring_geometry(inner="0.5[mm]")), "OKL-E-PARAMETRIC-REVOLVE", "knot x")

    def test_declared_kind_must_match_the_profile(self):
        self.assertRefused(source(ring_geometry(kind="open_surface")), "OKL-E-PARAMETRIC-KIND")
        self.assertRefused(source(ring_geometry(kind="thin_solid")), "OKL-E-PARAMETRIC-KIND", "kind")

    def test_knot_must_lie_in_the_profile_plane(self):
        text = source(ring_geometry()).replace('vec3(315.95[mm] + 2[mm], 0[m], 0[m])', 'vec3(315.95[mm] + 2[mm], 0[m], 1[mm])')
        self.assertRefused(text, "OKL-E-PARAMETRIC-KNOT", "position.z")

    def test_joint_kind(self):
        self.assertRefused(source(ring_geometry()).replace('"crown", vec3(315.95[mm] + 2[mm], 0[m], 0[m]), "smooth"',
                                                           '"crown", vec3(315.95[mm] + 2[mm], 0[m], 0[m]), "round"'),
                           "OKL-E-PARAMETRIC-KNOT", "joint")

    def test_knot_spacing(self):
        text = source(ring_geometry(outer="203.25[mm]", inner="203.2[mm]"))
        result = validate(text)
        self.assertEqual(result["outcome"], "invalid")

    def test_material_factors(self):
        self.assertRefused(source(ring_geometry(material='material("rubber", rgba(0.05, 0.05, 0.05, 1), 1.5, 0.9)')),
                           "OKL-E-PARAMETRIC-MATERIAL", "metallic")
        self.assertRefused(source(ring_geometry(material='material("rubber", rgba(0.05, 0.05, 0.05, 0.5), 0.0, 0.9)')),
                           "OKL-E-PARAMETRIC-MATERIAL", "base_color.alpha")

    def test_opening_must_stay_inside(self):
        edge = 'opening("window", "front", "mid-back", "inner-left", "inner-right")'
        self.assertRefused(source(panel_geometry(edge)), "OKL-E-PARAMETRIC-OPENING", "opening sections")
        side = 'opening("window", "mid-front", "mid-back", "left", "inner-right")'
        self.assertRefused(source(panel_geometry(side)), "OKL-E-PARAMETRIC-OPENING", "opening knots")

    def test_loft_caps_need_closed_profiles(self):
        self.assertRefused(source(panel_geometry(caps="both")), "OKL-E-PARAMETRIC-LOFT", "caps")

    def test_resource_limit_is_checked_before_any_vertex(self):
        result = validate(source(ring_geometry(steps=512, divisions=64)))
        self.assertIn("OKL-E-RESOURCE", diagnostic_codes(result))

    def test_wrong_argument_count(self):
        text = source(ring_geometry()).replace("64, 6, material", "64, material")
        self.assertNotEqual(text, source(ring_geometry()))
        self.assertRefused(text, "OKL-E-TYPE")


class Recipes(unittest.TestCase):
    def test_a_ring_records_its_recipe_in_metres(self):
        compiler = compile_source(source(ring_geometry()))
        recipe = compiler.model.objects["item"].geometry
        self.assertEqual(recipe["operation"], "revolve")
        self.assertEqual([k["name"] for k in recipe["profile"]["knots"]], ["bead-a", "shoulder-a", "crown", "shoulder-b", "bead-b"])
        self.assertAlmostEqual(recipe["profile"]["knots"][0]["position_m"][0], 0.2032, places=12)
        self.assertEqual(recipe["material"], {"name": "rubber", "base_color": [0.05, 0.05, 0.05, 1.0], "metallic": 0.0,
                                              "roughness": 0.9})

    def test_a_panel_with_a_window(self):
        window = 'opening("window", "mid-front", "mid-back", "inner-left", "inner-right")'
        compiler = compile_source(source(panel_geometry(window)))
        mesh = compiler.parametric_meshes["item"]
        names = {c.name for c in mesh.curves if c.kind == "opening"}
        self.assertEqual(names, {"window:mid-front", "window:mid-back", "window:inner-left", "window:inner-right"})


if __name__ == "__main__":
    unittest.main()
