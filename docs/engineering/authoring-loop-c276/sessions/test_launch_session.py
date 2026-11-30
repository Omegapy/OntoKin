"""Tests of the C276 session launcher with a scripted stand-in for the client. No model is called."""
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

STAND_IN = textwrap.dedent('''\
    #!PYTHON
    """Scripted stand-in for the client: reads the MCP config, calls three tools, prints stream-json."""
    import json, subprocess, sys
    if sys.argv[1:] == ["--version"]:
        print("0.0 (stand-in)"); sys.exit(0)
    args = sys.argv[1:]
    config = json.load(open(args[args.index("--mcp-config") + 1]))
    server = config["mcpServers"]["ontokin"]
    first = sys.stdin.read()
    proc = subprocess.Popen([server["command"], *server["args"]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            env=server["env"])
    def rpc(i, method, params=None):
        proc.stdin.write((json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}) + "\\n").encode())
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())
    emit = lambda e: print(json.dumps(e), flush=True)
    rpc(1, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "stand-in"}})
    emit({"type": "system", "subtype": "init", "model": "stand-in-model", "tools": ["mcp__ontokin__card"],
          "mcp_servers": [{"name": "ontokin", "status": "connected"}]})
    for i, (name, arguments) in enumerate([("card", {}), ("state", {}), ("help", {"topic": "edit"})], 2):
        emit({"type": "assistant", "message": {"model": "stand-in-model", "content": [
            {"type": "tool_use", "id": f"t{i}", "name": "mcp__ontokin__" + name, "input": arguments}]}})
        reply = rpc(i, "tools/call", {"name": name, "arguments": arguments})
        emit({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{i}",
                                                     "content": reply["result"]["content"]}]}})
    emit({"type": "assistant", "message": {"model": "stand-in-model", "content": [{"type": "text", "text": "done: " + first[:20]}]}})
    emit({"type": "result", "subtype": "success", "result": "done", "num_turns": 4, "usage": {}})
    proc.stdin.close(); proc.wait(20)
    ''')

LOOPING = textwrap.dedent('''\
    #!PYTHON
    import json, sys, time
    if sys.argv[1:] == ["--version"]:
        print("0.0 (looping stand-in)"); sys.exit(0)
    sys.stdin.read()
    for i in range(1000):
        print(json.dumps({"type": "assistant", "message": {"model": "m", "content": [
            {"type": "tool_use", "id": str(i), "name": "mcp__ontokin__card", "input": {}}]}}), flush=True)
        time.sleep(0.01)
    ''')


def write_client(directory: Path, text: str) -> Path:
    path = directory / "client"
    path.write_text(text.replace("PYTHON", sys.executable), encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


class LauncherTests(unittest.TestCase):
    def test_a_session_with_the_stand_in_records_tool_calls_and_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, STAND_IN)
            out = base / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--time-limit", "120"])
            self.assertEqual(code, 0)
            record = json.loads((out / "SESSION-RECORD.json").read_text())
            self.assertEqual(record["model_reported_by_client"]["messages"], ["stand-in-model"])
            self.assertEqual([c.get("tool") for c in record["sequence"] if "tool" in c],
                             ["mcp__ontokin__card", "mcp__ontokin__state", "mcp__ontokin__help"])
            self.assertEqual([c["tool"] for c in record["adapter_calls"]], ["card", "state", "help"])
            for call in record["adapter_calls"]:
                self.assertGreater(call["envelope_bytes"], call["result_bytes"])
                self.assertIn("duration_s", call)
            self.assertEqual(record["protocol"], {"requested": "2025-11-25", "answered": "2025-11-25"})
            self.assertEqual(record["interventions"], [])
            code_text = (out / "session-code.txt").read_text().strip()
            self.assertEqual(len(code_text), 4)
            log = (out / "adapter.log").read_text()
            self.assertNotIn(code_text, (out / "stream.jsonl").read_text())
            self.assertIn("--session-code", json.dumps(json.loads((out / "mcp.json").read_text())))
            self.assertNotIn(code_text, log)

    def test_the_only_tool_source_is_the_adapter_and_built_in_tools_are_removed(self):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary) / "session"
            self.assertEqual(launcher.main(["--session", "3", "--output-dir", str(out), "--client", "/usr/bin/true",
                                            "--python", sys.executable, "--dry-run"]), 0)
            given = json.loads((out / "given.json").read_text())
            argv = given["argv"]
            self.assertEqual(argv[argv.index("--tools") + 1], "")
            self.assertIn("--strict-mcp-config", argv)
            self.assertIn("--no-session-persistence", argv)
            self.assertTrue(all(t.startswith("mcp__ontokin__") for t in given["allowed_tools"]))
            servers = json.loads((out / "mcp.json").read_text())["mcpServers"]
            self.assertEqual(list(servers), ["ontokin"])
            self.assertEqual(servers["ontokin"]["args"][:3], ["-B", "-m", "ontokin.authoring"])
            self.assertIn("CLAUDE_CODE_DISABLE_AUTO_MEMORY", given["environment_names"])
            self.assertIn("CLAUDE_CODE_DISABLE_CLAUDE_MDS", given["environment_names"])
            self.assertEqual(given["first_message"], (HERE / "INSTRUCTIONS-3-second-object.md").read_text())

    def test_session_2_starts_from_a_revision_that_a_second_client_replaced(self):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary) / "session"
            launcher.main(["--session", "2", "--output-dir", str(out), "--client", "/usr/bin/true",
                           "--python", sys.executable, "--dry-run"])
            given = json.loads((out / "given.json").read_text())
            stale = "sha256:8f9d976568e2a9fa39573e3fb90f616529097241a098b21d4eb22eabe4b7032f"
            self.assertEqual(given["start_revision"], stale)
            self.assertNotEqual(given["accepted_before_session"], stale)
            self.assertIn(stale, given["first_message"])

    def test_the_tool_call_limit_stops_the_client(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, LOOPING)
            out = base / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--tool-call-limit", "5", "--time-limit", "60"])
            self.assertEqual(code, 1)
            self.assertEqual(json.loads((out / "SESSION-RECORD.json").read_text())["stopped_by"], "tool_call_limit")

    def test_instructions_name_no_second_edit(self):
        text = (HERE / "INSTRUCTIONS-1-rack-loop.md").read_text()
        self.assertNotRegex(text, r"\d\.\d+\[m\]")
        self.assertIn("in your own words", text)

    def test_output_inside_the_checkout_is_refused(self):
        with self.assertRaises(SystemExit):
            launcher.main(["--session", "1", "--output-dir", str(launcher.ROOT / "build" / "c276-session"),
                           "--client", "/usr/bin/true", "--dry-run"])


if __name__ == "__main__":
    unittest.main()
