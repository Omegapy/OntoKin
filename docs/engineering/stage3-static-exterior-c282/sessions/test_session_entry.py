"""Focused test of session_entry.py's attribution of edits (C279; review N1; this copy is C282's own, from C281's).

Runs only where the sessions' raw records are beside the clone (OntoKin-local/c282/sessions) and the
committed evidence/SESSIONS.json exists; it is skipped elsewhere, and C282's CHECKS.md records that it was
seen to run. Run with: python3 -m unittest discover -s docs/engineering/stage3-static-exterior-c282/sessions
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import session_entry  # noqa: E402

ROOT = HERE.parents[3]
BASE = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
SESSIONS = BASE / "OntoKin-local/c282/sessions"
EVIDENCE = HERE.parent / "evidence/SESSIONS.json"


@unittest.skipUnless((SESSIONS / "session-2").exists() and EVIDENCE.exists(),
                     "the sessions' raw records are not beside the clone")
class AttributionTests(unittest.TestCase):
    def committed(self, number):
        return next(s for s in json.loads(EVIDENCE.read_text(encoding="utf-8"))["sessions"] if s["session"] == number)

    def test_documented_command_reproduces_the_committed_attribution(self):
        dirs = [SESSIONS / "session-1", SESSIONS / "session-2"]
        for i, directory in enumerate(dirs, start=1):
            made = session_entry.entry(directory, self.committed(i)["phase"], session_entry.earlier_edits(dirs[:i - 1]))
            self.assertEqual(made["edits_in_store"], self.committed(i)["edits_in_store"])

    def test_session_1s_edits_are_named_as_session_1s_in_session_2s_store(self):
        made = session_entry.entry(SESSIONS / "session-2", "x", session_entry.earlier_edits([SESSIONS / "session-1"]))
        mine = {e["request_id"] for e in session_entry.entry(SESSIONS / "session-1", "x", {})["edits_in_store"]}
        for edit in made["edits_in_store"]:
            expected = "the model, session 1" if edit.get("request_id") in mine else "the model, session 2"
            self.assertEqual(edit["by"], expected)


if __name__ == "__main__":
    unittest.main()
