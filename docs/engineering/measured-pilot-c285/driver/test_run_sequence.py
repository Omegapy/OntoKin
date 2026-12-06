#!/usr/bin/env python3
"""Tests of C285's driver (TASK-007; REQ-007, REQ-010, REQ-013).

    TMPDIR=... .venv/bin/python -B -m unittest -v docs/engineering/measured-pilot-c285/driver/test_run_sequence.py

Every case but two drives ``run_sequence.py`` as the owner would, in a process of its own, with a stand-in for the
frozen runner and a stand-in for the freeze check, over practice cases only. The stand-in runner writes what the
frozen runner writes (``given.json``, ``stream.jsonl``, ``ATTEMPT-RECORD.json``, ``VERDICTS.json`` and the second copy)
and ends as each case tells it. One case runs the real freeze check with the kept client first on the search path;
one runs the real frozen runner with C284's scripted stand-in client on the practice case WB-P2, on both routes. No
case names, reads or starts a scored variant: the refusals test an identifier that is not a practice case.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
DRIVER = HERE / "run_sequence.py"
sys.path.insert(0, str(HERE))
import run_sequence as rs  # noqa: E402

KEPT_CLIENT = rs.ROOT.parents[1] / "OntoKin-local/tools/claude-code-2.1.332/claude"
SEQUENCE = [{"n": 1, "task": "WB-P2", "kind": "local-edit", "route": "ontokin", "repetition": 1},
            {"n": 2, "task": "WB-P2", "kind": "local-edit", "route": "blender", "repetition": 1},
            {"n": 3, "task": "LP-P2", "kind": "local-edit", "route": "ontokin", "repetition": 1},
            {"n": 4, "task": "LP-P2", "kind": "local-edit", "route": "blender", "repetition": 1}]

# The driver admits only the practice cases of C284's manifest; this identifier is none of them and names no scored
# variant, so the refusals below need no scored identifier.
NOT_PRACTICE = "not-a-practice-case"
STANDIN_RUNNER = textwrap.dedent('''\
    import json, os, shutil, signal, sys
    a = sys.argv[1:]
    opt = lambda k: a[a.index(k) + 1]
    task, route, out, copy = opt("--task"), opt("--route"), opt("--output-dir"), opt("--second-copy")
    ident = os.path.basename(out).split("-")[0]
    case = json.loads(os.environ.get("C285_STANDIN", "{}")).get(ident, "ok")
    with open(os.environ["C285_STANDIN_LOG"], "a") as log:
        log.write(json.dumps({"ident": ident, "argv": a}) + "\\n")
    if case == "refuse":
        print(json.dumps({"refused": "stand-in refusal"}), file=sys.stderr); sys.exit(2)
    if case == "nothing":
        sys.exit(1)
    os.makedirs(out)
    json.dump({"task": task, "route": route}, open(os.path.join(out, "given.json"), "w"))
    open(os.path.join(out, "stream.jsonl"), "w").write("{}\\n")
    if case == "no_record":
        sys.exit(1)
    end = case if case in ("time_limit", "tool_call_limit", "ceiling_exceeded", "client_error", "runner_error") else \\
        "runner_error" if case == "runner_error_no_model" else "model_ended"
    record = {"end": end, "model_called": case != "runner_error_no_model", "seconds": 1.5, "tool_calls": 3,
              "usage": {"counted_tokens": 100}, "client_version": "0.0 (stand-in)", "measured": "--measured" in a,
              "tools_other_than_the_routes": ["Bash"] if case == "other_tool" else [],
              "servers_other_than_the_routes": []}
    json.dump(record, open(os.path.join(out, "ATTEMPT-RECORD.json"), "w"))
    json.dump({"successful": end == "model_ended"}, open(os.path.join(out, "VERDICTS.json"), "w"))
    shutil.copytree(out, copy)
    if case == "copy_mismatch":
        open(os.path.join(copy, "given.json"), "w").write("{}")
    if case == "stop_file":
        open(os.environ["C285_STOP_FILE"], "w").write("stop")
    if case == "signal_parent":
        os.kill(os.getppid(), signal.SIGTERM)
    sys.exit(0 if end == "model_ended" else 1)
    ''')
STANDIN_FREEZE = textwrap.dedent('''\
    import json, os, sys
    a = sys.argv[1:]
    record = a[a.index("--record") + 1]
    mode = os.environ.get("C285_FREEZE", "platform")
    differences = {"clean": [],
                   "platform": [{"kind": "identity", "name": "platform", "decision": "permitted by the owner"}],
                   "platform_not_permitted": [{"kind": "identity", "name": "platform", "decision": "not permitted"}],
                   "other": [{"kind": "identity", "name": "platform", "decision": "permitted by the owner"},
                             {"kind": "identity", "name": "client", "decision": "permitted by the owner"}]}[mode]
    result = {"files_frozen": 5, "files_now": 5, "differences": differences, "clean": not differences,
              "all_permitted": all(d["decision"].startswith("permitted") for d in differences),
              "runner_admits_every_scored_variant": True,
              "first_on_path": os.environ["PATH"].split(os.pathsep)[0]}
    json.dump(result, open(record, "w"))
    sys.exit(0 if result["clean"] or result["all_permitted"] else 1)
    ''')


class Fixture:
    def __init__(self, sequence=SEQUENCE):
        self.base = Path(tempfile.mkdtemp(prefix="c285-driver-test-")).resolve()
        self.ledger = self.base / "ledger.json"
        self.attempts, self.second, self.records = self.base / "attempts", self.base / "second", self.base / "records"
        self.client = self.base / "kept" / "claude"
        self.client.parent.mkdir()
        self.client.write_text("a stand-in for the kept client\n")
        self.client_sha = hashlib.sha256(self.client.read_bytes()).hexdigest()
        self.runner = self.base / "standin_runner.py"
        self.runner.write_text(STANDIN_RUNNER)
        self.freeze = self.base / "standin_freeze.py"
        self.freeze.write_text(STANDIN_FREEZE)
        self.sequence = self.base / "sequence.json"
        self.sequence.write_text(json.dumps(sequence))
        self.runner_log = self.base / "runner-calls.jsonl"
        self.stop_file = self.base / "STOP"

    def driver(self, *argv, env=None):
        done = subprocess.run([sys.executable, "-B", str(DRIVER), *argv], capture_output=True, text=True,
                              env={**os.environ, "C285_STANDIN_LOG": str(self.runner_log),
                                   "C285_STOP_FILE": str(self.stop_file), **(env or {})})
        return done.returncode, done.stdout, done.stderr

    def init(self, measured=4, further=2, check=4, test=True):
        code, out, err = self.driver("init", "--ledger", str(self.ledger), "--measured", str(measured),
                                     "--further-launches", str(further), "--launch-check", str(check),
                                     "--authorization", "a test authorization", *(["--test"] if test else []))
        assert code == 0, err
        return self

    def common(self):
        return ["--ledger", str(self.ledger), "--test", "--client", str(self.client), "--attempts-dir",
                str(self.attempts), "--second-root", str(self.second), "--records-dir", str(self.records),
                "--runner", str(self.runner), "--expect-client-sha256", self.client_sha]

    def run(self, cases=None, freeze="platform", extra=(), deadline="2099-01-01T00:00:00Z", plan=None,
            tracked=True, sequence=None):
        argv = ["run", *self.common(), "--no-slot-after", deadline, "--stop-file", str(self.stop_file),
                "--test-sequence", str(sequence or self.sequence), *(["--allow-tracked-changes"] if tracked else []),
                *(["--plan", str(plan)] if plan else []), *extra, "--freeze-command", sys.executable, str(self.freeze)]
        return self.driver(*argv, env={"C285_STANDIN": json.dumps(cases or {}), "C285_FREEZE": freeze})

    def state(self) -> dict:
        return json.loads(self.ledger.read_text())

    def runner_calls(self) -> list:
        return [json.loads(x) for x in self.runner_log.read_text().splitlines()] if self.runner_log.exists() else []


class Order(unittest.TestCase):
    def test_follows_the_sequence_in_order_and_passes_only_the_frozen_options(self):
        f = Fixture().init()
        code, out, err = f.run()
        self.assertEqual(code, 0, err)
        led = f.state()
        self.assertEqual([(l["id"], l["slot"], l["task"], l["route"]) for l in led["launches"]],
                         [(f"M0{s['n']}", s["n"], s["task"], s["route"]) for s in SEQUENCE])
        self.assertEqual([a["output"] for a in led["attempts"]],
                         [f"M0{s['n']}-{s['task']}-{s['route']}" for s in SEQUENCE])
        self.assertTrue(all(a["use"] == "measured" and a["repetition"] == 1 and a["second_copy_agrees"]
                            for a in led["attempts"]))
        for call in f.runner_calls():
            flags = [x for x in call["argv"] if x.startswith("--")]
            self.assertEqual(flags, ["--task", "--route", "--test-client", "--client", "--output-dir", "--second-copy"])
        self.assertEqual([c["label"] for c in led["freeze_checks"]], ["BEFORE-01", "AFTER-02"])
        self.assertTrue(all(c["passes"] and c["differences"] == ["platform"] for c in led["freeze_checks"]))
        first_on_path = json.loads((f.records / "FREEZE-CHECK-BEFORE-01.json").read_text())["first_on_path"]
        self.assertEqual(first_on_path, str(f.client.parent))
        self.assertEqual(len([x for x in out.splitlines() if x.startswith("slot=")]), 4)
        self.assertEqual(led["counts"]["measured_started"], 4)
        self.assertEqual(led["stops"], [])

    def test_does_not_stop_at_the_limits_of_an_attempt(self):
        f = Fixture().init()
        code, _, err = f.run({"M01": "time_limit", "M02": "tool_call_limit", "M03": "ceiling_exceeded"})
        self.assertEqual(code, 0, err)
        self.assertEqual([a["end"] for a in f.state()["attempts"]],
                         ["time_limit", "tool_call_limit", "ceiling_exceeded", "model_ended"])


class Stops(unittest.TestCase):
    def stopped(self, cases, cause):
        f = Fixture().init()
        code, out, err = f.run(cases)
        self.assertEqual(code, 3, err)
        led = f.state()
        self.assertEqual(len(led["stops"]), 1)
        self.assertEqual(led["stops"][0]["cause"], cause)
        self.assertIsNone(led["stops"][0]["owner_decision"])
        self.assertEqual(led["freeze_checks"][-1]["label"], "AFTER-02")
        return f, led

    def test_stops_at_a_refused_launch_which_starts_no_attempt(self):
        f, led = self.stopped({"M02": "refuse"}, "the runner refused the launch")
        self.assertEqual(len(led["launches"]), 2)
        self.assertEqual(len(led["attempts"]), 1)
        self.assertEqual(led["launches_without_attempt"][0]["id"], "M02")
        self.assertEqual(led["launches_without_attempt"][0]["refusal"], "stand-in refusal")

    def test_stops_at_client_error_which_is_an_attempt(self):
        f, led = self.stopped({"M01": "client_error"}, "the attempt ended as client_error")
        self.assertEqual([a["id"] for a in led["attempts"]], ["M01"])
        self.assertEqual(led["attempts"][0]["end"], "client_error")

    def test_stops_at_runner_error_after_the_model_was_called(self):
        _, led = self.stopped({"M02": "runner_error"}, "the attempt ended as runner_error")
        self.assertEqual([a["id"] for a in led["attempts"]], ["M01", "M02"])

    def test_runner_error_before_the_first_call_starts_no_attempt(self):
        _, led = self.stopped({"M01": "runner_error_no_model"},
                              "runner_error before the model's first call: no attempt started")
        self.assertEqual(led["attempts"], [])
        self.assertEqual(led["launches_without_attempt"][0]["id"], "M01")

    def test_no_record_after_the_client_started_is_a_started_attempt(self):
        _, led = self.stopped({"M01": "no_record"}, "the runner ended without an attempt record (an interruption)")
        self.assertEqual(led["attempts"], [])
        self.assertEqual(led["started_without_records"][0]["id"], "M01")
        self.assertEqual(led["counts"]["measured_started"], 1)

    def test_no_record_and_no_client_is_no_attempt(self):
        _, led = self.stopped({"M01": "nothing"}, "the runner ended without an attempt record (an interruption)")
        self.assertEqual(led["started_without_records"], [])
        self.assertEqual(led["launches_without_attempt"][0]["id"], "M01")

    def test_stops_at_a_tool_besides_the_routes(self):
        self.stopped({"M01": "other_tool"}, "the record lists a tool or a server besides the route's")

    def test_stops_when_the_second_copy_disagrees(self):
        _, led = self.stopped({"M03": "copy_mismatch"}, "the second copy disagrees")
        self.assertFalse(led["attempts"][-1]["second_copy_agrees"])

    def test_stops_at_the_stop_file_after_the_attempt_in_progress(self):
        _, led = self.stopped({"M01": "stop_file"}, "the stop file")
        self.assertEqual([a["id"] for a in led["attempts"]], ["M01"])

    def test_stops_at_a_signal_after_the_attempt_in_progress(self):
        _, led = self.stopped({"M02": "signal_parent"}, "a signal (SIGTERM)")
        self.assertEqual([a["id"] for a in led["attempts"]], ["M01", "M02"])

    def test_starts_no_slot_after_the_time_given(self):
        f = Fixture().init()
        code, out, err = f.run(deadline="2000-01-01T00:00:00Z")
        self.assertEqual(code, 3, err)
        led = f.state()
        self.assertEqual(led["launches"], [])
        self.assertEqual(led["stops"][0]["cause"], "the time after which no slot starts (--no-slot-after)")
        self.assertEqual([c["label"] for c in led["freeze_checks"]], ["BEFORE-01"])  # nothing launched

    def test_stops_at_the_ceiling_of_launches(self):
        f = Fixture().init(measured=2, further=1)
        code, _, err = f.run({"M01": "refuse"})
        self.assertEqual(code, 3, err)
        code, _, err = f.run(extra=["--resume-decision", "test resume 1"])
        self.assertEqual(code, 3, err)
        led = f.state()
        self.assertEqual([(l["id"], l["slot"]) for l in led["launches"]], [("M01", 1), ("M02", 1), ("M03", 2)])
        self.assertEqual(led["stops"][-1]["cause"], "the ceiling of launches")
        self.assertEqual(led["counts"]["remaining_measured_launches"], 0)


class Resume(unittest.TestCase):
    def test_needs_the_owners_decision_and_starts_at_the_first_slot_not_started(self):
        f = Fixture().init()
        self.assertEqual(f.run({"M03": "refuse"})[0], 3)
        code, _, err = f.run()
        self.assertEqual(code, 2)
        self.assertIn("--resume-decision", err)
        self.assertEqual(len(f.state()["launches"]), 3)
        code, _, err = f.run(extra=["--resume-decision", "the owner's test decision"])
        self.assertEqual(code, 0, err)
        led = f.state()
        self.assertEqual([(l["id"], l["slot"]) for l in led["launches"]],
                         [("M01", 1), ("M02", 2), ("M03", 3), ("M04", 3), ("M05", 4)])
        self.assertEqual([a["slot"] for a in led["attempts"]], [1, 2, 3, 4])
        self.assertEqual(led["stops"][0]["owner_decision"], "the owner's test decision")
        self.assertEqual(led["resumes"][0]["decision"], "the owner's test decision")

    def test_never_restarts_a_started_slot(self):
        f = Fixture().init()
        self.assertEqual(f.run({"M02": "client_error"})[0], 3)
        self.assertEqual(f.run(extra=["--resume-decision", "resume"])[0], 0)
        led = f.state()
        self.assertEqual([l["slot"] for l in led["launches"]], [1, 2, 3, 4])

    def test_a_launch_without_an_end_waits_for_the_owner(self):
        for answer, slots in (("yes", [1, 2, 3, 4]), ("no", [1, 1, 2, 3, 4])):
            f = Fixture().init()
            led = f.state()
            led["launches"].append({"id": "M01", "use": "measured", "slot": 1, "task": "WB-P2", "kind": "local-edit",
                                    "route": "ontokin", "repetition": 1, "launched_utc": "2026-12-06T00:00:00Z",
                                    "ended_utc": None, "started": None})
            f.ledger.write_text(json.dumps(led))
            code, _, err = f.run(extra=["--resume-decision", "resume"])
            self.assertEqual(code, 2)
            self.assertIn("--unfinished-started", err)
            code, _, err = f.run(extra=["--resume-decision", "resume", "--unfinished-started", answer])
            self.assertEqual(code, 0, err)
            led = f.state()
            self.assertEqual([l["slot"] for l in led["launches"]], slots)
            target = "started_without_records" if answer == "yes" else "launches_without_attempt"
            self.assertEqual(led[target][0]["id"], "M01")


class Refusals(unittest.TestCase):
    def refused(self, f, result, words):
        code, out, err = result
        self.assertEqual(code, 2, err)
        self.assertIn(words, err)
        self.assertEqual(f.runner_calls(), [])

    def test_refuses_a_sequence_whose_sha256_differs(self):
        f = Fixture().init()
        plan = json.loads(rs.PLAN.read_text())
        plan["sequence"] = plan["sequence"][1:] + plan["sequence"][:1]
        changed = f.base / "plan.json"
        changed.write_text(json.dumps(plan))
        self.refused(f, f.run(plan=changed), "frozen SHA-256")

    def test_refuses_any_case_but_a_practice_case_in_test_mode(self):
        f = Fixture().init()
        seq = f.base / "not-practice.json"
        seq.write_text(json.dumps([{"n": 1, "task": NOT_PRACTICE, "kind": "local-edit", "route": "ontokin",
                                    "repetition": 1}]))
        self.refused(f, f.run(sequence=seq), "a scored variant is refused")

    def test_refuses_a_freeze_check_that_does_not_pass(self):
        for mode in ("platform_not_permitted", "other"):
            f = Fixture().init()
            self.refused(f, f.run(freeze=mode), "freeze check")
            self.assertFalse(f.state()["freeze_checks"][0]["passes"])

    def test_a_clean_freeze_check_passes(self):
        f = Fixture().init()
        self.assertEqual(f.run(freeze="clean")[0], 0)

    def test_refuses_another_client(self):
        f = Fixture().init()
        argv = ["run", *f.common(), "--no-slot-after", "2099-01-01T00:00:00Z", "--test-sequence", str(f.sequence),
                "--allow-tracked-changes", "--freeze-command", sys.executable, str(f.freeze)]
        argv[argv.index("--expect-client-sha256") + 1] = "0" * 64
        self.refused(f, f.driver(*argv), "not the kept frozen client")

    def test_refuses_a_checkout_with_tracked_changes(self):
        f = Fixture().init()
        real = subprocess.run

        def git_dirty(command, *a, **k):
            if command[:2] == ["git", "status"]:
                return subprocess.CompletedProcess(command, 0, " M somewhere\n", "")
            return real(command, *a, **k)
        argv = ["run", *f.common(), "--no-slot-after", "2099-01-01T00:00:00Z", "--test-sequence", str(f.sequence),
                "--freeze-command", sys.executable, str(f.freeze)]
        err = io.StringIO()
        with mock.patch.object(rs.subprocess, "run", git_dirty), contextlib.redirect_stderr(err), \
                contextlib.redirect_stdout(io.StringIO()):
            code = rs.main(argv)
        self.assertEqual(code, 2)
        self.assertIn("tracked changes", err.getvalue())
        self.assertEqual(f.state()["launches"], [])

    def test_test_options_need_test_mode(self):
        f = Fixture().init(test=False)
        base = ["run", "--ledger", str(f.ledger), "--client", str(f.client), "--attempts-dir", str(f.attempts),
                "--second-root", str(f.second), "--records-dir", str(f.records), "--no-slot-after",
                "2099-01-01T00:00:00Z"]
        for extra in (["--test-sequence", str(f.sequence)], ["--runner", str(f.runner)],
                      ["--allow-tracked-changes"], ["--expect-client-sha256", f.client_sha],
                      ["--plan", str(f.sequence)], ["--freeze-command", sys.executable]):
            code, _, err = f.driver(*base, *extra)
            self.assertNotEqual(code, 0)
            self.assertIn("only with --test", err)
        self.assertEqual(f.runner_calls(), [])

    def test_ledger_mode_must_match(self):
        f = Fixture().init(test=False)
        self.refused(f, f.run(), "mode")

    def test_ledger_must_be_new_and_outside_the_checkout(self):
        f = Fixture().init()
        code, _, err = f.driver("init", "--ledger", str(f.ledger), "--measured", "1", "--further-launches", "0",
                                "--launch-check", "0", "--authorization", "x")
        self.assertEqual(code, 2)
        self.assertIn("exists already", err)
        code, _, err = f.driver("init", "--ledger", str(rs.C285 / "ledger-inside.json"), "--measured", "1",
                                "--further-launches", "0", "--launch-check", "0", "--authorization", "x")
        self.assertEqual(code, 2)
        self.assertIn("outside the checkout", err)
        self.assertFalse((rs.C285 / "ledger-inside.json").exists())


class LaunchCheck(unittest.TestCase):
    def check(self, f, task="LP-P2", route="ontokin", cases=None):
        return f.driver("launch-check", *f.common(), "--task", task, "--route", route,
                        env={"C285_STANDIN": json.dumps(cases or {})})

    def test_practice_only_within_its_allowance_and_before_the_measured_run(self):
        f = Fixture().init(check=2)
        code, _, err = self.check(f, task=NOT_PRACTICE)
        self.assertEqual(code, 2)
        self.assertIn("practice cases only", err)
        self.assertEqual(self.check(f)[0], 0)
        self.assertEqual(self.check(f, "WB-P2", "blender")[0], 0)
        code, _, err = self.check(f)
        self.assertEqual(code, 2)
        self.assertIn("allowance", err)
        led = f.state()
        self.assertEqual([(l["id"], l["use"], l["kind"]) for l in led["launches"]],
                         [("L01", "launch-check", "local-edit"), ("L02", "launch-check", "local-edit")])
        self.assertTrue(all(a["use"] == "launch-check" for a in led["attempts"]))  # the analysis reads use measured
        g = Fixture().init()
        self.assertEqual(g.run()[0], 0)
        code, _, err = self.check(g)
        self.assertEqual(code, 2)
        self.assertIn("precedes the first measured launch", err)


class RealFreezeCheck(unittest.TestCase):
    def test_the_real_freeze_check_with_the_kept_client_first_on_the_path(self):
        self.assertTrue(KEPT_CLIENT.is_file(), "the kept client is missing")
        records = Path(tempfile.mkdtemp(prefix="c285-driver-freeze-")).resolve()
        args = mock.Mock(client=str(KEPT_CLIENT), freeze_command=None)
        check = rs.freeze_check(args, records, "TEST")
        self.assertEqual(check["differences"], ["platform"])
        self.assertEqual(check["files_frozen"], check["files_now"])
        self.assertTrue(check["runner_admits_every_scored_variant"])
        self.assertEqual(check["passes"], bool(check["all_permitted"]))


class RealRunner(unittest.TestCase):
    def test_the_frozen_runner_with_the_scripted_stand_in_client(self):
        sys.path.insert(0, str(rs.C284 / "runner"))
        import test_run_attempt as frozen_tests  # noqa: E402  (C284's scripted client, unchanged)
        f = Fixture(SEQUENCE[:2]).init()
        f.client = frozen_tests.write_client(f.base / "kept", frozen_tests.SCRIPTED)
        f.client_sha = hashlib.sha256(f.client.read_bytes()).hexdigest()
        f.runner = rs.RUNNER
        code, out, err = f.run()
        self.assertEqual(code, 0, err + out)
        led = f.state()
        self.assertEqual([(a["id"], a["task"], a["route"], a["end"]) for a in led["attempts"]],
                         [("M01", "WB-P2", "ontokin", "model_ended"), ("M02", "WB-P2", "blender", "model_ended")])
        self.assertTrue(all(a["successful"] is True and a["second_copy_agrees"] for a in led["attempts"]))
        for a in led["attempts"]:
            record = json.loads((f.attempts / a["output"] / "ATTEMPT-RECORD.json").read_text())
            self.assertTrue(record["test_of_runner"])
            self.assertFalse(record["measured"])
        self.assertTrue(all(l["runner_exit"] == 0 for l in led["launches"]))


if __name__ == "__main__":
    unittest.main()
