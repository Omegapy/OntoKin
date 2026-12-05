"""Tests of session_counts.py on a small synthetic session directory (C283's copy of C282's; C283 TASK-030)."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import session_counts  # noqa: E402


def write_session(directory: Path, results: list, interventions=(), log_errors=None) -> None:
    lines = []
    for number, (tool, flagged, body) in enumerate(results, 1):
        lines.append({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": f"t{number}", "name": f"mcp__car__{tool}", "input": {}}]}})
        lines.append({"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": f"t{number}", "is_error": flagged,
             "content": [{"type": "text", "text": json.dumps(body)}]}]}})
    (directory / "stream.jsonl").write_text("\n".join(json.dumps(x) for x in lines) + "\n", encoding="utf-8")
    flags = [r[1] for r in results] if log_errors is None else log_errors
    record = {"session": 4, "name": "recoveries", "interventions": list(interventions),
              "adapters": {"car": {"calls": [{"event": "tool-call", "is_error": f} for f in flags]}}}
    (directory / "SESSION-RECORD.json").write_text(json.dumps(record), encoding="utf-8")


class Counts(unittest.TestCase):
    def test_errors_refusals_and_rejected_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            write_session(d, [
                ("card", False, {"interface": "x"}),
                ("edit", False, {"outcome": "refused", "reason": "invalid_candidate", "candidate_revision": "sha256:c"}),
                ("edit", False, {"outcome": "accepted"}),
                ("inspect", True, {"error": {"code": "result_too_large"}}),
                ("edit", False, {"outcome": "refused", "reason": "stale_revision"}),
                ("reconcile", False, {"outcome": "not_found"}),
            ])
            got = session_counts.counts([d])
        self.assertEqual(got["tool_calls"], 6)
        self.assertEqual(got["errors"], 1)
        self.assertEqual(got["by_session"][0]["errors"], [{"call": 4, "tool": "inspect", "code": "result_too_large"}])
        self.assertEqual(got["refusals"], 2)
        self.assertEqual(got["rejected_candidates"], 1)
        self.assertEqual(got["by_session"][0]["rejected_candidates"][0]["call"], 2)
        self.assertEqual(got["not_found"], 1)
        self.assertEqual(got["interventions"], 0)
        self.assertTrue(got["every_call_answered"])
        self.assertTrue(got["adapter_logs_agree"])

    def test_a_disagreeing_adapter_log_and_an_intervention_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            write_session(d, [("inspect", True, {"error": {"code": "service_error"}})],
                          interventions=[{"at": "t", "what": "x"}], log_errors=[False])
            got = session_counts.counts([d])
        self.assertFalse(got["adapter_logs_agree"])
        self.assertEqual(got["interventions"], 1)


if __name__ == "__main__":
    unittest.main()
