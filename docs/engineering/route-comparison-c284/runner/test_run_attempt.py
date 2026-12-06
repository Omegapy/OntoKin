"""Tests of the C284 runner with scripted stand-ins for the client. No model is called (TASK-014).

    TMPDIR=... .venv/bin/python -B -m unittest -v docs/engineering/route-comparison-c284/runner/test_run_attempt.py

The stand-ins speak the client's side: they read the MCP configuration that the runner wrote, start the route's one
server, call its tools over JSON-RPC and print the client's stream-json events. The scripted stand-in does on each
route what a solving attempt of the practice case WB-P2 would do (card, state, the edit of the shelf height, and on
the Blender route the submission) and reports a usage; the looping one issues tool calls without end; the sleeping
one says nothing. The Blender route's tests build in the pinned Blender 5.2.5 under its confinement; they need it
beside the clone, as every check of the route does.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import re
import stat
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_attempt as runner  # noqa: E402

TASK = "WB-P2"  # a practice case: set the shelf height to 200 mm (fallback 180)
SCRIPTED = textwrap.dedent('''\
    #!PYTHON
    import json, os, re, subprocess, sys
    if sys.argv[1:] == ["--version"]:
        print("0.0 (stand-in)"); sys.exit(0)
    args = sys.argv[1:]
    config = json.load(open(args[args.index("--mcp-config") + 1]))
    first = sys.stdin.read()
    emit = lambda e: print(json.dumps(e), flush=True)
    (name, server), = config["mcpServers"].items()
    emit({"type": "system", "subtype": "init", "model": "stand-in-model", "tools": [],
          "mcp_servers": [{"name": name, "status": "connected"}],
          "output_cap_seen": os.environ.get("CLAUDE_CODE_MAX_OUTPUT_TOKENS")})
    proc = subprocess.Popen([server["command"], *server["args"]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            env=server["env"])
    def rpc(i, method, params=None):
        proc.stdin.write((json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}) + "\\n").encode())
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())
    rpc(1, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "stand-in"}})
    tools = [t["name"] for t in rpc(2, "tools/list")["result"]["tools"]]
    n = [10]
    def call(tool, arguments):
        n[0] += 1
        emit({"type": "assistant", "message": {"id": f"m{n[0]}", "model": "stand-in-model", "content": [
            {"type": "tool_use", "id": f"t{n[0]}", "name": f"mcp__{name}__{tool}", "input": arguments}],
            "usage": {"input_tokens": 1, "output_tokens": 1}}})
        reply = rpc(n[0], "tools/call", {"name": tool, "arguments": arguments})
        result = reply.get("result") or {"content": [{"type": "text", "text": json.dumps(reply.get("error"))}], "isError": True}
        emit({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{n[0]}",
              "content": result["content"], "is_error": result.get("isError", False)}]}})
        return "\\n".join(c.get("text", "") for c in result["content"] if c.get("type") == "text")
    call("card", {})
    state = call("state", {})
    if "submit" in tools:
        call("read", {"path": "assembly.py"})
        call("edit", {"path": "assembly.py", "old_text": "shelf_height = 150", "new_text": "shelf_height = 200"})
        call("submit", {})
    else:
        revision = re.search(r'"accepted_revision":\\s*"([^"]+)"', state).group(1)
        call("edit", {"request_id": "stand-in-1", "expected_revision": revision,
                      "set": [{"path": "workbench.shelf_height", "value": "200[mm]"}]})
    proc.stdin.close(); proc.wait(60)
    emit({"type": "assistant", "message": {"id": "m-end", "model": "stand-in-model",
          "content": [{"type": "text", "text": "done: " + first[:20]}]}})
    emit({"type": "result", "subtype": "success", "result": "done", "num_turns": n[0],
          "usage": {"input_tokens": 10, "cache_creation_input_tokens": 5, "cache_read_input_tokens": 100,
                    "output_tokens": 7}})
    ''')
LOOPING = textwrap.dedent('''\
    #!PYTHON
    import json, sys, time
    if sys.argv[1:] == ["--version"]:
        print("0.0 (looping stand-in)"); sys.exit(0)
    sys.stdin.read()
    for i in range(1000):
        print(json.dumps({"type": "assistant", "message": {"id": f"m{i}", "model": "m", "content": [
            {"type": "tool_use", "id": str(i), "name": "mcp__design__card", "input": {}}],
            "usage": {"input_tokens": 2, "output_tokens": 3}}}), flush=True)
        time.sleep(0.01)
    ''')
SLEEPING = textwrap.dedent('''\
    #!PYTHON
    import json, sys, time
    if sys.argv[1:] == ["--version"]:
        print("0.0 (sleeping stand-in)"); sys.exit(0)
    sys.stdin.read()
    print(json.dumps({"type": "system", "subtype": "init", "model": "m"}), flush=True)
    time.sleep(120)
    ''')
WRONG_VERSION = textwrap.dedent('''\
    #!PYTHON
    import sys
    print("2.1.331 (Claude Code)")
    ''')


def write_client(directory: Path, text: str) -> Path:
    path = directory / "client"
    path.write_text(text.replace("PYTHON", sys.executable), encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


def base_dir() -> Path:
    # A new directory outside the checkout (the runner refuses one inside it).
    return Path(tempfile.mkdtemp(prefix="c284-runner-test-"))


class Runner(unittest.TestCase):
    def call(self, *arguments) -> tuple[int, str]:
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = runner.main(list(arguments))
        return code, err.getvalue()

    def attempt(self, route: str, client_text: str, *extra: str) -> tuple[int, Path]:
        base = base_dir()
        client = write_client(base, client_text)
        out = base / "attempt"
        code, err = self.call("--task", TASK, "--route", route, "--output-dir", str(out), "--client", str(client),
                              "--test-client", *extra)
        self.assertNotIn("refused", err)
        return code, out

    # -- one documented command, the same on both routes --------------------------------------------------------
    def test_dry_run_gives_both_routes_the_same_command_and_inputs(self):
        given = {}
        for route in runner.ROUTES:
            code, out = self.attempt(route, SCRIPTED, "--dry-run")
            self.assertEqual(code, 0)
            given[route] = json.loads((out / "given.json").read_text(encoding="utf-8"))
            self.assertTrue(runner.outside(out))
            config = json.loads((out / "mcp.json").read_text(encoding="utf-8"))
            self.assertEqual(list(config["mcpServers"]), ["design"])
        a, b = given["ontokin"], given["blender"]
        for key in ("model", "effort", "system_text", "first_message", "limits", "environment_names", "client"):
            self.assertEqual(a[key], b[key], key)
        # argv[0] is each test's own stand-in client; the rest of the command must be the same on both routes.
        strip = lambda g: [x for x in g["argv"][1:] if not x.startswith("mcp__") and "mcp.json" not in x]
        self.assertEqual(strip(a), strip(b))
        self.assertIn("--strict-mcp-config", a["argv"])
        self.assertEqual(a["argv"][a["argv"].index("--tools") + 1], "")
        self.assertEqual(a["identities"]["served_sha256"], runner.FROZEN_SERVED_SHA256)
        self.assertEqual(a["identities"]["start_sha256"], runner.start_entry(TASK)["ontokin_start"]["sha256"])
        self.assertEqual(b["identities"]["start_sha256"], runner.start_entry(TASK)["blender_start"]["sha256"])

    def test_a_tool_or_server_besides_the_routes_is_listed(self):
        extra = SCRIPTED.replace('"tools": [],', '"tools": ["mcp__claude_ai_Drive__search"],').replace(
            '"mcp_servers": [{"name": name, "status": "connected"}]',
            '"mcp_servers": [{"name": name, "status": "connected"}, {"name": "claude.ai Drive", "status": "connected"}]')
        self.assertNotEqual(extra, SCRIPTED)
        code, out = self.attempt("blender", extra)
        record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        self.assertEqual(record["tools_other_than_the_routes"], ["mcp__claude_ai_Drive__search"])
        self.assertEqual(record["servers_other_than_the_routes"], ["claude.ai Drive"])

    # -- a complete attempt record on each route ------------------------------------------------------------------
    def test_scripted_attempt_is_recorded_completely_on_both_routes(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                code, out = self.attempt(route, SCRIPTED)
                record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
                self.assertEqual(code, 0, record.get("states_error"))
                self.assertEqual(record["end"], "model_ended")
                self.assertIsNone(record["runner_error"])
                self.assertTrue(record["model_called"])
                self.assertTrue(record["test_of_runner"])
                self.assertEqual(record["usage"]["counted_tokens"], 122)
                self.assertEqual(record["usage"]["source"], "result")
                calls = json.loads((out / "calls.json").read_text(encoding="utf-8"))
                self.assertEqual(record["tool_calls"], len(calls))
                self.assertTrue(all(c["result"] is not None and c["is_error"] is False for c in calls), calls)
                self.assertEqual(calls[0]["tool"], "card")
                self.assertEqual(record["accepted_states"], 2)
                self.assertEqual(record["tools_other_than_the_routes"], [])
                self.assertEqual(record["servers_other_than_the_routes"], [])
                for state in record["states"]:
                    self.assertTrue((out / "states" / f"{state['index']:03d}" / "delivery.glb").is_file())
                verdicts = json.loads((out / "VERDICTS.json").read_text(encoding="utf-8"))
                self.assertEqual(verdicts["end"], "model_ended")
                self.assertEqual(verdicts["verdicts"], {"correctness": "pass", "geometry": "pass", "identity": "pass"})
                self.assertTrue(verdicts["successful"])
                given = json.loads((out / "given.json").read_text(encoding="utf-8"))
                self.assertEqual(given["first_message"],
                                 (runner.SCOPE / runner.task_entry(TASK)["path"] / "statement.md").read_text(encoding="utf-8"))
                self.assertTrue((out / "stream.jsonl").stat().st_size > 0)
                self.assertTrue((out / "server.log").is_file())
                log = [json.loads(l) for l in (out / "server.log").read_text(encoding="utf-8").splitlines()]
                self.assertEqual(sum(1 for e in log if e.get("event") == "tool-call"), len(calls))
                for path in out.rglob("*"):
                    if path.is_file() and path.suffix in (".json", ".jsonl", ".log", ".txt"):
                        text = path.read_text(encoding="utf-8", errors="replace")
                        home = runner.os.environ.get("HOME")
                        self.assertFalse(home and home in text, f"the home directory in {path.name}")

    def test_scored_state_of_the_edit_is_the_requested_one(self):
        sys.path.insert(0, str(runner.SCOPE / "scorer"))
        import scorer as scorer_bridge
        for route in runner.ROUTES:
            with self.subTest(route=route):
                code, out = self.attempt(route, SCRIPTED)
                self.assertEqual(code, 0)
                result = scorer_bridge.score_attempt(out, TASK)
                self.assertEqual(result["verdicts"]["correctness"], "pass", result)
                self.assertEqual(result["verdicts"]["identity"], "pass", result)

    # -- the output cap of each call ------------------------------------------------------------------------------
    def test_each_call_is_capped_at_the_attempts_output_limit(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                code, out = self.attempt(route, SCRIPTED)
                given = json.loads((out / "given.json").read_text(encoding="utf-8"))
                limit = runner.limits(runner.task_entry(TASK)["kind"])["output_tokens"]
                self.assertEqual(given["output_cap_per_call"], limit)
                self.assertIn(runner.OUTPUT_CAP, given["environment_names"])
                init = json.loads((out / "stream.jsonl").read_text(encoding="utf-8").splitlines()[0])
                self.assertEqual(init["output_cap_seen"], str(limit))

    # -- the causes of the end (PROTOCOL section 9) ----------------------------------------------------------------
    def test_a_finished_attempt_over_a_token_ceiling_is_ceiling_exceeded(self):
        over = SCRIPTED.replace('"output_tokens": 7}', '"output_tokens": 15001}')
        self.assertNotEqual(over, SCRIPTED)
        code, out = self.attempt("ontokin", over)
        record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        verdicts = json.loads((out / "VERDICTS.json").read_text(encoding="utf-8"))
        self.assertEqual(code, 1)
        self.assertEqual(record["end"], "ceiling_exceeded")
        self.assertFalse(record["within_ceilings"]["output_tokens"])
        self.assertTrue(verdicts["all_verdicts_pass"])
        self.assertFalse(verdicts["successful"])

    def test_a_client_that_ends_without_success_is_client_error(self):
        failing = SCRIPTED.replace('"subtype": "success"', '"subtype": "error_during_execution"')
        self.assertNotEqual(failing, SCRIPTED)
        code, out = self.attempt("ontokin", failing)
        record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        self.assertEqual(code, 1)
        self.assertEqual(record["end"], "client_error")
        self.assertFalse(json.loads((out / "VERDICTS.json").read_text(encoding="utf-8"))["successful"])

    def test_a_fault_of_the_runner_after_the_start_is_runner_error(self):
        with mock.patch.object(runner, "collect_states", side_effect=RuntimeError("stand-in fault")):
            code, out = self.attempt("ontokin", SCRIPTED)
        record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        verdicts = json.loads((out / "VERDICTS.json").read_text(encoding="utf-8"))
        self.assertEqual(code, 1)
        self.assertEqual(record["end"], "runner_error")
        self.assertIn("stand-in fault", record["runner_error"])
        self.assertTrue(record["model_called"])
        self.assertFalse(verdicts["successful"])

    def test_every_end_is_one_of_the_protocols(self):
        self.assertEqual(set(runner.ENDS), {"model_ended", "time_limit", "tool_call_limit", "ceiling_exceeded",
                                            "client_error", "runner_error"})
        within = {"output_tokens": True, "cache_read_tokens": True}
        self.assertEqual(runner.end_cause("time_limit", "success", within, "x"), "time_limit")
        self.assertEqual(runner.end_cause(None, "success", within, "x"), "runner_error")
        self.assertEqual(runner.end_cause(None, None, within, None), "client_error")
        self.assertEqual(runner.end_cause(None, "success", {**within, "cache_read_tokens": False}, None), "ceiling_exceeded")
        self.assertEqual(runner.end_cause(None, "success", within, None), "model_ended")

    # -- each limit enforced in the same way on both routes -----------------------------------------------------
    def test_tool_call_limit_stops_both_routes(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                code, out = self.attempt(route, LOOPING, "--tool-call-limit", "3")
                record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
                self.assertEqual(code, 1)
                self.assertEqual(record["stopped_by"], "tool_call_limit")
                self.assertEqual(record["end"], "tool_call_limit")
                self.assertFalse(record["within_ceilings"]["tool_calls"])
                self.assertEqual(record["usage"]["source"], "messages (no result event)")
                self.assertEqual(record["accepted_states"], 1)  # the starting state only
                self.assertFalse(json.loads((out / "VERDICTS.json").read_text(encoding="utf-8"))["successful"])

    def test_time_limit_stops_both_routes(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                code, out = self.attempt(route, SLEEPING, "--time-limit", "2")
                record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
                self.assertEqual(code, 1)
                self.assertEqual(record["end"], "time_limit")
                self.assertLess(record["seconds"], 10)
                self.assertFalse(record["within_ceilings"]["time"])

    # -- refusals: nothing is started ---------------------------------------------------------------------------
    def refused(self, *arguments) -> str:
        base = base_dir()
        out = base / "attempt"
        client = write_client(base, SCRIPTED)
        args = list(arguments)
        if "--client" not in args:
            args += ["--client", str(client), "--test-client"]
        code, err = self.call(*args, "--output-dir", str(out))
        self.assertEqual(code, 2, err)
        self.assertFalse(out.exists(), "a refused attempt created its directory")
        return json.loads(err)["refused"]

    def test_scored_variant_is_refused_without_a_measured_attempt(self):
        self.assertIn("scored variant", self.refused("--task", "WB-S2", "--route", "ontokin"))

    def test_limit_above_the_ceiling_is_refused(self):
        self.assertIn("ceilings", self.refused("--task", TASK, "--route", "blender", "--time-limit", "601"))
        self.assertIn("ceilings", self.refused("--task", TASK, "--route", "ontokin", "--tool-call-limit", "31"))

    def test_output_inside_the_checkout_is_refused(self):
        code, err = self.call("--task", TASK, "--route", "ontokin", "--output-dir", str(runner.ROOT / "tmp-attempt"),
                              "--client", "/usr/bin/true", "--test-client")
        self.assertEqual(code, 2)
        self.assertIn("outside the checkout", err)

    def test_unauthorized_client_version_is_refused(self):
        base = base_dir()
        client = write_client(base, WRONG_VERSION)
        self.assertIn("not the authorized", self.refused("--task", TASK, "--route", "ontokin", "--client", str(client)))

    def test_measured_attempt_without_a_freeze_record_is_refused(self):
        missing = base_dir() / "FREEZE.json"
        for route in runner.ROUTES:
            self.assertIn("freeze record", self.refused("--task", TASK, "--route", route, "--measured",
                                                        "--freeze", str(missing)))

    def test_measured_attempt_with_a_differing_or_missing_identity_is_refused(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                current = runner.identities(route, TASK, "0.0 (stand-in)", runner.pinned_blender())
                for change in ("differ", "missing"):
                    frozen = dict(current)
                    if change == "differ":
                        frozen["served_sha256"] = "sha256:" + "0" * 64
                    else:
                        frozen.pop("start_sha256")
                    path = base_dir() / "FREEZE.json"
                    path.write_text(json.dumps({"runner": {"common": frozen}}), encoding="utf-8")
                    reason = self.refused("--task", TASK, "--route", route, "--measured", "--freeze", str(path))
                    self.assertIn("served_sha256" if change == "differ" else "start_sha256", reason)

    def test_measured_attempt_with_the_frozen_identities_is_prepared(self):
        for route in runner.ROUTES:
            with self.subTest(route=route):
                current = runner.identities(route, TASK, "0.0 (stand-in)", runner.pinned_blender())
                path = base_dir() / "FREEZE.json"
                path.write_text(json.dumps({"runner": {"common": current}}), encoding="utf-8")
                code, out = self.attempt(route, SCRIPTED, "--measured", "--freeze", str(path), "--dry-run")
                self.assertEqual(code, 0)
                self.assertTrue(json.loads((out / "given.json").read_text(encoding="utf-8"))["measured"])

    def test_changed_starting_source_is_refused(self):
        original = runner.start_entry
        try:
            def tampered(task):
                entry = json.loads(json.dumps(original(task)))
                entry["ontokin_start"]["sha256"] = "sha256:" + "1" * 64
                entry["blender_start"]["sha256"] = "sha256:" + "1" * 64
                return entry
            runner.start_entry = tampered
            for route in runner.ROUTES:
                self.assertIn("differs from START-STATES", self.refused("--task", TASK, "--route", route))
        finally:
            runner.start_entry = original

    def test_changed_statement_is_refused(self):
        original = runner.task_entry
        try:
            runner.task_entry = lambda task: {**original(task), "statement_sha256": "2" * 64}
            self.assertIn("statement", self.refused("--task", TASK, "--route", "blender"))
        finally:
            runner.task_entry = original


class Parsing(unittest.TestCase):
    def test_calls_pair_each_tool_use_with_its_result(self):
        events = [{"type": "assistant", "_t": 1, "message": {"content": [{"type": "tool_use", "id": "a", "name": "mcp__design__edit", "input": {"x": 1}}]}},
                  {"type": "user", "_t": 2, "message": {"content": [{"type": "tool_result", "tool_use_id": "a", "is_error": True,
                                                                   "content": [{"type": "text", "text": "refused"}, {"type": "image", "data": ""}]}]}}]
        (call,) = runner.calls_of(events)
        self.assertEqual((call["tool"], call["arguments"], call["result"], call["is_error"], call["images"]),
                         ("edit", {"x": 1}, "refused", True, 1))

    def test_usage_without_a_result_event_is_summed_once_per_message(self):
        events = [{"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": 3, "output_tokens": 2}}},
                  {"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": 3, "output_tokens": 2}}},
                  {"type": "assistant", "message": {"id": "m2", "usage": {"cache_read_input_tokens": 10, "output_tokens": 1}}}]
        usage = runner.usage_of(events)
        self.assertEqual((usage["counted_tokens"], usage["output_tokens"]), (16, 3))

    def test_scrub_replaces_the_home_directory_and_the_user(self):
        pairs = [(b"/Users/someone", b"<home>"), (b"someone", b"<user>")]
        self.assertEqual(runner.scrub(b"cwd /Users/someone/x by someone", pairs), b"cwd <home>/x by <user>")

    def test_ontokin_revisions_follow_the_request_order(self):
        import sqlite3
        directory = base_dir()
        db = sqlite3.connect(directory / "program-agent.sqlite3")
        db.execute("CREATE TABLE requests (sequence INTEGER PRIMARY KEY AUTOINCREMENT, project_id TEXT, operation TEXT, state TEXT, response TEXT)")
        for op, state, rev in (("create", "succeeded", "r1"), ("export", "succeeded", "r1"), ("edit", "failed", "rx"),
                               ("edit", "succeeded", "r2"), ("edit", "succeeded", "r2"), ("edit", "succeeded", "r3")):
            db.execute("INSERT INTO requests (project_id, operation, state, response) VALUES (?,?,?,?)",
                       ("design", op, state, json.dumps({"accepted_program_revision": rev})))
        db.commit()
        db.close()
        self.assertEqual(runner.ontokin_revisions(directory), ["r1", "r2", "r3"])


if __name__ == "__main__":
    unittest.main()
