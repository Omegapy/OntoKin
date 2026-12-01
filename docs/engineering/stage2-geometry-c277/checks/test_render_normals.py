"""C277 TASK-038 (REQ-018): imported normals compared by face and corner correspondence, with controls.

The render path's import check (ontokin/authoring/blender_studio.py) compares each corner normal
that the pinned Blender 5.2.5 imported with the GLB's NORMAL of the same triangle corner, where the
importer keeps the triangle and corner order, and fails a parametric GLB whose largest angle exceeds
the settings' tolerance (T10, 0.1 degrees). For each specimen the delivered GLB is imported and must
pass by correspondence. The controls import a GLB in which one corner normal at a seam, or at a
sharp edge, is turned by 1 degree, and compare it with the delivered GLB: the check must fail. No
modifier, merge or normal recalculation is applied, as the studio's own test states.

When ``C277_NORMALS_OUT`` names a directory, the observations are appended to ``normals.jsonl``.
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))
from authoring_support import sha256  # noqa: E402
from ontokin.authoring.preview import isolated_environment  # noqa: E402
from ontokin.authoring.preview_settings import RENDERER, SETTINGS  # noqa: E402

SPECIMENS = ("wheel-tire", "curved-panel", "instrument-housing")


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
AVAILABLE = BLENDER.is_file() and sha256(BLENDER.read_bytes()) == RENDERER["executable_sha256"]
OUT = os.environ.get("C277_NORMALS_OUT")


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "normals.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False) + "\n")


def deliver(name: str) -> bytes:
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb
    bundle = load_bundle(json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8")))
    compiler = program_runtime.compile_program(bundle, profile="parametric-0.1")
    return build_glb(compiler, program_revision=bundle.program_revision, entry_sha256=bundle.entry.revision)[0]


def turned(glb: bytes, kind: str) -> tuple[bytes, dict]:
    """The GLB with one corner normal of the first object's first region on a curve of ``kind`` turned by 1 degree."""
    length = struct.unpack_from("<I", glb, 12)[0]
    document = json.loads(glb[20:20 + length])
    entry = document["extras"]["ontokin"]["objects"][0]
    curve = next(c for c in entry["curves"] if c["kind"] == kind)
    on = curve["on"][0]
    region = next(r for r in entry["regions"] if r["name"] == on["region"])
    node = next(n for n in document["nodes"] if n.get("name") == entry["path"])
    primitive = document["meshes"][node["mesh"]]["primitives"][region["primitive"]]
    accessor = document["accessors"][primitive["attributes"]["NORMAL"]]
    view = document["bufferViews"][accessor["bufferView"]]
    vertex = on["vertices"][len(on["vertices"]) // 2]
    offset = 20 + length + 8 + view.get("byteOffset", 0) + accessor.get("byteOffset", 0) + 12 * vertex
    data = bytearray(glb)
    x, y, z = struct.unpack_from("<3f", data, offset)
    a = math.radians(1.0)
    struct.pack_into("<3f", data, offset, x * math.cos(a) - z * math.sin(a), y, x * math.sin(a) + z * math.cos(a))
    return bytes(data), {"object": entry["path"], "curve": curve["name"], "vertex": vertex}


def run_studio(work: Path, label: str, glb: Path, reference: Path) -> tuple[int, dict]:
    out = work / label
    out.mkdir()
    job = {"glb": str(glb), "reference_glb": str(reference), "output_dir": str(out),
           "settings": {**SETTINGS, "views": SETTINGS["views"][:1]}, "framing": None,
           "revision_label": "normals", "session_code": None}
    (out / "job.json").write_text(json.dumps(job), encoding="utf-8")
    run = subprocess.run([str(BLENDER), *RENDERER["flags"], "--python", str(ROOT / "ontokin/authoring/blender_studio.py"),
                          "--", str(out / "job.json")], env=isolated_environment(work / f"iso-{label}"),
                         capture_output=True, timeout=300)
    return run.returncode, json.loads((out / ".record.partial.json").read_text(encoding="utf-8"))["import_check"]


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER}")
class RenderNormals(unittest.TestCase):
    def test_each_specimen_passes_by_correspondence(self):
        with tempfile.TemporaryDirectory(prefix="c277-normals-") as temporary:
            work = Path(temporary)
            for name in SPECIMENS:
                with self.subTest(name):
                    path = work / f"{name}.glb"
                    path.write_bytes(deliver(name))
                    code, check = run_studio(work, name, path, path)
                    normals = check["normals"]
                    self.assertEqual(code, 0, check["failures"])
                    self.assertTrue(check["passed"])
                    self.assertTrue(normals["correspondence"], normals)
                    self.assertTrue(normals["enforced"])
                    self.assertLessEqual(normals["max_angle_deg"], SETTINGS["normal_check"]["tolerance_deg"])
                    record(name, passed=check["passed"], normals=normals,
                           objects=[{k: d[k] for k in ("object", "max_normal_angle_deg")} for d in check["detail"]])

    def test_controls_a_normal_turned_at_a_seam_or_a_sharp_edge_fails(self):
        with tempfile.TemporaryDirectory(prefix="c277-normals-control-") as temporary:
            work = Path(temporary)
            delivered = work / "delivered.glb"
            delivered.write_bytes(deliver("wheel-tire"))
            for kind in ("seam", "sharp_edge"):
                with self.subTest(kind):
                    data, where = turned(delivered.read_bytes(), kind)
                    changed = work / f"turned-{kind}.glb"
                    changed.write_bytes(data)
                    code, check = run_studio(work, f"control-{kind}", changed, delivered)
                    self.assertEqual(code, 1)
                    self.assertFalse(check["passed"])
                    self.assertTrue(any("corner normal differs" in f for f in check["failures"]), check["failures"])
                    record(f"control-{kind}", where=where, exit_status=code, passed=check["passed"],
                           max_angle_deg=check["normals"]["max_angle_deg"], failures=check["failures"][:2])


if __name__ == "__main__":
    unittest.main()
