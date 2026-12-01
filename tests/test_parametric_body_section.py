"""C279 TASK-021, TASK-024, TASK-025 (REQ-009, REQ-011, REQ-013, REQ-014): the body section's committed form.

Compiles examples/authoring/body-section at its starting dimensions and judges it with the independent
shape evaluation: every E1, E2, B1, B2 and S1 row holds, the wheel arch is an opening of the delivered mesh
(no triangle inside it), and the controls fail as they should (a displaced axle, a moved component, a
mirror boundary off the plane). The four dimension sets are delivered through the interface by
docs/engineering/stage3-first-shell-c279/checks/body_section_eval.py.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = ROOT / "docs/engineering/stage3-first-shell-c279/checks"


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BodySection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        from ontokin.parametric.delivery import build_sidecar
        if str(CHECKS) not in sys.path:
            sys.path.insert(0, str(CHECKS))
        import body_section_eval
        program = load_bundle(json.loads((ROOT / "examples/authoring/body-section/bundle.json").read_text(encoding="utf-8")))
        cls.compiler = program_runtime.compile_program(program, profile="parametric-0.1")
        cls.sidecar = json.loads(build_sidecar(cls.compiler, program_revision=program.program_revision, glb_sha256="0" * 64))
        cls.declaration = body_section_eval.declaration(2.600, 1.450)
        cls.shape = tool("parametric_shape_check")

    def test_every_row_holds_at_the_starting_dimensions(self):
        result = self.shape.check(self.sidecar, self.declaration)
        self.assertTrue(result["passed"], [r for r in result["rows"] if not r["passed"]])
        self.assertEqual(self.sidecar["contract"], "ontokin.semantic-export/0.3")

    def test_the_wheel_arch_is_an_opening_of_the_mesh(self):
        mesh = self.compiler.parametric_meshes["car.front"]
        side = next(r for r in mesh.regions if r.name == "front-body")
        axle_z, hub = 3.45, 0.31595
        inside = 0
        for triangle in side.triangles:
            points = [side.positions[i] for i in triangle]
            cz = sum(p[2] for p in points) / 3
            cy = sum(p[1] for p in points) / 3
            cx = sum(p[0] for p in points) / 3
            # Centroids on the outer side, inside the tire's nominal circle, would be surface over the wheel.
            if cx > 0.8 and ((cz - axle_z) ** 2 + (cy - hub) ** 2) ** 0.5 < 0.31595:
                inside += 1
        self.assertEqual(inside, 0)
        names = {c.name for c in mesh.curves}
        self.assertTrue(any(n.startswith("front-arch") for n in names), names)

    def test_the_controls_fail_as_they_should(self):
        moved = copy.deepcopy(self.declaration)
        moved["arches"][0]["axle_m"][0] += 0.002
        self.assertFalse(self.shape.check(self.sidecar, moved)["passed"])
        shifted = copy.deepcopy(self.sidecar)
        next(o for o in shifted["objects"] if o["path"] == "car.cabin")["placement"]["position_m"][1] += 0.0001
        self.assertFalse(self.shape.check(shifted, {"shared_boundaries": self.declaration["shared_boundaries"]})["passed"])
        bent = copy.deepcopy(self.sidecar)
        source = next(o for o in bent["objects"] if o["path"] == "car.front")["geometry"]["source"]
        source["sections"][2]["profile"]["knots"][0]["position_m"][0] = 0.0001
        self.assertFalse(self.shape.check(bent, {})["passed"])


if __name__ == "__main__":
    unittest.main()
