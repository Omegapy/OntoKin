"""Focused test of session_entry.py's attribution of edits (C279; review N1; this copy is C280's own).

Runs only where the sessions' raw records are beside the clone (OntoKin-local/c280/sessions); it is
skipped elsewhere. Run with: python3 -m unittest discover -s docs/engineering/stage3-shell-correction-c280/sessions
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
SESSIONS = BASE / "OntoKin-local/c280/sessions"
EVIDENCE = HERE.parent / "evidence/SESSIONS.json"


@unittest.skipUnless((SESSIONS / "s3-refusals").exists(), "the sessions' raw records are not beside the clone")
class AttributionTests(unittest.TestCase):
    def committed(self, number):
        return next(s for s in json.loads(EVIDENCE.read_text(encoding="utf-8"))["sessions"] if s["session"] == number)

    def test_documented_command_reproduces_the_committed_attribution(self):
        dirs = [SESSIONS / "s1-construction", SESSIONS / "s2-edits", SESSIONS / "s3-refusals"]
        for i, directory in enumerate(dirs, start=1):
            made = session_entry.entry(directory, self.committed(i)["phase"], session_entry.earlier_edits(dirs[:i - 1]))
            self.assertEqual(made["edits_in_store"], self.committed(i)["edits_in_store"])

    def test_without_earlier_sessions_the_scripted_client_is_still_named(self):
        made = session_entry.entry(SESSIONS / "s3-refusals", "x", {})
        by = {e["request_id"]: e["by"] for e in made["edits_in_store"]}
        self.assertEqual(by["second-client-1"], "the scripted second client")
        self.assertEqual(by["bw-1820-1"], "the model, session 3")


if __name__ == "__main__":
    unittest.main()
