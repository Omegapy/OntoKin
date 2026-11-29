"""Focused tests of both routes' tools over the real components (TASK-019, TASK-020, TASK-023).

They drive C273's unchanged store and Blender build and the real Agent/0.2 service with
scripted stand-ins of a model; these are tests of the runner, never attempts.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import limits  # noqa: E402
import record  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402
from tools_blender import BlenderTools  # noqa: E402
from tools_ontokin import OntoKinTools  # noqa: E402
from workspace import BoundaryError, Workspace  # noqa: E402
from test_runner import OUT, IDENT, PLAN, kinds, tmpdir  # noqa: E402

BLENDER = common.c273_harness("blender_env").default_blender(common.ROOT)


def real(route, case, script, plan=PLAN):
    base = tmpdir()
    spec = attempt.AttemptSpec(route, case, 1, base / "a", FakeProvider(script), plan, IDENT, {"tools": "real"}, blender=BLENDER)
    result = attempt.run_attempt(spec)
    return result, record.read_entries(base / "a"), base / "a"


class Boundary(unittest.TestCase):
    def test_paths_outside_the_workspace_are_refused_before_any_file_is_opened(self):
        base = tmpdir()
        ws = Workspace(base / "ws", {"assembly.py": b"x = 1\n", "route/build.py": b"pass\n"})
        (base / "outside.txt").write_text("secret")
        for path in ("../outside.txt", "/etc/hosts", str(base / "outside.txt"), "route/../assembly.py", "./assembly.py",
                     "docs/engineering/localized-repair-c273/blender_route/answers/endpoint-075/assembly.py",
                     "nothere.py", "", "route\\build.py"):
            with self.subTest(path):
                with self.assertRaises(BoundaryError):
                    ws.read(path)
        os.remove(base / "ws" / "assembly.py")
        os.symlink(base / "outside.txt", base / "ws" / "assembly.py")
        with self.assertRaises(BoundaryError):
            ws.read("assembly.py")


class BlenderRoute(unittest.TestCase):
    def test_the_staged_candidate_is_exactly_what_the_recorded_calls_produced(self):
        variants = {"wrong edit": (scripts.BLENDER_065, '"middle": {"length": (0.70, "m")}'),
                    "frozen form": (scripts.BLENDER_065, scripts.BLENDER_075)}
        for label, (old, new) in variants.items():
            with self.subTest(label):
                result, entries, adir = real("blender_python", "V1", scripts.blender_author(old, new))
                candidate = kinds(entries, "candidate")[0]
                start = kinds(entries, "attempt-start")[0]["start"]
                rebuilt = (adir / "bytes" / start["files"]["assembly.py"]).read_bytes().decode()
                by_seq = {e["seq"]: e["body"] for e in entries}
                for seq in candidate["derivedFrom"]:
                    call = by_seq[seq]
                    if call["name"] == "edit_file":
                        rebuilt = rebuilt.replace(call["arguments"]["old_text"], call["arguments"]["new_text"], 1)
                staged = (adir / "bytes" / candidate["files"]["assembly.py"]).read_bytes().decode()
                self.assertEqual(staged, rebuilt)
                self.assertIn(new, staged)
                self.assertEqual(candidate["decision"]["status"], "accepted")
        result, entries, _ = real("blender_python", "V1", [scripts.text("no edit")])
        self.assertEqual(kinds(entries, "candidate"), [])
        self.assertEqual(result["terminal"]["finalAcceptedRevision"], result["terminal"]["startAcceptedRevision"])

    def test_a_stalled_build_is_ended_at_the_admitted_limit_not_at_600_s(self):
        base = tmpdir()
        stall = base / "stalling-blender"
        stall.write_text("#!/bin/sh\nsleep 120\n")
        stall.chmod(0o755)
        ws = Workspace(base / "ws", common.load("c274_composer", HERE / "composer.py").starting_files("blender_python", "V1"))
        tools = BlenderTools(base / "a", ws, "V1", stall, tool_limit_s=PLAN["limits"]["toolWallSecondsPerCall"])
        self.assertEqual(tools.route_build.timeout, float(PLAN["limits"]["toolWallSecondsPerCall"]))
        import time
        started = time.monotonic()
        run = tools.build({}, timeout=1.0)
        self.assertLess(time.monotonic() - started, 10)
        self.assertTrue(run.is_error)
        self.assertIn("status: failed", run.text)


class OntoKinRoute(unittest.TestCase):
    def _tools(self):
        base = tmpdir()
        ws = Workspace(base / "ws", common.load("c274_composer", HERE / "composer.py").starting_files("ontokin", "V1"))
        tools = OntoKinTools(base / "a", ws, project="c274-test")
        tools.setup()
        return tools

    def test_retries_behave_as_the_service_contract_says_and_inspect_gets_a_limit(self):
        tools = self._tools()
        run = tools.inspect({"selector": {"path": "second"}, "fields": ["identity"]}, 30.0)
        self.assertEqual(json.loads(run.text)["status"], "succeeded")
        sent = run.exchanges[0]["request"]
        self.assertEqual(sent["limit"], 20)
        path = tools.requests_dir / "retry.json"
        path.write_text(json.dumps(sent))
        again = tools._call("request", 30.0, request=path)["response"]
        self.assertEqual(again, json.loads(run.text))
        changed = dict(sent, fields=["identity", "values"])
        path.write_text(json.dumps(changed))
        conflict = tools._call("request", 30.0, request=path)["response"]
        self.assertIsNotNone(conflict.get("protocol_error"))

    def test_an_edit_that_times_out_is_reconciled_from_the_accepted_pointer(self):
        tools = self._tools()
        before = tools.accepted
        run = tools.edit({"expected_program_revision": before, "patches": []}, timeout=0.01)
        self.assertTrue(run.timed_out)
        self.assertEqual(run.reconciliation["acceptedRevision"], before)
        self.assertEqual(run.candidate["decision"]["reason"], "outcome-unknown")

    def test_a_failure_after_the_service_accepted_is_reconciled(self):
        """Review 1, N1: the service accepted, then reading the candidate's files failed."""
        from unittest import mock
        tools = self._tools()
        before = tools.accepted
        inspected = tools.inspect({"selector": {"path": 'first.fingers["middle"].length'}, "fields": ["source"]}, 30.0).text
        source = tools.read_file({"path": "main.ok"}, 30.0).text
        messages = [{"role": "tool", "content": [{"text": inspected}, {"text": source}]}]
        args = scripts.ontokin_edit_from_inspect(messages, "0.75[m]")["blocks"][0]["arguments"]
        original = OntoKinTools.program_files
        calls = {"n": 0}

        def failing(self, revision, *rest):
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("the second request failed")
            return original(self, revision, *rest)
        with mock.patch.object(OntoKinTools, "program_files", failing):
            run = tools.edit(args, timeout=30.0)
        self.assertEqual(run.candidate["decision"]["reason"], "outcome-unknown")
        self.assertEqual(run.candidate["decision"]["status"], "accepted")
        self.assertNotEqual(run.reconciliation["acceptedRevision"], before)
        self.assertIn("RuntimeError", run.reconciliation["failure"])
        self.assertEqual(run.accepted["acceptedRevision"], run.reconciliation["acceptedRevision"])

    def test_n1_is_refused_by_the_compiler_with_every_accepted_byte_kept(self):
        result, entries, adir = real("ontokin", "N1", scripts.ontokin_author("0.75[kg]"))
        candidate = kinds(entries, "candidate")[0]
        self.assertEqual(candidate["decision"]["status"], "rejected")
        self.assertEqual(candidate["decision"]["diagnostic"]["mechanism"], "compiler")
        self.assertEqual(kinds(entries, "accepted"), [])
        self.assertEqual(result["terminal"]["finalAcceptedRevision"], result["terminal"]["startAcceptedRevision"])


class FileAccess(unittest.TestCase):
    def test_the_trial_path_opens_no_answer_endpoint_patch_or_corpus_candidate(self):
        forbidden = ["localized-repair-c273/blender_route/answers", "localized-repair-c273/blender_route/MANIFEST.json",
                     "localized-repair-c253/corpus.json", "rejected-candidate.ok", "localized-repair-c255",
                     "expected.json", "proof.json", "program.bundle.json"]
        endpoint = {"V1": ["after.main.ok", "start-075"], "V2": ["before.main.ok", "start-065"]}
        for route, case in (("ontokin", "V1"), ("blender_python", "V1"), ("ontokin", "V2"), ("blender_python", "V2")):
            with self.subTest(f"{route} {case}"):
                child = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
opened = []
sys.addaudithook(lambda e, a: opened.append(str(a[0])) if e == "open" and a and isinstance(a[0], (str, bytes)) else None)
import attempt, limits, scripts, common
from fake_provider import FakeProvider
from pathlib import Path
script = scripts.blender_author(scripts.BLENDER_065, scripts.BLENDER_075) if {route!r} == "blender_python" else scripts.ontokin_author("0.75[m]")
spec = attempt.AttemptSpec({route!r}, {case!r}, 1, Path({str(tmpdir() / 'a')!r}), FakeProvider(script), limits.load_plan(),
    {{"revision": "t", "tree": "t", "clean": False}}, {{}}, blender=common.c273_harness("blender_env").default_blender(common.ROOT))
attempt.run_attempt(spec)
print(json.dumps(sorted(set(opened))))
"""
                out = subprocess.run([sys.executable, "-c", child], capture_output=True, text=True, timeout=600)
                self.assertEqual(out.returncode, 0, out.stderr[-2000:])
                opened = json.loads(out.stdout.strip().splitlines()[-1])
                for path in opened:
                    for mark in forbidden + endpoint[case]:
                        self.assertNotIn(mark, path)


if __name__ == "__main__":
    unittest.main()
