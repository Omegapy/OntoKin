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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--toy-bodies")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    claude = Path(shutil.which("claude"))
    plan = limits.load_plan()
    rows = []
    for route in common.ROUTES:
        for case in common.CASES:
            base = out / f"{route}-{case}"
            with recorder.Recorder(base / "recorder", [{"content": [{"type": "text", "text": "done"}]}]) as rec:
                provider = adapter.ClaudeCliProvider(claude, base / "cli", capture_url=rec.url, purpose="received-information check")
                spec = attempt.AttemptSpec(route, case, 1, base / "attempt", provider, plan,
                                           {"revision": "received-check", "tree": "", "clean": False}, {},
                                           tools_factory=lambda d, w: StandInTools(d, w))
                attempt.run_attempt(spec)
            body = json.loads((base / "recorder" / "request-001.body").read_bytes())
            row = {"route": route, "case": case, "requests": len(rec.requests), **analyse(body, composer.compose(route, case))}
            rows.append(row)
    result = {"schema": "ontokin.c274.received-information/1", "method": provider.configuration(),
              "how": "the installed client, started with the adapter's arguments and environment, pointed at the local recorder "
                     "with a placeholder key; the first request of each thread is compared with the runner's composition",
              "captures": rows}
    if args.toy_bodies:
        bodies = sorted(Path(args.toy_bodies).glob("*.request.json"))
        first = json.loads(bodies[0].read_text())
        first = first.get("body", first)
        first = json.loads(first) if isinstance(first, str) else first
        toy = type("C", (), {"system": "You can use the tool add. Use it when it helps, then answer briefly.",
                             "first_message": "What is 17 + 25? Call the tool add once with these two numbers, then state the result in one sentence.",
                             "tools": [{"name": "add", "description": "Return the sum of the two numbers a and b.",
                                        "input_schema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                                                         "required": ["a", "b"], "additionalProperties": False}}]})
        result["subscriptionRun"] = {"source": "the toy task's real run on the owner's subscription (raw bodies written locally by the client)",
                                     **analyse(first, toy)}
    (out / "RECEIVED.json").write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print(json.dumps({"captures": [{k: r[k] for k in ("route", "case", "systemTextSentUnchanged", "firstMessageSentUnchanged",
                                                       "toolsEqualFrozen", "otherTools", "markersOfInstructionFilesOrMemory")}
                                   | {"additions": [a["where"] for a in r["additions"]]} for r in rows],
                      "subscription": {k: v for k, v in result.get("subscriptionRun", {}).items() if k in ("additions",)} and
                      [a["where"] for a in result["subscriptionRun"]["additions"]]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
