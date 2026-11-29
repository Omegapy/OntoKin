"""The toy task (DEC-013, REQ-030): one connectivity check of the chosen method.

The model is asked to call one neutral tool once, a tool that returns the sum of two given
numbers, and to state the result. Nothing of the trial's task sheet, packs, tools, starting
designs or the keyed-rack family is used. It is run once, on the owner's authorization, recorded
apart as setup, and never repeated to improve an answer.

    .venv/bin/python docs/engineering/localized-repair-c274/runner/toy_task.py --out NEW_DIR --authorized
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adapter import ClaudeCliProvider  # noqa: E402
from common import canonical, sha256, utc_now  # noqa: E402
from provider import Allowance, ToolOutcome, Verdict  # noqa: E402
from record import AttemptRecord  # noqa: E402

SYSTEM = "You can use the tool add. Use it when it helps, then answer briefly."
FIRST = "What is 17 + 25? Call the tool add once with these two numbers, then state the result in one sentence."
TOOLS = [{"name": "add", "description": "Return the sum of the two numbers a and b.",
          "input_schema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                           "required": ["a", "b"], "additionalProperties": False}}]


class ToyHooks:
    def __init__(self, record: AttemptRecord):
        self.record, self.calls, self.tool_calls = record, 0, 0

    def on_request(self, call, request_bytes):
        if call > 3:
            return Allowance(True, reason="the toy task allows at most three model calls")
        digest = self.record.put(request_bytes or b"")
        self.record.append("model-request", {"call": call, "requestSha256": digest, "requestBytes": len(request_bytes or b""),
                                             "messagesSha256": digest, "maxOutputTokens": 0, "timeoutS": 300})
        return Allowance(False, 4000, 300.0)

    def on_response(self, call, reply):
        self.calls += 1
        self.record.append("model-response", {"call": call, "responseSha256": self.record.put(reply.response_bytes or b""),
                                              "status": "ok", "stopReason": reply.stop_reason,
                                              "modelIdentity": reply.model_identity, "servingFingerprint": None,
                                              "usageRaw": reply.usage_raw, "usage": reply.usage.as_dict() if reply.usage else None,
                                              "blocks": reply.blocks, "counters": {}, "incident": reply.incident})
        return Verdict(False)

    def on_tool_call(self, call, tool_call):
        self.tool_calls += 1
        args = tool_call.arguments if isinstance(tool_call.arguments, dict) else {}
        if tool_call.name != "add" or self.tool_calls > 2:
            text, error = "error: not available", True
        else:
            text, error = str(args.get("a", 0) + args.get("b", 0)), False
        self.record.append("tool-call", {"call": call, "toolCallId": tool_call.id, "name": tool_call.name,
                                         "arguments": tool_call.arguments, "kind": "toy", "toolCallNumber": self.tool_calls,
                                         "submissionNumber": None, "executed": not error, "notExecutedReason": None})
        self.record.append("tool-result", {"toolCallId": tool_call.id, "text": text, "isError": error})
        return ToolOutcome(text, error)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--authorized", action="store_true", help="the owner authorized this one call (EXECUTION-CONTRACT.md)")
    parser.add_argument("--raw-bodies", action="store_true", help="also ask the client to write its raw API bodies locally")
    args = parser.parse_args()
    if not args.authorized:
        print("refused: the toy task needs the owner's recorded authorization (--authorized)")
        return 2
    out = Path(args.out)
    if out.exists():
        print("refused: the output directory must be new; the toy task is never repeated into the same record")
        return 2
    out.mkdir(parents=True)
    extra = {}
    if args.raw_bodies:
        (out / "raw-bodies").mkdir()
        extra = {"OTEL_LOG_RAW_API_BODIES": f"file:{out / 'raw-bodies'}"}
    provider = ClaudeCliProvider(Path(shutil.which("claude")), out / "cli", purpose="toy task (DEC-013)", extra_env=extra)
    record = AttemptRecord(out / "record")
    record.append("attempt-start", {"schema": "ontokin.c274.toy-task/1", "purpose": "DEC-013 connectivity check",
                                    "started": utc_now(), "model": provider.configuration(),
                                    "system": SYSTEM, "firstMessage": FIRST, "tools": TOOLS})
    hooks = ToyHooks(record)
    end = provider.run("toy", SYSTEM, FIRST, TOOLS, hooks)
    record.append("terminal", {"cause": end.cause, "incident": end.incident})
    report = end.report or {}
    summary = {"cause": end.cause, "modelCalls": hooks.calls, "toolCalls": hooks.tool_calls,
               "resultUsage": report.get("usage"), "modelUsage": report.get("modelUsage"),
               "totalCostUsdAsReportedByClient": report.get("total_cost_usd"), "numTurns": report.get("num_turns"),
               "isError": report.get("is_error"), "subtype": report.get("subtype"), "result": report.get("result")}
    (out / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
