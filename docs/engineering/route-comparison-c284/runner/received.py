"""What a thread receives besides the task statement, the reference information and the tool results (C284, TASK-015).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/runner/received.py \
        --out ../OntoKin-local/c284/received-1 --record docs/engineering/route-comparison-c284/evidence/RECEIVED.json

Modelled on C274's ``runner/received.py``. For each route, on two practice tasks, the installed client is started with
the runner's own preparation, command and environment (``run_attempt.prepare``, ``argv``, ``environment``). Only two
names are added: ``ANTHROPIC_BASE_URL``, which points the client at C274's local recorder (``recorder.py``, imported
unchanged), and ``ANTHROPIC_API_KEY``, set to a placeholder that is not a credential. No key is read, no model is
called and the plan is not used. The recorder answers the first request with one call of the route's ``card`` tool,
which the route's real server answers, and the second with ``done``.

The first request is compared with the system text, the task statement and the route's tools. Every other system
block, message block, tool and setting is listed as an addition of the client. The second request is compared with
the first and with the tool result that the client's stream shows. Each request is searched for the markers of an
instruction file, of memory, of the repository and of the comparison's private files.

What the subscription login adds (an account e-mail address in a system reminder) cannot be seen through the
recorder, which takes the placeholder key. RECEIVED.md cites C274's and C283's records of it. No e-mail address,
account name, home directory or user name is written: each is replaced by a label.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_attempt as R  # noqa: E402

C274_RUNNER = R.ROOT / "docs/engineering/localized-repair-c274/runner"
sys.path.insert(0, str(C274_RUNNER))
import recorder  # noqa: E402  (C274's, unchanged; it imports C274's common for sha256)
sys.path.remove(str(C274_RUNNER))

CAPTURES = (("ontokin", "WB-P1"), ("ontokin", "LP-P2"), ("blender", "WB-P1"), ("blender", "LP-P2"))
PLACEHOLDER = "c284-capture-placeholder-not-a-credential"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
VOLATILE = re.compile(r"cc_prompt_id=[\w-]+|cc_prev_req=\w+|cch=\w+|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
# Markers of what an attempt must not receive: instruction files, memory, the session's own context, the repository
# and this comparison's private files.
MARKERS = ["CLAUDE.md", "AGENTS.md", "MEMORY.md", "auto memory", "auto-memory", "claudeMd", "userEmail", "gitStatus",
           "Working on OntoKin", "Owner authorization", "OntoKin-worktrees", "OntoKin-local", "route-comparison-c284",
           "localized-repair-c2", "declaration.json", "scorer.py", "reference.py", "REFERENCES", "/reserved/",
           "WB-S", "LP-S", "Omegapy", "git status", "Current branch"]
SENT_HEADERS = ("anthropic-version", "anthropic-beta", "content-type", "user-agent", "x-app")


def label(text: str) -> str:
    text = EMAIL.sub("<email>", VOLATILE.sub("<id>", text))
    for old, new in sorted({tempfile.gettempdir(): "<tmp>", str(Path(tempfile.gettempdir()).resolve()): "<tmp>",
                            str(R.ROOT): "<checkout>"}.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(old, new)
    return R.scrub(text.encode("utf-8")).decode("utf-8")


def block_text(block) -> str:
    if isinstance(block, str):
        return block
    if block.get("type") == "text":
        return block.get("text", "")
    if block.get("type") == "tool_result":
        inner = block.get("content")
        return inner if isinstance(inner, str) else "".join(c.get("text", "") for c in inner or [] if isinstance(c, dict))
    return json.dumps(block, sort_keys=True)


def blocks(message: dict) -> list:
    content = message["content"]
    return [{"type": "text", "text": content}] if isinstance(content, str) else content


def markers(body: dict, own: list[str]) -> list[str]:
    """Markers found in the request, outside the texts that the runner itself gave (system text, statement)."""
    text = json.dumps(body, ensure_ascii=False)
    for given in own:
        text = text.replace(json.dumps(given, ensure_ascii=False)[1:-1], "")
    return sorted({m for m in MARKERS if m in text})


def first_request(body: dict, system: str, statement: str, tools: list[str], served: dict) -> dict:
    additions = []
    found_system = [b.get("text", "") for b in body.get("system", []) if isinstance(b, dict)]
    if isinstance(body.get("system"), str):
        found_system = [body["system"]]
    for i, text in enumerate(found_system):
        if text != system:
            additions.append({"where": f"system block {i}", "bytes": len(text.encode()), "text": label(text)})
    statement_seen = False
    for n, m in enumerate(body.get("messages", [])):
        for block in blocks(m):
            text = block_text(block)
            if m["role"] == "user" and text == statement and not statement_seen:
                statement_seen = True
                continue
            additions.append({"where": f"message {n} ({m['role']}, {block.get('type')})", "bytes": len(text.encode()),
                              "text": label(text)})
    sent = {t["name"]: t for t in body.get("tools", [])}
    route_tools = {f"mcp__{R.SERVER}__{name}" for name in tools}
    same_tools = all(sent.get(f"mcp__{R.SERVER}__{name}", {}).get("description") == served[name]["description"]
                     for name in served) if served else None
    return {"system_text_sent_unchanged": system in found_system,
            "statement_sent_unchanged": statement_seen,
            "tools_sent": sorted(sent),
            "tools_are_the_routes": set(sent) == route_tools,
            "tool_descriptions_equal_the_servers": same_tools,
            "other_tools": sorted(set(sent) - route_tools),
            "additions": additions,
            "markers": markers(body, [system, statement] + [t.get("description", "") for t in body.get("tools", [])]),
            "settings": {k: body[k] for k in ("model", "max_tokens", "thinking", "context_management", "output_config",
                                              "temperature", "stream") if k in body},
            "metadata_keys": sorted((body.get("metadata") or {}).keys())}


def later_request(before: dict, body: dict, results: list[str]) -> dict:
    """The second request: the earlier conversation, the model's turn, and one user turn of tool results."""
    earlier = before.get("messages", [])
    again = body.get("messages", [])[:len(earlier)]
    strip = lambda ms: [{"role": m["role"], "content": [{k: v for k, v in b.items() if k != "cache_control"}
                                                         for b in blocks(m)]} for m in ms]
    new = body.get("messages", [])[len(earlier):]
    seen, additions = [], []
    for m in new:
        for block in blocks(m):
            if m["role"] == "assistant":
                continue
            if block.get("type") == "tool_result":
                seen.append(block_text(block))
            else:
                additions.append({"role": m["role"], "type": block.get("type"), "text": label(block_text(block))[:2000]})
    return {"earlier_conversation_repeated": strip(again) == strip(earlier),
            "system_unchanged": [b.get("text") for b in body.get("system", []) if isinstance(b, dict)][-1:]
                                == [b.get("text") for b in before.get("system", []) if isinstance(b, dict)][-1:],
            "tools_unchanged": [t["name"] for t in body.get("tools", [])] == [t["name"] for t in before.get("tools", [])],
            "tool_results": len(seen), "tool_results_equal_the_stream": seen == results, "additions": additions,
            "markers": markers(body, [b.get("text", "") for b in before.get("system", []) if isinstance(b, dict)]
                               + [block_text(b) for m in body.get("messages", []) for b in blocks(m)
                                  if b.get("type") == "tool_result"]
                               + [t.get("description", "") for t in body.get("tools", [])])}


def stream_results(stream: Path) -> list[str]:
    out = []
    for line in stream.read_bytes().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "user":
            for block in (event.get("message") or {}).get("content", []):
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    out.append(block_text(block))
    return out


def served_tools(route: str) -> dict:
    if route == "blender":
        serve = R.load("c284_blender_serve_received", R.BLENDER_ROUTE / "serve.py")
        return {t["name"]: t for t in serve.TOOLS}
    return {}   # the OntoKin interface's tools are identified by its served hash, which the runner checks


def capture(route: str, task: str, out: Path, client: str) -> dict:
    inputs = R.verify_inputs(route, task)
    out.mkdir(parents=True)
    prepared = R.prepare(route, inputs, out, R.pinned_blender(), str(R.ROOT / ".venv/bin/python"), "CAPT")
    system, statement = inputs["system"].strip(), inputs["statement"]
    command = R.argv(client, system, out, prepared["allowed_tools"])
    cap = R.limits(R.task_entry(task)["kind"])["output_tokens"]  # the attempt's output limit, as the runner sets it
    card = {"type": "tool_use", "id": "toolu_c284_capture_1", "name": f"mcp__{R.SERVER}__card", "input": {}}
    script = [{"content": [card]}, {"content": [{"type": "text", "text": "done"}]}]
    cwd = Path(tempfile.mkdtemp(prefix="attempt-", dir="/private/tmp"))
    (out / "tmp").mkdir()
    with recorder.Recorder(out / "recorder", script) as rec:
        env = {**R.environment(out / "tmp", cap), "ANTHROPIC_BASE_URL": rec.url, "ANTHROPIC_API_KEY": PLACEHOLDER}
        done = subprocess.run(command, input=statement.encode("utf-8"), capture_output=True, cwd=str(cwd), env=env,
                              timeout=300, start_new_session=True)
    shutil.rmtree(cwd, ignore_errors=True)
    (out / "stream.jsonl").write_bytes(R.scrub(done.stdout))
    (out / "stderr.log").write_bytes(R.scrub(done.stderr))
    bodies = [json.loads(p.read_bytes()) for p in sorted((out / "recorder").glob("request-*.body"))
              if p.stat().st_size]
    messages = [b for b in bodies if "messages" in b]
    requests = [{"path": r["path"], "headers": sorted(r["headers"]),
                 "sent_headers": {k: v for k, v in r["headers"].items() if k.lower() in SENT_HEADERS},
                 "credential_headers_replaced": r["credentialHeadersReplaced"]} for r in rec.requests]
    row = {"route": route, "task": task, "exit_status": done.returncode, "requests": requests,
           "message_requests": len(messages), "output_cap_set": cap,
           "max_tokens_sent": sorted({m.get("max_tokens") for m in messages}, key=str)}
    row["every_call_capped_at_the_limit"] = bool(messages) and row["max_tokens_sent"] == [cap]
    if messages:
        row["first"] = first_request(messages[0], system, statement, [t.split("__")[-1] for t in prepared["allowed_tools"]],
                                     served_tools(route))
    if len(messages) > 1:
        row["second"] = later_request(messages[0], messages[1], stream_results(out / "stream.jsonl"))
    placeholder_only = all(PLACEHOLDER not in json.dumps(r) for r in rec.requests)
    row["placeholder_key_not_recorded"] = placeholder_only
    return row


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists() or not R.outside(out):
        raise SystemExit("the output directory must be new and lie outside the checkout")
    client = subprocess.run(["/usr/bin/which", "claude"], capture_output=True, text=True,
                            env={"PATH": os.environ.get("PATH", "")}).stdout.strip()
    version = subprocess.run([client, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    if not version.startswith(R.AUTHORIZED_CLIENT + " "):
        raise SystemExit(f"the client's version {version!r} is not the authorized {R.AUTHORIZED_CLIENT}")
    rows = [capture(route, task, out / f"{route}-{task}", client) for route, task in CAPTURES]
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=R.ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c284.received/1", "task": "TASK-015, TASK-020", "client_version": version,
              "code_revision": revision,
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", str(R.SCOPE)], cwd=R.ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "how": "the runner's preparation, command and environment, with ANTHROPIC_BASE_URL pointed at C274's local "
                     "recorder and a placeholder key; the recorder answers with one card call and then 'done'",
              # The search is sensitive: each marker, planted in a request outside the given texts, is found.
              "marker_search_sensitive": all(markers({"messages": [{"role": "user", "content": f"x {m} y"}]}, ["x"]) == [m]
                                             or m in markers({"messages": [{"role": "user", "content": f"x {m} y"}]}, ["x"])
                                             for m in MARKERS),
              "captures": rows}
    text = label(json.dumps(record, indent=1, ensure_ascii=False)) + "\n"
    (out / "RECEIVED.json").write_text(text, encoding="utf-8")
    args.record.write_text(text, encoding="utf-8")
    summary = [{k: r.get(k) for k in ("route", "task", "exit_status", "message_requests", "output_cap_set",
                                      "max_tokens_sent", "every_call_capped_at_the_limit")}
               | {k: (r.get("first") or {}).get(k) for k in ("system_text_sent_unchanged", "statement_sent_unchanged",
                                                             "tools_are_the_routes", "other_tools", "markers")}
               | {"first_additions": [a["where"] for a in (r.get("first") or {}).get("additions", [])],
                  "second": {k: (r.get("second") or {}).get(k) for k in ("earlier_conversation_repeated",
                                                                         "tool_results_equal_the_stream", "markers")},
                  "second_additions": [a["type"] for a in (r.get("second") or {}).get("additions", [])]}
               for r in rows]
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
