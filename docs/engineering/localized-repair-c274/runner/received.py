"""What a thread actually receives on the chosen method (TASK-037, REQ-012, DEC-010).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/received.py --out NEW_DIR [--toy-bodies DIR]

For every route and case the installed client is started exactly as the adapter starts it for a
thread, but pointed at the local recorder (no model call, no use of the plan). The first request
it sends is compared with what the runner composed, and every addition of the client is listed.
`--toy-bodies` adds the raw request bodies that the client wrote in the toy task's real run on the
subscription, to show what the subscription login adds; account identifiers are never copied
into the result.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adapter  # noqa: E402
import attempt  # noqa: E402
import common  # noqa: E402
import composer  # noqa: E402
import limits  # noqa: E402
import recorder  # noqa: E402
from standin import StandInTools  # noqa: E402

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
MARKERS = ["CLAUDE.md", "AGENTS.md", "MEMORY.md", "auto memory", "auto-memory", "claudeMd", "userEmail", "gitStatus",
           "localized-repair-c255", "blender_route/answers", "Working on OntoKin", "Owner authorization"]


def texts(body: dict) -> list[tuple[str, str]]:
    out = [("system", b.get("text", "")) for b in body.get("system", []) if isinstance(b, dict)]
    for m in body.get("messages", []):
        content = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
        for block in content:
            out.append((m["role"], block.get("text") or json.dumps(block)))
    return out


def analyse(body: dict, comp) -> dict:
    composed = {"system": comp.system, "first": comp.first_message}
    system = body.get("system", [])
    found_system = [b.get("text") for b in system if isinstance(b, dict)]
    messages = body.get("messages", [])
    first_user = next((m for m in messages if m["role"] == "user"), None)
    first_text = first_user["content"] if first_user and isinstance(first_user["content"], str) else \
        "".join(b.get("text", "") for b in (first_user or {}).get("content", []) if isinstance(b, dict) and b.get("type") == "text")
    tools = {t["name"].replace(adapter.PREFIX, ""): t for t in body.get("tools", [])}
    frozen = {t["name"]: t for t in comp.tools}
    additions = []
    for i, text in enumerate(found_system):
        if text != composed["system"]:
            additions.append({"where": f"system block {i}", "bytes": len(text.encode()),
                              "text": EMAIL.sub("<email>", re.sub(r"cc_prompt_id=[\w-]+|cc_prev_req=\w+|cch=\w+", "<id>", text))})
    for m in messages:
        if m["role"] == "system":
            text = m["content"] if isinstance(m["content"], str) else "".join(b.get("text", "") for b in m["content"])
            additions.append({"where": "system message after the first user message", "bytes": len(text.encode()),
                              "text": re.sub(r"thread-\w+", "thread-<random>", text)})
        elif m["role"] == "user" and isinstance(m["content"], list):
            for block in m["content"]:
                if block.get("type") == "text" and block.get("text") != comp.first_message:
                    additions.append({"where": "user turn, before the first message", "bytes": len(block["text"].encode()),
                                      "text": EMAIL.sub("<email>", block["text"])})
    leaks = sorted({mark for _, t in texts(body) for mark in MARKERS if mark in t and mark not in comp.system + comp.first_message})
    return {"systemTextSentUnchanged": composed["system"] in found_system,
            "firstMessageSentUnchanged": first_text == comp.first_message or comp.first_message in [
                b.get("text") for m in messages if m["role"] == "user" and isinstance(m["content"], list) for b in m["content"]],
            "toolsSent": sorted(t["name"] for t in body.get("tools", [])),
            "toolsEqualFrozen": set(tools) == set(frozen) and all(
                tools[n].get("description") == frozen[n]["description"] and tools[n].get("input_schema") == frozen[n]["input_schema"]
                for n in frozen),
            "otherTools": sorted(set(tools) - set(frozen)),
            "additions": additions, "markersOfInstructionFilesOrMemory": leaks,
            "parameters": {k: body[k] for k in ("model", "max_tokens", "thinking", "context_management", "output_config") if k in body},
            "metadataKeys": sorted((body.get("metadata") or {}).keys())}


def _as_text(message: dict) -> dict:
    """A message's role and text, its blocks' form and cache markers set aside."""
    content = message["content"]
    if isinstance(content, str):
        return {"role": message["role"], "content": [{"type": "text", "text": content}]}
    return {"role": message["role"], "content": [{k: v for k, v in b.items() if k != "cache_control"} for b in content]}


def later_requests(bodies: list[dict], recorded: list[str]) -> list[dict]:
    """Every request after the first: what it adds to the conversation beside the runner's tool results.

    `recorded` holds the tool-result texts of the attempt record, in order. Each later request must
    repeat the earlier conversation, add the model's turn and one user turn whose tool results are
    exactly the recorded texts; any other block in that user turn is an addition of the client.
    """
    rows, seen = [], 0
    for n in range(1, len(bodies)):
        before, body = bodies[n - 1], bodies[n]
        new = body.get("messages", [])[len(before.get("messages", [])):]
        results, additions = [], []
        for m in new:
            content = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
            for block in content:
                if m["role"] == "user" and block.get("type") == "tool_result":
                    inner = block.get("content")
                    text = inner if isinstance(inner, str) else "".join(c.get("text", "") for c in inner or [] if isinstance(c, dict))
                    results.append(text)
                elif m["role"] != "assistant":
                    additions.append({"role": m["role"], "type": block.get("type"),
                                      "text": EMAIL.sub("<email>", block.get("text") or json.dumps(block))[:2000]})
        expected = recorded[seen:seen + len(results)]
        seen += len(results)
        earlier, again = before.get("messages", []), body.get("messages", [])[:len(before.get("messages", []))]
        rows.append({"request": n + 1, "earlierConversationRepeated": [_as_text(m) for m in again] == [_as_text(m) for m in earlier],
                     "earlierConversationByteIdentical": again == earlier,
                     "systemUnchanged": body.get("system") == before.get("system") or
                         [b.get("text") for b in body.get("system", []) if isinstance(b, dict)][-1:] ==
                         [b.get("text") for b in before.get("system", []) if isinstance(b, dict)][-1:],
                     "toolsUnchanged": [t["name"] for t in body.get("tools", [])] == [t["name"] for t in before.get("tools", [])],
                     "toolResults": len(results), "toolResultsEqualRecord": results == expected, "additions": additions})
    return rows


def _bodies(paths) -> list[dict]:
    out = []
    for path in paths:
        doc = json.loads(Path(path).read_text())
        doc = doc.get("body", doc)
        out.append(json.loads(doc) if isinstance(doc, str) else doc)
    return sorted(out, key=lambda b: len(b.get("messages", [])))


def _recorded_results(attempt_dir: Path) -> list[str]:
    return [json.loads(l)["body"]["text"] for l in (attempt_dir / "attempt.jsonl").read_bytes().splitlines()
            if json.loads(l)["kind"] == "tool-result"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--toy-bodies")
    parser.add_argument("--toy-record", help="the toy task's attempt record, whose tool results the later requests must repeat")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    claude = Path(shutil.which("claude"))
    plan = limits.load_plan()
    rows = []
    for route in common.ROUTES:
        for case in common.CASES:
            base = out / f"{route}-{case}"
            # One tool call, then the end: the second request shows what reaches the model beside a tool result.
            read = {"type": "tool_use", "id": "toolu_capture_1", "name": adapter.PREFIX + "read_file",
                    "input": {"path": "main.ok" if route == "ontokin" else "assembly.py"}}
            script = [{"content": [read]}, {"content": [{"type": "text", "text": "done"}]}]
            with recorder.Recorder(base / "recorder", script) as rec:
                provider = adapter.ClaudeCliProvider(claude, base / "cli", capture_url=rec.url, purpose="received-information check")
                spec = attempt.AttemptSpec(route, case, 1, base / "attempt", provider, plan,
                                           {"revision": "received-check", "tree": "", "clean": False}, {},
                                           tools_factory=lambda d, w: StandInTools(d, w))
                attempt.run_attempt(spec)
            body = json.loads((base / "recorder" / "request-001.body").read_bytes())
            row = {"route": route, "case": case, "requests": len(rec.requests), **analyse(body, composer.compose(route, case)),
                   "laterRequests": later_requests(_bodies(sorted((base / "recorder").glob("request-*.body"))),
                                                   _recorded_results(base / "attempt"))}
            rows.append(row)
    result = {"schema": "ontokin.c274.received-information/1", "method": provider.configuration(),
              "how": "the installed client, started with the adapter's arguments and environment, pointed at the local recorder "
                     "with a placeholder key and a scripted reply with one tool call; the first request of each thread is compared with "
                     "the runner's composition, and the second with the first and the recorded tool result",
              "captures": rows}
    if args.toy_bodies:
        bodies = sorted(Path(args.toy_bodies).glob("*.request.json"))
        first = _bodies(bodies)[0]          # the request bodies are named by identifier; order them by conversation length
        toy = type("C", (), {"system": "You can use the tool add. Use it when it helps, then answer briefly.",
                             "first_message": "What is 17 + 25? Call the tool add once with these two numbers, then state the result in one sentence.",
                             "tools": [{"name": "add", "description": "Return the sum of the two numbers a and b.",
                                        "input_schema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                                                         "required": ["a", "b"], "additionalProperties": False}}]})
        result["subscriptionRun"] = {"source": "the toy task's real run on the owner's subscription (raw bodies written locally by the client)",
                                     **analyse(first, toy)}
        if args.toy_record:
            result["subscriptionRun"]["laterRequests"] = later_requests(_bodies(bodies), _recorded_results(Path(args.toy_record)))
    (out / "RECEIVED.json").write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print(json.dumps({"captures": [{k: r[k] for k in ("route", "case", "systemTextSentUnchanged", "firstMessageSentUnchanged",
                                                       "toolsEqualFrozen", "otherTools", "markersOfInstructionFilesOrMemory")}
                                   | {"additions": [a["where"] for a in r["additions"]]} for r in rows],
                      "subscription": {k: v for k, v in result.get("subscriptionRun", {}).items() if k in ("additions",)} and
                      [a["where"] for a in result["subscriptionRun"]["additions"]]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
