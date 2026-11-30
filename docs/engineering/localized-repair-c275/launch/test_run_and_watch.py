"""Focused tests of the halt rule and the wrapper (C275 TASK-008)."""
from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import tempfile
import textwrap
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_and_watch as w  # noqa: E402


def line(n, cause, route="ontokin", case="V1", rep=1):
    """The launch command's own console line for one finished attempt (qualify_trial._run_slots)."""
    return f"{n:2d}/36 {route:15s} {case} rep {rep}: {cause}\n"


class ParseTests(unittest.TestCase):
    def test_the_launch_commands_line_is_read(self):
        item = w.parse(line(7, "incident", "blender_python", "N1", 2))
        self.assertEqual(item, {"n": 7, "of": 36, "routeId": "blender_python", "caseId": "N1", "repetition": 2,
                                "cause": "incident"})

    def test_other_lines_are_not_attempts(self):
        for text in ("{", '  "attempts": 36,', "refused: the output directory must be new", "", "# note"):
            self.assertIsNone(w.parse(text))


class HaltRuleTests(unittest.TestCase):
    def feed(self, causes):
        rule = w.HaltRule()
        return [rule.feed({"n": i + 1, "cause": c}) for i, c in enumerate(causes)]

    def test_one_incident_alone_does_not_halt(self):
        self.assertEqual(self.feed(["model_ended", "incident", "model_ended", "limit"]), [False] * 4)

    def test_two_incidents_apart_do_not_halt(self):
        self.assertEqual(self.feed(["incident", "model_ended", "incident", "limit", "incident"]), [False] * 5)

    def test_two_incidents_in_a_row_halt_once(self):
        self.assertEqual(self.feed(["model_ended", "incident", "incident", "incident", "incident"]),
                         [False, False, True, False, False])

    def test_outcomes_on_cases_never_halt(self):
        # terminal causes other than incident, whatever the case's outcome, never count
        self.assertFalse(any(self.feed(["limit", "limit", "stopped", "model_ended", "interrupted", "interrupted"])))


CHILD = textwrap.dedent("""
    import json, signal, sys, time
    out = sys.argv[1]
    got = []
    def on_int(signum, frame):
        got.append(signum)
        json.dump({"argv": sys.argv[2:], "interrupts": len(got)}, open(out, "w"))
        print("interrupted", flush=True)
        sys.exit(130)
    signal.signal(signal.SIGINT, on_int)
    json.dump({"argv": sys.argv[2:], "interrupts": 0}, open(out, "w"))
    for text in sys.argv[2].split("|"):
        print(text, flush=True)
        time.sleep(0.05)
    print("child: stderr line", file=sys.stderr, flush=True)
    time.sleep(1.5)
    sys.exit(0)
""")


class WrapperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="c275-watch-test-"))
        (self.tmp / "child.py").write_text(CHILD)
        self.seen = self.tmp / "seen.json"

    def run_child(self, lines, extra=("--admission", "a b.json", "--provider", "cli")):
        command = [sys.executable, "-I", str(self.tmp / "child.py"), str(self.seen), "|".join(lines), *extra]
        console, record = self.tmp / "console.log", self.tmp / "watch.json"
        status = w.watch(command, console, record, None, echo=io.StringIO())
        return status, console.read_text(), json.loads(record.read_text()), json.loads(self.seen.read_text())

    def test_arguments_pass_unchanged_and_output_is_copied(self):
        lines = [line(1, "model_ended").rstrip("\n"), line(2, "limit").rstrip("\n")]
        status, console, record, seen = self.run_child(lines)
        self.assertEqual(status, 0)
        self.assertEqual(seen["argv"][1:], ["--admission", "a b.json", "--provider", "cli"])
        self.assertEqual(seen["interrupts"], 0)
        self.assertIn(lines[0], console)
        self.assertIn("child: stderr line", console)
        self.assertFalse(record["halted"])
        self.assertEqual(record["finishedAttempts"], 2)

    def test_two_incidents_in_a_row_send_one_interrupt_and_name_the_attempts(self):
        lines = [line(1, "model_ended").rstrip("\n"), line(2, "incident", "blender_python", "V1", 1).rstrip("\n"),
                 line(3, "incident", "ontokin", "V2", 1).rstrip("\n"), line(4, "incident").rstrip("\n")]
        status, console, record, seen = self.run_child(lines)
        self.assertEqual(status, 130)
        self.assertEqual(seen["interrupts"], 1)
        self.assertTrue(record["halted"])
        self.assertEqual([a["n"] for a in record["halt"]["attempts"]], [2, 3])
        self.assertEqual(record["halt"]["incidents"][0]["read"], False)
        self.assertIn("halt rule fired; SIGINT sent once", console)

    def test_one_incident_alone_sends_nothing(self):
        lines = [line(1, "incident").rstrip("\n"), line(2, "model_ended").rstrip("\n"), line(3, "incident").rstrip("\n")]
        status, console, record, seen = self.run_child(lines)
        self.assertEqual(status, 0)
        self.assertEqual(seen["interrupts"], 0)
        self.assertFalse(record["halted"])

    def test_incident_kinds_are_read_from_terminal_entries(self):
        run = self.tmp / "run"
        (run / "attempts" / "att-x").mkdir(parents=True)
        (run / "run-state.json").write_text(json.dumps({"slots": [{"n": 5, "opaqueId": "att-x"}]}))
        terminal = {"kind": "terminal", "body": {"cause": "incident", "incidentKind": "provider_error", "incident": {"detail": "d"}}}
        (run / "attempts" / "att-x" / "attempt.jsonl").write_text(json.dumps({"kind": "attempt-start"}) + "\n" + json.dumps(terminal) + "\n")
        before = sorted((p, p.stat().st_mtime_ns) for p in run.rglob("*"))
        found = w.incident_kinds(run, [{"n": 5}, {"n": 6}])
        self.assertEqual(found[0]["incidentKind"], "provider_error")
        self.assertTrue(found[0]["read"])
        self.assertFalse(found[1]["read"])
        self.assertEqual(before, sorted((p, p.stat().st_mtime_ns) for p in run.rglob("*")))

    def test_main_refuses_an_existing_console_file(self):
        (self.tmp / "exists.log").write_text("")
        status = w.main(["--console", str(self.tmp / "exists.log"), "--halt-record", str(self.tmp / "r.json"), "--", "true"])
        self.assertEqual(status, 2)


if __name__ == "__main__":
    unittest.main()
