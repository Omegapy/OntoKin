"""Interruptions at each point of trial contract section 11, on the real Blender route (TASK-024).

Each test interrupts a stand-in attempt (a scripted fake provider, never an attempt) and checks
that reconciliation reads the actual store, records what it found and concluded, and ends the
attempt with one terminal entry, keeping one complete accepted revision.
"""
from __future__ import annotations

from pathlib import Path
import sys
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import finalize  # noqa: E402
import reconcile  # noqa: E402
import record  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402
from test_runner import IDENT, PLAN, kinds, tmpdir  # noqa: E402

BLENDER = common.c273_harness("blender_env").default_blender(common.ROOT)


def interrupted(script, patch=None, collector=None):
    base = tmpdir()
    spec = attempt.AttemptSpec("blender_python", "V1", 1, base / "a", FakeProvider(script), PLAN, IDENT, {},
                               blender=BLENDER, collector=collector)
    with (patch if patch is not None else mock.patch.object(Path, "exists", Path.exists)):
        try:
            attempt.run_attempt(spec)
        except KeyboardInterrupt:
            pass
    return base / "a"


class Interruptions(unittest.TestCase):
    def _check(self, adir, point, accepted_moved):
        result = reconcile.reconcile_unfinished(adir)
        entries = record.read_entries(adir)
        self.assertEqual(result["point"], point)
        self.assertEqual(len(kinds(entries, "terminal")), 1)
        self.assertEqual(kinds(entries, "terminal")[0]["cause"], "interrupted")
        self.assertEqual(kinds(entries, "reconciliation")[-1]["point"], point)
        start = kinds(entries, "attempt-start")[0]["start"]["acceptedRevision"]
        final = kinds(entries, "terminal")[0]["finalAcceptedRevision"]
        self.assertEqual(final != start, accepted_moved)
        revisions = sorted(p.name for p in (adir / "store" / "revisions").iterdir() if not p.name.startswith("."))
        self.assertIn(final, revisions)
        self.assertTrue(record.verify_chain(adir)["ok"])
        terminal = kinds(entries, "terminal")[0]
        self.assertIsInstance(terminal["elapsedS"], float)
        self.assertGreaterEqual(terminal["elapsedS"], 0.0)
        self.assertEqual(terminal["counters"]["elapsedS"], terminal["elapsedS"])
        candidates = kinds(entries, "candidate")
        self.assertEqual(terminal["firstSubmission"], None if not candidates else
                         {"candidateId": candidates[0]["candidateId"], "status": candidates[0]["decision"]["status"]})
        self.assertFalse(reconcile.reconcile_unfinished(adir)["reconciled"])

    def test_before_a_submission(self):
        script = [{"blocks": [scripts.call(1, "edit_file", {"path": "assembly.py", "old_text": scripts.BLENDER_065,
                                                            "new_text": scripts.BLENDER_075})]},
                  {"raise": KeyboardInterrupt()}]
        self._check(interrupted(script), "before-submission", False)

    def test_during_staging(self):
        route = common.c273_harness("route")
        import confined_blender
        original = confined_blender.ConfinedBlenderRoute.build
        calls = {"n": 0}

        def build(self, *args, **kwargs):
            calls["n"] += 1
            if calls["n"] == 2:          # the first build is the start's; the second is the candidate's
                raise KeyboardInterrupt()
            return original(self, *args, **kwargs)
        script = scripts.blender_author(scripts.BLENDER_065, scripts.BLENDER_075)
        self._check(interrupted(script, mock.patch.object(confined_blender.ConfinedBlenderRoute, "build", build)), "during-decision", False)

    def test_after_the_decision_before_the_thread_received_it(self):
        import tools_blender
        original = tools_blender.BlenderTools.submit

        def submit(self, args, timeout):
            original(self, args, timeout)
            raise KeyboardInterrupt()
        script = scripts.blender_author(scripts.BLENDER_065, scripts.BLENDER_075)
        adir = interrupted(script, mock.patch.object(tools_blender.BlenderTools, "submit", submit))
        self._check(adir, "after-decision", True)
        self.assertEqual(len(kinds(record.read_entries(adir), "accepted")), 1)

    def test_during_the_rebuild(self):
        from confined_blender import ConfinedBlenderRoute
        route = ConfinedBlenderRoute(BLENDER, timeout=30.0)
        collector = finalize.Collector(blender_route=route, rebuild_root=tmpdir())
        with mock.patch.object(finalize.Collector, "_rebuild", side_effect=KeyboardInterrupt()):
            adir = interrupted(scripts.blender_author(scripts.BLENDER_065, scripts.BLENDER_075), collector=collector)
        entries = record.read_entries(adir)
        self.assertEqual(len(kinds(entries, "terminal")), 1)
        self.assertFalse(any(e["body"].get("step") == "rebuild" for e in entries if e["kind"] == "finalization"))
        self.assertTrue(reconcile.finish_rebuild(adir, collector)["rebuilt"])
        entries = record.read_entries(adir)
        rebuild = [e["body"] for e in entries if e["kind"] == "finalization" and e["body"].get("step") == "rebuild"]
        self.assertEqual(rebuild[0]["status"], "passed")
        self.assertEqual(kinds(entries, "interruption")[0]["point"], "during-rebuild")


if __name__ == "__main__":
    unittest.main()
