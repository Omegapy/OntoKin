"""The interface between the runner and a provider (trial contract version 3, section 5).

The provider drives the conversation and calls back into the runner, which owns every decision:
the counters, the record, the execution of tools and the limits. One interface serves the fake
provider, a provider's API and a command-line client. Standard library only; imports nothing
from the product, the answers or the checks.
"""
from __future__ import annotations

import dataclasses
from typing import Protocol


@dataclasses.dataclass
class ToolCall:
    id: str
    name: str
    arguments: object                 # exactly as the model gave them (normally a dict)


@dataclasses.dataclass
class Usage:
    """One call's usage mapped onto RP's rule (contract section 6); None means not reported."""
    input: int | None
    cached_input: int | None
    cache_creation_input: int | None
    output: int | None
    reasoning: int | None

    @property
    def complete(self) -> bool:
        return isinstance(self.input, int) and isinstance(self.output, int)

    def as_dict(self) -> dict:
        return {"input": self.input, "cachedInput": self.cached_input,
                "cacheCreationInput": self.cache_creation_input, "output": self.output,
                "reasoning": self.reasoning}


@dataclasses.dataclass
class Reply:
    blocks: list                      # {"type": "text", "text"} and {"type": "tool_call", "id", "name", "arguments"}
    stop_reason: str | None
    usage: Usage | None
    usage_raw: object | None
    model_identity: str | None
    serving_fingerprint: str | None
    request_bytes: bytes | None
    response_bytes: bytes | None
    incident: dict | None = None      # {"kind": "provider_error" | "provider_timeout" | "transport", "detail"}

    def tool_calls(self) -> list[ToolCall]:
        return [ToolCall(b["id"], b["name"], b.get("arguments")) for b in self.blocks if b.get("type") == "tool_call"]


@dataclasses.dataclass
class Allowance:
    """What the runner grants the next model call, or that none may be made."""
    stop: bool
    max_output_tokens: int = 0
    timeout_s: float = 0.0
    reason: str | None = None


@dataclasses.dataclass
class Verdict:
    stop: bool
    reason: str | None = None         # e.g. "limit:inputPlusOutputTokensPerAttempt", "incident:usage_missing"
    execute_tools: bool = True        # False: none of this response's tool calls may run


@dataclasses.dataclass
class ToolOutcome:
    text: str
    is_error: bool
    stop: bool = False
    reason: str | None = None


@dataclasses.dataclass
class ThreadEnd:
    cause: str                        # "model_ended", "stopped" or "incident"
    incident: dict | None = None
    report: dict | None = None        # the method's own final report, if any


class Hooks(Protocol):
    def on_request(self, call: int, request_bytes: bytes | None) -> Allowance: ...
    def on_response(self, call: int, reply: Reply) -> Verdict: ...
    def on_tool_call(self, call: int, tool_call: ToolCall) -> ToolOutcome: ...


class Provider(Protocol):
    method: str                       # "fake", "api" or "cli"

    def configuration(self) -> dict: ...
    def run(self, attempt_id: str, system: str, first_message: str, tools: list[dict],
            hooks: Hooks) -> ThreadEnd: ...
