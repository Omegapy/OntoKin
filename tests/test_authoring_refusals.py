"""C276 TASK-015: refusals, unknown outcomes and reconciliation (REQ-014, REQ-015).

A lost response is produced by a fault that the test injects between the service and the
interface; the service itself is unchanged.
"""
from __future__ import annotations

import threading
import time
import unittest

from authoring_support import N1_VALUE, TARGET, V1_VALUE, Project
from ontokin.authoring.interface import LostResponse


class RefusalTests(unittest.TestCase):
    def test_n1_is_refused_and_the_accepted_state_keeps_its_bytes(self):
        with Project() as project:
            project.call("artifact", {"kind": "glb"})
            before = project.snapshot()
            result = project.edit("n1", N1_VALUE)
            self.assertEqual((result["outcome"], result["reason"]), ("refused", "invalid_candidate"))
            self.assertEqual(result["accepted_revision"], before["accepted"])
            self.assertIn("candidate_revision", result)
            diagnostic = result["diagnostics"]["items"][0]
            self.assertEqual(diagnostic["code"], "OKL-E-UNIT")
            self.assertIn("Expected Length, received Mass", diagnostic["message"])
            self.assertIn("required type, dimension", diagnostic["repair"])
            self.assertEqual(project.snapshot(), before)
            following = project.edit("after-n1", V1_VALUE, expected=result["accepted_revision"])
            self.assertEqual(following["outcome"], "accepted")

    def test_a_stale_revision_is_refused_naming_the_current_one(self):
        with Project() as project:
            old = project.accepted()
            current = project.edit("first", V1_VALUE)["accepted_revision"]
            before = project.snapshot()
            result = project.edit("stale", "0.85[m]", expected=old)
            self.assertEqual((result["outcome"], result["reason"]), ("refused", "stale_revision"))
            self.assertEqual(result["accepted_revision"], current)
            self.assertEqual(project.snapshot(), before)
            following = project.edit("after-stale", "0.85[m]", expected=result["accepted_revision"])
            self.assertEqual(following["outcome"], "accepted")

    def test_a_lost_response_is_unknown_and_reconciled_by_its_identity(self):
        with Project() as project:
            base = project.accepted()
            real = project.interface.service.handle

            def lose_edit(request):
                response = real(request)
                if request["request_id"] == "lost" and request["operation"] == "edit":
                    raise LostResponse(request["request_id"])
                return response
            project.interface._transport = lose_edit
            result = project.edit("lost", V1_VALUE, expected=base)
            self.assertEqual(result["outcome"], "unknown")
            self.assertIn("reconcile", result["next"])
            self.assertNotIn("failed", result["note"])
            project.interface._transport = real
            reconciled = project.call("reconcile", {"request_id": "lost"})
            self.assertEqual(reconciled["outcome"], "accepted")
            committed = reconciled["accepted_revision"]
            self.assertNotEqual(committed, base)
            self.assertEqual(project.accepted(), committed)
            # The same edit under the same identity applies at most once.
            again = project.edit("lost", V1_VALUE, expected=base)
            self.assertEqual((again["outcome"], again["accepted_revision"]), ("accepted", committed))
            self.assertEqual(project.accepted(), committed)
            # The same edit as a new request against the stale base is refused.
            fresh = project.edit("lost-new", V1_VALUE, expected=base)
            self.assertEqual((fresh["outcome"], fresh["reason"]), ("refused", "stale_revision"))

    def test_an_edit_that_never_reached_the_store_is_reported_as_not_committed(self):
        with Project() as project:
            base = project.accepted()
            real = project.interface.service.handle

            def drop_edit(request):
                if request["request_id"] == "dropped" and request["operation"] == "edit":
                    raise LostResponse(request["request_id"])
                return real(request)
            project.interface._transport = drop_edit
            self.assertEqual(project.edit("dropped", V1_VALUE)["outcome"], "unknown")
            project.interface._transport = real
            reconciled = project.call("reconcile", {"request_id": "dropped"})
            self.assertEqual((reconciled["outcome"], reconciled["accepted_revision"]), ("not_found", base))
            retried = project.edit("dropped", V1_VALUE, expected=base)
            self.assertEqual(retried["outcome"], "accepted")

    def test_a_timeout_is_unknown_until_reconciled(self):
        with Project(call_timeout=0.5) as project:
            real = project.interface.service.handle
            release = threading.Event()

            def slow_edit(request):
                if request["request_id"] == "slow" and request["operation"] == "edit":
                    release.wait(10)
                return real(request)
            project.interface._transport = slow_edit
            result = project.edit("slow", V1_VALUE)
            self.assertEqual((result["outcome"], result["reason"]), ("unknown", "timeout"))
            release.set()
            deadline = time.monotonic() + 20
            while project.call("reconcile", {"request_id": "slow"})["outcome"] in ("not_found", "unknown"):
                self.assertLess(time.monotonic(), deadline)
                time.sleep(0.1)
            project.interface.call_timeout = 30
            self.assertEqual(project.call("reconcile", {"request_id": "slow"})["outcome"], "accepted")

    def test_a_reconcile_after_a_later_edit_names_the_edits_own_revision(self):
        # Review 1, M1: a late reconciliation must say which revision the reconciled edit produced.
        with Project() as project:
            first = project.edit("early", V1_VALUE)
            later = project.edit("later", "0.85[m]", expected=first["edit_revision"])
            self.assertEqual(first["edit_revision"], first["accepted_revision"])
            reconciled = project.call("reconcile", {"request_id": "early", "detail": True})  # handles (D6)
            self.assertEqual(reconciled["outcome"], "accepted")
            self.assertEqual(reconciled["edit_revision"], first["edit_revision"])
            self.assertEqual(reconciled["accepted_revision"], later["edit_revision"])
            self.assertNotEqual(reconciled["edit_revision"], reconciled["accepted_revision"])
            self.assertIn("later edit", reconciled["next"])
            self.assertEqual(reconciled["handles"]["glb"]["revision"], first["edit_revision"])

    def test_a_cancelled_queued_edit_leaves_the_accepted_revision_unchanged(self):
        with Project() as project:
            before = project.snapshot()
            service = project.interface.service
            real = project.interface._transport

            def queue_only(request):
                if request["request_id"] == "queued" and request["operation"] == "edit":
                    return service.submit(request)  # recorded and queued; no worker runs it
                return real(request)
            project.interface._transport = queue_only
            queued = project.edit("queued", V1_VALUE)
            self.assertEqual((queued["outcome"], queued["reason"]), ("unknown", "in_progress"))
            project.interface._transport = real
            cancelled = project.call("cancel", {"request_id": "queued"})
            self.assertEqual(cancelled["disposition"], "cancelled")
            self.assertEqual(cancelled["target"]["outcome"], "cancelled")
            self.assertEqual(project.snapshot(), before)
            self.assertEqual(project.call("reconcile", {"request_id": "queued"})["outcome"], "cancelled")

    def test_cancelling_a_completed_edit_reports_the_committed_revision(self):
        with Project() as project:
            committed = project.edit("done", V1_VALUE)["accepted_revision"]
            cancelled = project.call("cancel", {"request_id": "done"})
            self.assertEqual(cancelled["disposition"], "already_completed")
            self.assertEqual((cancelled["target"]["outcome"], cancelled["accepted_revision"]), ("accepted", committed))
            unknown = project.call("cancel", {"request_id": "never"})
            self.assertEqual(unknown["disposition"], "unknown_identity")

    def test_a_different_edit_under_a_used_identity_is_refused(self):
        with Project() as project:
            project.edit("same", V1_VALUE)
            before = project.snapshot()
            other = project.edit("same", "0.95[m]", expected=project.accepted())
            self.assertEqual((other["outcome"], other["reason"]), ("refused", "request_id_reused"))
            self.assertEqual(project.snapshot(), before)

    def test_a_path_without_an_authored_literal_is_refused_before_submission(self):
        with Project() as project:
            before = project.snapshot()
            result = project.edit("default", "0.7[m]", path="second.finger_length")
            self.assertEqual((result["outcome"], result["reason"], result["submitted"]),
                             ("refused", "not_editable", False))
            self.assertEqual(project.snapshot(), before)
            self.assertEqual(project.call("reconcile", {"request_id": "default"})["outcome"], "not_found")


if __name__ == "__main__":
    unittest.main()
