#!/usr/bin/env python3
"""Start one C283 model session: the client with the production adapter as its only tool source.

A session is one headless run of the client that MODEL-SESSIONS.md names (Claude Code on the
owner's subscription, model claude-opus-5-5 at effort medium; DEC-012 and the owner's answer to TASK-002 of C283).
The launcher

* session 1 (body) creates a new program store of the exterior's prepared starting project from its
  committed bundle; sessions 2 (detail), 3 (edits) and 4 (recoveries) continue on the previous session's
  store in place, so that every revision of the car forms one line. Session 4's stale revision is the
  revision it starts from, which the session's own first accepted edit replaces; no second client edits
  the store. Session 5 (enclosure) creates a new store of the non-car project. The contingency session
  (``--contingency-of N``) continues session N's store with session N's instructions, after a note of
  what was already accepted (CRITERIA.md, section 6); it is used only after a failure, an interruption or
  a ceiling (the owner's answer to TASK-002);
* refuses to start unless the interface it serves has the frozen served hash of MODEL-SESSIONS.md
  (``checks/interface_freeze.py``), and records that hash;
* writes the client's MCP configuration with one server for the session's project,
  ``python -m ontokin.authoring serve``, given the pinned Blender and one random session code that
  the contact sheets print and no text result contains;
* starts the client with its built-in tools removed, a strict MCP configuration, CLAUDE.md and
  auto-memory disabled, no session persistence and a new empty working directory outside every
  checkout, with the committed system text and the session's committed instructions as its only
  input; nothing is added to the session afterwards;
* stops the client at the session's time limit or tool-call limit (the owner's authorization: sessions 1
  and 2 1,800 s and 80 tool calls, session 3 1,200 s and 60, session 4 900 s and 40, session 5 900 s and
  50), and refuses a limit above it; the token ceilings are recorded and checked by the account afterwards;
* records the client's event stream, the adapter's log and a session record in a new directory
  outside every checkout and, with ``--second-copy DIR``, copies that directory afterwards into a new
  directory on another disk (the Mac's internal disk, the owner's answer to TASK-002) and records the
  SHA-256 of every file of both copies; the session record names neither location's path.

``--dry-run`` prepares everything and prints the command without starting the client (no model
call). Tests use ``--client`` with a scripted stand-in. Standard library only. C276's to C282's launchers
keep their bytes; this file is C283's own, adapted from C282's: the projects are C283's corrected ones, session
5's tool-call limit is 50, and the second copy is new.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import secrets
import selectors
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EXTERIOR = "examples/authoring/closed-exterior/bundle.json"
ENCLOSURE = "examples/authoring/instrument-enclosure-fine/bundle.json"
SESSIONS = {
    1: {"name": "body", "instructions": "INSTRUCTIONS-1-body.md", "projects": {"car": EXTERIOR},
        "store": "new", "time_limit_s": 1800, "tool_call_limit": 80, "tokens": {"output": 40000, "cache_read": 3000000}},
    2: {"name": "detail", "instructions": "INSTRUCTIONS-2-detail.md", "projects": {"car": EXTERIOR},
        "store": "continue", "time_limit_s": 1800, "tool_call_limit": 80, "tokens": {"output": 40000, "cache_read": 3000000}},
    3: {"name": "edits", "instructions": "INSTRUCTIONS-3-edits.md", "projects": {"car": EXTERIOR},
        "store": "continue", "time_limit_s": 1200, "tool_call_limit": 60, "tokens": {"output": 25000, "cache_read": 1600000}},
    # The stale revision named in the instructions is the revision session 4 starts from (session 3's last
    # accepted revision, the judged revision); the session's own valid height edit replaces it before step 3.
    4: {"name": "recoveries", "instructions": "INSTRUCTIONS-4-recoveries.md", "projects": {"car": EXTERIOR},
        "store": "continue", "time_limit_s": 900, "tool_call_limit": 40, "stale_revision": "start",
        "tokens": {"output": 25000, "cache_read": 1600000}},
    5: {"name": "enclosure", "instructions": "INSTRUCTIONS-5-enclosure.md", "projects": {"enclosure": ENCLOSURE},
        "store": "new", "time_limit_s": 900, "tool_call_limit": 50, "tokens": {"output": 25000, "cache_read": 1600000}},
}
CONTINGENCY = 6
CONTINGENCY_NOTE = ("A previous session on this project ended before it finished its steps ({reason}). Everything it "
                    "accepted is kept: the project's accepted revision is {revision}. Read the project's state first, "
                    "then carry out the steps below that are not yet done.\n\n")
MODEL, EFFORT = "claude-opus-5-5", "medium"
SESSION_CEILING = 6
FROZEN_SERVED_SHA256 = "sha256:f3172ccadadc26a749d89b0a796f8089f598fab1a907de7dfea94909a3d11f86"


def served_sha256() -> str:
    """The served hash of the interface this checkout would serve (checks/interface_freeze.py)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("interface_freeze", HERE.parent / "checks/interface_freeze.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.freeze()["served_sha256"]
SWITCHES = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_TOOL_SEARCH": "false",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1"}
CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def previous_store(previous: Path, server: str) -> Path:
    """The store an earlier session used: its own, or the one it continued (given.json names it)."""
    given = previous / "given.json"
    if given.is_file():
        named = (json.loads(given.read_text(encoding="utf-8")).get("store_dirs") or {}).get(server)
        if named:
            return Path(named)
    return previous / server / "store"


def prepare(session: int, out: Path, blender: Path, python: str, previous: Path | None) -> dict:
    import shutil
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from ontokin.authoring import registry
    from ontokin.authoring.interface import AuthoringInterface
    spec = SESSIONS[session]
    second_record = None
    code = "".join(secrets.choice(CODE_ALPHABET) for _ in range(4))
    servers, starts, allowed, store_dirs = {}, {}, [], {}
    for server, bundle_path in spec["projects"].items():
        if spec["store"] == "new":
            store, outputs = out / server / "store", out / server / "outputs"
            bundle = json.loads((ROOT / bundle_path).read_text(encoding="utf-8"))
            AuthoringInterface.create_project(store, server, bundle, outputs=outputs).close()
        elif spec["store"] == "continue":
            store = previous_store(previous, server)
            outputs = store.parent / "outputs"
            (out / server).mkdir(parents=True)
        else:
            source = previous_store(previous, server)
            store, outputs = out / server / "store", out / server / "outputs"
            shutil.copytree(source, store)
            if (source.parent / "outputs").is_dir():
                shutil.copytree(source.parent / "outputs", outputs)
        store_dirs[server] = str(store)
        with AuthoringInterface(store, server, outputs) as interface:
            created = interface.accepted()
            second = spec.get("second_client")
            if second and second["server"] == server:
                answer = interface.call("edit", {"request_id": second["request_id"], "expected_revision": created,
                                                 "set": [{"path": second["path"], "value": second["value"]}]})
                if answer.get("outcome") != "accepted":
                    raise SystemExit(f"the scripted second client's edit was not accepted: {answer}")
                second_record = {**second, "from_revision": created, "to_revision": interface.accepted()}
            starts[server] = interface.accepted()
        servers[server] = {"type": "stdio", "command": python,
                           "args": ["-B", "-m", "ontokin.authoring", "serve", "--store", str(store), "--project", server,
                                    "--outputs", str(outputs), "--blender", str(blender), "--session-code", code,
                                    "--log", str(out / server / "adapter.log")],
                           "env": {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"}}
        allowed += [f"mcp__{server}__{name}" for name in registry.OPERATIONS]
    (out / "mcp.json").write_text(json.dumps({"mcpServers": servers}, indent=1), encoding="utf-8")
    return {"session": session, "spec": spec, "start_revisions": starts, "session_code": code, "allowed_tools": allowed,
            "second_client": second_record, "store_dirs": store_dirs, "store": {"mode": spec["store"]}}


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
    cwd = Path(tempfile.mkdtemp(prefix="c283-session-", dir="/private/tmp"))
    (out / "tmp").mkdir(exist_ok=True)
    started = time.monotonic()
    events, tool_calls, stop = [], 0, None
    with (out / "stream.jsonl").open("wb") as stream, (out / "stderr.log").open("wb") as stderr:
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
                                   cwd=str(cwd), env=environment(out / "tmp"))
        process.stdin.write(first_message.encode("utf-8"))
        process.stdin.close()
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


def file_hashes(directory: Path) -> dict:
    import hashlib
    hashes = {}
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and p.name != "SECOND-COPY.json"):
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for block in iter(lambda: handle.read(1 << 20), b""):
                digest.update(block)
        hashes[path.relative_to(directory).as_posix()] = digest.hexdigest()
    return hashes


def second_copy(out: Path, target: Path, store_dirs: dict, store_mode: str) -> dict:
    """Copy the session's directory, and a continued store, into a new directory on another disk.

    Both copies get the same SECOND-COPY.json: the SHA-256 of every file in each and whether they agree. The record
    names the second copy only as "the Mac internal disk" (no path, REQ-020)."""
    import shutil
    shutil.copytree(out, target)
    if store_mode == "continue":
        for server, store in store_dirs.items():
            shutil.copytree(store, target / server / "store-continued")
    first, second = file_hashes(out), file_hashes(target)
    common = sorted(set(first) & set(second))
    record = {"schema": "ontokin.c283.second-copy/1", "second_copy": "the Mac internal disk",
              "copied_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "files_first": len(first), "files_second": len(second),
              "only_in_second": sorted(set(second) - set(first)),
              "only_in_first": sorted(set(first) - set(second)),
              "differing": [name for name in common if first[name] != second[name]],
              "agree": not (set(first) - set(second)) and all(first[name] == second[name] for name in common),
              "sha256_second": second}
    for directory in (out, target):
        (directory / "SECOND-COPY.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    return record


def summarize(events: list[dict], out: Path, servers) -> dict:
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {})
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    models = sorted({(e.get("message") or {}).get("model") for e in events if e.get("type") == "assistant"} - {None})
    sequence = []
    for event in events:
        if event.get("type") == "assistant":
            for block in (event.get("message") or {}).get("content", []):
                if block.get("type") == "tool_use":
                    sequence.append({"tool": block.get("name"), "arguments": block.get("input")})
                elif block.get("type") == "text" and block.get("text"):
                    sequence.append({"text": block["text"]})
    adapters = {}
    for server in servers:
        log = out / server / "adapter.log"
        entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
        adapters[server] = {"calls": [e for e in entries if e.get("event") in ("tool-call", "resource-read")],
                            "initialize": next((e for e in entries if e.get("event") == "initialize"), None)}
    return {"model_reported_by_client": {"init": init.get("model"), "messages": models},
            "client_tools": init.get("tools"), "mcp_servers": init.get("mcp_servers"),
            "turns": result.get("num_turns"), "result_subtype": result.get("subtype"),
            "final_text": result.get("result"), "usage": result.get("usage"),
            "sequence": sequence, "adapters": adapters}


def main(argv_list=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--session", type=int, choices=sorted(SESSIONS))
    parser.add_argument("--contingency-of", type=int, choices=sorted(SESSIONS),
                        help="run the contingency session, continuing this session's store and instructions")
    parser.add_argument("--reason", help="with --contingency-of: why the planned session did not finish")
    parser.add_argument("--output-dir", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--client", default=None, help="the client executable (default: claude on PATH)")
    parser.add_argument("--blender", type=Path, default=pinned_blender())
    parser.add_argument("--python", default=str(ROOT / ".venv/bin/python"))
    parser.add_argument("--previous", type=Path, help="the output directory of the session this one continues")
    parser.add_argument("--time-limit", type=float)
    parser.add_argument("--tool-call-limit", type=int)
    parser.add_argument("--dry-run", action="store_true", help="prepare and print the command; start no client")
    parser.add_argument("--second-copy", type=Path,
                        help="a new directory on another disk, outside every checkout, for a second copy of the records")
    args = parser.parse_args(argv_list)
    if (args.session is None) == (args.contingency_of is None):
        parser.error("name exactly one of --session and --contingency-of")
    if args.contingency_of is not None:
        if not args.reason:
            parser.error("--contingency-of needs --reason")
        SESSIONS[CONTINGENCY] = {**SESSIONS[args.contingency_of], "store": "continue",
                                 "name": f"contingency-of-{args.contingency_of}", "stale_revision": None,
                                 "contingency_of": args.contingency_of}
        args.session = CONTINGENCY
    cap = SESSIONS[args.session]
    server = next(iter(cap["projects"]))
    args.time_limit = cap["time_limit_s"] if args.time_limit is None else args.time_limit
    args.tool_call_limit = cap["tool_call_limit"] if args.tool_call_limit is None else args.tool_call_limit
    if args.time_limit > cap["time_limit_s"] or args.tool_call_limit > cap["tool_call_limit"]:
        parser.error(f"the owner's authorization caps session {args.session} at {cap['time_limit_s']} s and "
                     f"{cap['tool_call_limit']} tool calls")
    if cap["store"] != "new" and (args.previous is None or not previous_store(args.previous, server).is_dir()):
        parser.error("this session continues an earlier one: name its output directory with --previous")
    out = args.output_dir.resolve()
    if out.exists():
        parser.error("the output directory must not exist")
    if ROOT == out or ROOT in out.parents:
        parser.error("the output directory must lie outside the checkout")
    if args.second_copy is not None:
        copy = args.second_copy.resolve()
        if copy.exists() or ROOT == copy or ROOT in copy.parents or out == copy or out in copy.parents:
            parser.error("the second copy's directory must be new and lie outside the checkout and the output directory")
    out.mkdir(parents=True)
    client = args.client or subprocess.run(["/usr/bin/which", "claude"], capture_output=True, text=True,
                                           env={"PATH": os.environ.get("PATH", "")}).stdout.strip()
    served = served_sha256()
    if served != FROZEN_SERVED_SHA256:
        out.rmdir()
        parser.error(f"the interface's served hash {served} differs from the frozen {FROZEN_SERVED_SHA256} "
                     "(MODEL-SESSIONS.md: a change of the interface after the freeze needs the owner's decision)")
    prepared = prepare(args.session, out, args.blender, args.python, args.previous.resolve() if args.previous else None)
    system = (HERE / "SYSTEM.md").read_text(encoding="utf-8").strip()
    first = (HERE / prepared["spec"]["instructions"]).read_text(encoding="utf-8")
    if prepared["second_client"]:
        first = first.replace("{STALE_REVISION}", prepared["second_client"]["from_revision"])
    stale = None
    if prepared["spec"].get("stale_revision") == "start":
        stale = {"revision": prepared["start_revisions"]["car"],
                 "made_stale_by": "the session's own first accepted edit (step 2, the valid overall height)"}
        first = first.replace("{STALE_REVISION}", stale["revision"])
    if prepared["spec"].get("contingency_of") and "{STALE_REVISION}" in first:
        # A contingency of session 4 keeps session 4's stale revision, which session 4's given.json names.
        stale = json.loads((args.previous / "given.json").read_text(encoding="utf-8")).get("stale_revision")
        if not stale:
            parser.error("a contingency of session 4 continues session 4's own output directory (--previous)")
        first = first.replace("{STALE_REVISION}", stale["revision"])
    if prepared["spec"].get("contingency_of"):
        first = CONTINGENCY_NOTE.format(reason=args.reason, revision=prepared["start_revisions"][server]) + first
    command = argv(client, system, out, prepared["allowed_tools"])
    version = subprocess.run([client, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    from ontokin.authoring import interface_code_sha256
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    given = {"session": args.session, "name": prepared["spec"]["name"], "client": Path(client).name,
             "repository_revision": revision, "interface_code_sha256": interface_code_sha256(),
             "client_version": version, "model": MODEL, "effort": EFFORT, "system_text_file": "SYSTEM.md",
             "interface_served_sha256": served, "token_ceilings_checked_afterwards": prepared["spec"]["tokens"],
             "contingency_of": prepared["spec"].get("contingency_of"), "contingency_reason": args.reason,
             "instructions_file": prepared["spec"]["instructions"], "first_message": first, "system_text": system,
             "allowed_tools": prepared["allowed_tools"], "projects": prepared["spec"]["projects"],
             "start_revisions": prepared["start_revisions"], "second_client": prepared["second_client"],
             "stale_revision": stale,
             "store": prepared["store"], "store_dirs": prepared["store_dirs"],
             "time_limit_s": args.time_limit,
             "tool_call_limit": args.tool_call_limit, "environment_names": sorted(environment(out / "tmp")),
             "argv": [a if a != system else "<SYSTEM.md>" for a in command]}
    (out / "given.json").write_text(json.dumps(given, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "session-code.txt").write_text(prepared["session_code"] + "\n", encoding="utf-8")
    if args.dry_run:
        print(json.dumps({"dry_run": True, "output": str(out), "argv": given["argv"]}, indent=1))
        return 0
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    outcome = run(command, first, out, args.time_limit, args.tool_call_limit)
    summary = summarize(outcome.pop("events"), out, prepared["spec"]["projects"])
    record = {"schema": "ontokin.c283.session-record/1", "started_utc": started_utc, **{k: given[k] for k in (
        "session", "name", "client", "client_version", "model", "effort", "projects", "start_revisions", "time_limit_s",
        "tool_call_limit", "repository_revision", "interface_code_sha256", "interface_served_sha256",
        "token_ceilings_checked_afterwards", "contingency_of", "contingency_reason", "second_client", "stale_revision",
        "store")},
        "session_code": prepared["session_code"],
        "interventions": [], **outcome, **summary}
    (out / "SESSION-RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
    copied = None
    if args.second_copy is not None:
        copied = second_copy(out, args.second_copy.resolve(), prepared["store_dirs"], prepared["store"]["mode"])
    print(json.dumps({"second_copy_agrees": None if copied is None else copied["agree"], "session": args.session, "exit_status": outcome["exit_status"], "stopped_by": outcome["stopped_by"],
                      "seconds": outcome["seconds"], "tool_calls": len([c for c in summary["sequence"] if "tool" in c]),
                      "result": summary["result_subtype"], "output": str(out)}, indent=1))
    return 0 if outcome["exit_status"] == 0 and not outcome["stopped_by"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
