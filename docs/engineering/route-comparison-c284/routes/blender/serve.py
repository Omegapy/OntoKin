#!/usr/bin/env python3
"""The Blender/Python route's MCP server (C284, TASK-014; REQ-009, REQ-011, DEC-010, DEC-011).

    python -I -B serve.py --attempt DIR --blender PATH --assembly NAME [--session-code CODE] --log FILE
    python -I -B serve.py --prepare --attempt DIR --blender PATH --assembly NAME --state empty|assembled

JSON-RPC 2.0 over standard input and output, one message per line, with the same handshake, bounds and log form as
the production OntoKin adapter (``ontokin/authoring/mcp_server.py``), which it does not import. Its tools are the
comparison's own (PROTOCOL.md section 2): ``card``, ``help``, ``state``, ``read``, ``write``, ``edit``, ``build``,
``preview`` and ``submit``.

``--prepare`` (the runner, before the client starts) writes the task's starting closure into the attempt's
``workspace/`` and initializes the accepted store (``store/``) with it under C273's unchanged staging rule, building it
confined. The served process then works on that workspace and store:

- ``read`` reads a file of the working closure; ``write`` and ``edit`` change only ``assembly.py``;
- ``build`` builds a copy of the working closure under C274's unchanged confinement (``ConfinedBlenderRoute``) and
  accepts nothing;
- ``submit`` applies C273's unchanged ``AcceptedStore.submit`` to the working closure, with the current accepted
  revision as its parent: the candidate is staged apart, built confined, and accepted only when the build succeeds;
- ``preview`` renders the last successful build's GLB (or the accepted one before any build) with the production
  previewer's own Blender script and settings (``ontokin/authoring/blender_studio.py`` and ``preview_settings``), the
  pinned Blender 5.2.5, and returns the compact four-view sheet as image content. It keeps its framing from one
  preview to the next as the production previewer does. It has no before/after pair (the OntoKin route's
  ``compare_with``); REFERENCE-COMPARISON.md records the difference.

Every tool call is logged with its arguments, its result text and its error state. Results are bounded at 16,384
bytes. Bounds: 60 s for ``build`` and ``submit``, 180 s for ``preview``, 30 s for every other call.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parents[1]
ROOT = SCOPE.parents[2]
C273 = ROOT / "docs/engineering/localized-repair-c273"
C274_RUNNER = ROOT / "docs/engineering/localized-repair-c274/runner"
for p in (str(HERE), str(SCOPE / "scorer"), str(C274_RUNNER), str(ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

PROTOCOL_VERSION = "2025-11-25"
MAX_MESSAGE_BYTES = 262144
RESULT_BOUND = 16384
BOUNDS_S = {"build": 60.0, "submit": 60.0, "preview": 180.0}
OTHER_BOUND_S = 30.0
WRITABLE = "assembly.py"
REFERENCE = HERE / "reference"
CASE = "design"

TOOLS = [
    {"name": "card", "description": "The card of this design's tools: the tools and the help topics. Call it first.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "help", "description": "Read one help topic named by the card.",
     "inputSchema": {"type": "object", "properties": {"topic": {"type": "string"}}, "required": ["topic"],
                     "additionalProperties": False}},
    {"name": "state", "description": "The accepted design: its revision, its parts (key, class, bounds in mm), and "
                                     "whether the working copy differs from it.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "read", "description": "Read a file of the design: assembly.py, route/parts.py, route/common.py or "
                                    "route/build.py.",
     "inputSchema": {"type": "object", "properties": {"path": {"type": "string"},
                                                      "offset": {"type": "integer", "minimum": 0}},
                     "required": ["path"], "additionalProperties": False}},
    {"name": "write", "description": "Replace the whole working copy of assembly.py with the given text.",
     "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}, "text": {"type": "string"}},
                     "required": ["path", "text"], "additionalProperties": False}},
    {"name": "edit", "description": "Replace one exact occurrence of old_text by new_text in the working copy of "
                                    "assembly.py.",
     "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}, "old_text": {"type": "string"},
                                                      "new_text": {"type": "string"}},
                     "required": ["path", "old_text", "new_text"], "additionalProperties": False}},
    {"name": "build", "description": "Build the working copy in Blender and report its parts or its refusal. Accepts "
                                     "nothing.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "preview", "description": "Render the last successful build to a four-view sheet; the image is returned.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "submit", "description": "Build the working copy and, if the build succeeds, accept it as the new "
                                      "accepted design.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
]
NAMES = [t["name"] for t in TOOLS]


def load(name: str, path: Path, extra: Path | None = None):
    import importlib.util
    if name in sys.modules:
        return sys.modules[name]
    if extra is not None and str(extra) not in sys.path:
        sys.path.insert(0, str(extra))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def staging():
    return load("c273_staging", C273 / "harness/staging.py", C273 / "harness")


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


class Store:
    """C273's AcceptedStore, reopened: the runner initializes it, the server continues it."""

    @staticmethod
    def create(root: Path):
        return staging().AcceptedStore(root, CASE)

    @staticmethod
    def open(root: Path):
        st = staging()
        store = st.AcceptedStore.__new__(st.AcceptedStore)
        store.root, store.case_id = root, CASE
        history = root / "history.json"
        store.history = json.loads(history.read_text(encoding="utf-8")) if history.is_file() else []
        store.count = len(store.history)
        return store


def bounded(text: str) -> str:
    raw = text.encode("utf-8")
    if len(raw) <= RESULT_BOUND:
        return text
    note = f"\n[result cut at {RESULT_BOUND} bytes; read a part of it with offset]"
    return raw[:RESULT_BOUND - len(note.encode())].decode("utf-8", errors="ignore") + note


def neutral(text: str) -> str:
    return text.replace(f"{CASE}-accepted-", "accepted-").replace(f"{CASE}-candidate-", "candidate-")


class Route:
    def __init__(self, attempt: Path, blender: Path, session_code: str | None):
        import confined_blender
        self.dir = attempt
        self.workspace = attempt / "workspace"
        self.blender = blender
        self.session_code = session_code
        self.route = confined_blender.ConfinedBlenderRoute(blender, timeout=BOUNDS_S["build"])
        self.store = Store.open(attempt / "store")
        self.log = staging().ExchangeLog.__new__(staging().ExchangeLog)
        self.log.path, self.log.case_id = attempt / "store-exchanges.jsonl", CASE
        self.log.seq = len(self.log.path.read_text(encoding="utf-8").splitlines()) if self.log.path.exists() else 0
        self.scratch = attempt / "scratch"
        self.builds = self.submits = self.previews = 0
        self.last_glb: bytes | None = None
        self.last_glb_from: str | None = None

    # -- files -------------------------------------------------------------------------------------
    def files(self) -> dict:
        return staging().read_tree(self.workspace)

    def _path(self, value) -> str:
        if not isinstance(value, str) or value not in self.files():
            raise ValueError(f"no such file: {value!r}; the files are {', '.join(sorted(self.files()))}")
        return value

    def read(self, args) -> tuple[str, bool]:
        path = self._path(args.get("path"))
        text = self.files()[path].decode("utf-8", errors="replace")
        offset = args.get("offset", 0)
        return text[offset:] if isinstance(offset, int) and offset >= 0 else text, False

    def _writable(self, value) -> Path:
        if value != WRITABLE:
            raise ValueError(f"only {WRITABLE} can be changed; route/ is supplied and read-only")
        target = self.workspace / WRITABLE
        if target.is_symlink() or not target.is_file():
            raise ValueError(f"{WRITABLE} is not a regular file of the design")
        return target

    def write(self, args) -> tuple[str, bool]:
        target = self._writable(args.get("path"))
        text = args.get("text")
        if not isinstance(text, str):
            raise ValueError("text must be a string")
        target.write_text(text, encoding="utf-8")
        return f"wrote {WRITABLE} ({len(text.encode('utf-8'))} bytes); nothing is built or accepted until build or submit", False

    def edit(self, args) -> tuple[str, bool]:
        target = self._writable(args.get("path"))
        old, new = args.get("old_text"), args.get("new_text")
        if not isinstance(old, str) or not isinstance(new, str) or not old:
            raise ValueError("old_text (not empty) and new_text must be strings")
        text = target.read_text(encoding="utf-8")
        count = text.count(old)
        if count != 1:
            return f"error: old_text occurs {count} times in {WRITABLE}; it must occur exactly once", True
        target.write_text(text.replace(old, new, 1), encoding="utf-8")
        return f"replaced one occurrence in {WRITABLE}; nothing is built or accepted until build or submit", False

    # -- the accepted design -------------------------------------------------------------------------
    def parts_of(self, glb: bytes) -> list:
        import glb_reader
        out = []
        for p in glb_reader.read(glb)["parts"]:
            ident = glb_reader.identity(p)
            lo, hi = p["bounds"]
            out.append({"key": ident["key"], "class": ident["class"],
                        "bounds_mm": {a: [round(x, 3), round(y, 3)] for a, x, y in zip("XYZ", lo, hi)}})
        return out

    def state(self, args) -> tuple[str, bool]:
        revision = self.store.current()
        closure, artifacts = self.store.retrieve(revision)
        same = closure == self.files()
        body = {"accepted_revision": neutral(revision), "accepted_revisions": self.store.count,
                "working_copy_equals_accepted": same, "parts": self.parts_of(artifacts["assembly.glb"])}
        return json.dumps(body, indent=1), False

    # -- build, submit, preview ------------------------------------------------------------------------
    def build(self, args) -> tuple[str, bool]:
        st = staging()
        self.builds += 1
        base = self.scratch / f"build-{self.builds:02d}"
        files = self.files()
        st.write_tree(base / "closure", files)
        self.route.timeout = BOUNDS_S["build"]
        result = self.route.build(base / "closure", base / "output", base)
        if result.status == "built":
            self.last_glb, self.last_glb_from = result.artifacts["assembly.glb"], f"build {self.builds}"
        full = self._report(result)
        self.log.append("tool", "build", {"build": self.builds, "summary": result.summary()})
        text = f"build {self.builds}: " + full
        return text + "\nNothing was accepted; the accepted design is unchanged.", result.status != "built"

    def _report(self, result) -> str:
        """The build's report: every part line, or the refusal, or the error's last lines."""
        lines = [f"status: {result.status}"]
        if result.status == "built":
            parts = self.parts_of(result.artifacts["assembly.glb"])
            lines.append(f"built {len(parts)} parts")
            for p in parts:
                b = p["bounds_mm"]
                lines.append(f"part {p['key']} ({p['class']}): " + ", ".join(f"{a} {b[a][0]:g} to {b[a][1]:g}" for a in "XYZ") + " mm")
        elif result.status == "refused":
            lines.append(f"refusal: {result.route_diagnostic}")
        else:
            lines += [line for line in (result.stdout_tail or []) + (result.stderr_tail or [])]
        return "\n".join(lines)

    def submit(self, args) -> tuple[str, bool]:
        self.submits += 1
        closure = self.files()
        parent = self.store.current()
        candidate = f"{CASE}-candidate-{self.submits:02d}"
        self.route.timeout = BOUNDS_S["submit"]
        decision = self.store.submit(candidate, parent, closure, self.route, self.log, self.scratch / f"submit-{self.submits:02d}")
        if decision.status == "accepted":
            _, artifacts = self.store.retrieve(decision.accepted_revision)
            self.last_glb, self.last_glb_from = artifacts["assembly.glb"], f"submit {self.submits}"
            parts = self.parts_of(artifacts["assembly.glb"])
            text = (f"decision: accepted; the accepted revision is now {decision.accepted_revision}\n"
                    f"built {len(parts)} parts\n" + "\n".join(
                        f"part {p['key']} ({p['class']}): " + ", ".join(f"{a} {p['bounds_mm'][a][0]:g} to {p['bounds_mm'][a][1]:g}" for a in "XYZ") + " mm"
                        for p in parts))
            return neutral(text), False
        if decision.reason == "route-refused":
            text = f"decision: rejected; the build refused the design: {decision.route_diagnostic}"
        else:
            build = decision.build or {}
            tail = (build.get("stdout_tail") or []) + (build.get("stderr_tail") or [])
            text = "decision: rejected; the build failed\n" + "\n".join(tail)
        return neutral(text + f"\nThe accepted design is unchanged ({decision.accepted_revision})."), True

    def preview(self, args) -> tuple[str, bool, bytes | None]:
        from ontokin.authoring import preview as P
        from ontokin.authoring.preview_settings import RENDERER, SETTINGS
        glb, source = self.last_glb, self.last_glb_from
        if glb is None:
            _, artifacts = self.store.retrieve(self.store.current())
            glb, source = artifacts["assembly.glb"], f"the accepted design {neutral(self.store.current())}"
        self.previews += 1
        work = Path(tempfile.mkdtemp(prefix="render-", dir=self.scratch))
        (work / "out").mkdir()
        (work / "scene.glb").write_bytes(glb)
        # The framing is kept from one preview to the next, as the production previewer keeps it (framing.json): the
        # first preview frames the object, and a later one keeps that camera unless the object no longer fits it.
        stored = self.dir / "framing.json"
        framing = json.loads(stored.read_text(encoding="utf-8")) if stored.is_file() else None
        job = {"glb": str(work / "scene.glb"), "output_dir": str(work / "out"), "settings": SETTINGS, "framing": framing,
               "revision_label": sha(glb)[:12], "session_code": self.session_code, "fault": None}
        (work / "job.json").write_text(json.dumps(job), encoding="utf-8")
        command = [str(self.blender), *RENDERER["flags"], "--python", str(Path(P.__file__).with_name("blender_studio.py")),
                   "--", str(work / "job.json")]
        with (work / "blender.log").open("wb") as log:
            try:
                code = subprocess.run(command, cwd=str(work), env=P.isolated_environment(work / "isolation"),
                                      stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                      timeout=BOUNDS_S["preview"]).returncode
            except subprocess.TimeoutExpired:
                return f"error: the render passed its limit of {BOUNDS_S['preview']:g} s", True, None
        if code != 0:
            return f"error: the render failed (Blender status {code}); nothing was rendered", True, None
        image = (work / "out" / ".sheet-compact.partial.png").read_bytes()
        record = json.loads((work / "out" / ".record.partial.json").read_text(encoding="utf-8"))
        if framing is None or record.get("framing_state") == "changed":
            stored.write_text(json.dumps(record["framing"], sort_keys=True), encoding="utf-8")
        saved = self.dir / "previews"
        saved.mkdir(exist_ok=True)
        (saved / f"preview-{self.previews:02d}.png").write_bytes(image)
        shutil.rmtree(work, ignore_errors=True)
        text = (f"preview {self.previews}: four views ({', '.join(v['name'] for v in SETTINGS['views'])}) of {source}"
                f" (GLB {sha(glb)[:12]}); framing {record.get('framing_state')}; the image follows.")
        if record.get("framing_reason"):
            text += " " + record["framing_reason"]
        return text, False, image

    def card(self, args):
        return (REFERENCE / "CARD.md").read_text(encoding="utf-8"), False

    def help(self, args):
        topic = args.get("topic")
        names = sorted(p.stem for p in (REFERENCE / "help").glob("*.md"))
        if topic not in names:
            return f"error: no help topic {topic!r}; the topics are {', '.join(names)}", True
        return (REFERENCE / "help" / f"{topic}.md").read_text(encoding="utf-8"), False


class Server:
    def __init__(self, route: Route, log_path: Path):
        self.route = route
        self.log_stream = log_path.open("a", encoding="utf-8")
        self.out = None
        self.initialized = False

    def log(self, event: str, **fields) -> None:
        self.log_stream.write(json.dumps({"t": round(time.time(), 6), "event": event, **fields}, ensure_ascii=False) + "\n")
        self.log_stream.flush()

    def send(self, message: dict) -> int:
        raw = (json.dumps(message, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
        self.out.write(raw)
        self.out.flush()
        return len(raw)

    def serve(self, stdin, stdout) -> None:
        self.out = stdout
        self.log("start", tools=NAMES)
        while True:
            line = stdin.readline(MAX_MESSAGE_BYTES + 2)
            if not line:
                break
            if not line.strip():
                continue
            try:
                message = json.loads(line)
            except ValueError:
                self.send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
                continue
            self.dispatch(message)
        self.log("stop")

    def dispatch(self, message: dict) -> None:
        method, ident, params = message.get("method"), message.get("id"), message.get("params") or {}
        if "id" not in message:
            return
        if method == "initialize":
            self.initialized = True
            self.log("initialize", requested=params.get("protocolVersion"), client=params.get("clientInfo"))
            self.send({"jsonrpc": "2.0", "id": ident, "result": {
                "protocolVersion": PROTOCOL_VERSION, "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "design", "title": "Blender/Python design tools", "version": "1"},
                "instructions": "Blender/Python design tools. Call the card tool first."}})
        elif method == "ping":
            self.send({"jsonrpc": "2.0", "id": ident, "result": {}})
        elif method == "tools/list":
            self.send({"jsonrpc": "2.0", "id": ident, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            self.tool_call(ident, params)
        else:
            self.send({"jsonrpc": "2.0", "id": ident, "error": {"code": -32601, "message": f"Method not found: {method}"}})

    def tool_call(self, ident, params) -> None:
        name, arguments = params.get("name"), params.get("arguments") or {}
        started = time.monotonic()
        if name not in NAMES or not isinstance(arguments, dict):
            self.send({"jsonrpc": "2.0", "id": ident, "error": {"code": -32602, "message": f"Unknown tool: {name}"}})
            return
        box: dict = {}

        def work():
            try:
                box["result"] = getattr(self.route, name)(arguments)
            except Exception as exc:
                box["result"] = (f"error: {exc}", True)
        worker = threading.Thread(target=work, daemon=True)
        worker.start()
        limit = BOUNDS_S.get(name, OTHER_BOUND_S) + (15.0 if name in BOUNDS_S else 0.0)
        worker.join(limit)
        if worker.is_alive():
            result = (f"error: the call passed its time limit of {BOUNDS_S.get(name, OTHER_BOUND_S):g} s; call state", True)
        else:
            result = box["result"]
        text, is_error = bounded(result[0]), result[1]
        content = [{"type": "text", "text": text}]
        image = result[2] if len(result) > 2 else None
        if image:
            content.append({"type": "image", "data": base64.b64encode(image).decode("ascii"), "mimeType": "image/png"})
        envelope = self.send({"jsonrpc": "2.0", "id": ident, "result": {"content": content, "isError": is_error}})
        self.log("tool-call", id=ident, tool=name, arguments=arguments, result=text, is_error=is_error,
                 result_bytes=len(text.encode("utf-8")), envelope_bytes=envelope, image_bytes=len(image) if image else None,
                 duration_s=round(time.monotonic() - started, 4), accepted_revision=self.route.store.current())


def prepare(attempt: Path, blender: Path, files: dict) -> dict:
    """The runner's preparation: the workspace and the accepted store with the starting closure as its first revision."""
    import confined_blender
    st = staging()
    st.write_tree(attempt / "workspace", files)
    store = Store.create(attempt / "store")
    log = st.ExchangeLog(attempt / "store-exchanges.jsonl", CASE)
    route = confined_blender.ConfinedBlenderRoute(blender, timeout=BOUNDS_S["build"])
    revision, result = store.initialize(files, route, log, attempt / "scratch" / "start")
    return {"accepted_revision": revision, "source_revision": st.source_revision(files), "build": result.summary()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--attempt", type=Path, required=True)
    parser.add_argument("--blender", type=Path, required=True)
    parser.add_argument("--session-code")
    parser.add_argument("--log", type=Path)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--assembly")
    parser.add_argument("--state", choices=("empty", "assembled"))
    args = parser.parse_args(argv)
    if args.prepare:
        import designs
        print(json.dumps(prepare(args.attempt.resolve(), args.blender, designs.start(args.assembly, args.state))))
        return 0
    route = Route(args.attempt.resolve(), args.blender, args.session_code)
    Server(route, args.log).serve(sys.stdin.buffer, sys.stdout.buffer)
    return 0


if __name__ == "__main__":
    sys.exit(main())
