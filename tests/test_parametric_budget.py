"""C277 TASK-044 (REQ-029): the tessellation budget's limits, executed through the concise interface.

SPECIFICATION section 5 declares the limits (committed at a0a13b2b, before this implementation).
Each case lowers one limit inside this test only, so that a specimen's edit passes it, and checks:
the result is an error that names the limit; no artifact is registered for the request; the
previous valid artifacts keep their bytes; no handle presents the request's output as ready. The
polling of the request's deadline and cancellation during tessellation is shown with a stand-in
budget, and an ordinary request deadline ends a tessellating request.
"""
from __future__ import annotations

import hashlib
import json
import unittest
from unittest import mock

from parametric_support import ROOT, bundle, ring_geometry, source
from specimen_support import SpecimenProject


def artifacts(project: SpecimenProject) -> list:
    service = project.ui.service
    with service._store.connection() as db:
        return sorted((row[0], row[1]) for row in db.execute(
            "SELECT id, sha256 FROM artifacts WHERE project_id=?", (project.ui.project,)))


class Limits(unittest.TestCase):
    def setUp(self):
        self.project = SpecimenProject("wheel-tire")
        self.accepted = self.project.ui.accepted()
        self.glb = hashlib.sha256(self.project.glb()).hexdigest()
        self.stored = artifacts(self.project)

    def tearDown(self):
        self.project.close()

    def assert_refused_by(self, result, budget):
        # A resource limit ends the service's request as failed, as the ordinary ceilings do.
        self.assertEqual(result["outcome"], "failed", result)
        self.assertEqual(result["reason"], "limit", result)
        items = result["diagnostics"]["items"]
        self.assertTrue(any(i["code"] == "OKL-E-RESOURCE" and (i.get("details") or {}).get("budget") == budget
                            for i in items), items)
        self.assertEqual(self.project.ui.accepted(), self.accepted)
        self.assertEqual(hashlib.sha256(self.project.glb()).hexdigest(), self.glb)
        self.assertEqual(artifacts(self.project), self.stored)
        self.assertNotIn("handles", result)

    def edit_quality(self, request_id):
        return self.project.edit(request_id, "wheel_tire.angular_steps", "128")

    def test_the_work_limit(self):
        with mock.patch("ontokin.parametric.entry.MAX_TESSELLATION_UNITS", 80_000):
            self.assert_refused_by(self.edit_quality("units"), "tessellation_units")

    def test_the_triangle_limit(self):
        with mock.patch("ontokin.parametric.entry.MAX_TRIANGLES_PER_SCENE", 35_000):
            self.assert_refused_by(self.edit_quality("triangles"), "triangles")

    def test_the_memory_limit(self):
        with mock.patch("ontokin.parametric.entry.MAX_TESSELLATION_MEMORY_BYTES", 900_000):
            self.assert_refused_by(self.edit_quality("memory"), "tessellation_memory_bytes")

    def test_the_output_size_limit_registers_no_artifact(self):
        with mock.patch("ontokin.parametric.delivery.MAX_GLB_BYTES", 900_000):
            result = self.project.ui.call("edit", {"request_id": "glb-bytes", "expected_revision": self.project.ui.accepted(),
                                                   "set": [{"path": "wheel_tire.angular_steps", "value": "128"}],
                                                   "detail": True})  # 0.3: the handles come with detail: true (D6)
            # The candidate is valid source, so the edit is accepted; its export fails at the limit.
            self.assertEqual(result["outcome"], "accepted", result)
            handle = result["handles"]["glb"]
            self.assertNotEqual(handle["state"], "ready", handle)
            self.assertIn("glb_bytes", json.dumps(handle))  # the failure names the limit (review 2, O4)
            artifact = self.project.ui.call("artifact", {"kind": "glb"})
            self.assertNotEqual((artifact.get("handle") or {}).get("state"), "ready", artifact)
        self.assertEqual(artifacts(self.project), self.stored)


class Polling(unittest.TestCase):
    def test_tessellation_polls_the_deadline_and_cancellation(self):
        from ontokin.bundle import load_bundle
        from ontokin import program_runtime
        from ontokin.parametric import entry

        class Cancelled(Exception):
            pass

        polls = []
        original = entry.TessellationBudget.charge

        def charge(self, location, amount):
            real_tick = self.compiler.budget.tick

            def tick(node=None, amount=1):
                if amount == 0:
                    polls.append(1)
                    if len(polls) == 3:
                        raise Cancelled()
                return real_tick(node, amount=amount)
            self.compiler.budget.tick = tick
            return original(self, location, amount)

        with mock.patch.object(entry.TessellationBudget, "charge", charge):
            with self.assertRaises(Cancelled):
                program_runtime.compile_program(load_bundle(bundle(source(ring_geometry(steps=256)))),
                                                profile="parametric-0.1")
        self.assertEqual(len(polls), 3)

    def test_a_request_deadline_ends_a_tessellating_request(self):
        project = SpecimenProject("wheel-tire")
        try:
            accepted = project.ui.accepted()
            result = project.ui.call("edit", {"request_id": "deadline", "expected_revision": accepted,
                                              "set": [{"path": "wheel_tire.angular_steps", "value": "512"}],
                                              "budgets": {"max_elapsed_ms": 1}})
            self.assertIn(result.get("outcome"), ("refused", "failed"), result)
            self.assertEqual(project.ui.accepted(), accepted)
        finally:
            project.close()


if __name__ == "__main__":
    unittest.main()
