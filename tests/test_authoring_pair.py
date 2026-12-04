"""C282 TASK-009 (REQ-011): the comparable pair, preview with compare_with (the specification's section A).

These tests run without the pinned renderer: a stand-in replaces only the Blender run (``_run_blender``)
and writes the record and sheets that the studio script writes. They check the request's validation,
the binding of both halves to one camera, that the project's stored framing is neither read nor
changed, that a failure of either half registers nothing, that a request without compare_with sends
the single preview's job unchanged, and that the adapter returns both images, before first. The
executed cases with the pinned Blender are in test_authoring_mcp_cases_exterior.py.
"""
from __future__ import annotations

import base64
import io
import json
from pathlib import Path
import shutil
import struct
import tempfile
import unittest
import zlib

from authoring_support import variant_housing_bundle
from ontokin.authoring.handles import sha256
from ontokin.authoring.interface import AuthoringError, AuthoringInterface, compact
from ontokin.authoring.mcp_server import Server
from ontokin.authoring.preview import Previewer
from ontokin.authoring.preview_settings import SETTINGS, settings_sha256

# The committed settings' hash at the specification's commit (a9e06b9e): a pair renders under the same
# settings, so single previews keep their hash and stay current (C282, INTERFACE-ADDITIONS.md).
SETTINGS_SHA256_BEFORE_C282 = "sha256:475b35626c102f509fe2ee1a593722f73be55197d17746563a3259fcf3b07abd"
SINGLE_JOB_KEYS = {"glb", "output_dir", "settings", "framing", "revision_label", "session_code", "fault"}


def png(width: int, height: int, filler: bytes = b"") -> bytes:
    """A small PNG whose header names the given size (the previewer reads only the header)."""
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"\x00" * 4 + filler)) + chunk(b"IEND", b""))


def report(width: float) -> list:
    return [{"view": v["name"], "width_m": width, "height_m": width / 2, "frame_width_m": 1.0,
             "frame_height_m": 0.75, "inside_with_margin": True} for v in SETTINGS["views"]]


class StandIn(Previewer):
    """The previewer with the Blender run replaced; the record mimics blender_studio.py's."""

    def __init__(self, executable: Path, *, wrong_size: str | None = None):
        super().__init__(executable, expected_sha256=sha256(executable.read_bytes()))
        self.jobs, self.glbs, self.wrong_size = [], [], wrong_size

    def _run_blender(self, job, work):
        self.jobs.append(json.loads(json.dumps(job)))
        self.glbs.append(Path(job["glb"]).read_bytes())
        out = Path(job["output_dir"])
        camera = {"center": [0, 0, 0], "ortho_scale": 1.0, "distance": 4.0, "ground_z": 0.0,
                  "source": "union" if job.get("pair") else "single"}
        check = {"passed": True, "max_coordinate_difference_m": 0.0, "failures": []}
        if job.get("pair"):
            halves = {}
            for role in ("before", "after"):
                size = (10, 10) if role == self.wrong_size else tuple(SETTINGS["compact_pixels"])
                (out / f".{role}-sheet-compact.partial.png").write_bytes(png(*size, role.encode()))
                (out / f".{role}-sheet-large.partial.png").write_bytes(png(*SETTINGS["large_pixels"], role.encode()))
                halves[role] = {"import_check": check, "frame_report": report(0.5 if role == "before" else 0.6),
                                "views": [v["name"] for v in SETTINGS["views"]], "objects_rendered": 3}
            record = {"blender_version": "stand-in", "framing": camera, "framing_state": "pair", "pair": halves}
        else:
            (out / ".sheet-compact.partial.png").write_bytes(png(*SETTINGS["compact_pixels"]))
            (out / ".sheet-large.partial.png").write_bytes(png(*SETTINGS["large_pixels"]))
            record = {"blender_version": "stand-in", "framing": camera, "framing_state": "new", "framing_reason": None,
                      "frame_report": report(0.5), "views": [v["name"] for v in SETTINGS["views"]], "import_check": check}
        (out / ".record.partial.json").write_text(json.dumps(record), encoding="utf-8")
        return 0.0


class Pair(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="c282-pair-"))
        executable = self.dir / "renderer"
        executable.write_bytes(b"stand-in renderer\n")
        self.previewer = StandIn(executable)
        self.ui = AuthoringInterface.create_project(self.dir / "store", "housing", variant_housing_bundle(),
                                                    outputs=self.dir / "out", previewer=self.previewer)
        self.start = self.ui.accepted()
        edited = self.ui.call("edit", {"request_id": "deeper", "expected_revision": self.start,
                                       "set": [{"path": "housing.depth", "value": "190[mm]"}]})
        assert edited["outcome"] == "accepted", edited
        self.previews = self.ui.outputs / "previews"

    def tearDown(self):
        self.ui.close()
        shutil.rmtree(self.dir, ignore_errors=True)

    def registered(self) -> dict:
        names = sorted(p.name for p in self.previews.iterdir()) if self.previews.is_dir() else []
        artifacts = self.ui.outputs / "artifacts"
        images = sorted(p.name for p in artifacts.iterdir() if p.suffix == ".png") if artifacts.is_dir() else []
        glbs = sorted(p.name for p in artifacts.iterdir() if p.suffix == ".glb") if artifacts.is_dir() else []
        index = (self.previews / "index.jsonl").read_text(encoding="utf-8") if "index.jsonl" in names else ""
        return {"names": [n for n in names if not n.startswith("render-")], "images": images, "glbs": glbs,
                "index": index}

    def test_the_settings_hash_is_unchanged(self):
        self.assertEqual(settings_sha256(), SETTINGS_SHA256_BEFORE_C282)

    def test_an_accepted_pair_binds_both_sheets_to_one_camera(self):
        framing = self.previews / "framing.json"
        self.previews.mkdir(parents=True, exist_ok=True)
        framing.write_text('{"stored": "framing of the project"}', encoding="utf-8")
        result = self.ui.call("preview", {"compare_with": self.start})
        self.assertNotIn("error", result, result)
        after = self.ui.accepted()
        pair = result["pair"]
        self.assertEqual((pair["before"]["revision"], pair["after"]["revision"]), (self.start, after))
        self.assertEqual((pair["before"]["state"], pair["after"]["state"]), ("stale", "current"))
        self.assertTrue(pair["same_camera"])
        self.assertEqual(result["revision"], after)
        self.assertEqual(result["image"], pair["after"]["image"])
        self.assertEqual(result["framing"], "pair")
        self.assertEqual(result["binding"]["camera_sha256"], pair["camera_sha256"])
        self.assertEqual(result["binding"]["settings_sha256"], SETTINGS_SHA256_BEFORE_C282)
        for role in ("before", "after"):
            self.assertEqual([v["view"] for v in pair["frame_report"][role]], [v["name"] for v in SETTINGS["views"]])
            self.assertTrue(all(v["inside"] for v in pair["frame_report"][role]))
        # The stored framing was neither read (the job names none) nor changed.
        job = self.previewer.jobs[-1]
        self.assertIsNone(job["framing"])
        self.assertEqual(set(job["pair"]), {"before", "after"})
        self.assertEqual(framing.read_text(encoding="utf-8"), '{"stored": "framing of the project"}')
        bindings = {}
        for role in ("before", "after"):
            digest = pair[role]["image"]["sha256"].split(":", 1)[1]
            bindings[role] = json.loads((self.previews / f"{digest}.binding.json").read_text(encoding="utf-8"))
        self.assertEqual(bindings["before"]["camera"], bindings["after"]["camera"])
        self.assertEqual(bindings["before"]["camera_sha256"], bindings["after"]["camera_sha256"])
        self.assertEqual(bindings["before"]["pair"]["other_revision"], after)
        self.assertEqual(bindings["after"]["pair"]["other_revision"], self.start)
        self.assertEqual(bindings["before"]["pair"]["id"], bindings["after"]["pair"]["id"])
        for role, revision in (("before", self.start), ("after", after)):
            self.assertEqual(bindings[role]["revision"], revision)
            self.assertEqual(bindings[role]["settings_sha256"], SETTINGS_SHA256_BEFORE_C282)
            raw = Path(pair[role]["image"]["path"]).read_bytes()
            self.assertIn(b'"role": "' + role.encode() + b'"', raw)
        self.assertLess(len(compact(result)), 16384)
        again = self.ui.call("preview", {"compare_with": self.start})
        self.assertTrue(again["reused"])
        self.assertEqual(len(self.previewer.jobs), 1)
        self.assertEqual(again["pair"]["before"]["image"], pair["before"]["image"])

    def test_a_revision_the_project_does_not_hold_is_not_found_and_nothing_is_registered(self):
        # Both revisions are checked before either is exported: the start revision's GLB, not yet
        # exported, is not exported by a refused pair (review finding 3).
        before = self.registered()
        self.assertEqual(len(before["glbs"]), 1)
        for arguments in ({"compare_with": "sha256:" + "0" * 64},
                          {"compare_with": self.start, "revision": "sha256:" + "1" * 64}):
            with self.subTest(arguments=arguments):
                result = self.ui.call("preview", arguments)
                self.assertEqual(result["error"]["code"], "not_found", result)
                self.assertEqual(result["error"]["accepted_revision"], self.ui.accepted())
                self.assertEqual(self.registered(), before)
        self.assertEqual(self.previewer.jobs, [])

    def test_an_error_of_the_interface_is_passed_on_unchanged(self):
        def refusing(revision, timeout=None):
            raise AuthoringError("service_error", "The export did not answer.", "Ask the host.")
        self.ui.glb_bytes = refusing
        result = self.ui.call("preview", {"compare_with": self.start})
        self.assertEqual((result["error"]["code"], result["error"]["message"]),
                         ("service_error", "The export did not answer."), result)
        self.assertEqual(self.previewer.jobs, [])

    def test_a_registration_that_fails_part_way_leaves_no_file_of_either_half(self):
        before = self.registered()
        files, written = self.ui.files, []
        original = files.write

        def failing(kind, raw):
            if kind.startswith("preview"):
                if len(written) == 3:  # the before half's two sheets and the after half's first are written
                    raise OSError("disk full")
                written.append(kind)
            return original(kind, raw)
        files.write = failing
        try:
            result = self.ui.call("preview", {"compare_with": self.start})
        finally:
            files.write = original
        self.assertEqual((result["error"]["code"], result["error"]["reason"]), ("render_failed", "output"), result)
        self.assertIn("disk full", result["error"]["message"])
        after = self.registered()
        self.assertEqual({k: v for k, v in after.items() if k != "glbs"}, {k: v for k, v in before.items() if k != "glbs"})
        self.assertEqual(written, ["preview", "preview-large", "preview"])

    def test_invalid_arguments(self):
        for arguments, argument in (({"compare_with": "sha256:short"}, "arguments.compare_with"),
                                    ({"compare_with": self.start, "fresh_framing": True}, "arguments.fresh_framing")):
            with self.subTest(arguments=arguments):
                result = self.ui.call("preview", arguments)
                self.assertEqual((result["error"]["code"], result["error"]["argument"]), ("invalid_arguments", argument))
        self.assertEqual(self.previewer.jobs, [])

    def test_a_failure_of_either_half_registers_neither(self):
        before = self.registered()
        for role in ("before", "after"):
            with self.subTest(role=role):
                self.previewer.wrong_size = role
                result = self.ui.call("preview", {"compare_with": self.start})
                self.assertEqual((result["error"]["code"], result["error"]["reason"]), ("render_failed", "output"))
                # Both revisions exist, so their GLBs are exported; no preview is registered.
                self.assertEqual({k: v for k, v in self.registered().items() if k != "glbs"},
                                 {k: v for k, v in before.items() if k != "glbs"})

    def test_a_single_preview_sends_the_same_job_as_before(self):
        result = self.ui.call("preview", {})
        self.assertNotIn("pair", result)
        self.assertEqual(result["framing"], "new")
        job = self.previewer.jobs[-1]
        self.assertEqual(set(job), SINGLE_JOB_KEYS)
        # The values as a9e06b9e's _render wrote them: the GLB and the output in one fresh work folder,
        # the committed settings, no stored framing yet, the 12-hex label, no session code and no fault.
        work = Path(job["glb"]).parent
        self.assertEqual((work.parent, work.name[:7]), (self.previews.resolve(), "render-"))
        self.assertEqual(job, {"glb": str(work / "scene.glb"), "output_dir": str(work / "out"),
                               "settings": json.loads(json.dumps(SETTINGS)), "framing": None,
                               "revision_label": self.ui.accepted().split(":", 1)[1][:12],
                               "session_code": None, "fault": None})
        glb, _ = self.ui.glb_bytes(self.ui.accepted())
        self.assertEqual(self.previewer.glbs[-1], glb)
        # A later single preview of another revision sends the stored framing, as before.
        stored = json.loads((self.previews / "framing.json").read_text(encoding="utf-8"))
        edited = self.ui.call("edit", {"request_id": "wider", "expected_revision": self.ui.accepted(),
                                       "set": [{"path": "housing.half_width", "value": "62[mm]"}]})
        self.assertEqual(edited["outcome"], "accepted", edited)
        later = self.ui.call("preview", {})
        self.assertNotIn("error", later, later)
        self.assertEqual(self.previewer.jobs[-1]["framing"], stored)
        self.assertEqual(self.previewer.jobs[-1]["revision_label"], self.ui.accepted().split(":", 1)[1][:12])
        self.assertTrue((self.previews / "framing.json").is_file())
        # A pair's halves are never reused as a single preview, and a single preview never as a pair.
        pair = self.ui.call("preview", {"compare_with": self.start})
        self.assertFalse(pair["reused"])
        single = self.ui.call("preview", {})
        self.assertTrue(single["reused"])
        self.assertEqual(single["image"], later["image"])


class AdapterImages(unittest.TestCase):
    """The adapter delivers a pair's two compact sheets as two image items, before first."""

    def test_two_image_items_before_first(self):
        images = {"before": png(4, 3, b"before"), "after": png(4, 3, b"after")}

        class Files:
            @staticmethod
            def read(uri):
                return "image/png", images[uri.rsplit("/", 1)[1]]

        class Interface:
            previewer = None

            def read_uri(self, uri):
                return Files.read(uri)
        server = Server(Interface())
        server._out = io.BytesIO()
        handle = {"state": "ready"}
        result = {"operation": "preview", "image": {**handle, "uri": "x/after"},
                  "pair": {"before": {"image": {**handle, "uri": "x/before"}}, "after": {"image": {**handle, "uri": "x/after"}}}}
        server.finish(1, "preview", result, {"started": 0.0})
        reply = json.loads(server._out.getvalue())
        content = reply["result"]["content"]
        self.assertEqual([item["type"] for item in content], ["text", "image", "image"])
        self.assertEqual([base64.b64decode(item["data"]) for item in content[1:]], [images["before"], images["after"]])
        single = dict(result)
        single.pop("pair")
        server._out = io.BytesIO()
        server.finish(2, "preview", single, {"started": 0.0})
        content = json.loads(server._out.getvalue())["result"]["content"]
        self.assertEqual([item["type"] for item in content], ["text", "image"])
        self.assertEqual(base64.b64decode(content[1]["data"]), images["after"])


if __name__ == "__main__":
    unittest.main()
