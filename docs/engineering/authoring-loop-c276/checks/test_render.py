"""C276 render checks that need the pinned Blender 5.2.5 (TASK-021 to TASK-025).

Not part of the routine driver's unit step: run by tools/check_authoring.py and the scope's checks.
When the pinned executable is absent every test is skipped and says so. When ``C276_RENDER_OUT``
names a directory, the observations are appended to ``render-checks.jsonl`` there, for the
scope's evidence. Pillow (from the python-verification lock) reads pixels; the product does not.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))
from authoring_support import N1_VALUE, TARGET, V1_VALUE, Project, frozen_bundle, sha256  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface, compact  # noqa: E402
from ontokin.authoring.mcp_client import StdioClient  # noqa: E402
from ontokin.authoring.preview import Previewer, isolated_environment, png_size  # noqa: E402
from ontokin.authoring.preview_settings import RENDERER, SETTINGS  # noqa: E402


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local" / "tools" / "blender-5.2.5-macos-arm64" / "Blender.app" / "Contents" / "MacOS" / "Blender"


BLENDER = Path(os.environ.get("C276_BLENDER") or pinned_blender())
AVAILABLE = BLENDER.is_file() and sha256(BLENDER.read_bytes()) == RENDERER["executable_sha256"]
OUT = os.environ.get("C276_RENDER_OUT")


def record(check: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "render-checks.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"check": check, **observed}, ensure_ascii=False, default=str) + "\n")
        for key in ("keep",):
            for name, path in (observed.get(key) or {}).items():
                shutil.copyfile(path, Path(OUT) / name)


def blue_extent(path: Path, quadrant: int, band: tuple[float, float], half: str) -> int:
    """Width in pixels of the finger-blue pixels in one view of a large sheet, inside a row band."""
    from PIL import Image
    image = Image.open(path).convert("RGB")
    vw, vh = SETTINGS["view_pixels"]
    row, col = divmod(quadrant, 2)
    view = image.crop((col * vw, row * vh, (col + 1) * vw, (row + 1) * vh))
    x0, x1 = (0, vw // 2) if half == "left" else (vw // 2, vw)
    y0, y1 = int(band[0] * vh), int(band[1] * vh)
    xs = [x for y in range(y0, y1) for x in range(x0, x1)
          if (lambda p: p[2] > p[0] + 40 and p[2] > 110)(view.getpixel((x, y)))]
    return (max(xs) - min(xs) + 1) if xs else 0


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER} (or its hash differs); render checks not run")
class RenderChecks(unittest.TestCase):
    def project(self, **options):
        return Project(previewer=Previewer(BLENDER, **options))

    def test_contact_sheet_of_four_labelled_views_bound_to_its_inputs(self):
        with self.project(session_code="T3ST") as project:
            started = time.monotonic()
            result = project.call("preview", {})
            seconds = round(time.monotonic() - started, 2)
            self.assertNotIn("error", result, result.get("error"))
            image, large = result["image"], result["large"]
            raw = Path(image["path"]).read_bytes()
            self.assertEqual(png_size(raw), tuple(SETTINGS["compact_pixels"]))
            self.assertLessEqual(len(raw), SETTINGS["compact_max_bytes"])
            self.assertEqual(png_size(Path(large["path"]).read_bytes()), tuple(SETTINGS["large_pixels"]))
            self.assertEqual(result["views"], ["front", "side", "rear", "three-quarter"])
            self.assertEqual((result["revision"], result["state"]), (project.accepted(), "current"))
            glb, _ = project.interface.glb_bytes(result["revision"])
            self.assertEqual(result["binding"]["glb_sha256"], "sha256:" + sha256(glb))
            self.assertIn(b"tEXtontokin-preview", raw)
            self.assertNotIn("T3ST", json.dumps(result))
            self.assertTrue(result["import_check"]["passed"])
            record("contact-sheet", seconds=seconds, compact_bytes=len(raw), large_bytes=large["bytes"],
                   views=result["views"], binding=result["binding"], keep={"rack-start-compact.png": image["path"]})

    def test_two_renders_of_one_revision_have_the_same_camera_and_dimensions(self):
        results = []
        for _ in range(2):
            with self.project() as project:
                result = project.call("preview", {})
                binding = json.loads((project.interface.outputs / "previews" /
                                      f"{result['image']['sha256'].split(':')[1]}.binding.json").read_text())
                results.append((binding["camera"], result["image"]["sha256"], result["large"]["sha256"],
                                png_size(Path(result["image"]["path"]).read_bytes())))
        self.assertEqual(results[0][0], results[1][0])
        self.assertEqual(results[0][3], results[1][3])
        record("determinism", same_camera=True, same_dimensions=True,
               compact_bytes_identical=results[0][1] == results[1][1], large_bytes_identical=results[0][2] == results[1][2])

    def test_framing_is_kept_and_a_one_length_change_is_visible_in_pixels(self):
        with self.project() as project:
            before = project.call("preview", {})
            edited = project.edit("v1", V1_VALUE)
            after = project.call("preview", {})
            self.assertEqual((before["framing"], after["framing"]), ("new", "kept"))
            self.assertEqual(before["binding"]["camera_sha256"], after["binding"]["camera_sha256"])
            self.assertNotEqual(before["revision"], after["revision"])
            # Front view (quadrant 0): the first rack is in the left half; its middle finger is in the middle band.
            widths = [blue_extent(Path(r["large"]["path"]), 0, (0.45, 0.55), "left") for r in (before, after)]
            self.assertGreaterEqual(widths[1] - widths[0], 10, widths)
            stale = project.call("preview", {"revision": before["revision"]})
            self.assertEqual((stale["state"], stale["revision"]), ("stale", before["revision"]))
            self.assertEqual(stale["accepted_revision"], edited["accepted_revision"])
            fresh = project.call("preview", {"fresh_framing": True})
            self.assertEqual(fresh["framing"], "fresh")
            record("framing-control", revisions=[before["revision"], after["revision"]],
                   camera_sha256=before["binding"]["camera_sha256"], framing=[before["framing"], after["framing"]],
                   middle_finger_width_px=widths, difference_px=widths[1] - widths[0],
                   expected_px=round(0.1 / json.loads((project.interface.outputs / "previews" / "framing.json").read_text())["ortho_scale"] * SETTINGS["view_pixels"][0], 1),
                   stale_request_state=stale["state"], fresh_framing=fresh["framing"],
                   keep={"rack-before-large.png": before["large"]["path"], "rack-after-large.png": after["large"]["path"],
                         "rack-before-compact.png": before["image"]["path"], "rack-after-compact.png": after["image"]["path"]})

    def test_after_a_failed_render_the_earlier_image_keeps_its_own_revision_and_state(self):
        with self.project() as project:
            first = project.call("preview", {})
            project.edit("v1", V1_VALUE)
            project.call("artifact", {"kind": "glb"})
            project.interface.previewer.render_timeout = 2
            failed = project.call("preview", {})
            self.assertEqual((failed["error"]["code"], failed["error"]["reason"]), ("render_failed", "timeout"))
            latest = failed["error"]["latest_preview"]
            self.assertEqual((latest["revision"], latest["state"]), (first["revision"], "stale"))
            self.assertNotEqual(latest["revision"], project.accepted())
            index = (project.interface.outputs / "previews" / "index.jsonl").read_text().splitlines()
            self.assertEqual(len(index), 1)
            record("failed-render-earlier-image", error_code=failed["error"]["code"], reason=failed["error"]["reason"],
                   latest_preview=latest, previews_registered=len(index))

    def test_a_cancel_with_nothing_running_does_not_refuse_the_next_preview(self):
        # Review 1, O3: a cancel belongs to the request it was sent for.
        with self.project() as project:
            self.assertFalse(project.interface.previewer.cancel())
            result = project.call("preview", {})
            self.assertNotIn("error", result, result.get("error"))
            record("stray-cancel-then-preview", preview_state=result["state"])

    def test_a_candidate_revision_is_never_rendered(self):
        with self.project() as project:
            refused = project.edit("n1", N1_VALUE)
            before = project.snapshot()
            result = project.call("preview", {"revision": refused["candidate_revision"]})
            self.assertEqual(result["error"]["code"], "not_found")
            self.assertEqual(project.snapshot(), before)
            self.assertFalse((project.interface.outputs / "previews" / "index.jsonl").exists())
            record("candidate-refused", code=result["error"]["code"])

    def test_the_import_check_fails_on_a_moved_vertex(self):
        with self.project() as project:
            glb, _ = project.interface.glb_bytes(project.accepted())
        with tempfile.TemporaryDirectory() as temporary:
            work = Path(temporary)
            (work / "delivered.glb").write_bytes(glb)
            moved = bytearray(glb)
            json_length = struct.unpack_from("<I", glb, 12)[0]
            document = json.loads(glb[20:20 + json_length])
            accessor = document["accessors"][document["meshes"][0]["primitives"][0]["attributes"]["POSITION"]]
            view = document["bufferViews"][accessor["bufferView"]]
            offset = 20 + json_length + 8 + view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            value = struct.unpack_from("<f", moved, offset)[0]
            struct.pack_into("<f", moved, offset, value + 0.001)
            (work / "moved.glb").write_bytes(bytes(moved))
            for label, glb_name, expect in (("delivered", "delivered.glb", 0), ("moved-vertex", "moved.glb", 1)):
                out = work / label
                out.mkdir()
                job = {"glb": str(work / glb_name), "reference_glb": str(work / "delivered.glb"), "output_dir": str(out),
                       "settings": {**SETTINGS, "views": SETTINGS["views"][:1]}, "framing": None,
                       "revision_label": "control", "session_code": None}
                (out / "job.json").write_text(json.dumps(job), encoding="utf-8")
                run = subprocess.run([str(BLENDER), *RENDERER["flags"], "--python",
                                      str(ROOT / "ontokin/authoring/blender_studio.py"), "--", str(out / "job.json")],
                                     env=isolated_environment(work / f"iso-{label}"), capture_output=True, timeout=300)
                self.assertEqual(run.returncode, expect, run.stdout[-800:])
                check = json.loads((out / ".record.partial.json").read_text())["import_check"]
                self.assertEqual(check["passed"], expect == 0)
                record("import-" + label, exit_status=run.returncode, passed=check["passed"],
                       max_coordinate_difference_m=check["max_coordinate_difference_m"],
                       failures=check["failures"][:3], objects_checked=check["objects_checked"],
                       normals=check["normals"])


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER}; adapter preview not run")
class AdapterPreviewCase(unittest.TestCase):
    def test_the_specifications_preview_example_returns_image_content(self):
        import base64
        import re
        text = (ROOT / "docs/engineering/authoring-interface/SPECIFICATION.md").read_text(encoding="utf-8")
        example = json.loads(re.search(r"Example `preview`:\n\n```json\n(.*?)\n```", text, re.S).group(1))
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            AuthoringInterface.create_project(base / "store", "rack", frozen_bundle(), outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="rack", outputs=base / "out",
                                       extra=["--blender", str(BLENDER), "--session-code", "ZX81"],
                                       env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"}, cwd=ROOT)
            try:
                client.initialize()
                result = client.tool(example["operation"], example["arguments"])
                self.assertFalse(result["is_error"], result["structured"])
                images = [c for c in result["content"] if c["type"] == "image"]
                self.assertEqual(len(images), 1)
                self.assertEqual(images[0]["mimeType"], "image/png")
                raw = base64.b64decode(images[0]["data"])
                self.assertEqual(png_size(raw), tuple(SETTINGS["compact_pixels"]))
                self.assertLessEqual(len(raw), SETTINGS["compact_max_bytes"])
                self.assertEqual("sha256:" + sha256(raw), result["structured"]["image"]["sha256"])
                texts = [c["text"] for c in result["content"] if c["type"] == "text"]
                self.assertFalse(any("ZX81" in t for t in texts))
                self.assertNotIn("ZX81", json.dumps(result["structured"]))
                record("adapter-preview", image_bytes=len(raw), envelope_bytes=len(result["envelope"]),
                       result_bytes=len(compact(result["structured"])), pixels=list(png_size(raw)),
                       session_code_in_text=False)
            finally:
                client.close()


@unittest.skipUnless(AVAILABLE, f"the pinned Blender 5.2.5 is not at {BLENDER}; render failure cases not run")
class RenderFailureCases(unittest.TestCase):
    """The four failure cases through the adapter's entry point (REQ-025)."""

    def run_case(self, label: str, extra: list[str], *, cancel: bool = False, prepare_glb: bool = True) -> dict:
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            AuthoringInterface.create_project(base / "store", "rack", frozen_bundle(), outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="rack", outputs=base / "out", extra=extra,
                                       env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"}, cwd=ROOT)
            try:
                client.initialize()
                accepted = client.tool("state", {})["structured"]["accepted_revision"]
                if prepare_glb:
                    client.tool("artifact", {"kind": "glb"})
                reply, _ = client.request("resources/list")
                resources_before = sorted(r["uri"] for r in reply["result"]["resources"])
                if cancel:
                    client.send({"jsonrpc": "2.0", "id": 700, "method": "tools/call",
                                 "params": {"name": "preview", "arguments": {}}})
                    time.sleep(4)
                    client.send({"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": 700}})
                    time.sleep(2)
                    ping, _ = client.request("ping")
                    answered = any(m.get("id") == 700 for m in client.unsolicited)
                    structured = {"cancelled": True, "response_for_cancelled_id": answered}
                else:
                    result = client.tool("preview", {})
                    structured = result["structured"]
                    self.assertTrue(result["is_error"])
                    self.assertIn("next", structured["error"])
                reply, _ = client.request("resources/list")
                resources_after = sorted(r["uri"] for r in reply["result"]["resources"])
                state = client.tool("state", {})["structured"]
                leftovers = [p.name for p in (base / "out" / "previews").glob("render-*")] if (base / "out" / "previews").exists() else []
                self.assertEqual(state["accepted_revision"], accepted)
                self.assertEqual(resources_after, resources_before)
                self.assertFalse(any("/preview" in uri for uri in resources_after))
                self.assertEqual(leftovers, [])
                observed = {"error": structured.get("error"), "accepted_unchanged": True,
                            "resources_unchanged": True, "no_partial_files": True,
                            "latest_preview_in_state": state.get("latest_preview"), **({"cancel": structured} if cancel else {})}
                record("render-failure-" + label, **observed)
                return structured
            finally:
                client.close()

    def test_missing_executable(self):
        structured = self.run_case("missing-executable", ["--blender", "/nonexistent/Blender"], prepare_glb=False)
        self.assertEqual(structured["error"]["code"], "renderer_unavailable")

    def test_wrong_executable(self):
        structured = self.run_case("wrong-executable", ["--blender", "/usr/bin/true"], prepare_glb=False)
        self.assertEqual(structured["error"]["code"], "renderer_unavailable")

    def test_script_abort(self):
        structured = self.run_case("script-abort", ["--blender", str(BLENDER), "--render-fault", "abort"])
        self.assertEqual((structured["error"]["code"], structured["error"]["reason"]), ("render_failed", "blender_exit"))

    def test_time_limit(self):
        structured = self.run_case("time-limit", ["--blender", str(BLENDER), "--render-timeout", "3"])
        self.assertEqual((structured["error"]["code"], structured["error"]["reason"]), ("render_failed", "timeout"))

    def test_cancelled_render(self):
        structured = self.run_case("cancelled", ["--blender", str(BLENDER)], cancel=True)
        self.assertFalse(structured["response_for_cancelled_id"])


if __name__ == "__main__":
    unittest.main()
