"""The provider adapter of the chosen method: Claude Code as a child process (TASK-036).

EXECUTION-CONTRACT.md fixes the method: for every attempt the runner starts the installed
`claude` client as a fresh, non-interactive session on the owner's subscription, model
claude-opus-5-5 at effort medium, with its built-in tools removed and the trial's tools offered
through `mcp_bridge.py`. The adapter reads the client's event stream as it is written, reports
each model call to the runner's hooks and holds each bridged tool call until the response that
requested it has been reported (trial contract version 3, section 5). It never reads or writes a
credential: the client holds its own login. With `capture_url` it points the client at the
local recorder instead (no model call), with a placeholder key that is no credential.
Standard library only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import secrets
import socketserver
import subprocess
import sys
import tempfile
import threading
import time

from common import RUNNER, canonical, sha256
from provider import ThreadEnd, ToolCall, Reply
from usage import from_anthropic

PREFIX = "mcp__trial__"
SWITCHES = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_TOOL_SEARCH": "false",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1"}
PLACEHOLDER_KEY = "c274-capture-placeholder-not-a-credential"


class ClaudeCliProvider:
    method = "cli"

    def __init__(self, claude: Path, work_root: Path, model: str = "claude-opus-5-5", effort: str = "medium",
                 capture_url: str | None = None, purpose: str = "trial", match_wait_s: float = 20.0,
                 extra_env: dict | None = None):
        self.claude, self.work_root = Path(claude), Path(work_root)
        self.model, self.effort, self.capture_url, self.purpose = model, effort, capture_url, purpose
        self.match_wait_s = match_wait_s
        self.extra_env = dict(extra_env or {})
        raw = self.claude.resolve().read_bytes()
        self.client_sha256 = sha256(raw)
        self.client_version = subprocess.run([str(self.claude), "--version"], capture_output=True, text=True,
                                             timeout=60).stdout.strip()

    def configuration(self) -> dict:
        return {"provider": "anthropic via Claude Code (owner's subscription)" if not self.capture_url else "local recorder (capture)",
                "model": self.model, "effort": self.effort, "method": "cli", "client": "claude",
                "clientVersion": self.client_version, "clientSha256": self.client_sha256,
                "fallbacks": "none: switchModelsOnFlag false, no --fallback-model", "sampling": "not settable",
                "maxOutputTokensPerCall": "the attempt's remaining output allowance at the client's start, through CLAUDE_CODE_MAX_OUTPUT_TOKENS",
                "purpose": self.purpose}

    def argv(self, system: str, mcp_config: Path, allowed: list[str]) -> list[str]:
        return [str(self.claude), "-p", "--input-format", "text", "--output-format", "stream-json", "--verbose",
                "--include-partial-messages", "--model", self.model, "--effort", self.effort,
                "--system-prompt", system, "--tools", "", "--strict-mcp-config", "--mcp-config", str(mcp_config),
                "--allowedTools", ",".join(allowed), "--permission-prompts", "none", "--restricted",
                "--settings", json.dumps({"switchModelsOnFlag": False}), "--disable-slash-commands",
                "--no-session-persistence"]

    def environment(self, scratch: Path, extra: dict | None = None) -> dict:
        # USER and LOGNAME let the client find the owner's own login in the system keychain; their
        # values are the account's names and are never written to a committed record.
        env = {"HOME": os.environ.get("HOME", str(scratch)), "USER": os.environ.get("USER", ""),
               "LOGNAME": os.environ.get("LOGNAME", os.environ.get("USER", "")), "PATH": "/usr/bin:/bin",
               "LANG": "C.UTF-8", "TMPDIR": str(scratch) + "/", **SWITCHES, **(extra or {})}
        if self.capture_url:
            env.update({"ANTHROPIC_BASE_URL": self.capture_url, "ANTHROPIC_API_KEY": PLACEHOLDER_KEY})
        return env

    # ------------------------------------------------------------------------------------------------
    def run(self, attempt_id, system, first_message, tools, hooks) -> ThreadEnd:
        work = self.work_root / attempt_id
        work.mkdir(parents=True)
        (work / "tmp").mkdir()
        # The client tells the model its working directory; a neutral empty directory says nothing of the run.
        cwd = Path(tempfile.mkdtemp(prefix="thread-", dir="/private/tmp"))
        (work / "cwd.txt").write_text(str(cwd), encoding="utf-8")
        tools_path = work / "tools.json"
        tools_path.write_text(json.dumps(tools, ensure_ascii=False), encoding="utf-8")
        lock = threading.RLock()
        state = {"call": 0, "pending": [], "released": {}, "stop": False, "stop_after": False, "results": [],
                 "kill": False, "blocks": {}, "usage": None, "stop_reason": None, "model": None, "raw": []}
        cond = threading.Condition(lock)
        token = secrets.token_hex(16)
        adapter = self

        class Handler(socketserver.StreamRequestHandler):
            def handle(self):
                line = self.rfile.readline()
                try:
                    request = json.loads(line)
                except ValueError:
                    return
                if request.get("token") != token:
                    self.wfile.write(b'{"text": "refused", "is_error": true}\n')
                    return
                answer = adapter._tool(state, cond, hooks, request.get("name"), request.get("arguments"))
                self.wfile.write((json.dumps(answer) + "\n").encode())

        server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        mcp = {"mcpServers": {"trial": {"type": "stdio", "command": sys.executable,
                                        "args": ["-I", "-B", str(RUNNER / "mcp_bridge.py")],
                                        "env": {"C274_BRIDGE": f"127.0.0.1:{server.server_address[1]}",
                                                "C274_TOKEN": token, "C274_TOOLS": str(tools_path)}}}}
        mcp_path = work / "mcp.json"
        mcp_path.write_text(json.dumps(mcp), encoding="utf-8")
        allowed = [PREFIX + t["name"] for t in tools]
        argv = self.argv(system, mcp_path, allowed)
        cap = getattr(hooks, "output_cap_per_call", None)
        # The client sends max_tokens 128,000 unless told otherwise; one call may take no more than the attempt's
        # remaining output allowance, so the output limit is overshot by less than one call (review 1, M4).
        env = self.environment(work / "tmp", {**(self.extra_env or {}),
                                              **({"CLAUDE_CODE_MAX_OUTPUT_TOKENS": str(cap())} if cap else {})})
        given = canonical({"argv": [a if a != system else f"<system text, sha256 {sha256(system.encode())}>" for a in argv],
                           "environmentNames": sorted(env), "system": system, "firstMessage": first_message,
                           "tools": tools})
        (work / "given.json").write_bytes(given)
        state["given"] = given
        stream_log = open(work / "stream.jsonl", "wb")
        stderr = open(work / "stderr.log", "wb")
        proc = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
                                cwd=str(cwd), env=env)
        state["proc"] = proc
        proc.stdin.write(first_message.encode("utf-8"))
        proc.stdin.close()
        # The attempt's clock is running: the client's start and its first call are bounded by what remains of it.
        remaining = getattr(hooks, "remaining_wall_s", None)
        report, deadline = None, [time.monotonic() + (remaining() if remaining else 3600)]

        def watchdog():
            while proc.poll() is None:
                if time.monotonic() > deadline[0]:
                    with cond:
                        hooks.on_request(state["call"] + 1, None)   # records the wall limit
                        state["stop"] = True
                    self._kill(proc)
                    return
                time.sleep(0.2)
        threading.Thread(target=watchdog, daemon=True).start()
        try:
            for raw in proc.stdout:
                stream_log.write(raw)
                stream_log.flush()
                try:
                    event = json.loads(raw)
                except ValueError:
                    continue
                kind = event.get("type")
                if kind == "result":
                    report = event
                    continue
                if kind == "system" and event.get("subtype") == "init":
                    state["init"] = event
                    continue
                if kind != "stream_event":
                    continue
                api = event.get("event", {})
                with cond:
                    if state["stop"] and not state["stop_after"]:
                        continue
                    self._api_event(state, cond, hooks, api, deadline)
                    if state["kill"]:
                        self._kill(proc)
        finally:
            proc.wait(timeout=60)
            server.shutdown()
            server.server_close()
            stream_log.close()
            stderr.close()
        report = report or {}
        (work / "result.json").write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")
        if state["stop"] or state["kill"]:
            return ThreadEnd("stopped", report=report)
        if proc.returncode != 0 or report.get("is_error"):
            tail = (work / "stderr.log").read_bytes()[-1500:].decode("utf-8", "replace")
            return ThreadEnd("incident", {"kind": "provider_error",
                                          "detail": f"the client exited {proc.returncode}: {report.get('subtype')} {tail}"}, report)
        return ThreadEnd("model_ended", report=report)

    def _kill(self, proc) -> None:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

    def _api_event(self, state, cond, hooks, api, deadline) -> None:
        kind = api.get("type")
        if kind == "message_start":
            state["call"] += 1
            state["blocks"], state["stop_reason"] = {}, None
            message = api.get("message", {})
            state["usage"] = dict(message.get("usage") or {})
            state["model"] = message.get("model")
            given = state.pop("given", None)
            request = given if given is not None else canonical({"toolResultsSinceLastCall": state["results"]})
            state["results"] = []
            allowance = hooks.on_request(state["call"], request)
            if allowance.stop:
                state["stop"], state["kill"] = True, True
                return
            deadline[0] = time.monotonic() + allowance.timeout_s
            state["message_raw"] = [api]
        elif kind in ("content_block_start", "content_block_delta", "content_block_stop"):
            state.setdefault("message_raw", []).append(api)
            index = api.get("index")
            if kind == "content_block_start":
                block = api.get("content_block", {})
                state["blocks"][index] = {"type": block.get("type"), "text": block.get("text", ""),
                                          "id": block.get("id"), "name": block.get("name"), "json": ""}
            elif kind == "content_block_delta":
                delta, block = api.get("delta", {}), state["blocks"].get(index)
                if block is None:
                    return
                if delta.get("type") == "text_delta":
                    block["text"] += delta.get("text", "")
                elif delta.get("type") == "input_json_delta":
                    block["json"] += delta.get("partial_json", "")
        elif kind == "message_delta":
            state.setdefault("message_raw", []).append(api)
            state["stop_reason"] = api.get("delta", {}).get("stop_reason")
            usage = api.get("usage") or {}
            for name, value in usage.items():
                state["usage"][name] = value
            state["usage"]["_output_from_message_delta"] = "output_tokens" in usage
        elif kind == "message_stop":
            state.setdefault("message_raw", []).append(api)
            blocks, released = [], []
            for index in sorted(state["blocks"]):
                b = state["blocks"][index]
                if b["type"] == "text" and b["text"]:
                    blocks.append({"type": "text", "text": b["text"]})
                elif b["type"] == "tool_use":
                    try:
                        arguments = json.loads(b["json"]) if b["json"] else {}
                    except ValueError:
                        arguments = {"_unparsed": b["json"]}
                    name = b["name"][len(PREFIX):] if (b["name"] or "").startswith(PREFIX) else b["name"]
                    blocks.append({"type": "tool_call", "id": b["id"], "name": name, "arguments": arguments})
                    released.append((b["id"], name, arguments, b["name"]))
            usage_raw = dict(state["usage"] or {})
            exact_output = usage_raw.pop("_output_from_message_delta", False)
            usage = from_anthropic(usage_raw)
            if usage is not None and not exact_output:
                usage.output = None
            reply = Reply(blocks, state["stop_reason"], usage, usage_raw, state["model"], None, None,
                          canonical(state.get("message_raw", [])))
            verdict = hooks.on_response(state["call"], reply)
            for ident, name, arguments, wire in released:
                if not wire.startswith(PREFIX):
                    continue      # a built-in of the client (EndConversation): it ends the thread, not a trial tool
                state["pending"].append({"id": ident, "name": name, "arguments": arguments, "call": state["call"],
                                         "allowed": verdict.execute_tools})
            if verdict.stop:
                state["stop"] = True
                if verdict.execute_tools and any(w.startswith(PREFIX) for *_, w in released):
                    state["stop_after"] = True
                else:
                    state["kill"] = True
            cond.notify_all()

    def _tool(self, state, cond, hooks, name, arguments) -> dict:
        wire = name or ""
        name = wire[len(PREFIX):] if wire.startswith(PREFIX) else wire
        with cond:
            end = time.monotonic() + self.match_wait_s
            match = None
            while match is None:
                match = next((p for p in state["pending"] if p["name"] == name and p["arguments"] == arguments), None)
                if match is None:
                    remaining = end - time.monotonic()
                    if remaining <= 0:
                        return {"text": "error: the runner could not match this call to a model response", "is_error": True}
                    cond.wait(timeout=remaining)
            state["pending"].remove(match)
            if not match["allowed"]:
                return {"text": "the attempt has ended; this call was not executed", "is_error": True}
            outcome = hooks.on_tool_call(match["call"], ToolCall(match["id"], name, arguments))
            state["results"].append({"id": match["id"], "text": outcome.text, "is_error": outcome.is_error})
            if outcome.stop or (state["stop_after"] and not state["pending"]):
                state["stop"], state["kill"] = True, True
                threading.Timer(0.5, self._kill, args=(state["proc"],)).start()
            return {"text": outcome.text, "is_error": outcome.is_error}
