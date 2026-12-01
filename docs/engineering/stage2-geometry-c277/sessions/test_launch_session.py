"""Tests of the C277 session launcher and verifier with a scripted stand-in for the client. No model is called.

    .venv/bin/python -B -m unittest docs/engineering/stage2-geometry-c277/sessions/test_launch_session.py
"""
from __future__ import annotations

import json
from pathlib import Path
import stat
import sys
import tempfile
import textwrap
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch_session as launcher  # noqa: E402
import verify_session as verifier  # noqa: E402

STAND_IN = textwrap.dedent('''\
    #!PYTHON
    """Scripted stand-in: reads the MCP config, calls card on one server and state on each, prints stream-json."""
    import json, subprocess, sys
    if sys.argv[1:] == ["--version"]:
        print("0.0 (stand-in)"); sys.exit(0)
    args = sys.argv[1:]
    config = json.load(open(args[args.index("--mcp-config") + 1]))
    first = sys.stdin.read()
    emit = lambda e: print(json.dumps(e), flush=True)
    emit({"type": "system", "subtype": "init", "model": "stand-in-model", "tools": ["mcp__wheel__card"],
          "mcp_servers": [{"name": n, "status": "connected"} for n in config["mcpServers"]]})
    calls = 0
    for name, server in config["mcpServers"].items():
        proc = subprocess.Popen([server["command"], *server["args"]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                env=server["env"])
        def rpc(i, method, params=None):
            proc.stdin.write((json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}) + "\\n").encode())
            proc.stdin.flush()
            return json.loads(proc.stdout.readline())
        rpc(1, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "stand-in"}})
        for i, (tool, arguments) in enumerate([("state", {})], 2):
            calls += 1
            emit({"type": "assistant", "message": {"model": "stand-in-model", "content": [
                {"type": "tool_use", "id": f"{name}{i}", "name": f"mcp__{name}__" + tool, "input": arguments}]}})
            reply = rpc(i, "tools/call", {"name": tool, "arguments": arguments})
            emit({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"{name}{i}",
                                                         "content": reply["result"]["content"]}]}})
        proc.stdin.close(); proc.wait(30)
    emit({"type": "assistant", "message": {"model": "stand-in-model", "content": [{"type": "text", "text": "done: " + first[:20]}]}})
    emit({"type": "result", "subtype": "success", "result": "done", "num_turns": calls + 1, "usage": {}})
    ''')

LOOPING = textwrap.dedent('''\
    #!PYTHON
    import json, sys, time
    if sys.argv[1:] == ["--version"]:
        print("0.0 (looping stand-in)"); sys.exit(0)
    sys.stdin.read()
    for i in range(1000):
        print(json.dumps({"type": "assistant", "message": {"model": "m", "content": [
            {"type": "tool_use", "id": str(i), "name": "mcp__wheel__card", "input": {}}]}}), flush=True)
        time.sleep(0.01)
    ''')


def write_client(directory: Path, text: str) -> Path:
    path = directory / "client"
    path.write_text(text.replace("PYTHON", sys.executable), encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


class Launcher(unittest.TestCase):
    def test_instructions_name_the_task_and_contain_no_tool_call_or_value(self):
        text = (HERE / "INSTRUCTIONS-1-checkpoint-specimens.md").read_text(encoding="utf-8")
        for forbidden in ("mcp__", '"set"', "expected_revision", "[mm]", "[m]", "request_id\":"):
            self.assertNotIn(forbidden, text)
        self.assertIn("card", text)

    def test_completion_instructions_contain_no_tool_call_and_supply_no_second_edit(self):
        for session in (2, 3, 4):
            with self.subTest(session):
                text = (HERE / launcher.SESSIONS[session]["instructions"]).read_text(encoding="utf-8")
                for forbidden in ("mcp__", '"set"', "request_id\":", "{\""):
                    self.assertNotIn(forbidden, text)
                self.assertIn("card", text)
        for session in (2, 4):
            text = (HERE / launcher.SESSIONS[session]["instructions"]).read_text(encoding="utf-8")
            for forbidden in ("expected revision", "sha256:", "[mm]", "[m]"):
                self.assertNotIn(forbidden, text)
        # DEC-013: session 3's invalid value and replaced revision are given, to be submitted as given.
        text = (HERE / launcher.SESSIONS[3]["instructions"]).read_text(encoding="utf-8")
        from ontokin.bundle import load_bundle
        start = load_bundle(json.loads((launcher.ROOT / launcher.SESSIONS[3]["projects"]["wheel"]).read_text(
            encoding="utf-8"))).program_revision
        self.assertIn(start, text)

    def test_session_3_starts_after_a_recorded_second_client_edit(self):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary) / "s3"
            launcher.main(["--session", "3", "--output-dir", str(out), "--client", "/usr/bin/true", "--dry-run"])
            given = json.loads((out / "given.json").read_text(encoding="utf-8"))
            second = given["second_client"]
            self.assertEqual(second["path"], "wheel_tire.flange_height")
            self.assertNotEqual(second["from_revision"], second["to_revision"])
            self.assertEqual(given["start_revisions"]["wheel"], second["to_revision"])
            text = (HERE / launcher.SESSIONS[3]["instructions"]).read_text(encoding="utf-8")
            self.assertIn(second["from_revision"], text)

    def test_limits_above_the_owners_authorization_are_refused(self):
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaises(SystemExit):
                launcher.main(["--session", "1", "--output-dir", str(Path(temporary) / "s"), "--time-limit", "901",
                               "--dry-run"])

    def test_a_scripted_session_is_recorded_and_verified(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, STAND_IN)
            out = base / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--blender", "/nonexistent/Blender"])
            self.assertEqual(code, 0)
            record = json.loads((out / "SESSION-RECORD.json").read_text(encoding="utf-8"))
            self.assertEqual(set(record["projects"]), {"wheel", "panel", "housing"})
            self.assertEqual([s["tool"] for s in record["sequence"] if "tool" in s],
                             ["mcp__wheel__state", "mcp__panel__state", "mcp__housing__state"])
            given = json.loads((out / "given.json").read_text(encoding="utf-8"))
            self.assertNotIn(str(Path.home()), json.dumps(given["argv"]))
            self.assertIn("--strict-mcp-config", given["argv"])
            verified = verifier.main([str(out)])
            self.assertEqual(verified, 0)
            report = json.loads((out / "VERIFY.json").read_text(encoding="utf-8"))
            self.assertTrue(report["record"]["every_action_is_an_adapter_tool_call"])
            self.assertEqual(report["projects"]["wheel"]["edits"], [])

    def test_the_tool_call_limit_stops_the_client(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, LOOPING)
            out = base / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--blender", "/nonexistent/Blender", "--tool-call-limit", "5"])
            self.assertEqual(code, 1)
            record = json.loads((out / "SESSION-RECORD.json").read_text(encoding="utf-8"))
            self.assertEqual(record["stopped_by"], "tool_call_limit")


if __name__ == "__main__":
    unittest.main()
