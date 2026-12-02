"""C279 TASK-031 (REQ-026): executed cases of the highlight-line diagnostic.

    .venv/bin/python -B -m unittest docs/engineering/stage3-first-shell-c279/checks/test_highlight_view.py

The failure cases (a missing renderer, a renderer whose hash is not the pin, a revision never accepted, an
aborted render) register nothing. With the pinned Blender 5.2.5 beside the clone, one view of C277's curved
panel is rendered, its binding is read, and a later accepted revision makes it stale. The renders that
show the control (the panel's wave) are kept by HIGHLIGHT-CONTROL.json, not by this test.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BLENDER = ROOT.parent / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"
if not BLENDER.exists():   # a worktree under OntoKin-worktrees reaches the clone's neighbour one level higher
    BLENDER = ROOT.parent.parent / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"
PANEL = ROOT / "examples/authoring/curved-panel/bundle.json"


class HighlightCases(unittest.TestCase):
    def setUp(self):
        from ontokin.authoring.interface import AuthoringInterface
        self._dir = tempfile.TemporaryDirectory(prefix="c279-highlight-")
        self.base = Path(self._dir.name)
        self.ui = AuthoringInterface.create_project(self.base / "store", "panel",
                                                    json.loads(PANEL.read_text(encoding="utf-8")), outputs=self.base / "out")
        self.views = self.base / "views"

    def tearDown(self):
        self.ui.close()
        self._dir.cleanup()

    def renderer(self, executable, **options):
        from ontokin.authoring.highlight import HighlightRenderer
        return HighlightRenderer(executable, self.views, **options)

    def assert_nothing_registered(self):
        self.assertFalse(list(self.views.glob("*.png")) if self.views.exists() else [])
        self.assertFalse((self.views / "index.jsonl").exists())

    def test_a_missing_renderer_registers_nothing(self):
        from ontokin.authoring.preview import RenderFailure
        with self.assertRaises(RenderFailure) as caught:
            self.renderer(self.base / "no-blender").render(self.ui, self.ui.accepted())
        self.assertEqual(caught.exception.reason, "executable")
        self.assert_nothing_registered()

    def test_a_renderer_off_its_pin_registers_nothing(self):
        from ontokin.authoring.preview import RenderFailure
        fake = self.base / "fake-blender"
        fake.write_text("#!/bin/sh\nexit 0\n")
        fake.chmod(0o755)
        with self.assertRaises(RenderFailure) as caught:
            self.renderer(fake).render(self.ui, self.ui.accepted())
        self.assertEqual(caught.exception.reason, "executable")
        self.assert_nothing_registered()

    @unittest.skipUnless(BLENDER.exists(), "the pinned Blender 5.2.5 is not beside the clone")
    def test_a_revision_never_accepted_is_refused(self):
        from ontokin.authoring.preview import RenderFailure
        with self.assertRaises(RenderFailure) as caught:
            self.renderer(BLENDER).render(self.ui, "sha256:" + "0" * 64)
        self.assertEqual(caught.exception.reason, "revision")
        self.assert_nothing_registered()

    @unittest.skipUnless(BLENDER.exists(), "the pinned Blender 5.2.5 is not beside the clone")
    def test_an_aborted_render_registers_nothing(self):
        from ontokin.authoring.preview import RenderFailure
        with self.assertRaises(RenderFailure) as caught:
            self.renderer(BLENDER, fault="abort").render(self.ui, self.ui.accepted())
        self.assertEqual(caught.exception.reason, "blender_exit")
        self.assert_nothing_registered()

    @unittest.skipUnless(BLENDER.exists(), "the pinned Blender 5.2.5 is not beside the clone")
    def test_a_view_is_bound_to_its_revision_and_goes_stale(self):
        from ontokin.authoring.preview_settings import HIGHLIGHT_SETTINGS, settings_sha256
        renderer = self.renderer(BLENDER)
        first = self.ui.accepted()
        entry = renderer.render(self.ui, first)
        self.assertEqual(entry["state"], "current")
        self.assertEqual(entry["revision"], first)
        self.assertEqual(entry["settings_sha256"], settings_sha256(HIGHLIGHT_SETTINGS))
        self.assertTrue(entry["renderer"]["executable_sha256"].startswith("sha256:"))
        self.assertEqual(entry["pattern"], HIGHLIGHT_SETTINGS["highlight"])
        self.assertTrue(entry["import_check"]["passed"])
        self.assertTrue((self.views / entry["image"]).is_file())
        raw = (self.views / entry["image"]).read_bytes()
        self.assertIn(b"ontokin-highlight", raw)
        # A later accepted revision makes the view stale.
        edit = self.ui.call("edit", {"request_id": "later", "expected_revision": first,
                                     "set": [{"path": "panel.crown_height", "value": "470[mm]"}]})
        self.assertEqual(edit["outcome"], "accepted", edit)
        self.assertNotEqual(self.ui.accepted(), first)
        self.assertEqual(renderer.state(entry, self.ui.accepted()), "stale")


if __name__ == "__main__":
    unittest.main()
