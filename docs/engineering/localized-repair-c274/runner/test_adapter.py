"""The Claude Code adapter against the local recorder: no model call, no use of the plan (TASK-036).

The real `claude` client is started as the adapter starts it for a thread, but pointed at the
local recorder, which plays scripted model responses. Skipped when the client is not installed.
"""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adapter  # noqa: E402
import attempt  # noqa: E402
import composer  # noqa: E402
import record  # noqa: E402
import recorder  # noqa: E402
from standin import StandInTools  # noqa: E402
from test_runner import IDENT, PLAN, kinds, tmpdir  # noqa: E402

CLAUDE = shutil.which("claude")


def tool_use(i, name, args):
    return {"type": "tool_use", "id": f"toolu_test_{i:02d}", "name": "mcp__trial__" + name, "input": args}


@unittest.skipUnless(CLAUDE, "the claude client is not installed")
class Adapter(unittest.TestCase):
    def _run(self, script, plan=PLAN):
        base = tmpdir()
        with recorder.Recorder(base / "recorder", script) as rec:
            provider = adapter.ClaudeCliProvider(Path(CLAUDE), base / "cli", capture_url=rec.url, purpose="adapter test")
            spec = attempt.AttemptSpec("blender_python", "V1", 1, base / "a", provider, plan, IDENT, {},
                                       tools_factory=lambda d, w: StandInTools(d, w))
            result = attempt.run_attempt(spec)
        return result, record.read_entries(base / "a"), rec

    def test_a_tool_call_makes_the_round_trip_and_usage_is_exact_per_call(self):
        script = [{"content": [tool_use(1, "read_file", {"path": "assembly.py"})], "usage_start": {"input_tokens": 3000,
                   "cache_read_input_tokens": 500}, "output_tokens": 40},
                  {"content": [{"type": "text", "text": "done"}], "output_tokens": 7}]
        result, entries, rec = self._run(script)
        self.assertEqual(result["terminal"]["cause"], "model_ended")
        self.assertEqual([c["name"] for c in kinds(entries, "tool-call")], ["read_file"])
        self.assertTrue(kinds(entries, "tool-call")[0]["executed"])
        self.assertIn("keyed-rack", kinds(entries, "tool-result")[0]["text"])
        usage = [r["usage"] for r in kinds(entries, "model-response")]
        self.assertEqual(usage[0]["input"], 3500)
        self.assertEqual(usage[0]["output"], 40)
        self.assertEqual(usage[0]["cachedInput"], 500)
        self.assertEqual(result["terminal"]["counters"]["tokens"], 3500 + 40 + usage[1]["input"] + 7)
        first = json.loads((rec.out / "request-001.body").read_bytes())
        comp = composer.compose("blender_python", "V1")
        self.assertEqual(first["system"][-1]["text"], comp.system)
        self.assertEqual(first["messages"][0]["content"], comp.first_message)
        self.assertEqual(sorted(t["name"] for t in first["tools"]), sorted("mcp__trial__" + t["name"] for t in comp.tools))
        self.assertEqual(first["model"], "claude-opus-5-5")
        self.assertEqual(first["output_config"], {"effort": "medium"})

    def test_an_over_budget_response_has_its_tool_refused_and_the_client_ended(self):
        plan = json.loads(json.dumps(PLAN))
        plan["limits"]["inputPlusOutputTokensPerAttempt"] = 1000
        script = [{"content": [tool_use(1, "submit", {})], "usage_start": {"input_tokens": 990}, "output_tokens": 20},
                  {"content": [{"type": "text", "text": "should not be reached"}]}]
        result, entries, rec = self._run(script, plan)
        self.assertEqual(result["terminal"]["limit"], "inputPlusOutputTokensPerAttempt")
        call = kinds(entries, "tool-call")[0]
        self.assertFalse(call["executed"])
        self.assertEqual(kinds(entries, "candidate"), [])
        self.assertEqual(len([r for r in rec.requests if r["path"].startswith("/v1/messages")]), 1)

    def test_the_wall_limit_bounds_the_first_call(self):
        plan = json.loads(json.dumps(PLAN))
        plan["limits"]["wallSecondsPerAttempt"] = 6
        script = [{"content": [{"type": "text", "text": "too late"}], "delay_s": 40}]
        result, entries, rec = self._run(script, plan)
        self.assertEqual(result["terminal"]["cause"], "limit")
        self.assertEqual(result["terminal"]["limit"], "wallSecondsPerAttempt")
        self.assertLess(result["terminal"]["elapsedS"], 30)

    def test_the_client_caps_one_call_at_the_remaining_output(self):
        script = [{"content": [{"type": "text", "text": "done"}]}]
        result, entries, rec = self._run(script)
        first = json.loads((rec.out / "request-001.body").read_bytes())
        self.assertEqual(first["max_tokens"], PLAN["limits"]["outputTokensPerAttempt"])


if __name__ == "__main__":
    unittest.main()
