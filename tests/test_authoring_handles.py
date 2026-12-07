"""C276 TASK-016: artifacts are delivered as handles (REQ-016)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import threading
import unittest

from authoring_support import ROOT, V1_VALUE, Project, agent02_v1, sha256
from ontokin.authoring.interface import compact

HANDLE_FIELDS = {"kind", "uri", "path", "revision", "sha256", "media_type", "bytes", "state"}


class HandleTests(unittest.TestCase):
    def test_glb_handle_names_its_bytes_and_they_match(self):
        with Project() as project:
            result = project.call("artifact", {"kind": "glb"})
            handle = result["handle"]
            self.assertEqual(set(handle), HANDLE_FIELDS)
            self.assertEqual((handle["state"], handle["revision"], handle["media_type"]),
                             ("ready", project.accepted(), "model/gltf-binary"))
            raw = Path(handle["path"]).read_bytes()
            self.assertEqual(len(raw), handle["bytes"])
            self.assertEqual("sha256:" + sha256(raw), handle["sha256"])
            media, through_uri = project.interface.read_uri(handle["uri"])
            self.assertEqual((media, through_uri), ("model/gltf-binary", raw))
            self.assertNotIn("data_base64", compact(result).decode("utf-8"))

    def test_the_handles_bytes_equal_the_agent02_artifact_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            reference = agent02_v1(Path(temporary) / "store")
        with Project() as project:
            edited = project.edit("v1", V1_VALUE, detail=True)  # C286, section D6: handles on request
            self.assertEqual(sha256(Path(edited["handles"]["glb"]["path"]).read_bytes()), sha256(reference["glb"]))

    def test_the_historical_chunked_retrieval_returns_the_base_revisions_bytes(self):
        measured = json.loads((ROOT / "docs/engineering/authoring-loop-c276/evidence/MEASURES.json").read_text(encoding="utf-8"))
        base_run = next(run for run in measured["runs"] if run["label"].startswith("base"))
        with tempfile.TemporaryDirectory() as temporary:
            reference = agent02_v1(Path(temporary) / "store")
        self.assertEqual(sha256(reference["glb"]), base_run["result"]["glb"]["sha256"])
        self.assertEqual(len(reference["glb"]), base_run["result"]["glb"]["bytes"])

    def test_semantic_sidecar_is_reachable_by_handle(self):
        with Project() as project:
            project.edit("v1", V1_VALUE)
            result = project.call("artifact", {"kind": "semantic"})
            handle = result["handle"]
            self.assertEqual((handle["state"], handle["media_type"]), ("ready", "application/json"))
            sidecar = json.loads(Path(handle["path"]).read_bytes())
            self.assertIn(project.accepted(), json.dumps(sidecar))
            self.assertEqual(handle["revision"], project.accepted())
            self.assertLess(len(compact(result)), 2048)

    def test_a_handle_of_an_earlier_revision_is_stale(self):
        with Project() as project:
            first = project.call("artifact", {"kind": "glb"})["handle"]
            project.edit("v1", V1_VALUE)
            again = project.call("artifact", {"kind": "glb", "revision": first["revision"]})["handle"]
            self.assertEqual((again["state"], again["sha256"]), ("stale", first["sha256"]))

    def test_a_handle_whose_export_is_still_running_is_not_ready(self):
        with Project(call_timeout=0.3) as project:
            real = project.interface.service.handle
            release = threading.Event()

            def slow_export(request):
                if request["operation"] == "export":
                    release.wait(10)
                return real(request)
            project.interface._transport = slow_export
            handle = project.call("artifact", {"kind": "glb"})["handle"]
            self.assertEqual(handle["state"], "not_ready")
            release.set()

    def test_a_uri_that_the_interface_did_not_write_is_not_resolved(self):
        with Project() as project:
            for uri in ("ontokin-author://rack/glb/" + "0" * 64, "ontokin-author://other/glb/" + "0" * 64,
                        "file:///etc/passwd", "ontokin-author://rack/glb/../../x"):
                result = project.interface.files
                with self.assertRaises(KeyError):
                    result.resolve(uri)


if __name__ == "__main__":
    unittest.main()
