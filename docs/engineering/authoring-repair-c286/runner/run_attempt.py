#!/usr/bin/env python3
"""Start one attempt of one case on the OntoKin route through ontokin.author/0.3 (C286, TASK-016; REQ-012).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/runner/run_attempt.py \
        --task LP-P2 --route ontokin --use development|after --output-dir NEW_DIR [--candidate CANDIDATE.json] \
        [--second-copy NEW_DIR] [--dry-run]

A copy of C284's ``runner/run_attempt.py`` (which keeps its bytes), changed only where its record
(``evidence/RUNNER-TESTS.json``, ``differences``) names a difference. The runner

* admits C284's twenty cases as development fixtures: a practice case for a development attempt (``--use
  development``), a spent variant for an attempt of the after-measurement (``--use after``), and refuses the other
  pairing; it verifies, before anything starts, the case's frozen texts against C284's MANIFEST.json (the system text
  and the statement) and the starting source against C284's START-STATES.json (SHA-256);
* records the interface's identity (``ontokin.author/0.3`` and its code identity, ``interface_code_sha256``) and the
  tools that the adapter lists by default, in place of C284's check of the frozen served hash; an attempt of the
  after-measurement needs the candidate's record (``--candidate``, CANDIDATE.json, DEC-013) and is refused unless the
  interface it would serve has the candidate's code identity;
* refuses a client whose version is not the authorized 2.1.332, except with ``--test-client``, which marks the record
  as a test of the runner and never as an attempt of the scope;
* creates, in a new directory outside every checkout, the attempt's workspace from the frozen starting state (a new
  program store of the starting bundle, project ``design``), and writes the client's MCP configuration with one
  server named ``design``, the worktree's adapter ``python -m ontokin.authoring serve`` in its default listing;
* starts the client (Claude Code, headless) exactly as C284's runner does: its built-in tools removed, a strict MCP
  configuration, CLAUDE.md and auto-memory off, no session persistence, a new empty working directory, the frozen
  system text and the statement as its only input; the allowed tools are the nine that the adapter lists;
* applies C284's limits of an attempt, which C285 used (construction 900 s and 50 calls, other kinds 600 s and 30;
  25,000 and 1,600,000 or 15,000 and 1,000,000 tokens), and records what was sent, the stream, the server's log, the
  calls, the accepted states, the usage, the times and the end (``ATTEMPT-RECORD.json``), and C284's scorer's
  verdicts (``VERDICTS.json``), with the home directory and the user name replaced by labels; with ``--second-copy``
  it copies the attempt's directory and compares every file.

No route but OntoKin is served: no attempt of the Blender/Python route is started by this scope. ``--dry-run``
prepares everything and prints the command without starting the client. Its tests use ``--client`` with a scripted
stand-in and ``--test-client`` (``test_runner.py``). Standard library and the repository only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import selectors
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
# C284's manifest, starting states, statements, system text, assemblies and scorer, read only.
C284 = ROOT / "docs/engineering/route-comparison-c284"
for p in (str(ROOT), str(C284 / "assemblies")):
    if p not in sys.path:
        sys.path.insert(0, p)

ROUTES = ("ontokin",)
USES = ("development", "after")  # a practice case for a development attempt, a spent variant for the after-measurement
SERVER = "design"
MODEL, EFFORT = "claude-opus-5-5", "medium"
AUTHORIZED_CLIENT = "2.1.332"
LIMITS = {"construction": {"time_limit_s": 900, "tool_call_limit": 50, "output_tokens": 25000, "cache_read_tokens": 1600000}}
OTHER_LIMITS = {"time_limit_s": 600, "tool_call_limit": 30, "output_tokens": 15000, "cache_read_tokens": 1000000}
SWITCHES = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_TOOL_SEARCH": "false",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1"}
CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
OUTPUT_CAP = "CLAUDE_CODE_MAX_OUTPUT_TOKENS"
# The causes of an attempt's end (PROTOCOL section 9).
ENDS = ("model_ended", "time_limit", "tool_call_limit", "ceiling_exceeded", "client_error", "runner_error")


def ok_tools() -> list[str]:
    """The tools that the adapter lists by default: 0.3's nine (the specification's section D1)."""
    from ontokin.authoring import registry
    return registry.operations("model")


class Refused(SystemExit):
    """The runner refuses to start the attempt; nothing was started."""


def sha256_bytes(raw: bytes) -> str:
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return "sha256:" + digest.hexdigest()


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def load(name: str, path: Path):
    import importlib.util
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


# -- the task and its frozen inputs ---------------------------------------------------------------------------------
def task_entry(task: str) -> dict:
    manifest = json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))
    entry = next((t for t in manifest["tasks"] if t["id"] == task), None)
    if entry is None:
        raise Refused(f"no task {task} in MANIFEST.json")
    return {**entry, "system_sha256": manifest["system_sha256"]}


def start_entry(task: str) -> dict:
    record = json.loads((C284 / "evidence/START-STATES.json").read_text(encoding="utf-8"))
    entry = next((t for t in record["tasks"] if t["task"] == task), None)
    if entry is None or not entry.get("passed"):
        raise Refused(f"START-STATES.json has no passed starting state for {task}")
    return entry


def limits(kind: str) -> dict:
    return dict(LIMITS.get(kind, OTHER_LIMITS))


def interface_identity() -> dict:
    """The interface that the adapter would serve: its identifier, its code identity and its default listing."""
    from ontokin.authoring import INTERFACE_ID, interface_code_sha256
    return {"interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(), "listed_tools": ok_tools()}


def identities(route: str, task: str, client_version: str, blender: Path) -> dict:
    """What the attempt runs with: the model, the effort, the client, the frozen inputs and the interface."""
    entry, start = task_entry(task), start_entry(task)
    out = {"model": MODEL, "effort": EFFORT, "client_version": client_version,
           "system_sha256": "sha256:" + entry["system_sha256"], "statement_sha256": "sha256:" + entry["statement_sha256"],
           "start_sha256": start[f"{route}_start"]["sha256"], "runner_sha256": sha256_file(Path(__file__)),
           "blender_executable_sha256": sha256_file(blender)}
    out.update(interface_identity())
    return out


def candidate_problems(current: dict, candidate: dict) -> list[str]:
    """An attempt of the after-measurement runs the fixed candidate (DEC-013): its interface and code identity."""
    problems = []
    for key in ("interface", "interface_code_sha256"):
        if key not in candidate:
            problems.append(f"{key}: missing from the candidate's record")
        elif candidate[key] != current[key]:
            problems.append(f"{key}: {current[key]} differs from the candidate's {candidate[key]}")
    return problems


def verify_inputs(route: str, task: str) -> dict:
    """The frozen texts and the starting source, checked against their records before anything starts."""
    entry, start = task_entry(task), start_entry(task)
    system = (C284 / "tasks/SYSTEM.md").read_bytes()
    statement = (C284 / entry["path"] / "statement.md").read_bytes()
    if hashlib.sha256(system).hexdigest() != entry["system_sha256"]:
        raise Refused("tasks/SYSTEM.md differs from MANIFEST.json")
    if hashlib.sha256(statement).hexdigest() != entry["statement_sha256"]:
        raise Refused(f"the statement of {task} differs from MANIFEST.json")
    recorded = start[f"{route}_start"]
    path = ROOT / recorded["file"]
    if sha256_file(path) != recorded["sha256"]:
        raise Refused(f"the starting source {recorded['file']} differs from START-STATES.json")
    return {"entry": entry, "start": recorded, "system": system.decode("utf-8"), "statement": statement.decode("utf-8")}


# -- preparation -------------------------------------------------------------------------------------------------
def prepare(route: str, inputs: dict, out: Path, blender: Path, python: str, code: str) -> dict:
    if route == "ontokin":
        from ontokin.authoring.interface import AuthoringInterface
        store, outputs = out / "store", out / "outputs"
        bundle = json.loads((ROOT / inputs["start"]["file"]).read_text(encoding="utf-8"))
        with AuthoringInterface.create_project(store, SERVER, bundle, outputs=outputs) as interface:
            accepted = interface.accepted()
        server = {"type": "stdio", "command": python,
                  "args": ["-B", "-m", "ontokin.authoring", "serve", "--store", str(store), "--project", SERVER,
                           "--outputs", str(outputs), "--blender", str(blender), "--session-code", code,
                           "--log", str(out / "server.log")],
                  "env": {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"}}
        tools = ok_tools()
    else:
        raise Refused(f"no route {route} in this scope")
    (out / "mcp.json").write_text(json.dumps({"mcpServers": {SERVER: server}}, indent=1), encoding="utf-8")
    return {"start_revision": accepted, "allowed_tools": [f"mcp__{SERVER}__{name}" for name in tools]}


def argv(client: str, system: str, out: Path, allowed: list[str]) -> list[str]:
    return [client, "-p", "--input-format", "text", "--output-format", "stream-json", "--verbose",
            "--model", MODEL, "--effort", EFFORT, "--system-prompt", system, "--tools", "",
            "--strict-mcp-config", "--mcp-config", str(out / "mcp.json"), "--allowedTools", ",".join(allowed),
            "--permission-prompts", "none", "--restricted", "--settings", json.dumps({"switchModelsOnFlag": False}),
            "--disable-slash-commands", "--no-session-persistence"]


def environment(scratch: Path, output_limit: int | None = None) -> dict:
    """The client's environment. HOME, USER and LOGNAME let the client find the owner's own login; their values are
    never recorded. With ``output_limit``, the output cap of each of the client's calls is the attempt's output limit
    (PROTOCOL section 6): the client cannot be stopped at a sum of tokens, but no single call can exceed it."""
    env = {"HOME": os.environ.get("HOME", str(scratch)), "USER": os.environ.get("USER", ""),
           "LOGNAME": os.environ.get("LOGNAME", os.environ.get("USER", "")), "PATH": "/usr/bin:/bin",
           "LANG": "C.UTF-8", "TMPDIR": str(scratch) + "/", **SWITCHES}
    if output_limit is not None:
        env[OUTPUT_CAP] = str(int(output_limit))
    return env


def labels() -> list[tuple[bytes, bytes]]:
    """The home directory and the user name, replaced in every file the runner writes (longest first)."""
    pairs = []
    home = os.environ.get("HOME")
    if home and len(home) > 1:
        pairs.append((home.encode(), b"<home>"))
        real = os.path.realpath(home)
        if real != home:
            pairs.append((real.encode(), b"<home>"))
    user = os.environ.get("USER")
    if user and len(user) > 2:
        pairs.append((user.encode(), b"<user>"))
    return sorted(pairs, key=lambda p: -len(p[0]))


def scrub(raw: bytes, pairs=None) -> bytes:
    for old, new in pairs if pairs is not None else labels():
        raw = raw.replace(old, new)
    return raw


# -- the run ------------------------------------------------------------------------------------------------------
def kill_group(process: subprocess.Popen) -> None:
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def run(command: list[str], first_message: str, out: Path, time_limit: float, tool_limit: int, env: dict) -> dict:
    """C283's run loop (``sessions/launch_session.py``), adapted: the client runs in its own process group, which the
    runner ends at a limit and after the client's end, so that no server outlives the attempt; the stream is written
    line by line with the labels applied."""
    cwd = Path(tempfile.mkdtemp(prefix="attempt-", dir="/private/tmp"))
    (out / "tmp").mkdir(exist_ok=True)
    pairs = labels()
    started = time.monotonic()
    events, tool_calls, stop = [], 0, None
    with (out / "stream.jsonl").open("wb") as stream, (out / "stderr.raw.log").open("wb") as stderr:
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
                                   cwd=str(cwd), env=env, start_new_session=True)
        process.stdin.write(first_message.encode("utf-8"))
        process.stdin.close()
        selector = selectors.DefaultSelector()
        selector.register(process.stdout, selectors.EVENT_READ)
        buffer = b""
        while True:
            if time.monotonic() - started > time_limit:
                stop = "time_limit"
                break
            if not selector.select(timeout=0.5):
                if process.poll() is not None:
                    break
                continue
            chunk = os.read(process.stdout.fileno(), 65536)
            if not chunk:
                break
            buffer += chunk
            while b"\n" in buffer:
                line, buffer = buffer.split(b"\n", 1)
                stream.write(scrub(line, pairs) + b"\n")
                stream.flush()
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                event["_t"] = round(time.monotonic() - started, 3)
                events.append(event)
                if event.get("type") == "assistant":
                    tool_calls += sum(1 for block in (event.get("message") or {}).get("content", [])
                                      if block.get("type") == "tool_use")
                    if tool_calls > tool_limit:
                        stop = "tool_call_limit"
            if stop:
                break
        if buffer:
            stream.write(scrub(buffer, pairs))
        if stop:
            kill_group(process)
        try:
            code = process.wait(30)
        except subprocess.TimeoutExpired:
            kill_group(process)
            code = process.wait(30)
        kill_group(process)
    raw = out / "stderr.raw.log"
    (out / "stderr.log").write_bytes(scrub(raw.read_bytes(), pairs))
    raw.unlink()
    shutil.rmtree(cwd, ignore_errors=True)
    return {"exit_status": code, "stopped_by": stop, "seconds": round(time.monotonic() - started, 2), "events": events}


def calls_of(events: list[dict]) -> list[dict]:
    """Every tool call of the client's stream with its arguments and its result, in order (the same on both routes)."""
    calls, index = [], {}
    for event in events:
        content = (event.get("message") or {}).get("content", [])
        if not isinstance(content, list):
            continue
        for block in content:
            if event.get("type") == "assistant" and block.get("type") == "tool_use":
                name = str(block.get("name", ""))
                index[block.get("id")] = len(calls)
                calls.append({"index": len(calls), "tool": name.split("__")[-1], "client_tool": name,
                              "arguments": block.get("input"), "result": None, "is_error": None, "images": 0,
                              "issued_at_s": event.get("_t"), "answered_at_s": None})
            elif event.get("type") == "user" and block.get("type") == "tool_result":
                i = index.get(block.get("tool_use_id"))
                if i is None:
                    continue
                parts = block.get("content")
                texts = [parts] if isinstance(parts, str) else [p.get("text", "") for p in parts or [] if p.get("type") == "text"]
                calls[i].update({"result": "\n".join(texts), "is_error": bool(block.get("is_error")),
                                 "images": 0 if isinstance(parts, str) else sum(1 for p in parts or [] if p.get("type") == "image"),
                                 "answered_at_s": event.get("_t")})
    return calls


def usage_of(events: list[dict]) -> dict:
    """The usage that the client reports at its end; without a result event, the sum over its messages (by id)."""
    result = next((e for e in reversed(events) if e.get("type") == "result"), None)
    keys = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
    if result and isinstance(result.get("usage"), dict):
        usage, source = {k: int(result["usage"].get(k) or 0) for k in keys}, "result"
    else:
        seen = {}
        for e in events:
            message = e.get("message") or {}
            if e.get("type") == "assistant" and message.get("id") and isinstance(message.get("usage"), dict):
                seen[message["id"]] = message["usage"]
        usage = {k: sum(int(u.get(k) or 0) for u in seen.values()) for k in keys}
        source = "messages (no result event)"
    usage["counted_tokens"] = sum(usage[k] for k in keys)
    usage["source"] = source
    return usage


def stream_events(path: Path) -> list[dict]:
    """The events already written to the attempt's stream, read back after a fault of the runner."""
    events = []
    for line in path.read_bytes().splitlines() if path.is_file() else []:
        try:
            events.append(json.loads(line))
        except ValueError:
            continue
    return events


def end_cause(stopped_by: str | None, result_subtype: str | None, within: dict, runner_fault: str | None) -> str:
    """The cause of the end, one of ``ENDS``. A limit that the runner enforced comes first; then a fault of the runner
    after the client started; then the client's own end, which is the model's only when the client reports success;
    a finished attempt over a token ceiling is ``ceiling_exceeded``."""
    if stopped_by:
        return stopped_by
    if runner_fault is not None:
        return "runner_error"
    if result_subtype != "success":
        return "client_error"
    if not (within["output_tokens"] and within["cache_read_tokens"]):
        return "ceiling_exceeded"
    return "model_ended"


def verdicts_of(out: Path, record: dict) -> dict:
    """The scorer's verdicts on the attempt (PROTOCOL sections 8 and 9), written beside its record. The attempt
    succeeds only when every verdict of its task passes and it ended within every ceiling (DECISION-RULE section 2).
    A fault of the scorer is recorded, and the attempt then counts as unsuccessful."""
    if str(C284 / "scorer") not in sys.path:
        sys.path.insert(0, str(C284 / "scorer"))
    import scorer  # noqa: E402  (C284's scorer, unchanged; it imports no route)
    base = {"schema": "ontokin.c286.attempt-verdicts/1", "scorer": scorer.SCORER_VERSION, "task": record["task"],
            "route": record["route"], "kind": record["kind"], "end": record["end"]}
    try:
        result = scorer.score_attempt(out, record["task"])
    except Exception as error:  # recorded, never hidden
        return {**base, "scoring_error": f"{type(error).__name__}: {error}", "verdicts": None, "all_verdicts_pass": False,
                "successful": False}
    return {**base, "verdicts": result["verdicts"], "all_verdicts_pass": result["passed"],
            "successful": result["passed"] and record["end"] == "model_ended",
            "mechanism": (result.get("mechanism") or {}).get("mechanism"), "result": result}


def summarize(events: list[dict]) -> dict:
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {})
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    models = sorted({(e.get("message") or {}).get("model") for e in events if e.get("type") == "assistant"} - {None})
    texts = [block["text"] for e in events if e.get("type") == "assistant"
             for block in (e.get("message") or {}).get("content", []) if block.get("type") == "text" and block.get("text")]
    return {"model_reported_by_client": {"init": init.get("model"), "messages": models},
            "client_tools": init.get("tools"), "mcp_servers": init.get("mcp_servers"),
            "turns": result.get("num_turns"), "result_subtype": result.get("subtype"),
            "final_text": result.get("result"), "texts": texts}


# -- the accepted states ---------------------------------------------------------------------------------------------
def ontokin_revisions(store: Path) -> list[str]:
    db = sqlite3.connect(f"file:{store / 'program-agent.sqlite3'}?mode=ro", uri=True)
    try:
        rows = db.execute("SELECT operation, state, response FROM requests WHERE project_id=? ORDER BY sequence",
                          (SERVER,)).fetchall()
    finally:
        db.close()
    revisions = []
    for operation, state, response in rows:
        if operation not in ("create", "edit") or state != "succeeded":
            continue
        accepted = (json.loads(response) or {}).get("accepted_program_revision")
        if accepted and (not revisions or revisions[-1] != accepted):
            revisions.append(accepted)
    return revisions


def collect_states(route: str, out: Path) -> list[dict]:
    """Every accepted state of the attempt in order, the starting state first, as delivered GLBs."""
    states = []
    if route == "ontokin":
        from ontokin.authoring.interface import AuthoringInterface
        revisions = ontokin_revisions(out / "store")
        with AuthoringInterface(out / "store", SERVER, out / "outputs") as ui:
            for n, revision in enumerate(revisions):
                target = out / "states" / f"{n:03d}"
                target.mkdir(parents=True)
                for kind, name in (("glb", "delivery.glb"), ("semantic", "delivery.semantic.json")):
                    answer = ui.call("artifact", {"kind": kind, "revision": revision})
                    if "error" in answer:
                        raise RuntimeError(f"the export of {revision} failed: {answer['error']}")
                    shutil.copy(answer["handle"]["path"], target / name)
                states.append({"index": n, "revision": revision,
                               "glb_sha256": sha256_file(target / "delivery.glb")})
    return states


# -- the second copy (C283's, adapted) ----------------------------------------------------------------------------
def file_hashes(directory: Path) -> dict:
    return {p.relative_to(directory).as_posix(): sha256_file(p)
            for p in sorted(p for p in directory.rglob("*") if p.is_file() and p.name != "SECOND-COPY.json")}


def second_copy(out: Path, target: Path) -> dict:
    shutil.copytree(out, target, symlinks=True)
    first, second = file_hashes(out), file_hashes(target)
    common = sorted(set(first) & set(second))
    record = {"schema": "ontokin.c286.second-copy/1", "second_copy": "the Mac internal disk",
              "copied_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "files_first": len(first), "files_second": len(second),
              "only_in_first": sorted(set(first) - set(second)), "only_in_second": sorted(set(second) - set(first)),
              "differing": [n for n in common if first[n] != second[n]],
              "agree": set(first) == set(second) and all(first[n] == second[n] for n in common),
              "sha256_second": second}
    for directory in (out, target):
        (directory / "SECOND-COPY.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    return record


# -- the command ---------------------------------------------------------------------------------------------------
def write_json(path: Path, value) -> None:
    path.write_bytes(scrub((json.dumps(value, indent=1, ensure_ascii=False) + "\n").encode("utf-8")))


def outside(path: Path) -> bool:
    return not (ROOT == path or ROOT in path.parents)


def main(argv_list=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--task", required=True)
    parser.add_argument("--route", choices=ROUTES, required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--client", help="the client executable (default: claude on PATH)")
    parser.add_argument("--test-client", action="store_true",
                        help="a stand-in client: skip the client version check; the record is a test of the runner")
    parser.add_argument("--blender", type=Path, default=pinned_blender())
    parser.add_argument("--python", default=str(ROOT / ".venv/bin/python"))
    parser.add_argument("--time-limit", type=float)
    parser.add_argument("--tool-call-limit", type=int)
    parser.add_argument("--use", choices=USES, required=True,
                        help="development (a practice case) or after (a spent variant, on the fixed candidate)")
    parser.add_argument("--candidate", type=Path, help="the fixed candidate's record (CANDIDATE.json); needed for --use after")
    parser.add_argument("--dry-run", action="store_true", help="prepare and print the command; start no client")
    parser.add_argument("--second-copy", type=Path, help="a new directory on another disk for a second copy")
    args = parser.parse_args(argv_list)
    try:
        return attempt(args)
    except Refused as refusal:
        print(json.dumps({"refused": str(refusal)}), file=sys.stderr)
        return 2


def attempt(args) -> int:
    entry = task_entry(args.task)
    if args.use == "development" and entry["set"] != "practice":
        raise Refused(f"{args.task} is a spent variant: only an attempt of the after-measurement (--use after) may start it")
    if args.use == "after" and entry["set"] == "practice":
        raise Refused(f"{args.task} is a practice case: an attempt of the after-measurement runs the spent variants")
    cap = limits(entry["kind"])
    time_limit = cap["time_limit_s"] if args.time_limit is None else args.time_limit
    tool_limit = cap["tool_call_limit"] if args.tool_call_limit is None else args.tool_call_limit
    if time_limit > cap["time_limit_s"] or tool_limit > cap["tool_call_limit"]:
        raise Refused(f"the ceilings of a {entry['kind']} attempt are {cap['time_limit_s']} s and {cap['tool_call_limit']} tool calls")
    out = args.output_dir.resolve()
    if out.exists():
        raise Refused("the output directory must not exist")
    if not outside(out):
        raise Refused("the output directory must lie outside the checkout")
    copy = args.second_copy.resolve() if args.second_copy else None
    if copy is not None and (copy.exists() or not outside(copy) or out == copy or out in copy.parents or copy in out.parents):
        raise Refused("the second copy's directory must be new and lie outside the checkout and the output directory")
    inputs = verify_inputs(args.route, args.task)
    client = args.client or subprocess.run(["/usr/bin/which", "claude"], capture_output=True, text=True,
                                           env={"PATH": os.environ.get("PATH", "")}).stdout.strip()
    if not client:
        raise Refused("no client")
    version = subprocess.run([client, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    if not args.test_client and not version.startswith(AUTHORIZED_CLIENT + " "):
        raise Refused(f"the client's version {version!r} is not the authorized {AUTHORIZED_CLIENT}")
    current = identities(args.route, args.task, version, args.blender)
    if args.use == "after":
        if args.candidate is None or not args.candidate.is_file():
            raise Refused("an attempt of the after-measurement needs the candidate's record (--candidate), which is missing")
        problems = candidate_problems(current, json.loads(args.candidate.read_text(encoding="utf-8")))
        if problems:
            raise Refused("the interface is not the fixed candidate: " + "; ".join(problems))
    out.mkdir(parents=True)
    code = "".join(secrets.choice(CODE_ALPHABET) for _ in range(4))
    prepared = prepare(args.route, inputs, out, args.blender, args.python, code)
    system = inputs["system"].strip()
    first = inputs["statement"]
    command = argv(client, system, out, prepared["allowed_tools"])
    env = environment(out / "tmp", cap["output_tokens"])
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT, capture_output=True,
                           text=True).stdout.strip()
    given = {"schema": "ontokin.c286.attempt-given/1", "task": args.task, "route": args.route,
             "assembly": entry["assembly"], "kind": entry["kind"], "set": entry["set"], "start": entry["start"],
             "test_of_runner": bool(args.test_client), "use": args.use, "measured": args.use == "after",
             "client": Path(client).name, "client_version": version, "model": MODEL, "effort": EFFORT,
             "repository_revision": revision, "tracked_changes": bool(dirty), "identities": current,
             "limits": {**cap, "time_limit_s": time_limit, "tool_call_limit": tool_limit},
             "start_revision": prepared["start_revision"], "allowed_tools": prepared["allowed_tools"],
             "system_text": system, "first_message": first, "environment_names": sorted(env),
             "output_cap_per_call": int(env[OUTPUT_CAP]),
             "argv": [a if a != system else "<tasks/SYSTEM.md>" for a in command]}
    write_json(out / "given.json", given)
    (out / "session-code.txt").write_text(code + "\n", encoding="utf-8")
    if args.dry_run:
        print(json.dumps({"dry_run": True, "output": str(out), "argv": given["argv"]}, indent=1))
        return 0
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    clock = time.monotonic()
    try:
        outcome, run_error = run(command, first, out, time_limit, tool_limit, env), None
    except Exception as error:  # a fault of the runner after the client started: the stream on disk is kept
        outcome = {"exit_status": None, "stopped_by": None, "seconds": round(time.monotonic() - clock, 2),
                   "events": stream_events(out / "stream.jsonl")}
        run_error = f"{type(error).__name__}: {error}"
    ended_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    events = outcome.pop("events")
    calls = calls_of(events)
    usage = usage_of(events)
    summary = summarize(events)
    write_json(out / "calls.json", calls)
    try:
        states, states_error = collect_states(args.route, out), None
    except Exception as error:  # recorded, never hidden: the scorer then reports the evidence as missing
        states, states_error = [], f"{type(error).__name__}: {error}"
    within = {"time": outcome["seconds"] <= time_limit and outcome["stopped_by"] != "time_limit",
              "tool_calls": len(calls) <= tool_limit and outcome["stopped_by"] != "tool_call_limit",
              "output_tokens": usage["output_tokens"] <= cap["output_tokens"],
              "cache_read_tokens": usage["cache_read_input_tokens"] <= cap["cache_read_tokens"]}
    runner_fault = run_error or states_error
    end = end_cause(outcome["stopped_by"], summary["result_subtype"], within, runner_fault)
    model_called = any(e.get("type") == "assistant" for e in events)
    record = {"schema": "ontokin.c286.attempt-record/1", **{k: given[k] for k in (
        "task", "route", "assembly", "kind", "set", "start", "test_of_runner", "use", "measured", "client", "client_version",
        "model", "effort", "repository_revision", "tracked_changes", "identities", "limits", "start_revision")},
        "started_utc": started_utc, "ended_utc": ended_utc, "seconds": outcome["seconds"],
        "exit_status": outcome["exit_status"], "stopped_by": outcome["stopped_by"], "end": end,
        "runner_error": runner_fault, "model_called": model_called,
        "tool_calls": len(calls), "usage": usage, "within_ceilings": within,
        "states": states, "states_error": states_error, "accepted_states": len(states),
        "session_code": code, "interventions": [], **summary,
        # RECEIVED.md: with the subscription login the client could load other servers or tools; any is listed here.
        "tools_other_than_the_routes": sorted(set(summary["client_tools"] or []) - set(prepared["allowed_tools"])),
        "servers_other_than_the_routes": sorted({s.get("name") for s in summary["mcp_servers"] or []} - {SERVER})}
    write_json(out / "ATTEMPT-RECORD.json", record)
    verdicts = verdicts_of(out, record)
    write_json(out / "VERDICTS.json", verdicts)
    copied = second_copy(out, copy) if copy is not None else None
    print(json.dumps({"task": args.task, "route": args.route, "end": end, "seconds": outcome["seconds"],
                      "tool_calls": len(calls), "accepted_states": len(states), "counted_tokens": usage["counted_tokens"],
                      "within_ceilings": within, "verdicts": verdicts["verdicts"], "successful": verdicts["successful"], "second_copy_agrees": None if copied is None else copied["agree"],
                      "output": str(out)}, indent=1))
    return 0 if end == "model_ended" else 1


if __name__ == "__main__":
    raise SystemExit(main())
