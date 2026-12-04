"""C282 TASK-022 (REQ-007): the exterior's material subset in Blender and in the web GLB view.

The swatch set (examples/authoring/exterior-material-set, written by checks/swatch_source.py) holds one
swatch for each material of the documented subset: paint, glass, lamp-clear, lamp-red, rubber and chrome.
Under DEC-006 no material kind is added: every one is opaque, with the three factors of C277's kind. The set
is created through the concise interface. Its preview is rendered with the pinned Blender 5.2.5 under the
committed studio settings, and the image's binding names the revision, the GLB, the renderer and the
settings. The same GLB is read by the Three.js loader of the visual-verification profile (C277's
verify_three.mjs), whose material factors must equal the subset's, and shown in the repository's offline web
viewer (C277's view_material_set.mjs), whose screenshot is kept. The images are looked at by a person; this
test checks what can be checked. When ``C282_SWATCH_OUT`` names a directory, the observations and the images
are written there. This is C282's own copy of C277's test; C277's file and its two scripts keep their bytes.

Needs the pinned Blender, Node 22 (``C277_NODE``, default the Homebrew keg) and the profile's packages
(``ONTOKIN_TOOLS``, default tools/).
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))
from authoring_support import sha256  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface  # noqa: E402
from ontokin.authoring.preview import Previewer  # noqa: E402
from ontokin.authoring.preview_settings import RENDERER, settings_sha256  # noqa: E402

BUNDLE = ROOT / "examples/authoring/exterior-material-set/bundle.json"
C277 = ROOT / "docs/engineering/stage2-geometry-c277/checks"
EXPECTED = {"paint": {"color": [0.1, 0.22, 0.42, 1.0], "metalness": 0.0, "roughness": 0.35},
            "glass": {"color": [0.04, 0.06, 0.08, 1.0], "metalness": 0.0, "roughness": 0.05},
            "lamp-clear": {"color": [0.92, 0.92, 0.86, 1.0], "metalness": 0.0, "roughness": 0.1},
            "lamp-red": {"color": [0.7, 0.05, 0.04, 1.0], "metalness": 0.0, "roughness": 0.15},
            "rubber": {"color": [0.05, 0.05, 0.05, 1.0], "metalness": 0.0, "roughness": 0.9},
            "chrome": {"color": [0.9, 0.9, 0.92, 1.0], "metalness": 1.0, "roughness": 0.15}}


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
NODE = Path(os.environ.get("C277_NODE") or "/opt/homebrew/opt/node@22/bin/node")
TOOLS = Path(os.environ.get("ONTOKIN_TOOLS") or ROOT / "tools")
AVAILABLE = (BLENDER.is_file() and sha256(BLENDER.read_bytes()) == RENDERER["executable_sha256"]
             and NODE.is_file() and (TOOLS / "node_modules/three").is_dir())
OUT = os.environ.get("C282_SWATCH_OUT")


@unittest.skipUnless(AVAILABLE, "needs the pinned Blender 5.2.5, Node 22 and the visual-verification packages")
class Swatches(unittest.TestCase):
    def test_blender_and_the_web_view_receive_the_same_factors(self):
        work = Path(tempfile.mkdtemp(prefix="c282-swatches-"))
        out = Path(OUT) if OUT else work / "kept"
        out.mkdir(parents=True, exist_ok=True)
        ui = AuthoringInterface.create_project(work / "store.sqlite3", "exterior-material-set",
                                               json.loads(BUNDLE.read_text(encoding="utf-8")),
                                               outputs=work / "out", previewer=Previewer(BLENDER))
        try:
            preview = ui.call("preview", {})
            self.assertNotIn("error", preview, preview)
            glb_handle = ui.call("artifact", {"kind": "glb"})["handle"]
            glb = Path(glb_handle["path"])
            binding = preview["binding"]
            self.assertEqual(binding["glb_sha256"], glb_handle["sha256"])
            self.assertEqual(binding["settings_sha256"], settings_sha256())
            self.assertTrue(binding["renderer"]["version"].startswith(RENDERER["version"]), binding["renderer"])
            self.assertEqual(preview["state"], "current")
            self.assertTrue(preview["import_check"]["passed"])
            shutil.copyfile(glb, out / "exterior-material-set.glb")
            shutil.copyfile(preview["large"]["path"], out / "blender-preview-large.png")
            shutil.copyfile(preview["image"]["path"], out / "blender-preview.png")
            three = subprocess.run([str(NODE), str(C277 / "verify_three.mjs"), str(glb)], cwd=TOOLS,
                                   capture_output=True, text=True, env={**os.environ, "ONTOKIN_TOOLS": str(TOOLS)})
            self.assertEqual(three.returncode, 0, three.stderr[-2000:])
            reading = json.loads(three.stdout.splitlines()[-1])
            self.assertEqual(reading["errors"], 0)
            factors = {m["material"]["name"]: {k: m["material"][k] for k in ("color", "metalness", "roughness")}
                       for m in reading["meshes"]}
            self.assertEqual(set(factors), set(EXPECTED))
            for name, expected in EXPECTED.items():
                got = factors[name]
                self.assertEqual([round(c, 6) for c in got["color"]] + [1.0], expected["color"], name)
                self.assertAlmostEqual(got["metalness"], expected["metalness"], places=6)
                self.assertAlmostEqual(got["roughness"], expected["roughness"], places=6)
            web = subprocess.run([str(NODE), str(C277 / "view_material_set.mjs"), str(glb), str(out / "web-view.png")],
                                 cwd=ROOT, capture_output=True, text=True, env={**os.environ, "ONTOKIN_TOOLS": str(TOOLS)})
            self.assertEqual(web.returncode, 0, web.stderr[-2000:])
            view = json.loads(web.stdout.splitlines()[-1])
            self.assertEqual(view["page_errors"], [])
            self.assertEqual("sha256:" + view["glb_sha256"], glb_handle["sha256"])
            record = {"revision": preview["revision"], "glb_sha256": glb_handle["sha256"], "binding": binding,
                      "framing": preview["framing"], "import_check": preview["import_check"],
                      "blender_images": {"compact": preview["image"]["sha256"], "large": preview["large"]["sha256"]},
                      "three_js": {"revision": reading.get("three_revision"), "validator_version": reading.get("validator_version"),
                                   "factors": factors, "validator_errors": reading["errors"]},
                      "web_view": view}
            (out / "exterior-material-set.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        finally:
            ui.close()
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
