"""A scripted stand-in for a provider, for the runner's tests and controls (TASK-017).

A script is data that a test or a control supplies: a list of turns, one for each model call.
A turn gives the call's blocks and usage and can omit usage, delay, fail, return another model
identity or raise an exception (to stand for an interruption). A turn may also be a function of
the conversation so far, so that a script can react to tool results without reading any file.
The fake provider reads no file at all. It is a test stand-in, not a second provider.
Standard library only.
"""
from __future__ import annotations

import copy
import json
import time

from provider import Allowance, Reply, ThreadEnd, Usage

FAKE_MODEL = "fake-model-c274"
DEFAULT_USAGE = {"input": 1000, "output": 50}


class FakeProvider:
    method = "fake"

    def __init__(self, scripts):
        """SCRIPTS: one list of turns for every attempt, or a dict from an attempt key ('*' default)."""
        self.scripts = scripts
        self.requests: list[dict] = []      # every request it was given, for tests of the composer

    def configuration(self) -> dict:
        return {"provider": "fake", "model": FAKE_MODEL, "method": "fake",
                "note": "a scripted stand-in for tests of the runner; not a model and not a second provider"}

    def script_for(self, attempt_id: str) -> list:
        if isinstance(self.scripts, dict):
            return self.scripts.get(attempt_id, self.scripts.get("*", []))
        return self.scripts

    def run(self, attempt_id, system, first_message, tools, hooks) -> ThreadEnd:
        messages = [{"role": "user", "content": [{"type": "text", "text": first_message}]}]
        script = list(self.script_for(attempt_id))
        call = 0
        while True:
            call += 1
            request = {"attempt": attempt_id, "system": system, "tools": tools, "messages": messages}
            raw_request = json.dumps(request, sort_keys=True, ensure_ascii=False).encode("utf-8")
            allowance: Allowance = hooks.on_request(call, raw_request)
            if allowance.stop:
                return ThreadEnd("stopped")
            self.requests.append(copy.deepcopy({**request, "max_output_tokens": allowance.max_output_tokens}))
            turn = script[call - 1] if call <= len(script) else {"blocks": [{"type": "text", "text": "(no further scripted turn)"}]}
            if callable(turn):
                turn = turn(copy.deepcopy(messages))
            if turn.get("raise"):
                raise turn["raise"]
            delay = float(turn.get("delay_s", 0))
            if delay > allowance.timeout_s:
                time.sleep(max(0.0, allowance.timeout_s))
                reply = Reply([], None, None, None, None, None, raw_request, None,
                              {"kind": "provider_timeout", "detail": f"no response within {allowance.timeout_s:.3f} s"})
            elif turn.get("fail"):
                time.sleep(delay)
                reply = Reply([], None, None, None, None, None, raw_request, None,
                              {"kind": "provider_error", "detail": str(turn["fail"])})
            else:
                time.sleep(delay)
                blocks = copy.deepcopy(turn.get("blocks", []))
                usage_raw = copy.deepcopy(turn.get("usage", DEFAULT_USAGE))
                usage = None if usage_raw is None else Usage(usage_raw.get("input"), usage_raw.get("cached_input"),
                                                             usage_raw.get("cache_creation_input"),
                                                             usage_raw.get("output"), usage_raw.get("reasoning"))
                has_tools = any(b.get("type") == "tool_call" for b in blocks)
                response = {"blocks": blocks, "usage": usage_raw, "model": turn.get("model_identity", FAKE_MODEL),
                            "stop_reason": turn.get("stop_reason", "tool_use" if has_tools else "end_turn")}
                reply = Reply(blocks, response["stop_reason"], usage, usage_raw, response["model"],
                              turn.get("serving_fingerprint"), raw_request,
                              json.dumps(response, sort_keys=True, ensure_ascii=False).encode("utf-8"))
            verdict = hooks.on_response(call, reply)
            if reply.incident:
                return ThreadEnd("incident", reply.incident)
            if verdict.stop and not verdict.execute_tools:
                return ThreadEnd("stopped")
            calls = reply.tool_calls()
            results = []
            for tool_call in calls:
                outcome = hooks.on_tool_call(call, tool_call)
                results.append({"type": "tool_result", "id": tool_call.id, "text": outcome.text, "is_error": outcome.is_error})
                if outcome.stop:
                    return ThreadEnd("stopped")
            if verdict.stop:
                return ThreadEnd("stopped")
            if not calls:
                return ThreadEnd("model_ended")
            messages = messages + [{"role": "assistant", "content": reply.blocks}, {"role": "tool", "content": results}]
