"""C277 render checks of the corrected preview framing (TASK-013, TASK-014, REQ-030, REQ-031).

They need the pinned Blender 5.2.5 and are run by tools/check_authoring.py beside C276's render
checks, which keep their bytes (DEC-017). When ``C277_RENDER_OUT`` names a directory, the
observations are appended to ``render-framing.jsonl`` there for the scope's evidence.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))
from authoring_support import sha256  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface  # noqa: E402
from ontokin.authoring.preview import Previewer  # noqa: E402
from ontokin.authoring.preview_settings import RENDERER, SETTINGS, settings_sha256  # noqa: E402

C276_SETTINGS_SHA256 = "sha256:5aad910b292e959e2047dab6801ab801a3f9b9a20f6cc0b880487e48850ed855"
CABINET = ROOT / "examples/authoring/second-object/bundle.json"
WHEEL_TIRE = ROOT / "examples/authoring/wheel-tire/bundle.json"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local" / "tools" / "blender-5.2.5-macos-arm64" / "Blender.app" / "Contents" / "MacOS" / "Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
AVAILABLE = BLENDER.is_file() and sha256(BLENDER.read_bytes()) == RENDERER["executable_sha256"]
OUT = os.environ.get("C277_RENDER_OUT")


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "render-framing.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")
        for name, path in (observed.get("keep") or {}).items():
            shutil.copyfile(path, Path(OUT) / name)


def long_panel_bundle() -> dict:
    source = ('ontokin "0.2";\nmodule LongPanel @ "long-panel";\nprofile "construction-0.1";\n\n'
              'public class Panel @ "panel" {\n    public param length @ "length": Length = 3[m];\n'
              '    geometry = box(vec3(self.length, 0.35[m], 0.02[m]));\n    appearance = rgba(0.3, 0.45, 0.7, 1);\n}\n\n'
              'scene LongPanel @ "long-panel" {\n    duration = 1[s];\n    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);\n'
              '    object panel @ "panel": Panel {\n        placement = pose(world, vec3(0[m], 0.2[m], 0[m]), quat(1, 0, 0, 0));\n'
              '        length = 3[m];\n    }\n}\n')
    return {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": source}, "modules": []}


class Project:
    def __init__(self, bundle: dict, name: str):
        self.dir = Path(tempfile.mkdtemp(prefix=f"c277-framing-{name}-"))
        self.ui = AuthoringInterface.create_project(self.dir / "store.sqlite3", name, bundle, outputs=self.dir / "out",
                                                    previewer=Previewer(BLENDER))

    def preview(self) -> dict:
        result = self.ui.call("preview", {})
        assert "error" not in result, result
        binding = json.loads((self.ui.outputs / "previews" /
                              f"{result['image']['sha256'].split(':')[1]}.binding.json").read_text(encoding="utf-8"))
        return {**result, "frame_report": binding["frame_report"], "camera": binding["camera"]}

    def edit(self, request_id, path, value):
        return self.ui.call("edit", {"request_id": request_id, "expected_revision": self.ui.accepted(),
                                     "set": [{"path": path, "value": value}]})

    def close(self):
        self.ui.close()
        shutil.rmtree(self.dir, ignore_errors=True)


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER} (or its hash differs); render checks not run")
class Framing(unittest.TestCase):
    def assertInside(self, report):
        self.assertEqual([v["view"] for v in report], ["front", "side", "rear", "three-quarter"])
        for view in report:
            self.assertTrue(view["inside_with_margin"], view)
            self.assertLessEqual(view["width_m"] * SETTINGS["framing_margin"], view["frame_width_m"] + 1e-9)
            self.assertLessEqual(view["height_m"] * SETTINGS["framing_margin"], view["frame_height_m"] + 1e-9)

    def test_the_settings_and_their_hash_name_the_corrected_rule(self):
        self.assertIn("framing_rule", SETTINGS)
        self.assertNotEqual(settings_sha256(), C276_SETTINGS_SHA256)

    def test_compact_object_fits_both_image_dimensions(self):
        project = Project(json.loads(CABINET.read_text(encoding="utf-8")), "cabinet")
        try:
            result = project.preview()
            self.assertEqual(result["framing"], "new")
            self.assertInside(result["frame_report"])
            self.assertEqual(result["binding"]["settings_sha256"], settings_sha256())
            record("compact", report=result["frame_report"], camera=result["camera"],
                   keep={"compact-cabinet.png": result["large"]["path"]})
        finally:
            project.close()

    def test_long_panel_fits_both_image_dimensions(self):
        project = Project(long_panel_bundle(), "long-panel")
        try:
            result = project.preview()
            self.assertInside(result["frame_report"])
            record("long-panel", report=result["frame_report"], camera=result["camera"],
                   keep={"long-panel.png": result["large"]["path"]})
        finally:
            project.close()

    def test_an_object_that_grows_gets_a_disclosed_fresh_framing_and_a_smaller_edit_keeps_it(self):
        project = Project(json.loads(CABINET.read_text(encoding="utf-8")), "growing")
        try:
            first = project.preview()
            self.assertEqual(project.edit("taller", "cabinet.height", "1.6[m]")["outcome"], "accepted")
            grown = project.preview()
            self.assertEqual(grown["framing"], "changed")
            self.assertIn("no longer fits", grown["framing_reason"])
            self.assertNotEqual(grown["binding"]["camera_sha256"], first["binding"]["camera_sha256"])
            self.assertInside(grown["frame_report"])
            # A fresh framing fits with exactly the margin, so an edit that does not grow the object keeps it.
            self.assertEqual(project.edit("narrower", "cabinet.width", "0.76[m]")["outcome"], "accepted")
            kept = project.preview()
            self.assertEqual(kept["framing"], "kept")
            self.assertEqual(kept["binding"]["camera_sha256"], grown["binding"]["camera_sha256"])
            self.assertInside(kept["frame_report"])
            for key in ("glb_sha256", "renderer", "settings_sha256", "camera_sha256"):
                self.assertIn(key, kept["binding"])
            self.assertEqual(kept["revision"], project.ui.accepted())
            record("grows", first=first["frame_report"], grown=grown["frame_report"], kept=kept["frame_report"],
                   reason=grown["framing_reason"], keep={"grows-before.png": first["large"]["path"],
                                                        "grows-after.png": grown["large"]["path"]})
        finally:
            project.close()

    def test_parametric_specimen_renders_with_its_import_check(self):
        project = Project(json.loads(WHEEL_TIRE.read_text(encoding="utf-8")), "wheel-tire")
        try:
            result = project.preview()
            self.assertTrue(result["import_check"]["passed"], result["import_check"])
            self.assertInside(result["frame_report"])
            record("wheel-tire", report=result["frame_report"], import_check=result["import_check"],
                   keep={"wheel-tire.png": result["large"]["path"]})
        finally:
            project.close()


if __name__ == "__main__":
    unittest.main()
