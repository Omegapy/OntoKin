"""C277 TASK-026: the delivered specimens, built straight from their committed bundles.

Fast and without Blender: for each specimen the GLB and the sidecar are built twice and must be
byte-identical; both independent checkers must pass, the normal check on the decoded GLB
included; every named shared boundary must have the
same binary32 positions on its two sides. The interface path with previews is
build_specimens.py. Run from the repository root:

    .venv/bin/python -B -m unittest docs/engineering/stage2-geometry-c277/checks/test_specimens.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def deliver(name: str):
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb, build_sidecar
    bundle = load_bundle(json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8")))
    compiler = program_runtime.compile_program(bundle, profile="parametric-0.1")
    glb, _ = build_glb(compiler, program_revision=bundle.program_revision, entry_sha256=bundle.entry.revision)
    sidecar = build_sidecar(compiler, program_revision=bundle.program_revision, glb_sha256=hashlib.sha256(glb).hexdigest())
    return glb, sidecar


class Specimens(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.verify = load(ROOT / "tools/verify_parametric_glb.py", "verify_parametric_glb")
        cls.bound = load(ROOT / "tools/parametric_deviation_bound.py", "parametric_deviation_bound")
        cls.builder = load(HERE / "build_specimens.py", "build_specimens")

    def test_each_specimen(self):
        for name in ("wheel-tire", "curved-panel", "instrument-housing"):
            with self.subTest(name):
                glb, sidecar = deliver(name)
                again, sidecar_again = deliver(name)
                self.assertEqual(glb, again)
                self.assertEqual(sidecar, sidecar_again)
                document, binary = self.verify.read_glb(glb)
                result = self.verify.check(document, binary)
                self.assertTrue(result["passed"], result)
                normals = self.verify.check_normals(document, binary, json.loads(sidecar))  # review 1, M1
                self.assertTrue(normals["passed"], normals)
                self.assertTrue(all(o["sidecar_compared"] for o in normals["objects"]))
                judged = self.bound.judge(json.loads(sidecar), glb)
                self.assertTrue(judged["passed"], judged)
                self.assertTrue(all(row["bound_m"] <= 0.001 for row in judged["regions"]))
                for boundary in self.builder.shared_boundaries(glb):
                    self.assertTrue(boundary["identical"], boundary)


if __name__ == "__main__":
    unittest.main()
