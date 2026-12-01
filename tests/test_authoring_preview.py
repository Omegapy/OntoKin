"""C276 TASK-021/022: the preview's request validation, settings and failures without a renderer.

The tests that need the pinned Blender live in docs/engineering/authoring-loop-c276/checks/ and run
in the focused subset and the scope's checks, not in the routine driver's unit step.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
import stat
import struct
import tempfile
import unittest
import zlib

from authoring_support import ROOT, V1_VALUE, Project
from ontokin.authoring import preview as preview_module
from ontokin.authoring.interface import compact
from ontokin.authoring.preview import Previewer, png_size, with_text_chunk
from ontokin.authoring.preview_settings import RENDERER, SETTINGS, settings_sha256

STUDIO = ROOT / "ontokin/authoring/blender_studio.py"


def tiny_png() -> bytes:
    raw = b"\x00\x00\x00\x00"
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


class RequestTests(unittest.TestCase):
    def test_a_request_can_name_only_a_revision_and_a_fresh_framing(self):
        with Project() as project:
            for arguments, argument in (({"script": "import os"}, "arguments.script"),
                                        ({"path": "/tmp/x.glb"}, "arguments.path"),
                                        ({"args": ["--python-expr", "1"]}, "arguments.args"),
                                        ({"fresh_framing": "yes"}, "arguments.fresh_framing")):
                result = project.call("preview", arguments)
                self.assertEqual((result["error"]["code"], result["error"]["argument"]), ("invalid_arguments", argument))

    def test_without_a_renderer_preview_is_unavailable_and_nothing_changes(self):
        with Project() as project:
            before = project.snapshot()
            result = project.call("preview", {})
            self.assertEqual(result["error"]["code"], "renderer_unavailable")
            self.assertEqual(project.snapshot(), before)

    def test_a_missing_or_wrong_executable_is_refused_before_any_render(self):
        with tempfile.TemporaryDirectory() as temporary:
            wrong = Path(temporary) / "Blender"
            wrong.write_bytes(b"#!/bin/sh\nexit 0\n")
            wrong.chmod(wrong.stat().st_mode | stat.S_IEXEC)
            for executable in (Path(temporary) / "missing", wrong):
                with Project(previewer=Previewer(executable)) as project:
                    before = project.snapshot()
                    result = project.call("preview", {})
                    self.assertEqual(result["error"]["code"], "renderer_unavailable")
                    self.assertIn("next", result["error"])
                    self.assertEqual(project.snapshot(), before)
                    self.assertFalse((project.interface.outputs / "previews" / "index.jsonl").exists())

    def test_an_image_made_under_other_settings_is_not_current(self):
        # C277, REQ-030: previews made before the framing change stay bound to their settings.
        with Project() as project:
            previews = project.interface.outputs / "previews"
            previews.mkdir(parents=True, exist_ok=True)
            entry = {"revision": project.accepted(), "settings_sha256": "sha256:" + "0" * 64}
            (previews / "index.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")
            latest = Previewer(Path("/nonexistent")).latest_summary(project.interface, project.accepted())
            self.assertEqual((latest["revision"], latest["state"]), (project.accepted(), "stale"))
            self.assertEqual(latest["settings_sha256"], entry["settings_sha256"])
            entry["settings_sha256"] = settings_sha256()
            (previews / "index.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")
            latest = Previewer(Path("/nonexistent")).latest_summary(project.interface, project.accepted())
            self.assertEqual(latest["state"], "current")

    def test_no_edit_result_and_no_card_carries_an_image(self):
        with Project() as project:
            for result in (project.call("card"), project.edit("v1", V1_VALUE), project.call("state")):
                text = compact(result).decode("utf-8")
                self.assertNotIn("image/png", text)
                self.assertNotIn("iVBOR", text)


class SettingsTests(unittest.TestCase):
    def test_settings_declare_the_studio_views_bounds_and_material_realization(self):
        self.assertEqual([v["name"] for v in SETTINGS["views"]], ["front", "side", "rear", "three-quarter"])
        self.assertEqual(SETTINGS["compact_pixels"], [1024, 768])
        self.assertEqual(SETTINGS["compact_max_bytes"], 524288)
        self.assertEqual(SETTINGS["import_tolerance_m"], 0.000001)
        self.assertEqual(SETTINGS["render_timeout_s"], 180)
        self.assertEqual(SETTINGS["large_pixels"], [2 * SETTINGS["compact_pixels"][0], 2 * SETTINGS["compact_pixels"][1]])
        self.assertIn("No modifier", SETTINGS["material_realization"])
        self.assertTrue(settings_sha256().startswith("sha256:"))
        self.assertEqual(RENDERER["version"], "5.2.5")
        record = json.loads((ROOT / RENDERER["record"]).read_text(encoding="utf-8"))
        self.assertEqual(record["executable"]["sha256"], RENDERER["executable_sha256"])

    def test_the_studio_script_applies_no_mesh_edit(self):
        text = STUDIO.read_text(encoding="utf-8")
        for forbidden in ("modifier_add", "remove_doubles", "merge_by_distance", "normals_make_consistent",
                          "shade_smooth", "shade_flat", "bmesh", "transform_apply", "mesh.validate", "update(calc_edges"):
            self.assertNotIn(forbidden, text)
        self.assertIn("merge_vertices=False", text)
        tree = ast.parse(text)
        imported = {alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
        imported |= {node.module.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}
        self.assertNotIn("ontokin", imported)

    def test_png_helpers(self):
        raw = tiny_png()
        self.assertEqual(png_size(raw), (1, 1))
        tagged = with_text_chunk(raw, "ontokin-preview", '{"a":1}')
        self.assertIn(b"tEXtontokin-preview\x00{\"a\":1}", tagged)
        self.assertTrue(tagged.endswith(raw[-12:]))
        self.assertEqual(png_size(tagged), (1, 1))

    def test_the_isolated_environment_holds_no_user_configuration(self):
        with tempfile.TemporaryDirectory() as temporary:
            env = preview_module.isolated_environment(Path(temporary))
            self.assertEqual(env["PATH"], "/usr/bin:/bin")
            for key in ("HOME", "BLENDER_USER_CONFIG", "BLENDER_USER_SCRIPTS"):
                self.assertTrue(env[key].startswith(temporary))


if __name__ == "__main__":
    unittest.main()
