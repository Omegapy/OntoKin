"""C277 TASK-044 (REQ-026, REQ-029): one tessellation for equal recipes within a scene.

Objects whose recipes are equal except for their source locations share one local mesh; each
reuse is charged one unit of the tessellation budget. The delivered GLB is the same with and
without reuse, a recipe that differs in any field is tessellated on its own, and the static
assembly that the ordinary ceiling refused at the checkpoint is now constructed within it.
"""
from __future__ import annotations

import json
import unittest
from unittest import mock

from parametric_support import HEADER, ROOT, RUBBER, bundle, ring_geometry


def scene(rings: list[str]) -> str:
    objects = "".join(
        f'    object ring{i} @ "ring{i}": Ring{i} {{\n'
        f'        placement = pose(world, vec3({0.8 * i}[m], 0.4[m], 0[m]), quat(1, 0, 0, 0));\n    }}\n'
        for i in range(len(rings)))
    classes = "".join(f'public class Ring{i} @ "ring-{i}" {{\n    geometry = {g};\n}}\n\n' for i, g in enumerate(rings))
    return (HEADER + "\n" + classes + 'scene Rings @ "rings" {\n    duration = 1[s];\n'
            "    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);\n" + objects + "}\n")


def compile_and_deliver(text: str, *, reuse: bool = True):
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric import entry
    from ontokin.parametric.delivery import build_glb
    b = load_bundle(bundle(text))
    if reuse:
        compiler = program_runtime.compile_program(b, profile="parametric-0.1")
    else:
        with mock.patch.object(entry, "recipe_key", side_effect=lambda recipe: object()):
            compiler = program_runtime.compile_program(b, profile="parametric-0.1")
    glb = build_glb(compiler, program_revision=b.program_revision, entry_sha256=b.entry.revision)[0]
    return compiler, glb


class Reuse(unittest.TestCase):
    def test_equal_recipes_are_tessellated_once_and_deliver_the_same_bytes(self):
        text = scene([ring_geometry()] * 4)
        compiler, glb = compile_and_deliver(text)
        plain, plain_glb = compile_and_deliver(text, reuse=False)
        self.assertEqual(compiler.parametric_reused, 3)
        self.assertEqual(plain.parametric_reused, 0)
        self.assertEqual(glb, plain_glb)
        self.assertLess(compiler.tessellation_budget.units, plain.tessellation_budget.units)
        self.assertEqual(compiler.tessellation_budget.triangles, plain.tessellation_budget.triangles)
        meshes = compiler.parametric_meshes
        self.assertIs(meshes["ring1"], meshes["ring0"])

    def test_a_recipe_that_differs_in_one_field_is_tessellated_on_its_own(self):
        rings = [ring_geometry(), ring_geometry(outer="316[mm]"), ring_geometry(steps=72),
                 ring_geometry(material=RUBBER.replace("0.9)", "0.8)"))]
        compiler, _ = compile_and_deliver(scene(rings))
        self.assertEqual(compiler.parametric_reused, 0)
        self.assertEqual(len({id(m) for m in compiler.parametric_meshes.values()}), 4)

    def test_the_static_assembly_is_constructed_within_the_ordinary_ceiling(self):
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        b = load_bundle(json.loads((ROOT / "examples/authoring/static-assembly/bundle.json").read_text(encoding="utf-8")))
        compiler = program_runtime.compile_program(b, profile="parametric-0.1")
        self.assertEqual(len(compiler.parametric_meshes), 13)
        self.assertEqual(compiler.parametric_reused, 9)
        self.assertLess(compiler.budget.operations, 100_000)
        self.assertLess(compiler.tessellation_budget.units, 4_000_000)


class RecipeKeys(unittest.TestCase):
    def test_recipes_hold_only_json_values(self):
        """Review 2, O10: the reuse key's premise; a value without a JSON form would raise here."""
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        from ontokin.parametric.entry import recipe_key
        for name in ("wheel-tire", "curved-panel", "instrument-housing", "static-assembly", "material-set"):
            b = load_bundle(json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8")))
            compiler = program_runtime.compile_program(b, profile="parametric-0.1")
            for path, obj in compiler.model.objects.items():
                if isinstance(obj.geometry, dict) and obj.geometry.get("kind") == "parametric":
                    with self.subTest(path=path):
                        json.dumps(obj.geometry)
                        self.assertNotIn(" at 0x", recipe_key(obj.geometry))


if __name__ == "__main__":
    unittest.main()
