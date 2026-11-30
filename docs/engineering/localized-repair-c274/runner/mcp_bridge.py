"""The trial's tool bridge: a minimal MCP server over standard input and output (TASK-036).

The Claude Code client starts this file as its only MCP server. It offers the route's frozen
tool definitions and forwards every `tools/call` to the runner over a local socket, with a
token that the runner gave it; it executes nothing itself. Standard library only.
Environment: C274_BRIDGE (host:port), C274_TOKEN, C274_TOOLS (path of the tool definitions as
sent: a JSON list of {name, description, input_schema}).
"""
from __future__ import annotations

import json
import os
import socket
import sys


def runner_call(name: str, arguments) -> dict:
    host, port = os.environ["C274_BRIDGE"].rsplit(":", 1)
    with socket.create_connection((host, int(port)), timeout=900) as conn:
        conn.sendall((json.dumps({"token": os.environ["C274_TOKEN"], "name": name, "arguments": arguments}) + "\n").encode())
        data = b""
        while not data.endswith(b"\n"):
            chunk = conn.recv(65536)
            if not chunk:
                break
            data += chunk
    return json.loads(data or b'{"text": "the runner did not answer", "is_error": true}')


def main() -> int:
    tools = json.loads(open(os.environ["C274_TOOLS"], encoding="utf-8").read())
    listed = [{"name": t["name"], "description": t["description"], "inputSchema": t["input_schema"]} for t in tools]
    for line in sys.stdin:
        if not line.strip():
            continue
        message = json.loads(line)
        method, ident = message.get("method"), message.get("id")
        if ident is None:          # a notification
            continue
        if method == "initialize":
            result = {"protocolVersion": message.get("params", {}).get("protocolVersion", "2025-06-18"),
                      "capabilities": {"tools": {}}, "serverInfo": {"name": "trial", "version": "1"}}
        elif method == "tools/list":
            result = {"tools": listed}
        elif method == "tools/call":
            params = message.get("params", {})
            answer = runner_call(params.get("name"), params.get("arguments"))
            result = {"content": [{"type": "text", "text": answer["text"]}], "isError": bool(answer["is_error"])}
        elif method == "ping":
            result = {}
        else:
            reply = {"jsonrpc": "2.0", "id": ident, "error": {"code": -32601, "message": f"unknown method {method}"}}
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
            continue
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": ident, "result": result}) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
