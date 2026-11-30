#!/usr/bin/env python3
"""Start one C276 model session: the client with the production adapter as its only tool source.

A session is one headless run of the client named in MODEL-SESSIONS.md (Claude Code on the owner's
subscription, model claude-opus-5-5 at effort medium). The launcher

* creates a new program store with the session's project (session 2 first lets a scripted second
  client replace the starting revision, so that the instructions' older revision is stale);
* writes the client's MCP configuration with one server, ``python -m ontokin.authoring serve``,
  given the pinned Blender and a random session code that the contact sheets print and no text
  result contains;
* starts the client with its built-in tools removed, a strict MCP configuration, CLAUDE.md and
  auto-memory disabled, no session persistence and a new empty working directory outside every
  checkout, with the committed system text and the session's committed instructions as its only
  input; nothing is added to the session afterwards;
* stops the client at the session's time limit or tool-call limit;
* records the client's event stream, the adapter's log and a session record (model identity as
  the client reports it, every tool call with its bytes, envelope and duration) in a new
  directory outside every checkout.

``--dry-run`` writes everything and prints the command without starting the client (no model
call). Tests use ``--client`` with a scripted stand-in. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SESSIONS = {
    1: {"name": "rack-loop", "instructions": "INSTRUCTIONS-1-rack-loop.md",
        "bundle": "docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json"},
    2: {"name": "rack-refusals", "instructions": "INSTRUCTIONS-2-rack-refusals.md",
        "bundle": "docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json",
        "second_client_edit": {"path": "second.mounts", "value": (
            'keyed<Vec3<Length>> {"bottom": vec3(0[m], -1.2[m], 0[m]), "lower": vec3(0[m], -0.6[m], 0[m]), '
            '"middle": vec3(0[m], 0[m], 0[m]), "upper": vec3(0[m], 0.6[m], 0[m]), "top": vec3(0[m], 1.3[m], 0[m])}')}},
    3: {"name": "second-object", "instructions": "INSTRUCTIONS-3-second-object.md",
        "bundle": "examples/authoring/second-object/bundle.json"},
}
MODEL, EFFORT = "claude-opus-5-5", "medium"
TIME_LIMIT_S, TOOL_CALL_LIMIT = 900, 40
SWITCHES = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_TOOL_SEARCH": "false",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1"}
CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def prepare(session: int, out: Path, blender: Path, python: str) -> dict:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from ontokin.authoring import registry
    from ontokin.authoring.interface import AuthoringInterface
    spec = SESSIONS[session]
    bundle = json.loads((ROOT / spec["bundle"]).read_text(encoding="utf-8"))
    store, outputs = out / "store", out / "outputs"
    with AuthoringInterface.create_project(store, "project", bundle, outputs=outputs) as interface:
        start = interface.accepted()
        second = None
        if "second_client_edit" in spec:
            edit = spec["second_client_edit"]
            second = interface.call("edit", {"request_id": "second-client-1", "expected_revision": start,
                                             "set": [{"path": edit["path"], "value": edit["value"]}]})
            if second.get("outcome") != "accepted":
                raise SystemExit(f"the scripted second client's edit was not accepted: {second}")
        accepted = interface.accepted()
    code = "".join(secrets.choice(CODE_ALPHABET) for _ in range(4))
    mcp = {"mcpServers": {"ontokin": {"type": "stdio", "command": python,
                                      "args": ["-B", "-m", "ontokin.authoring", "serve", "--store", str(store),
                                               "--project", "project", "--outputs", str(outputs), "--blender", str(blender),
                                               "--session-code", code, "--log", str(out / "adapter.log")],
                                      "env": {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"}}}}
    (out / "mcp.json").write_text(json.dumps(mcp, indent=1), encoding="utf-8")
    allowed = ["mcp__ontokin__" + name for name in registry.OPERATIONS]
    return {"session": session, "spec": spec, "start_revision": start, "accepted_before_session": accepted,
            "second_client": None if second is None else {"edit": spec["second_client_edit"],
                                                          "accepted_revision": second["accepted_revision"]},
            "session_code": code, "allowed_tools": allowed}


def argv(client: str, system: str, out: Path, allowed: list[str]) -> list[str]:
    return [client, "-p", "--input-format", "text", "--output-format", "stream-json", "--verbose",
            "--model", MODEL, "--effort", EFFORT, "--system-prompt", system, "--tools", "",
            "--strict-mcp-config", "--mcp-config", str(out / "mcp.json"), "--allowedTools", ",".join(allowed),
            "--permission-prompts", "none", "--restricted", "--settings", json.dumps({"switchModelsOnFlag": False}),
            "--disable-slash-commands", "--no-session-persistence"]


def environment(scratch: Path) -> dict:
    # HOME, USER and LOGNAME let the client find the owner's own login; their values are never
    # written to a committed record.
    return {"HOME": os.environ.get("HOME", str(scratch)), "USER": os.environ.get("USER", ""),
            "LOGNAME": os.environ.get("LOGNAME", os.environ.get("USER", "")), "PATH": "/usr/bin:/bin",
            "LANG": "C.UTF-8", "TMPDIR": str(scratch) + "/", **SWITCHES}


def run(command: list[str], first_message: str, out: Path, time_limit: float, tool_limit: int) -> dict:
    cwd = Path(tempfile.mkdtemp(prefix="c276-session-", dir="/private/tmp"))
    (out / "tmp").mkdir(exist_ok=True)
    started = time.monotonic()
    stream_path, stderr_path = out / "stream.jsonl", out / "stderr.log"
    events, tool_calls, stop = [], 0, None
    with stream_path.open("wb") as stream, stderr_path.open("wb") as stderr:
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
                                   cwd=str(cwd), env=environment(out / "tmp"))
        process.stdin.write(first_message.encode("utf-8"))
        process.stdin.close()
        import selectors
        selector = selectors.DefaultSelector()
        selector.register(process.stdout, selectors.EVENT_READ)
        buffer = b""
        while True:
            if time.monotonic() - started > time_limit:
                stop = "time_limit"
                break
            if not selector.select(timeout=1.0):
                if process.poll() is not None:
                    break
                continue
            chunk = os.read(process.stdout.fileno(), 65536)
            if not chunk:
                break
            stream.write(chunk)
            stream.flush()
            buffer += chunk
            while b"\n" in buffer:
                line, buffer = buffer.split(b"\n", 1)
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                events.append(event)
                if event.get("type") == "assistant":
                    tool_calls += sum(1 for block in (event.get("message") or {}).get("content", [])
                                      if block.get("type") == "tool_use")
                    if tool_calls > tool_limit:
                        stop = "tool_call_limit"
            if stop:
                break
        if stop:
            process.kill()
        code = process.wait(30)
    return {"exit_status": code, "stopped_by": stop, "seconds": round(time.monotonic() - started, 2),
            "events": events, "cwd_was_new_and_empty": True}


def summarize(events: list[dict], adapter_log: Path) -> dict:
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {})
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    models = sorted({(e.get("message") or {}).get("model") for e in events if e.get("type") == "assistant"} - {None})
    calls = []
    for event in events:
        if event.get("type") == "assistant":
            for block in (event.get("message") or {}).get("content", []):
                if block.get("type") == "tool_use":
                    calls.append({"tool": block.get("name"), "arguments": block.get("input")})
                elif block.get("type") == "text" and block.get("text"):
                    calls.append({"text": block["text"]})
    log = [json.loads(line) for line in adapter_log.read_text(encoding="utf-8").splitlines()] if adapter_log.exists() else []
    adapter_calls = [entry for entry in log if entry.get("event") in ("tool-call", "resource-read")]
    initialize = next((entry for entry in log if entry.get("event") == "initialize"), None)
    return {"model_reported_by_client": {"init": init.get("model"), "messages": models},
            "client_tools": init.get("tools"), "mcp_servers": init.get("mcp_servers"),
            "protocol": None if initialize is None else {"requested": initialize.get("requested"),
                                                         "answered": initialize.get("answered")},
            "turns": result.get("num_turns"), "result_subtype": result.get("subtype"),
            "final_text": result.get("result"), "usage": result.get("usage"),
            "sequence": calls, "adapter_calls": adapter_calls}


def main(argv_list=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--session", type=int, choices=sorted(SESSIONS), required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--client", default=None, help="the client executable (default: claude on PATH)")
    parser.add_argument("--blender", type=Path, default=pinned_blender())
    parser.add_argument("--python", default=str(ROOT / ".venv/bin/python"))
    parser.add_argument("--time-limit", type=float, default=TIME_LIMIT_S)
    parser.add_argument("--tool-call-limit", type=int, default=TOOL_CALL_LIMIT)
    parser.add_argument("--dry-run", action="store_true", help="prepare and print the command; start no client")
    args = parser.parse_args(argv_list)
    out = args.output_dir.resolve()
    if out.exists():
        parser.error("the output directory must not exist")
    if ROOT == out or ROOT in out.parents:
        parser.error("the output directory must lie outside the checkout")
    out.mkdir(parents=True)
    client = args.client or subprocess.run(["/usr/bin/which", "claude"], capture_output=True, text=True,
                                           env={"PATH": os.environ.get("PATH", "")}).stdout.strip()
    prepared = prepare(args.session, out, args.blender, args.python)
    system = (HERE / "SYSTEM.md").read_text(encoding="utf-8").strip()
    first = (HERE / prepared["spec"]["instructions"]).read_text(encoding="utf-8")
    command = argv(client, system, out, prepared["allowed_tools"])
    version = subprocess.run([client, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    from ontokin.authoring import interface_code_sha256
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    given = {"session": args.session, "name": prepared["spec"]["name"], "client": Path(client).name,
             "repository_revision": revision, "interface_code_sha256": interface_code_sha256(),
             "client_version": version, "model": MODEL, "effort": EFFORT,
             "system_text_file": "SYSTEM.md", "instructions_file": prepared["spec"]["instructions"],
             "first_message": first, "system_text": system, "allowed_tools": prepared["allowed_tools"],
             "start_revision": prepared["start_revision"], "accepted_before_session": prepared["accepted_before_session"],
             "second_client": prepared["second_client"], "time_limit_s": args.time_limit,
             "tool_call_limit": args.tool_call_limit, "environment_names": sorted(environment(out / "tmp")),
             "argv": [a if a != system else "<SYSTEM.md>" for a in command]}
    (out / "given.json").write_text(json.dumps(given, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "session-code.txt").write_text(prepared["session_code"] + "\n", encoding="utf-8")
    if args.dry_run:
        print(json.dumps({"dry_run": True, "output": str(out), "argv": given["argv"]}, indent=1))
        return 0
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    outcome = run(command, first, out, args.time_limit, args.tool_call_limit)
    summary = summarize(outcome.pop("events"), out / "adapter.log")
    record = {"schema": "ontokin.c276.session-record/1", "started_utc": started_utc, **{k: given[k] for k in (
        "session", "name", "client", "client_version", "model", "effort", "start_revision", "accepted_before_session",
        "second_client", "time_limit_s", "tool_call_limit")}, "session_code": prepared["session_code"],
        "interventions": [], **outcome, **summary}
    (out / "SESSION-RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"session": args.session, "exit_status": outcome["exit_status"], "stopped_by": outcome["stopped_by"],
                      "seconds": outcome["seconds"], "tool_calls": len([c for c in summary["sequence"] if "tool" in c]),
                      "result": summary["result_subtype"], "output": str(out)}, indent=1))
    return 0 if outcome["exit_status"] == 0 and not outcome["stopped_by"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
