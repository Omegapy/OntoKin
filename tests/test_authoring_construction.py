"""C277 TASK-040 (REQ-020, DEC-012): the construction action instantiate, in process.

On the instrument housing a chrome Bezel is added as a new part "dial" of the assembly "housing":
it gets its own stable identity, the existing parts keep theirs, its delivered GLB passes the
independent checks, and its values can then be edited like any part's. Requests outside the
declared bounds are refused before submission, an invalid candidate by the service; each refusal
names the accepted revision and leaves the stored source and artifacts as they were.
"""
from __future__ import annotations

import hashlib
import json
import unittest

from specimen_support import SpecimenProject, load_tool

DIAL = {"assembly": "housing", "component": "Bezel", "name": "dial", "offset": [0.035, 0.0, 0.15],
        "set": [{"param": "outer_radius", "value": "12[mm]"}, {"param": "inner_radius", "value": "8[mm]"}]}


def snapshot(project: SpecimenProject) -> dict:
    """The accepted revision, its source bytes and every stored artifact, read from the store directly."""
    service = project.ui.service
    accepted = project.ui.accepted()
    program = service.read_program(project.ui.project, accepted)
    files = {program.entry.filename: hashlib.sha256(program.entry.raw).hexdigest()}
    with service._store.connection() as db:
        stored = sorted((row[0], row[1]) for row in db.execute(
            "SELECT id, sha256 FROM artifacts WHERE project_id=?", (project.ui.project,)))
    return {"accepted": accepted, "files": files, "artifacts": stored}


class Construction(unittest.TestCase):
    def setUp(self):
        self.project = SpecimenProject("instrument-housing")

    def tearDown(self):
        self.project.close()

    def instantiate(self, request_id="dial-1", **changes):
        arguments = {"request_id": request_id, "expected_revision": self.project.ui.accepted(), **DIAL, **changes}
        return self.project.ui.call("instantiate", arguments)

    def test_a_new_part_with_its_own_identity_and_the_others_unchanged(self):
        before = {path: element for path, (element, _) in self.project.objects().items()}
        result = self.instantiate()
        self.assertEqual(result["outcome"], "accepted", result)
        self.assertEqual(result["changed_parts"]["items"], [{"part": "housing.dial", "fields": ["added"]}])
        self.assertEqual(result["handles"]["glb"]["state"], "ready")
        after = {path: element for path, (element, _) in self.project.objects().items()}
        self.assertEqual({k: after[k] for k in before}, before)
        self.assertEqual(after["housing.dial"], ["instrument-housing", "instrument-housing-specimen", "housing", "dial"])
        glb = self.project.glb()
        verify, bound = load_tool("verify_parametric_glb"), load_tool("parametric_deviation_bound")
        document, binary = verify.read_glb(glb)
        self.assertTrue(verify.check(document, binary)["passed"])
        self.assertTrue(verify.check_normals(document, binary, self.project.sidecar())["passed"])
        self.assertTrue(bound.judge(self.project.sidecar(), glb)["passed"])

    def test_the_new_part_is_then_edited_like_any_part(self):
        self.assertEqual(self.instantiate()["outcome"], "accepted")
        radius = self.project.edit("dial-radius", "housing.dial.outer_radius", "14[mm]")
        self.assertEqual(radius["outcome"], "accepted", radius)
        self.assertEqual(radius["changed_parts"]["items"], [{"part": "housing.dial", "fields": ["geometry"]}])
        moved = self.project.edit("dial-offset", "housing.dial.offset", "vec3(0.03[m], 0.01[m], 0.15[m])")
        self.assertEqual(moved["outcome"], "accepted", moved)
        self.assertAlmostEqual(self.project.value("housing.dial.outer_radius"), 0.014, places=12)

    def assert_refused(self, result, reason, before):
        self.assertEqual((result["outcome"], result["reason"]), ("refused", reason), result)
        self.assertEqual(result["accepted_revision"], before["accepted"])
        self.assertEqual(snapshot(self.project), before)

    def test_requests_outside_the_declared_bounds_are_refused_before_submission(self):
        before = snapshot(self.project)
        self.assert_refused(self.instantiate("shell", component="Shell"), "not_instantiable", before)
        self.assert_refused(self.instantiate("nobody", assembly="nobody"), "not_instantiable", before)
        self.assert_refused(self.instantiate("twice", name="bezel"), "duplicate_name", before)
        self.assert_refused(self.instantiate("unknown", set=[{"param": "mass", "value": "1[kg]"}]),
                            "not_instantiable", before)
        self.assert_refused(self.instantiate("frame", set=[{"param": "parent_frame", "value": "world"}]),
                            "not_instantiable", before)
        comment = self.instantiate("comment", set=[{"param": "outer_radius", "value": "12[mm] // x"}])
        self.assertEqual((comment["outcome"], comment["reason"]), ("refused", "invalid_arguments"), comment)
        self.assertEqual(snapshot(self.project), before)
        for name, value in (("name", "Dial"), ("component", "bezel"), ("offset", [0, 0, 9])):
            with self.subTest(name):
                result = self.instantiate("bad-" + name, **{name: value})
                self.assertEqual(result["error"]["code"], "invalid_arguments", result)
                self.assertEqual(snapshot(self.project), before)

    def test_an_invalid_candidate_and_a_stale_revision_are_refused_by_the_service(self):
        before = snapshot(self.project)
        wrong = self.instantiate("wrong-unit", set=[{"param": "outer_radius", "value": "12[kg]"}])
        self.assert_refused(wrong, "invalid_candidate", before)
        start = self.project.ui.accepted()
        self.assertEqual(self.instantiate("first")["outcome"], "accepted")
        late = self.project.ui.call("instantiate", {"request_id": "late", "expected_revision": start, **DIAL,
                                                    "name": "dial_two"})
        self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
        self.assertEqual(late["accepted_revision"], self.project.ui.accepted())

    def test_a_repeated_request_is_applied_once(self):
        first = self.instantiate("once")
        self.assertEqual(first["outcome"], "accepted")
        accepted = self.project.ui.accepted()
        again = self.project.ui.call("instantiate", {"request_id": "once", "expected_revision": first["base_revision"],
                                                     **DIAL})
        self.assertEqual(self.project.ui.accepted(), accepted)
        source = self.project.ui.service.read_program(self.project.ui.project, self.project.ui.accepted()).entry.raw
        self.assertEqual(source.count(b'public part dial @ "dial"'), 1)
        self.assertIn(again.get("outcome"), ("accepted", "refused"), again)


if __name__ == "__main__":
    unittest.main()
