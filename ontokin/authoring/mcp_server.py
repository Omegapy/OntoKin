"""Production MCP adapter of ``ontokin.author/0.3``: JSON-RPC 2.0 over standard input and output.

Revision 2025-11-25 with its ``initialize`` handshake; one message per line; logs go to standard
error (and, when given, a log file) only. The adapter runs in one process with the service and
calls the concise interface directly; it opens no socket and reads no trial variable. Its
forwarding loop follows the shape of C274's bridge (one line in, one dispatch, one line out);
nothing is imported from the trial tree.
"""
from __future__ import annotations

import base64
import json
import sys
import threading
import time

from . import INTERFACE_ID, registry
from .interface import AuthoringInterface, compact

PROTOCOL_VERSION = "2025-11-25"
SUPPORTED = (PROTOCOL_VERSION,)
MAX_MESSAGE_BYTES = 262144
TOOL_TIMEOUT_S = 30.0
RENDER_TIMEOUT_S = 180.0
META_VERSION = "io.modelcontextprotocol/protocolVersion"
# The tools that submit one edit under the caller's request_id: a timeout answers outcome unknown with
# that request_id, and a cancel is forwarded to the service (C282 review finding 7: replace as edit).
EDITING_TOOLS = ("edit", "instantiate", "replace")


class Server:
    def __init__(self, interface: AuthoringInterface, *, log=None, tool_timeout: float = TOOL_TIMEOUT_S,
                 render_timeout: float = RENDER_TIMEOUT_S):
        self.interface = interface
        self.log_stream = log
        self.tool_timeout, self.render_timeout = tool_timeout, render_timeout
        self.initialized = False
        self.client = None
        self._out = None
        self._lock = threading.Lock()
        self._running: dict = {}  # JSON-RPC id -> {"cancelled": bool, "arguments": dict, "tool": str}

    def preview_wait(self) -> float:
        return self.render_timeout + min(150.0, self.render_timeout) + 15.0

    # -- output and log -------------------------------------------------------------------------
    def log(self, event: str, **fields) -> None:
        line = json.dumps({"t": round(time.time(), 6), "event": event, **fields}, ensure_ascii=False, default=str)
        print(line, file=sys.stderr, flush=True)
        if self.log_stream is not None:
            self.log_stream.write(line + "\n")
            self.log_stream.flush()

    def send(self, message: dict) -> int:
        raw = compact(message) + b"\n"
        with self._lock:
            self._out.write(raw)
            self._out.flush()
        return len(raw)

    NEXT = {-32700: "Send one JSON-RPC object per line, without embedded newlines.",
            -32600: "Send a JSON-RPC 2.0 request within the bound, after initialize.",
            -32601: "Call tools/list or resources/list for what this server offers.",
            -32602: "Check the tool name, the arguments or the resource uri; call tools/list or resources/list.",
            -32022: "Retry with protocolVersion 2025-11-25."}

    def error(self, ident, code: int, message: str, data=None) -> int:
        body = {"code": code, "message": message,
                "data": {**(data or {}), "next": self.NEXT.get(code, "Call tools/list.")}}
        return self.send({"jsonrpc": "2.0", "id": ident, "error": body})

    def reply(self, ident, result) -> int:
        return self.send({"jsonrpc": "2.0", "id": ident, "result": result})

    # -- loop -------------------------------------------------------------------------------------
    def serve(self, stdin, stdout) -> None:
        self._out = stdout
        self.log("start", interface=INTERFACE_ID, supported=list(SUPPORTED))
        while True:
            line = stdin.readline(MAX_MESSAGE_BYTES + 2)
            if not line:
                break
            if len(line) > MAX_MESSAGE_BYTES or (len(line) == MAX_MESSAGE_BYTES + 1 and not line.endswith(b"\n")):
                rest = line
                while rest and not rest.endswith(b"\n"):
                    rest = stdin.readline(MAX_MESSAGE_BYTES)
                self.log("oversize", bytes_at_least=len(line))
                self.error(None, -32600, f"The message exceeds the bound of {MAX_MESSAGE_BYTES} bytes.",
                           {"bound": MAX_MESSAGE_BYTES})
                continue
            if not line.strip():
                continue
            self.dispatch(line)
        for entry in list(self._running.values()):
            entry["thread"].join(5)
        self.log("stop")

    def dispatch(self, line: bytes) -> None:
        try:
            message = json.loads(line)
        except (ValueError, UnicodeError):
            self.error(None, -32700, "Parse error: the line is not JSON.")
            return
        if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or not isinstance(message.get("method"), str):
            if isinstance(message, dict) and ("result" in message or "error" in message):
                return  # a response to nothing we sent; ignored
            self.error(message.get("id") if isinstance(message, dict) else None, -32600, "Invalid JSON-RPC request.")
            return
        method, ident, params = message["method"], message.get("id"), message.get("params") or {}
        is_notification = "id" not in message
        meta = params.get("_meta") if isinstance(params, dict) else None
        if isinstance(meta, dict) and META_VERSION in meta and meta[META_VERSION] not in SUPPORTED:
            self.log("unsupported-version", requested=meta[META_VERSION], method=method)
            if not is_notification:
                self.error(ident, -32022, "Unsupported protocol version",
                           {"supported": list(SUPPORTED), "requested": meta[META_VERSION]})
            return
        if method == "initialize":
            requested = params.get("protocolVersion") if isinstance(params, dict) else None
            self.client = params.get("clientInfo") if isinstance(params, dict) else None
            self.initialized = True
            self.log("initialize", requested=requested, answered=PROTOCOL_VERSION, client=self.client)
            self.reply(ident, {"protocolVersion": PROTOCOL_VERSION,
                               "capabilities": {"tools": {"listChanged": False},
                                                "resources": {"subscribe": False, "listChanged": False}},
                               "serverInfo": {"name": "ontokin-author", "title": "OntoKin concise authoring interface (experimental)",
                                              "version": "0.1"},
                               "instructions": "Experimental OntoKin interface " + INTERFACE_ID + ". Call the card tool first."})
            return
        if method == "notifications/initialized":
            return
        if method == "notifications/cancelled":
            self.cancelled(params)
            return
        if method == "ping":
            if not is_notification:
                self.reply(ident, {})
            return
        if is_notification:
            return
        if not self.initialized:
            self.error(ident, -32600, f"Not initialized: send initialize with protocolVersion {PROTOCOL_VERSION} first.")
            return
        if method == "tools/list":
            self.reply(ident, {"tools": registry.tool_definitions(self.interface.listing)})
        elif method == "tools/call":
            self.tool_call(ident, params)
        elif method == "resources/list":
            self.reply(ident, {"resources": [{**r, "name": r["name"]} for r in self.interface.files.listing()]})
        elif method == "resources/read":
            self.resource_read(ident, params)
        else:
            self.error(ident, -32601, f"Method not found: {method}")

    # -- tools ------------------------------------------------------------------------------------
    # The adapter's own next steps name only operations of its listing (C286, section D1).
    TOOL_NEXT = {
        "service_error": ("Call reconcile or state before retrying.",
                          "Call design; for an edit, instantiate or replace send the same request again with its "
                          "request_id: the recorded outcome returns and nothing is applied twice."),
        "timeout": ("Call state; for an edit, instantiate or replace call reconcile with its request_id.",
                    "Call design; for an edit, instantiate or replace send the same request again with its "
                    "request_id: the recorded outcome returns and nothing is applied twice."),
    }

    def next_text(self, key: str) -> str:
        hosts, model = self.TOOL_NEXT[key]
        return hosts if self.interface.listing == "all" else model

    def tool_call(self, ident, params) -> None:
        name = params.get("name") if isinstance(params, dict) else None
        arguments = params.get("arguments", {}) if isinstance(params, dict) else None
        listed = registry.operations(self.interface.listing)
        if name not in listed:  # an operation outside the listing is unknown here (C286, section D1)
            self.error(ident, -32602, f"Unknown tool: {name}", {"tools": listed})
            return
        if not isinstance(arguments, dict):
            self.error(ident, -32602, "Tool arguments must be a JSON object.")
            return
        entry = {"cancelled": False, "tool": name, "arguments": arguments, "started": time.monotonic()}
        box: dict = {}

        def work():
            try:
                box["result"] = self.interface.call(name, arguments)
            except Exception as exc:  # never leave the client without an answer
                box["result"] = {"interface": INTERFACE_ID, "operation": name,
                                 "error": {"code": "service_error", "message": f"{type(exc).__name__}: {exc}",
                                           "next": self.next_text("service_error")}}

        def run():
            worker = threading.Thread(target=work, name=f"tool-{name}", daemon=True)
            worker.start()
            # A preview first waits for its GLB (at most min(150 s, the render limit)), then the
            # previewer enforces the render's own limit; the adapter waits both plus a margin so that
            # the previewer's answer arrives (review 1, O10).
            worker.join(self.preview_wait() if name == "preview" else self.tool_timeout)
            if entry["cancelled"]:
                self.log("tool-cancelled", id=ident, tool=name)
                return
            if worker.is_alive():
                result = {"interface": INTERFACE_ID, "operation": name,
                          "error": {"code": "timeout", "message": "The call passed its time limit.",
                                    "bound_s": self.preview_wait() if name == "preview" else self.tool_timeout,
                                    "next": self.next_text("timeout")}}
                if name in EDITING_TOOLS:
                    result.update(outcome="unknown", request_id=arguments.get("request_id"),
                                  note="The edit may or may not have committed.")
            else:
                result = box["result"]
            self.finish(ident, name, result, entry)
            self._running.pop(ident, None)

        entry["thread"] = threading.Thread(target=run, name=f"call-{ident}", daemon=True)
        self._running[ident] = entry
        entry["thread"].start()

    def finish(self, ident, name: str, result: dict, entry: dict) -> None:
        text = compact(result).decode("utf-8")
        content = [{"type": "text", "text": text}]
        images = []
        handles = [(result.get("image") or {})] if name == "preview" else []
        if name == "preview" and isinstance(result.get("pair"), dict):
            # A comparable pair (C282): both compact sheets, the before image first.
            handles = [(result["pair"].get(role) or {}).get("image") or {} for role in ("before", "after")]
        for compact_handle in handles:
            if compact_handle.get("state") in ("ready", "stale") and not result.get("error"):
                # The compact image is delivered as image content; the larger one stays behind its handle.
                image = self.interface.read_uri(compact_handle["uri"])[1]
                images.append(len(image))
                content.append({"type": "image", "data": base64.b64encode(image).decode("ascii"), "mimeType": "image/png"})
        is_error = "error" in result
        envelope = self.reply(ident, {"content": content, "structuredContent": result, "isError": is_error})
        self.log("tool-call", id=ident, tool=name, result_bytes=len(text.encode("utf-8")), envelope_bytes=envelope,
                 duration_s=round(time.monotonic() - entry["started"], 4), is_error=is_error,
                 outcome=result.get("outcome"),
                 image_bytes=(images[0] if len(images) == 1 else images) if images else None)

    def cancelled(self, params) -> None:
        ident = params.get("requestId") if isinstance(params, dict) else None
        entry = self._running.get(ident)
        self.log("cancel-notice", id=ident, known=entry is not None, reason=(params or {}).get("reason"))
        if entry is None:
            return
        entry["cancelled"] = True
        if entry["tool"] == "preview" and self.interface.previewer is not None:
            self.interface.previewer.cancel()
        if entry["tool"] in EDITING_TOOLS and isinstance(entry["arguments"].get("request_id"), str):
            try:
                forwarded = self.interface.call("cancel", {"request_id": entry["arguments"]["request_id"]})
                self.log("cancel-forwarded", id=ident, tool=entry["tool"], request_id=entry["arguments"]["request_id"],
                         outcome=forwarded.get("outcome"))
            except Exception as exc:
                self.log("cancel-forward-failed", error=str(exc))

    # -- resources --------------------------------------------------------------------------------
    def resource_read(self, ident, params) -> None:
        uri = params.get("uri") if isinstance(params, dict) else None
        if not isinstance(uri, str):
            self.error(ident, -32602, "resources/read needs a uri.")
            return
        try:
            media, raw = self.interface.read_uri(uri)
        except Exception:
            self.error(ident, -32602, f"Resource not found: {uri}", {"uri": uri})
            return
        envelope = self.reply(ident, {"contents": [{"uri": uri, "mimeType": media,
                                                     "blob": base64.b64encode(raw).decode("ascii")}]})
        self.log("resource-read", id=ident, uri=uri, bytes=len(raw), envelope_bytes=envelope)


def serve_stdio(interface: AuthoringInterface, log=None, **options) -> None:
    Server(interface, log=log, **options).serve(sys.stdin.buffer, sys.stdout.buffer)
