"""Focused tests of regenerate.py (C277, TASK-030).

    .venv/bin/python -B -m unittest docs/engineering/stage2-geometry-c277/test_regenerate.py
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


def load():
    spec = importlib.util.spec_from_file_location("regenerate", HERE / "regenerate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Regenerate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tool = load()

    def test_comparison_names_bytes_binding_and_difference(self):
        binding = {"glb_sha256": "sha256:a", "renderer": {"name": "Blender"}, "settings_sha256": "s", "camera_sha256": "c"}
        expected = {"x.glb": {"sha256": "1"}, "x-preview.png": {"sha256": "2", "binding": binding}}
        produced = {"x.glb": {"sha256": "1"}, "x-preview.png": {"sha256": "3", "binding": binding}}
        rows = {r["output"]: r["match"] for r in self.tool.compare(expected, produced)}
        self.assertEqual(rows, {"x.glb": "bytes", "x-preview.png": "binding only"})
        produced["x.glb"] = {"sha256": "9"}
        self.assertEqual(self.tool.compare(expected, produced)[0]["match"], "differs")

    def test_the_manifest_lists_every_specimen_output(self):
        manifest = json.loads((HERE / "evidence/OUTPUTS.json").read_text(encoding="utf-8"))
        for name in self.tool.SPECIMENS:
            labels = set(self.tool.expected_entries(manifest, name))
            self.assertTrue({f"{name}.glb", f"{name}.semantic.json", f"{name}-preview.png"} <= labels, labels)

    def test_a_regeneration_without_preview_matches_the_manifest_byte_for_byte(self):
        manifest = json.loads((HERE / "evidence/OUTPUTS.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as work:
            produced = self.tool.regenerate("instrument-housing", Path(work), None)
        rows = self.tool.compare(self.tool.expected_entries(manifest, "instrument-housing"), produced)
        self.assertEqual({r["output"]: r["match"] for r in rows},
                         {"instrument-housing.glb": "bytes", "instrument-housing.semantic.json": "bytes"})


if __name__ == "__main__":
    unittest.main()
