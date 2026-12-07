"""A small scripted MCP client for the adapter: tests, measurements and first-use checks.

It starts ``python -m ontokin.authoring serve`` as a child process and speaks JSON-RPC over its
standard input and output. It is no model and carries no authorization.
"""
from __future__ import annotations

import base64
import json
import os
from pathlib import Path
import subprocess
import sys
import threading


class StdioClient:
    def __init__(self, process: subprocess.Popen):
        self.process = process
        self.serial = 0
        self.unsolicited: list = []

    @classmethod
    def start(cls, *, store: Path, project: str, outputs: Path, extra: list[str] | None = None, env: dict | None = None,
              python: str | None = None, cwd: Path | None = None, tools: str | None = "all"):
        """Start the adapter. A scripted client lists every operation (``tools="all"``) unless it asks for the
        model's listing (``tools="model"``) or for the adapter's default (``tools=None``)."""
        root = Path(__file__).resolve().parents[2]
        command = [python or sys.executable, "-B", "-m", "ontokin.authoring", "serve", "--store", str(store),
                   "--project", project, "--outputs", str(outputs), *(["--tools", tools] if tools else []),
                   *(extra or [])]
        environment = env if env is not None else {"PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                                                    "PYTHONPATH": str(root)}
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   env=environment, cwd=str(cwd or root))
        client = cls(process)
        client._stderr = []
        threading.Thread(target=lambda: client._stderr.extend(process.stderr), daemon=True).start()
        return client

    def send_raw(self, raw: bytes) -> None:
        self.process.stdin.write(raw)
        self.process.stdin.flush()

    def send(self, message: dict) -> None:
        self.send_raw(json.dumps(message, separators=(",", ":")).encode("utf-8") + b"\n")

    def receive(self) -> tuple[dict, bytes]:
        line = self.process.stdout.readline()
        if not line:
            raise EOFError("the adapter closed its output; stderr: " + b"".join(self._stderr[-5:]).decode("utf-8", "replace"))
        return json.loads(line), line

    def request(self, method: str, params: dict | None = None) -> tuple[dict, bytes]:
        self.serial += 1
        ident = self.serial
        message = {"jsonrpc": "2.0", "id": ident, "method": method}
        if params is not None:
            message["params"] = params
        self.send(message)
        while True:
            reply, raw = self.receive()
            if reply.get("id") == ident:
                return reply, raw
            self.unsolicited.append(reply)

    def initialize(self, version: str = "2025-11-25") -> dict:
        reply, _ = self.request("initialize", {"protocolVersion": version, "capabilities": {},
                                               "clientInfo": {"name": "ontokin-scripted-client", "version": "1"}})
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return reply

    def tool(self, name: str, arguments: dict) -> dict:
        reply, raw = self.request("tools/call", {"name": name, "arguments": arguments})
        if "error" in reply:
            return {"rpc_error": reply["error"], "envelope": raw}
        result = reply["result"]
        return {"structured": result.get("structuredContent"), "content": result["content"],
                "is_error": result.get("isError", False), "envelope": raw}

    def read_resource(self, uri: str) -> dict:
        reply, raw = self.request("resources/read", {"uri": uri})
        if "error" in reply:
            return {"rpc_error": reply["error"], "envelope": raw}
        item = reply["result"]["contents"][0]
        return {"data": base64.b64decode(item["blob"]), "mime_type": item["mimeType"], "envelope": raw}

    def stderr_text(self) -> str:
        return b"".join(self._stderr).decode("utf-8", "replace")

    def close(self) -> int:
        if self.process.poll() is None:
            self.process.stdin.close()
            try:
                self.process.wait(20)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(5)
        for stream in (self.process.stdout, self.process.stderr):
            try:
                stream.close()
            except Exception:
                pass
        return self.process.returncode
