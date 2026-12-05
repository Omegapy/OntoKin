"""Tests of the C283 session launcher and verifier with a scripted stand-in for the client. No model is called.

    .venv/bin/python -B -m unittest docs/engineering/stage3-geometry-repair-c283/sessions/test_launch_session.py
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
    emit({"type": "system", "subtype": "init", "model": "stand-in-model", "tools": ["mcp__car__card"],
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
            {"type": "tool_use", "id": str(i), "name": "mcp__car__card", "input": {}}]}}), flush=True)
        time.sleep(0.01)
    ''')


def write_client(directory: Path, text: str) -> Path:
    path = directory / "client"
    path.write_text(text.replace("PYTHON", sys.executable), encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


class Launcher(unittest.TestCase):
    def dry(self, base: Path, name: str, *extra: str) -> dict:
        self.assertEqual(launcher.main([*extra, "--output-dir", str(base / name), "--client", "/usr/bin/true",
                                        "--dry-run"]), 0)
        return json.loads((base / name / "given.json").read_text(encoding="utf-8"))

    def test_instructions_name_the_task_and_contain_no_tool_call(self):
        import re
        for session in launcher.SESSIONS:
            with self.subTest(session):
                text = (HERE / launcher.SESSIONS[session]["instructions"]).read_text(encoding="utf-8")
                for forbidden in ("mcp__", '"set"', "request_id\":", "{\"", "instantiate", "front_axle_station",
                                  "sha256:"):
                    self.assertNotIn(forbidden, text)
                self.assertIn("card", text)
                # No parameter path to set, and no value in the source's unit form.
                self.assertIsNone(re.search(r"\b(car|enclosure)\.[a-z_]+", text))
                self.assertNotIn("[mm]", text)
        self.assertEqual(sum("{STALE_REVISION}" in (HERE / s["instructions"]).read_text(encoding="utf-8")
                             for s in launcher.SESSIONS.values()), 1)

    def test_limits_follow_the_owners_authorization(self):
        self.assertEqual(sorted(launcher.SESSIONS), [1, 2, 3, 4, 5])
        self.assertEqual({n: (s["time_limit_s"], s["tool_call_limit"]) for n, s in launcher.SESSIONS.items()},
                         {1: (1800, 80), 2: (1800, 80), 3: (1200, 60), 4: (900, 40), 5: (900, 50)})
        self.assertEqual({n: (s["tokens"]["output"], s["tokens"]["cache_read"]) for n, s in launcher.SESSIONS.items()},
                         {1: (40000, 3000000), 2: (40000, 3000000), 3: (25000, 1600000), 4: (25000, 1600000),
                          5: (25000, 1600000)})
        self.assertEqual((launcher.SESSION_CEILING, launcher.CONTINGENCY), (6, 6))

    def test_each_instruction_states_its_sessions_tool_call_limit(self):
        # C282's session 5 instructions said 40; C283's ceiling for session 5 is 50 (the owner's answer to TASK-002)
        for number, spec in launcher.SESSIONS.items():
            text = (HERE / spec["instructions"]).read_text(encoding="utf-8")
            self.assertIn(f"You have at most {spec['tool_call_limit']} tool calls for the whole session", text, number)
        self.assertEqual((launcher.MODEL, launcher.EFFORT), ("claude-opus-5-5", "medium"))
        with tempfile.TemporaryDirectory() as temporary:
            for argv in (["--session", "1", "--time-limit", "1801"], ["--session", "3", "--tool-call-limit", "61"], ["--session", "5", "--tool-call-limit", "51"],
                         ["--session", "2"], ["--contingency-of", "1"], ["--session", "1", "--contingency-of", "1",
                                                                         "--reason", "x"]):
                with self.subTest(argv), self.assertRaises(SystemExit):
                    launcher.main([*argv, "--output-dir", str(Path(temporary) / "s"), "--dry-run"])

    def test_a_changed_interface_is_refused(self):
        original = launcher.served_sha256
        launcher.served_sha256 = lambda: "sha256:" + "0" * 64
        try:
            with tempfile.TemporaryDirectory() as temporary:
                with self.assertRaises(SystemExit):
                    launcher.main(["--session", "1", "--output-dir", str(Path(temporary) / "s"), "--dry-run",
                                   "--client", "/usr/bin/true"])
                self.assertFalse((Path(temporary) / "s").exists())
        finally:
            launcher.served_sha256 = original

    def test_the_interface_served_is_the_frozen_one(self):
        self.assertEqual(launcher.served_sha256(), launcher.FROZEN_SERVED_SHA256)

    def test_sessions_1_to_4_continue_one_store_and_session_4_names_its_own_start_as_stale(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            given = [self.dry(base, "s1", "--session", "1")]
            for n in (2, 3, 4):
                given.append(self.dry(base, f"s{n}", "--session", str(n), "--previous", str(base / f"s{n - 1}")))
            self.assertEqual({g["store_dirs"]["car"] for g in given}, {given[0]["store_dirs"]["car"]})
            self.assertEqual([g["store"]["mode"] for g in given], ["new", "continue", "continue", "continue"])
            fourth = given[3]
            self.assertIsNone(fourth["second_client"])
            self.assertEqual(fourth["stale_revision"]["revision"], fourth["start_revisions"]["car"])
            self.assertIn(fourth["start_revisions"]["car"], fourth["first_message"])
            self.assertNotIn("{STALE_REVISION}", fourth["first_message"])
            self.assertEqual([g["stale_revision"] for g in given[:3]], [None, None, None])
            self.assertEqual(fourth["interface_served_sha256"], launcher.FROZEN_SERVED_SHA256)
            # No edit was made by the launcher: the store still accepts the revision it was created at.
            from ontokin.parametric.service import ParametricService
            service = ParametricService(Path(given[0]["store_dirs"]["car"]))
            try:
                self.assertEqual(service.accepted_revision("car"), given[0]["start_revisions"]["car"])
            finally:
                service.close()
            # A contingency of session 4 continues the same store, keeps session 4's stale revision and says why.
            extra = self.dry(base, "s6", "--contingency-of", "4", "--reason", "the time limit", "--previous",
                             str(base / "s4"))
            self.assertEqual((extra["session"], extra["contingency_of"]), (6, 4))
            self.assertEqual(extra["store_dirs"]["car"], given[0]["store_dirs"]["car"])
            self.assertEqual(extra["instructions_file"], "INSTRUCTIONS-4-recoveries.md")
            self.assertIn("the time limit", extra["first_message"])
            self.assertIn(fourth["stale_revision"]["revision"], extra["first_message"])
            self.assertEqual((extra["time_limit_s"], extra["tool_call_limit"]), (900, 40))

    def test_the_starting_projects(self):
        self.assertEqual(launcher.EXTERIOR, "examples/authoring/closed-exterior/bundle.json")
        self.assertEqual(launcher.ENCLOSURE, "examples/authoring/instrument-enclosure-fine/bundle.json")
        self.assertEqual(launcher.SESSIONS[5]["projects"], {"enclosure": launcher.ENCLOSURE})
        self.assertEqual(launcher.SESSIONS[5]["store"], "new")
        with tempfile.TemporaryDirectory() as temporary:
            given = self.dry(Path(temporary), "s5", "--session", "5")
            self.assertEqual(set(given["store_dirs"]), {"enclosure"})
            self.assertEqual(given["allowed_tools"][0].split("__")[1], "enclosure")

    def test_a_scripted_session_is_recorded_and_verified(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, STAND_IN)
            out = base / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--blender", "/nonexistent/Blender"])
            self.assertEqual(code, 0)
            record = json.loads((out / "SESSION-RECORD.json").read_text(encoding="utf-8"))
            self.assertEqual(set(record["projects"]), {"car"})
            self.assertEqual([s["tool"] for s in record["sequence"] if "tool" in s], ["mcp__car__state"])
            given = json.loads((out / "given.json").read_text(encoding="utf-8"))
            self.assertNotIn(str(Path.home()), json.dumps(given["argv"]))
            self.assertIn("--strict-mcp-config", given["argv"])
            self.assertEqual(verifier.main([str(out)]), 0)
            report = json.loads((out / "VERIFY.json").read_text(encoding="utf-8"))
            self.assertTrue(report["record"]["every_action_is_an_adapter_tool_call"])
            self.assertEqual(report["projects"]["car"]["edits"], [])

    def test_the_second_copy_is_made_and_agrees(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            client = write_client(base, STAND_IN)
            out, copy = base / "session", base / "other-disk" / "session"
            code = launcher.main(["--session", "1", "--output-dir", str(out), "--client", str(client),
                                  "--python", sys.executable, "--blender", "/nonexistent/Blender",
                                  "--second-copy", str(copy)])
            self.assertEqual(code, 0)
            first = json.loads((out / "SECOND-COPY.json").read_text(encoding="utf-8"))
            self.assertEqual(first, json.loads((copy / "SECOND-COPY.json").read_text(encoding="utf-8")))
            self.assertTrue(first["agree"])
            self.assertIn("SESSION-RECORD.json", first["sha256_second"])
            self.assertNotIn(str(base), json.dumps(first))
            self.assertNotIn(str(copy), (out / "SESSION-RECORD.json").read_text(encoding="utf-8"))
            # A continuing session copies the store that it continued as well.
            out2, copy2 = base / "session2", base / "other-disk" / "session2"
            self.assertEqual(launcher.main(["--session", "2", "--previous", str(out), "--output-dir", str(out2),
                                            "--client", str(client), "--python", sys.executable,
                                            "--blender", "/nonexistent/Blender", "--second-copy", str(copy2)]), 0)
            second = json.loads((copy2 / "SECOND-COPY.json").read_text(encoding="utf-8"))
            self.assertTrue(second["agree"])
            self.assertTrue(any(name.startswith("car/store-continued/") for name in second["only_in_second"]))
            # An existing directory is refused before anything starts.
            with self.assertRaises(SystemExit):
                launcher.main(["--session", "1", "--output-dir", str(base / "s3"), "--client", str(client),
                               "--second-copy", str(copy), "--dry-run"])
            self.assertFalse((base / "s3").exists())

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
