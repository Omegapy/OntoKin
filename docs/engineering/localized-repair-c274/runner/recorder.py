"""A local stand-in of the Anthropic Messages API for the capture check (TASK-037, DEC-010).

It listens on 127.0.0.1, records every request that a client sends it (body byte for byte; any
header that carries a credential replaced by `<credential>`), and answers each `/v1/messages`
request from a script, as a streamed Messages response. It calls no model and uses no plan.
A script turn is {"content": [blocks], "usage": {...}, "stop_reason": ...}; a function of the
request body may stand in for a turn. Standard library only.
"""
from __future__ import annotations

import http.server
import json
import time
import threading
from pathlib import Path

from common import sha256

CREDENTIAL_HEADERS = {"authorization", "x-api-key", "cookie", "proxy-authorization", "anthropic-oauth"}


class Recorder:
    def __init__(self, out_dir: Path, script: list, model: str = "claude-opus-5-5"):
        self.out = Path(out_dir)
        self.out.mkdir(parents=True, exist_ok=True)
        self.script, self.model, self.turn, self.requests = list(script), model, 0, []
        recorder = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _record(self, body: bytes) -> dict:
                headers = {k: ("<credential>" if k.lower() in CREDENTIAL_HEADERS else v) for k, v in self.headers.items()}
                n = len(recorder.requests) + 1
                (recorder.out / f"request-{n:03d}.body").write_bytes(body)
                entry = {"n": n, "method": self.command, "path": self.path, "headers": headers,
                         "bodyBytes": len(body), "bodySha256": sha256(body),
                         "credentialHeadersReplaced": sorted(k for k in self.headers.keys() if k.lower() in CREDENTIAL_HEADERS)}
                recorder.requests.append(entry)
                with (recorder.out / "requests.jsonl").open("a", encoding="utf-8") as stream:
                    stream.write(json.dumps(entry) + "\n")
                return entry

            def do_GET(self):
                self._record(b"")
                self.send_response(404)
                self.end_headers()

            def do_POST(self):
                body = self.rfile.read(int(self.headers.get("content-length") or 0))
                self._record(body)
                if not self.path.startswith("/v1/messages") or "count_tokens" in self.path:
                    self.send_response(404)
                    self.end_headers()
                    return
                request = json.loads(body or b"{}")
                turn = recorder.next_turn(request)
                time.sleep(float(turn.get("delay_s", 0)) if isinstance(turn, dict) else 0)   # a slow provider
                self.send_response(200)
                self.send_header("content-type", "text/event-stream")
                self.end_headers()
                for event, data in recorder.events(turn, request):
                    self.wfile.write(f"event: {event}\ndata: {json.dumps(data)}\n\n".encode())
                    self.wfile.flush()

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server.server_address[1]}"

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.server.shutdown()
        self.server.server_close()

    def next_turn(self, request: dict) -> dict:
        self.turn += 1
        turn = self.script[self.turn - 1] if self.turn <= len(self.script) else {"content": [{"type": "text", "text": "done"}]}
        return turn(request) if callable(turn) else turn

    def events(self, turn: dict, request: dict):
        usage = {"input_tokens": 100, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 1}
        usage.update(turn.get("usage_start", {}))
        mid = f"msg_c274_{self.turn:03d}"
        yield "message_start", {"type": "message_start", "message": {"id": mid, "type": "message", "role": "assistant",
                                "model": turn.get("model", self.model), "content": [], "stop_reason": None,
                                "stop_sequence": None, "usage": usage}}
        content = turn.get("content", [])
        for index, block in enumerate(content):
            if block["type"] == "text":
                yield "content_block_start", {"type": "content_block_start", "index": index, "content_block": {"type": "text", "text": ""}}
                yield "content_block_delta", {"type": "content_block_delta", "index": index, "delta": {"type": "text_delta", "text": block["text"]}}
            else:
                yield "content_block_start", {"type": "content_block_start", "index": index,
                                              "content_block": {"type": "tool_use", "id": block["id"], "name": block["name"], "input": {}}}
                yield "content_block_delta", {"type": "content_block_delta", "index": index,
                                              "delta": {"type": "input_json_delta", "partial_json": json.dumps(block["input"])}}
            yield "content_block_stop", {"type": "content_block_stop", "index": index}
        stop = turn.get("stop_reason", "tool_use" if any(b["type"] == "tool_use" for b in content) else "end_turn")
        yield "message_delta", {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None},
                                "usage": {"output_tokens": turn.get("output_tokens", 20)}}
        yield "message_stop", {"type": "message_stop"}
