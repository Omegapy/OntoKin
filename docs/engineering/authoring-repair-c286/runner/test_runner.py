"""Tests of C286's runner with scripted stand-ins for the client. No model is called (TASK-016; REQ-012).

    TMPDIR=... .venv/bin/python -B -m unittest -v docs/engineering/authoring-repair-c286/runner/test_runner.py

A copy of C284's ``runner/test_run_attempt.py`` (which keeps its bytes), on the OntoKin route only. The stand-ins
speak the client's side: they read the MCP configuration that the runner wrote, start the route's one server (the
worktree's adapter of 0.3 in its default listing), call its tools over JSON-RPC and print the client's stream-json
events. The scripted stand-in does what a solving attempt of the practice case WB-P2 would do (card, design, the edit
of the shelf height) and reports a usage; the looping one issues tool calls without end; the sleeping one says
nothing. Further tests: a spent variant is refused for a development attempt and a practice case for the
after-measurement; an attempt of the after-measurement is refused without the candidate's record or with another
interface code identity, and prepared with the candidate's.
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
import run_attempt as runner  # noqa: E402  (the scope's runner)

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
    design = call("design", {})
    revision = re.search(r'"accepted_revision":\\s*"([^"]+)"', design).group(1)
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
    return Path(tempfile.mkdtemp(prefix="c286-runner-test-"))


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
        use = [] if "--use" in extra else ["--use", "development"]
        code, err = self.call("--task", TASK, "--route", route, "--output-dir", str(out), "--client", str(client),
                              "--test-client", *use, *extra)
        self.assertNotIn("refused", err)
        return code, out

    # -- one documented command, the same on both routes --------------------------------------------------------
    def test_dry_run_records_the_command_the_inputs_and_the_interface(self):
        from ontokin.authoring import INTERFACE_ID, interface_code_sha256, registry
        code, out = self.attempt("ontokin", SCRIPTED, "--dry-run")
        self.assertEqual(code, 0)
        given = json.loads((out / "given.json").read_text(encoding="utf-8"))
        self.assertTrue(runner.outside(out))
        config = json.loads((out / "mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(list(config["mcpServers"]), ["design"])
        self.assertNotIn("--tools", config["mcpServers"]["design"]["args"])  # the adapter's default listing
        self.assertEqual(config["mcpServers"]["design"]["env"]["PYTHONPATH"], str(runner.ROOT))
        self.assertIn("--strict-mcp-config", given["argv"])
        self.assertEqual(given["argv"][given["argv"].index("--tools") + 1], "")
        self.assertEqual((given["model"], given["effort"]), ("claude-opus-5-5", "medium"))
        self.assertEqual(given["identities"]["interface"], INTERFACE_ID)
        self.assertEqual(given["identities"]["interface_code_sha256"], interface_code_sha256())
        self.assertEqual(given["identities"]["listed_tools"], registry.operations("model"))
        self.assertEqual(given["allowed_tools"], [f"mcp__design__{t}" for t in registry.operations("model")])
        self.assertNotIn("served_sha256", given["identities"])
        self.assertEqual(given["identities"]["start_sha256"], runner.start_entry(TASK)["ontokin_start"]["sha256"])
        self.assertEqual((given["use"], given["measured"]), ("development", False))
        self.assertEqual(given["limits"], {**runner.limits("local-edit")})

    def test_a_tool_or_server_besides_the_routes_is_listed(self):
        extra = SCRIPTED.replace('"tools": [],', '"tools": ["mcp__claude_ai_Drive__search"],').replace(
            '"mcp_servers": [{"name": name, "status": "connected"}]',
            '"mcp_servers": [{"name": name, "status": "connected"}, {"name": "claude.ai Drive", "status": "connected"}]')
        self.assertNotEqual(extra, SCRIPTED)
        code, out = self.attempt("ontokin", extra)
        record = json.loads((out / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        self.assertEqual(record["tools_other_than_the_routes"], ["mcp__claude_ai_Drive__search"])
        self.assertEqual(record["servers_other_than_the_routes"], ["claude.ai Drive"])

    # -- a complete attempt record on each route ------------------------------------------------------------------
    def test_scripted_attempt_is_recorded_completely(self):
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
                                 (runner.C284 / runner.task_entry(TASK)["path"] / "statement.md").read_text(encoding="utf-8"))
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
        sys.path.insert(0, str(runner.C284 / "scorer"))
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
    def test_tool_call_limit_stops_the_attempt(self):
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

    def test_time_limit_stops_the_attempt(self):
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
        if "--use" not in args:
            args += ["--use", "development"]
        code, err = self.call(*args, "--output-dir", str(out))
        self.assertEqual(code, 2, err)
        self.assertFalse(out.exists(), "a refused attempt created its directory")
        return json.loads(err)["refused"]

    def test_a_spent_variant_is_refused_for_a_development_attempt(self):
        self.assertIn("spent variant", self.refused("--task", "WB-S2", "--route", "ontokin"))

    def test_a_practice_case_is_refused_for_the_after_measurement(self):
        self.assertIn("practice case", self.refused("--task", TASK, "--route", "ontokin", "--use", "after"))

    def candidate(self, **change) -> Path:
        from ontokin.authoring import INTERFACE_ID, interface_code_sha256
        path = base_dir() / "CANDIDATE.json"
        path.write_text(json.dumps({"interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(),
                                    **change}), encoding="utf-8")
        return path

    def test_the_after_measurement_needs_the_candidates_identity(self):
        missing = base_dir() / "CANDIDATE.json"
        self.assertIn("candidate's record", self.refused("--task", "WB-S2", "--route", "ontokin", "--use", "after",
                                                         "--candidate", str(missing)))
        self.assertIn("candidate's record", self.refused("--task", "WB-S2", "--route", "ontokin", "--use", "after"))
        other = self.candidate(interface_code_sha256="sha256:" + "0" * 64)
        self.assertIn("not the fixed candidate", self.refused("--task", "WB-S2", "--route", "ontokin", "--use",
                                                              "after", "--candidate", str(other)))
        base = base_dir()
        client = write_client(base, SCRIPTED)
        code, err = self.call("--task", "WB-S2", "--route", "ontokin", "--use", "after", "--candidate",
                              str(self.candidate()), "--output-dir", str(base / "attempt"), "--client", str(client),
                              "--test-client", "--dry-run")
        self.assertEqual(code, 0, err)
        given = json.loads((base / "attempt" / "given.json").read_text(encoding="utf-8"))
        self.assertEqual((given["use"], given["measured"], given["set"]), ("after", True, "scored"))

    def test_only_the_ontokin_route_is_served(self):
        self.assertEqual(runner.ROUTES, ("ontokin",))
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as exited:  # argparse's own refusal
            runner.main(["--task", TASK, "--route", "blender", "--use", "development", "--output-dir",
                         str(base_dir() / "attempt"), "--client", "/usr/bin/true", "--test-client"])
        self.assertEqual(exited.exception.code, 2)
        self.assertIn("invalid choice", err.getvalue())

    def test_limit_above_the_ceiling_is_refused(self):
        self.assertIn("ceilings", self.refused("--task", TASK, "--route", "ontokin", "--time-limit", "601"))
        self.assertIn("ceilings", self.refused("--task", TASK, "--route", "ontokin", "--tool-call-limit", "31"))

    def test_output_inside_the_checkout_is_refused(self):
        code, err = self.call("--task", TASK, "--route", "ontokin", "--output-dir", str(runner.ROOT / "tmp-attempt"),
                              "--client", "/usr/bin/true", "--test-client", "--use", "development")
        self.assertEqual(code, 2)
        self.assertIn("outside the checkout", err)

    def test_unauthorized_client_version_is_refused(self):
        base = base_dir()
        client = write_client(base, WRONG_VERSION)
        self.assertIn("not the authorized", self.refused("--task", TASK, "--route", "ontokin", "--client", str(client)))

    def test_changed_starting_source_is_refused(self):
        original = runner.start_entry
        try:
            def tampered(task):
                entry = json.loads(json.dumps(original(task)))
                entry["ontokin_start"]["sha256"] = "sha256:" + "1" * 64
                return entry
            runner.start_entry = tampered
            self.assertIn("differs from START-STATES", self.refused("--task", TASK, "--route", "ontokin"))
        finally:
            runner.start_entry = original

    def test_changed_statement_is_refused(self):
        original = runner.task_entry
        try:
            runner.task_entry = lambda task: {**original(task), "statement_sha256": "2" * 64}
            self.assertIn("statement", self.refused("--task", TASK, "--route", "ontokin"))
            runner.task_entry = lambda task: {**original(task), "system_sha256": "3" * 64}
            self.assertIn("SYSTEM.md", self.refused("--task", TASK, "--route", "ontokin"))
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


# -- the sequence script (run_sequence.py), with a stand-in runner --------------------------------------------------
import hashlib  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402

import run_sequence as rs  # noqa: E402

SEQUENCE_SCRIPT = HERE / "run_sequence.py"
STANDIN_RUNNER = textwrap.dedent('''\
    import json, os, shutil, sys
    a = sys.argv[1:]
    opt = lambda k: a[a.index(k) + 1]
    task, out, copy = opt("--task"), opt("--output-dir"), opt("--second-copy")
    ident = os.path.basename(out).split("-")[0]
    cases = json.loads(os.environ.get("C286_STANDIN", "{}"))
    case = cases.get(ident, cases.get("*", "ok"))
    with open(os.environ["C286_STANDIN_LOG"], "a") as log:
        log.write(json.dumps({"ident": ident, "argv": a}) + "\\n")
    if case == "refuse":
        print(json.dumps({"refused": "stand-in refusal"}), file=sys.stderr); sys.exit(2)
    if case == "nothing":
        sys.exit(1)
    os.makedirs(out)
    json.dump({"task": task}, open(os.path.join(out, "given.json"), "w"))
    open(os.path.join(out, "stream.jsonl"), "w").write("{}\\n")
    if case == "no_record":
        sys.exit(1)
    end = case if case in ("time_limit", "tool_call_limit", "ceiling_exceeded", "client_error", "runner_error") else \\
        "runner_error" if case == "runner_error_no_model" else "model_ended"
    tokens = int(os.environ.get("C286_TOKENS", "100"))
    record = {"end": end, "model_called": case != "runner_error_no_model", "seconds": 1.5, "tool_calls": 3,
              "usage": {"counted_tokens": tokens}, "client_version": "0.0 (stand-in)", "use": opt("--use"),
              "tools_other_than_the_routes": ["Bash"] if case == "other_tool" else [],
              "servers_other_than_the_routes": []}
    json.dump(record, open(os.path.join(out, "ATTEMPT-RECORD.json"), "w"))
    json.dump({"successful": end == "model_ended"}, open(os.path.join(out, "VERDICTS.json"), "w"))
    shutil.copytree(out, copy)
    if case == "copy_mismatch":
        open(os.path.join(copy, "given.json"), "w").write("{}")
    if case == "stop_file":
        open(os.environ["C286_STOP_FILE"], "w").write("stop")
    sys.exit(0 if end == "model_ended" else 1)
    ''')
PRACTICE = [t["id"] for t in json.loads(rs.MANIFEST.read_text(encoding="utf-8"))["tasks"] if t["set"] == "practice"]
SPENT = [t["id"] for t in json.loads(rs.MANIFEST.read_text(encoding="utf-8"))["tasks"] if t["set"] != "practice"]


class Sequence:
    def __init__(self, **authorized):
        self.base = Path(tempfile.mkdtemp(prefix="c286-sequence-test-")).resolve()
        self.ledger = self.base / "ledger.json"
        self.attempts, self.second, self.records = self.base / "attempts", self.base / "second", self.base / "records"
        self.client = self.base / "kept" / "claude"
        self.client.parent.mkdir()
        self.client.write_text("a stand-in for the kept client\n")
        self.client_sha = hashlib.sha256(self.client.read_bytes()).hexdigest()
        self.runner = self.base / "standin_runner.py"
        self.runner.write_text(STANDIN_RUNNER)
        self.log = self.base / "runner-calls.jsonl"
        self.stop_file = self.base / "STOP"
        self.candidate = self.base / "CANDIDATE.json"
        self.candidate.write_text("{}")
        self.authorization = self.base / "AUTHORIZATION.json"
        record = {"authorized": True, "model": "claude-opus-5-5", "effort": "medium", "client_version": "2.1.332",
                  "client_sha256": self.client_sha, "development_attempts": 20, "after_attempts": 30,
                  "second_after_attempts": 30, "further_launches": 6, "ceiling_counted_tokens": 12_000_000,
                  "decided_utc": "test", "owner_words": "a test authorization"}
        record.update(authorized)
        self.authorization.write_text(json.dumps(record))

    def script(self, *argv, env=None):
        done = subprocess.run([sys.executable, "-B", str(SEQUENCE_SCRIPT), *argv], capture_output=True, text=True,
                              env={**os.environ, "C286_STANDIN_LOG": str(self.log), "C286_STOP_FILE": str(self.stop_file),
                                   **(env or {})})
        return done.returncode, done.stdout, done.stderr

    def init(self):
        code, _, err = self.script("init", "--ledger", str(self.ledger), "--test", "--authorization-record",
                                   str(self.authorization))
        assert code == 0, err
        return self

    def run(self, use="development", *extra, env=None):
        return self.script("run", "--ledger", str(self.ledger), "--test", "--authorization-record",
                           str(self.authorization), "--use", use, "--client", str(self.client), "--attempts-dir",
                           str(self.attempts), "--second-root", str(self.second), "--records-dir", str(self.records),
                           "--runner", str(self.runner), "--expect-client-sha256", self.client_sha,
                           "--no-slot-after", "2999-01-01T00:00:00Z", "--allow-tracked-changes", *extra, env=env)

    def calls(self) -> list:
        return [json.loads(l) for l in self.log.read_text().splitlines()] if self.log.is_file() else []

    def state(self) -> dict:
        return json.loads(self.ledger.read_text(encoding="utf-8"))


class SequenceScript(unittest.TestCase):
    def test_nothing_starts_without_the_owners_authorization(self):
        f = Sequence()
        f.authorization.unlink()
        code, _, err = f.script("init", "--ledger", str(f.ledger), "--test", "--authorization-record", str(f.authorization))
        self.assertEqual(code, 2)
        self.assertIn("no authorization record", err)
        g = Sequence(authorized=False)
        code, _, err = g.script("init", "--ledger", str(g.ledger), "--test", "--authorization-record", str(g.authorization))
        self.assertEqual(code, 2)
        self.assertIn("authorizes no attempt", err)
        self.assertFalse(f.ledger.exists() or g.ledger.exists())
        # outside test mode the record must be the committed one, as it stands
        code, _, err = f.script("init", "--ledger", str(f.ledger), "--authorization-record", str(g.authorization))
        self.assertNotEqual(code, 0)
        self.assertIn("only with --test", err)

    def test_the_development_round_runs_the_ten_practice_cases_in_order_with_only_the_named_options(self):
        f = Sequence().init()
        code, out, err = f.run("development")
        self.assertEqual(code, 0, err)
        calls = f.calls()
        self.assertEqual([c["argv"][c["argv"].index("--task") + 1] for c in calls], PRACTICE)
        self.assertEqual([c["ident"] for c in calls], [f"D{n:02d}" for n in range(1, 11)])
        for c in calls:
            options = [a for a in c["argv"] if a.startswith("--")]
            self.assertEqual(options, ["--task", "--route", "--use", "--test-client", "--client", "--output-dir",
                                       "--second-copy"])
            self.assertEqual(c["argv"][c["argv"].index("--use") + 1], "development")
            self.assertEqual(c["argv"][c["argv"].index("--route") + 1], "ontokin")
        ledger = f.state()
        self.assertEqual(len(ledger["attempts"]), 10)
        self.assertEqual(ledger["counts"]["counted_tokens"], 1000)
        # further development attempts: new slots, practice cases only
        code, _, err = f.run("development", "--only", "LP-P1", "WB-P3")
        self.assertEqual(code, 0, err)
        self.assertEqual([c["ident"] for c in f.calls()][-2:], ["D11", "D12"])
        code, _, err = f.run("development", "--only", SPENT[0])
        self.assertEqual(code, 2)
        self.assertIn("practice cases only", err)

    def test_the_after_measurement_follows_the_pilot_order_on_the_candidate(self):
        f = Sequence().init()
        code, _, err = f.run("after")
        self.assertEqual(code, 2)
        self.assertIn("candidate", err)
        code, _, err = f.run("after", "--candidate", str(f.candidate))
        self.assertEqual(code, 0, err)
        calls = f.calls()
        self.assertEqual([c["argv"][c["argv"].index("--task") + 1] for c in calls], SPENT * 3)
        self.assertEqual([c["ident"] for c in calls], [f"A{n:02d}" for n in range(1, 31)])
        for c in calls:
            self.assertEqual(c["argv"][c["argv"].index("--candidate") + 1], str(f.candidate))
            self.assertEqual(c["argv"][c["argv"].index("--use") + 1], "after")
        ledger = f.state()
        self.assertEqual([a["repetition"] for a in ledger["attempts"]], [1] * 10 + [2] * 10 + [3] * 10)
        self.assertEqual(ledger["counts"]["after_started"], 30)

    def test_stops_at_the_authorized_number_and_at_the_ceiling_of_counted_tokens(self):
        f = Sequence(development_attempts=3).init()
        code, out, _ = f.run("development")
        self.assertEqual(code, 3)
        self.assertEqual(len(f.calls()), 3)
        self.assertIn("authorized number", f.state()["stops"][0]["cause"])
        g = Sequence(ceiling_counted_tokens=250).init()
        code, out, _ = g.run("development")
        self.assertEqual(code, 3)
        self.assertEqual(len(g.calls()), 3)  # 300 counted tokens after three attempts: no fourth launch
        self.assertEqual(g.state()["stops"][0]["cause"], "the ceiling of counted tokens")

    def test_stops_at_client_error_runner_error_a_refusal_another_tool_and_a_copy_that_disagrees(self):
        for case, started in (("client_error", True), ("runner_error", True), ("refuse", False),
                              ("other_tool", True), ("copy_mismatch", True), ("runner_error_no_model", False)):
            with self.subTest(case=case):
                f = Sequence().init()
                code, _, _ = f.run("development", env={"C286_STANDIN": json.dumps({"D02": case})})
                self.assertEqual(code, 3)
                self.assertEqual([c["ident"] for c in f.calls()], ["D01", "D02"])
                ledger = f.state()
                self.assertEqual(ledger["launches"][-1]["started"], started)
                self.assertEqual(len(ledger["stops"]), 1)

    def test_does_not_stop_at_the_limits_of_an_attempt(self):
        f = Sequence().init()
        cases = {"D01": "time_limit", "D02": "tool_call_limit", "D03": "ceiling_exceeded"}
        code, _, err = f.run("development", env={"C286_STANDIN": json.dumps(cases)})
        self.assertEqual(code, 0, err)
        self.assertEqual(len(f.calls()), 10)

    def test_a_resume_needs_the_owners_decision_and_never_runs_a_started_attempt_again(self):
        f = Sequence().init()
        f.run("development", env={"C286_STANDIN": json.dumps({"D03": "client_error"})})
        code, _, err = f.run("development")
        self.assertEqual(code, 2)
        self.assertIn("owner's recorded decision", err)
        code, _, err = f.run("development", "--resume-decision", "the owner's test decision")
        self.assertEqual(code, 0, err)
        tasks = [c["argv"][c["argv"].index("--task") + 1] for c in f.calls()]
        self.assertEqual(tasks, PRACTICE)  # D03 started (client_error) and is not run again
        self.assertEqual(f.state()["stops"][0]["owner_decision"], "the owner's test decision")

    def test_a_launch_that_started_no_attempt_uses_a_further_launch(self):
        f = Sequence(further_launches=1).init()
        f.run("development", env={"C286_STANDIN": json.dumps({"D01": "refuse"})})
        code, _, err = f.run("development", "--resume-decision", "resume once",
                             env={"C286_STANDIN": json.dumps({"D02": "refuse"})})
        self.assertEqual(code, 3)
        code, _, err = f.run("development", "--resume-decision", "resume twice")
        self.assertEqual(code, 3)
        self.assertEqual(f.state()["stops"][-1]["cause"], "the further launches are used up")
        self.assertEqual(f.state()["counts"]["launches_without_attempt"], 2)

    def test_stops_at_the_stop_file_after_the_attempt_in_progress(self):
        f = Sequence().init()
        code, _, _ = f.run("development", "--stop-file", str(f.stop_file),
                           env={"C286_STANDIN": json.dumps({"D02": "stop_file"})})
        self.assertEqual(code, 3)
        self.assertEqual(len(f.calls()), 2)
        self.assertEqual(f.state()["stops"][0]["cause"], "the stop file")

    def test_refuses_another_client_and_needs_test_mode_for_test_options(self):
        f = Sequence().init()
        code, _, err = f.script("run", "--ledger", str(f.ledger), "--test", "--authorization-record",
                                str(f.authorization), "--use", "development", "--client", str(f.client),
                                "--attempts-dir", str(f.attempts), "--second-root", str(f.second), "--records-dir",
                                str(f.records), "--runner", str(f.runner), "--expect-client-sha256", "0" * 64,
                                "--no-slot-after", "2999-01-01T00:00:00Z", "--allow-tracked-changes")
        self.assertEqual(code, 2)
        self.assertIn("not the kept client", err)
        code, _, err = f.script("run", "--ledger", str(f.ledger), "--use", "development", "--client", str(f.client),
                                "--attempts-dir", str(f.attempts), "--second-root", str(f.second), "--records-dir",
                                str(f.records), "--runner", str(f.runner), "--no-slot-after", "2999-01-01T00:00:00Z")
        self.assertNotEqual(code, 0)
        self.assertIn("only with --test", err)
        self.assertEqual(f.calls(), [])

    def test_a_second_after_measurement_follows_a_first(self):
        f = Sequence().init()
        code, _, err = f.run("after", "--second", "--candidate", str(f.candidate))
        self.assertEqual(code, 2)
        self.assertIn("follows a first", err)


if __name__ == "__main__":
    unittest.main()
