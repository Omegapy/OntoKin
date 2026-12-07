"""The concise interface ontokin.author/0.2 on a parametric-0.1 project (C277, TASK-019)."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from parametric_support import bundle, ring_geometry, source

PARAMS = ('    public param inner_radius @ "inner-radius": Length = 203.2[mm];\n'
          '    public param outer_radius @ "outer-radius": Length = 315.95[mm];\n')
PLACEMENT = "        placement = pose(world, vec3(0[m], 0.5[m], 0[m]), quat(1, 0, 0, 0));"


def ring_project_source():
    text = source(ring_geometry(inner="self.inner_radius", outer="self.outer_radius"), params=PARAMS)
    return text.replace(PLACEMENT, PLACEMENT + "\n        outer_radius = 315.95[mm];")


class ParametricProject(unittest.TestCase):
    def setUp(self):
        from ontokin.authoring.interface import AuthoringInterface
        self.dir = Path(tempfile.mkdtemp())
        self.ui = AuthoringInterface.create_project(self.dir / "store.sqlite3", "ring", bundle(ring_project_source()),
                                                    outputs=self.dir / "out")

    def tearDown(self):
        self.ui.close()
        shutil.rmtree(self.dir, ignore_errors=True)

    def edit(self, request_id, value, base=None):
        return self.ui.call("edit", {"request_id": request_id, "expected_revision": base or self.ui.accepted(),
                                     "set": [{"path": "item.outer_radius", "value": value}]})

    def artifact_count(self):
        with self.ui.service._store.connection() as db:
            return db.execute("SELECT COUNT(*) FROM artifacts WHERE project_id=?", ("ring",)).fetchone()[0]

    def test_state_names_the_profile_and_its_destination(self):
        state = self.ui.call("state")
        self.assertEqual(state["interface"], "ontokin.author/0.3")
        self.assertEqual(state["profile"], "parametric-0.1")
        self.assertEqual(state["destination"], "ontokin.parametric-glb/0.1")
        self.assertEqual(state["service"], "ontokin.agent/0.2")

    def test_discover_lists_the_constructors(self):
        result = self.ui.call("discover", {"filter": "section_loft", "limit": 5})
        self.assertNotIn("error", result, result)
        self.assertIn("section_loft", [item["name"] for item in result["items"]])

    def test_an_accepted_edit_delivers_a_parametric_glb_and_sidecar(self):
        result = self.edit("grow", "320[mm]")
        self.assertEqual(result["outcome"], "accepted", result)
        glb = self.ui.call("artifact", {"kind": "glb"})["handle"]
        self.assertEqual(glb["state"], "ready")
        data = Path(glb["path"]).read_bytes()
        length = int.from_bytes(data[12:16], "little")
        meta = json.loads(data[20:20 + length])["extras"]["ontokin"]
        self.assertEqual(meta["contract"], "ontokin.parametric-glb/0.1")
        self.assertEqual(meta["program_revision"], self.ui.accepted())
        semantic = self.ui.call("artifact", {"kind": "semantic"})["handle"]
        sidecar = json.loads(Path(semantic["path"]).read_text(encoding="utf-8"))
        self.assertEqual(sidecar["contract"], "ontokin.semantic-export/0.2")
        knots = sidecar["objects"][0]["geometry"]["profile"]["knots"]
        self.assertAlmostEqual(knots[1]["position_m"][0], 0.32, places=12)

    def test_an_invalid_edit_leaves_the_revision_and_artifacts_unchanged(self):
        self.ui.call("artifact", {"kind": "glb"})
        before, artifacts = self.ui.accepted(), self.artifact_count()
        result = self.edit("collapse", "203.2[mm]")
        self.assertEqual(result["outcome"], "refused")
        self.assertEqual(result["reason"], "invalid_candidate")
        self.assertEqual(self.ui.accepted(), before)
        self.assertEqual(self.artifact_count(), artifacts)

    def test_a_stale_edit_is_refused_and_names_the_accepted_revision(self):
        start = self.ui.accepted()
        self.assertEqual(self.edit("first", "320[mm]")["outcome"], "accepted")
        result = self.edit("late", "330[mm]", base=start)
        self.assertEqual(result["reason"], "stale_revision")
        self.assertEqual(result["accepted_revision"], self.ui.accepted())

    def test_the_construction_sidecar_is_refused_for_a_parametric_program(self):
        from ontokin.semantic_export import build_semantic_manifest
        program = self.ui.service.read_program("ring", self.ui.accepted())
        from ontokin.semantic_export import SemanticExportError
        with self.assertRaises(SemanticExportError) as caught:
            build_semantic_manifest(program, b"", accepted_program_revision=self.ui.accepted(),
                                    required_features=["stable_identities"])
        self.assertEqual(caught.exception.code, "OKS-E-PROFILE")

    def test_reopening_the_store_finds_the_profile(self):
        from ontokin.authoring.interface import AuthoringInterface
        self.ui.close()
        self.ui = AuthoringInterface(self.dir / "store.sqlite3", "ring", self.dir / "out")
        self.assertEqual(self.ui.profile, "parametric-0.1")


class ProfileDetection(unittest.TestCase):
    """Review 1, M2: the interface reads the profile from the lexed header, as the parser does."""

    def commented(self, comment: str) -> dict:
        from authoring_support import frozen_bundle
        data = frozen_bundle()
        text = data["entry"]["source"]
        self.assertEqual(text.count('profile "construction-0.1";'), 1)
        data["entry"]["source"] = text.replace('profile "construction-0.1";', comment + '\nprofile "construction-0.1";')
        return data

    def test_the_header_decides_and_a_comment_does_not(self):
        from authoring_support import frozen_bundle
        from ontokin.authoring.interface import source_profile
        self.assertEqual(source_profile(frozen_bundle()["entry"]["source"]), "construction-0.1")
        self.assertEqual(source_profile(source(ring_geometry())), "parametric-0.1")
        for comment in ('/*\n  profile "parametric-0.1";\n*/', '// profile "parametric-0.1";'):
            with self.subTest(comment):
                self.assertEqual(source_profile(self.commented(comment)["entry"]["source"]), "construction-0.1")

    def test_a_construction_source_with_a_commented_profile_line_is_served_as_at_the_base(self):
        from ontokin.authoring.interface import AuthoringInterface
        with tempfile.TemporaryDirectory(prefix="c277-profile-") as work:
            ui = AuthoringInterface.create_project(Path(work) / "store.sqlite3", "rack",
                                                   self.commented('/*\n  profile "parametric-0.1";\n*/'),
                                                   outputs=Path(work) / "out")
            try:
                self.assertEqual(ui.profile, "construction-0.1")
                self.assertEqual(ui.call("state", {})["parts"], 18)
            finally:
                ui.close()
            reopened = AuthoringInterface(Path(work) / "store.sqlite3", "rack", Path(work) / "out")
            try:
                self.assertEqual(reopened.profile, "construction-0.1")
            finally:
                reopened.close()


if __name__ == "__main__":
    unittest.main()
