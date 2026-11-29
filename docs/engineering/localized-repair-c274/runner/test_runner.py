"""Focused tests of the trial runner with the fake provider and a stand-in route (TASK-017 to TASK-025).

Runs of the fake provider are tests of the runner, never attempts or results.
    .venv/bin/python -m unittest discover -s docs/engineering/localized-repair-c274/runner -p 'test_*.py'
"""
from __future__ import annotations

import ast
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import composer  # noqa: E402
import limits  # noqa: E402
import monitor  # noqa: E402
import account  # noqa: E402
import record  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402
from standin import StandInTools  # noqa: E402
import scripts  # noqa: E402

OUT = common.ROOT.parent.parent / "OntoKin-local" / "c274" / "tests" if common.ROOT.parent.name == "OntoKin-worktrees" else common.ROOT.parent / "OntoKin-local" / "c274" / "tests"
PLAN = limits.load_plan()
IDENT = {"revision": "test", "tree": "test", "clean": False}


def tmpdir() -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    return Path(tempfile.mkdtemp(prefix="runner-", dir=OUT))


def run(script, route="blender_python", case="V1", plan=PLAN, factory=None, provider=None):
    base = tmpdir()
    factory = factory or (lambda d, w: StandInTools(d, w))
    spec = attempt.AttemptSpec(route, case, 1, base / "a", provider or FakeProvider(script), plan, IDENT, {"tools": "stand-in"},
                               tools_factory=factory)
    result = attempt.run_attempt(spec)
    entries = record.read_entries(base / "a")
    return result, entries, base / "a"


def kinds(entries, kind):
    return [e["body"] for e in entries if e["kind"] == kind]


def tc(i, name, args=None):
    return scripts.call(i, name, args or {})


class ProviderAndRecord(unittest.TestCase):
    def test_fake_provider_plays_actions_usage_identity_and_failures(self):
        script = [{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": {"input": 10, "output": 2},
                   "model_identity": "another-model"},
                  {"blocks": [{"type": "text", "text": "done"}], "usage": {"input": 12, "output": 3}}]
        result, entries, _ = run(script)
        responses = kinds(entries, "model-response")
        self.assertEqual([r["modelIdentity"] for r in responses], ["another-model", "fake-model-c274"])
        self.assertEqual(result["terminal"]["counters"]["tokens"], 27)
        self.assertEqual(result["terminal"]["cause"], "model_ended")
        _, entries, _ = run([{"fail": "scripted failure"}])
        self.assertEqual(kinds(entries, "terminal")[0]["cause"], "incident")
        self.assertEqual(kinds(entries, "terminal")[0]["incidentKind"], "provider_error")

    def test_record_chain_detects_a_changed_and_a_removed_entry(self):
        _, _, adir = run([scripts.text("done")])
        self.assertTrue(record.verify_chain(adir)["ok"])
        lines = (adir / "attempt.jsonl").read_bytes().splitlines()
        changed = tmpdir() / "changed"
        shutil.copytree(adir, changed)
        bad = json.loads(lines[1]); bad["body"]["call"] = 99
        (changed / "attempt.jsonl").write_bytes(b"\n".join([lines[0], common.canonical(bad)] + lines[2:]) + b"\n")
        self.assertFalse(record.verify_chain(changed)["ok"])
        removed = tmpdir() / "removed"
        shutil.copytree(adir, removed)
        (removed / "attempt.jsonl").write_bytes(b"\n".join([lines[0]] + lines[2:]) + b"\n")
        self.assertFalse(record.verify_chain(removed)["ok"])
        with self.assertRaises(record.RecordError):
            record.AttemptRecord(adir)

    def test_record_lies_outside_the_workspace_and_names_the_attempt(self):
        _, entries, adir = run([scripts.text("done")])
        start = kinds(entries, "attempt-start")[0]
        self.assertEqual(set(start["attemptId"]), {"protocolVersion", "routeId", "caseId", "repetition"})
        self.assertTrue(start["opaqueId"].startswith("att-"))
        self.assertFalse((adir / "attempt.jsonl").resolve().is_relative_to((adir / "workspace").resolve()))
        for field in ("taskSheetSha256", "packSha256", "toolDefinitionsSha256", "startingFiles"):
            self.assertIn(field, start["inputs"])
        self.assertEqual(start["plan"]["sha256"], PLAN["sha256"])


class Limits(unittest.TestCase):
    def _plan(self, **changes):
        plan = json.loads(json.dumps(PLAN))
        plan["limits"].update(changes)
        return plan

    def test_the_limits_come_from_the_plan_and_no_constant(self):
        values = set()
        for name in ("attempt.py", "limits.py", "tools_blender.py", "tools_ontokin.py", "adapter.py", "workspace.py", "composer.py"):
            values |= {n.value for n in ast.walk(ast.parse((HERE / name).read_text()))
                       if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool)}
        # The large limits must not appear as literals; the small ones (24, 6, 30) are shown to come from
        # the plan by test_each_limit_ends_the_attempt_and_names_itself, which runs with changed plans.
        for limit in ("inputPlusOutputTokensPerAttempt", "outputTokensPerAttempt", "wallSecondsPerAttempt"):
            self.assertNotIn(PLAN["limits"][limit], values, limit)
        self.assertEqual(PLAN["limits"]["inputPlusOutputTokensPerAttempt"], 32000)

    def test_each_limit_ends_the_attempt_and_names_itself(self):
        many = [{"blocks": [tc(i, "read_file", {"path": "assembly.py"})], "usage": {"input": 100, "output": 10}} for i in range(40)]
        cases = {
            "toolCallsPerAttempt": (self._plan(toolCallsPerAttempt=3), many),
            "inputPlusOutputTokensPerAttempt": (self._plan(inputPlusOutputTokensPerAttempt=250), many),
            "outputTokensPerAttempt": (self._plan(outputTokensPerAttempt=25), many),
            "candidateSubmissionsPerAttempt": (self._plan(candidateSubmissionsPerAttempt=2),
                                               [{"blocks": [tc(i, "submit")], "usage": {"input": 1, "output": 1}} for i in range(5)]),
            "wallSecondsPerAttempt": (self._plan(wallSecondsPerAttempt=0.5),
                                      [{"blocks": [tc(i, "read_file", {"path": "assembly.py"})], "delay_s": 0.2,
                                        "usage": {"input": 1, "output": 1}} for i in range(10)]),
        }
        for name, (plan, script) in cases.items():
            with self.subTest(name):
                result, entries, _ = run(script, plan=plan)
                self.assertEqual(result["terminal"]["cause"], "limit")
                self.assertEqual(result["terminal"]["limit"], name)
                self.assertEqual([l["limit"] for l in kinds(entries, "limit")], [name])
        result, entries, _ = run([{"blocks": [tc(1, "build")], "usage": {"input": 1, "output": 1}}],
                                 plan=self._plan(toolWallSecondsPerCall=0.3),
                                 factory=lambda d, w: StandInTools(d, w, stall_s=2.0))
        self.assertEqual(result["terminal"]["limit"], "toolWallSecondsPerCall")
        self.assertTrue(kinds(entries, "tool-result")[0]["timedOut"])

    def test_an_over_budget_response_runs_none_of_its_tools(self):
        plan = self._plan(inputPlusOutputTokensPerAttempt=100)
        result, entries, _ = run([{"blocks": [tc(1, "submit")], "usage": {"input": 95, "output": 10}}], plan=plan)
        call = kinds(entries, "tool-call")[0]
        self.assertFalse(call["executed"])
        self.assertEqual(call["notExecutedReason"], "limit:inputPlusOutputTokensPerAttempt")
        self.assertEqual(kinds(entries, "candidate"), [])
        result, entries, _ = run([{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": {"input": 90, "output": 10}}], plan=plan)
        self.assertTrue(kinds(entries, "tool-call")[0]["executed"])
        self.assertEqual(result["terminal"]["limit"], "inputPlusOutputTokensPerAttempt")

    def test_missing_usage_is_missing_never_zero(self):
        result, entries, _ = run([{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": None}])
        self.assertEqual(result["terminal"]["cause"], "incident")
        self.assertEqual(result["terminal"]["incidentKind"], "usage_missing")
        self.assertIsNone(result["terminal"]["counters"]["tokens"])
        self.assertFalse(kinds(entries, "tool-call")[0]["executed"])
        result, _, _ = run([{"blocks": [], "usage": {"input": 5}}])
        self.assertEqual(result["terminal"]["incidentKind"], "usage_missing")

    def test_every_requested_call_counts_failed_ones_included(self):
        script = [{"blocks": [tc(1, "read_file", {"path": "../secret"}), tc(2, "no_such_tool"), tc(3, "edit_file", {"path": "assembly.py"})],
                   "usage": {"input": 1, "output": 1}}, scripts.text("done")]
        result, entries, _ = run(script)
        self.assertEqual(result["terminal"]["counters"]["toolCalls"], 3)
        self.assertTrue(all(r["isError"] for r in kinds(entries, "tool-result")))


class Composer(unittest.TestCase):
    def test_composition_uses_the_frozen_sources_only_and_refuses_a_difference(self):
        for route in common.ROUTES:
            for case in common.CASES:
                comp = composer.compose(route, case)
                self.assertTrue(comp.system.startswith("## Working rules"))
                self.assertIn(comp.workspace_files[composer.ENTRY[route]].decode(), comp.first_message)
                visible = comp.system + comp.first_message + json.dumps(comp.tools)
                for mark in ("V1", "V2", "N1", "valid", "invalid"):
                    self.assertNotIn(mark, visible.replace("validate", "").replace("validation", "").replace("validates", ""))
        inputs = json.loads(common.INPUTS.read_text())
        inputs["packs"]["ontokin"]["sha256"] = "0" * 64
        bad = tmpdir() / "INPUTS.json"
        bad.write_text(json.dumps(inputs))
        with self.assertRaises(composer.InputMismatch):
            composer.compose("ontokin", "V1", inputs_path=bad)

    def test_requests_hold_only_the_composition_and_tool_results_and_threads_share_nothing(self):
        provider = FakeProvider([{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": {"input": 1, "output": 1}},
                                 scripts.text("done")])
        run(None, provider=provider)
        run(None, provider=provider)
        comp = composer.compose("blender_python", "V1")
        first, second, third, fourth = provider.requests
        for request in provider.requests:
            self.assertEqual(request["system"], comp.system)
            self.assertEqual(request["messages"][0]["content"][0]["text"], comp.first_message)
        self.assertEqual(len(first["messages"]), 1)
        self.assertEqual([m["role"] for m in second["messages"]], ["user", "assistant", "tool"])
        self.assertEqual(third["messages"], first["messages"])
        self.assertNotEqual(first["attempt"], third["attempt"])


class MonitorAndAccount(unittest.TestCase):
    def test_the_monitor_reads_only_and_offers_no_means_to_act(self):
        _, _, adir = run([{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": {"input": 1, "output": 1}}, scripts.text("done")])
        out = io.StringIO()
        monitor.follow(adir, out=out, once=True)
        self.assertIn("END: model_ended", out.getvalue())
        import os
        with os.fdopen(os.open(adir / "attempt.jsonl", os.O_RDONLY), "rb") as stream:
            with self.assertRaises(io.UnsupportedOperation):
                stream.write(b"x")
        tree = ast.parse((HERE / "monitor.py").read_text())
        imported = {n.names[0].name for n in ast.walk(tree) if isinstance(n, ast.Import)} | \
                   {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertFalse(imported & {"attempt", "tools_blender", "tools_ontokin", "adapter", "provider", "record"})

    def test_the_account_lists_calls_in_order_and_the_offered_functions_never_used(self):
        _, _, adir = run([{"blocks": [tc(1, "read_file", {"path": "assembly.py"})], "usage": {"input": 1, "output": 1}},
                          {"blocks": [tc(2, "submit")], "usage": {"input": 1, "output": 1}}, scripts.text("done")])
        doc = account.account(adir)
        self.assertEqual([s["function"] for s in doc["steps"]], ["read_file", "submit"])
        self.assertEqual(doc["offeredNeverUsed"], ["edit_file", "build", "refuse"])
        self.assertEqual(doc["steps"][0]["next"], "submit")
        self.assertIn("local agent's reading", doc["readings"]["note"])


if __name__ == "__main__":
    unittest.main()
