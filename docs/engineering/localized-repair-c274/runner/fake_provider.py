"""A scripted stand-in for a provider, for the runner's tests and controls (TASK-017).

A script is data that a test or a control supplies: a list of turns, one for each model call.
The fake provider plays each turn's blocks and usage, and can omit usage, delay, fail, time
out and return another model identity. It reads no file at all. It is a test stand-in, not a
second provider. Standard library only.
"""
from __future__ import annotations

import copy
import json
import time

from provider import Reply, Usage

FAKE_MODEL = "fake-model-c274"


class FakeThread:
    def __init__(self, provider: "FakeProvider", attempt_id: str, system: str, tools: list[dict]):
        self.provider, self.attempt_id, self.system, self.tools = provider, attempt_id, system, tools
        self.turn = 0
        self.closed = False

    def send(self, messages: list[dict], max_output_tokens: int, timeout_s: float) -> Reply:
        request = {"attempt": self.attempt_id, "system": self.system, "tools": self.tools,
                   "messages": messages, "max_output_tokens": max_output_tokens}
        raw_request = json.dumps(request, sort_keys=True, ensure_ascii=False).encode("utf-8")
        self.provider.requests.append(copy.deepcopy(request))
        script = self.provider.script_for(self.attempt_id)
        if self.turn >= len(script):
            turn = {"blocks": [{"type": "text", "text": "(the script has no further turn)"}]}
        else:
            turn = script[self.turn]
        self.turn += 1
        if callable(turn):
            turn = turn(messages)
        delay = float(turn.get("delay_s", 0))
        if delay > timeout_s:
            time.sleep(max(0.0, timeout_s))
            return Reply([], None, None, None, None, None, raw_request, None,
                         {"kind": "provider_timeout", "detail": f"the scripted delay {delay} s exceeds the {timeout_s:.3f} s given"})
        if delay:
            time.sleep(delay)
        if turn.get("fail"):
            return Reply([], None, None, None, None, None, raw_request, None,
                         {"kind": "provider_error", "detail": str(turn["fail"])})
        blocks = copy.deepcopy(turn.get("blocks", []))
        usage_raw = turn.get("usage", {"input": 100, "output": 20})
        usage = None
        if usage_raw is not None:
            usage = Usage(usage_raw.get("input"), usage_raw.get("cached_input"), usage_raw.get("cache_creation_input"),
                          usage_raw.get("output"), usage_raw.get("reasoning"))
        response = {"blocks": blocks, "usage": usage_raw, "model": turn.get("model_identity", FAKE_MODEL),
                    "stop_reason": turn.get("stop_reason", "tool_use" if any(b.get("type") == "tool_call" for b in blocks) else "end_turn")}
        raw_response = json.dumps(response, sort_keys=True, ensure_ascii=False).encode("utf-8")
        return Reply(blocks, response["stop_reason"], usage, copy.deepcopy(usage_raw), response["model"],
                     turn.get("serving_fingerprint"), raw_request, raw_response)

    def close(self) -> None:
        self.closed = True


class FakeProvider:
    method = "fake"

    def __init__(self, scripts: dict | list):
        """SCRIPTS: one list of turns for every attempt, or a dict from an attempt key to its list."""
        self.scripts = scripts
        self.requests: list[dict] = []
        self.threads: list[FakeThread] = []

    def script_for(self, attempt_id: str) -> list:
        if isinstance(self.scripts, dict):
            return self.scripts.get(attempt_id) or self.scripts.get("*", [])
        return self.scripts

    def configuration(self) -> dict:
        return {"provider": "fake", "model": FAKE_MODEL, "method": "fake",
                "note": "a scripted stand-in for tests of the runner; not a model and not a second provider"}

    def open(self, attempt_id: str, system: str, tools: list[dict]) -> FakeThread:
        thread = FakeThread(self, attempt_id, system, tools)
        self.threads.append(thread)
        return thread
