"""The interface between the runner and a provider (trial contract section 5).

One interface serves the fake provider, a provider's API and a command-line client. The
runner speaks only this neutral form; an adapter translates it to its method's wire format
and returns the exact bytes it exchanged. Standard library only; imports nothing from the
product, the answers or the checks.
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
    """One call's usage, mapped onto RP's rule (contract section 6); None means not reported."""
    input: int | None
    cached_input: int | None
    cache_creation_input: int | None
    output: int | None
    reasoning: int | None

    @property
    def complete(self) -> bool:
        return self.input is not None and self.output is not None

    def as_dict(self) -> dict:
        return {"input": self.input, "cachedInput": self.cached_input,
                "cacheCreationInput": self.cache_creation_input, "output": self.output,
                "reasoning": self.reasoning}


@dataclasses.dataclass
class Reply:
    blocks: list                      # dicts {"type": "text", "text"} and {"type": "tool_call", "id", "name", "arguments"}
    stop_reason: str | None
    usage: Usage | None
    usage_raw: object | None
    model_identity: str | None
    serving_fingerprint: str | None
    request_bytes: bytes
    response_bytes: bytes | None
    incident: dict | None = None      # {"kind": "provider_error" | "provider_timeout" | "transport", "detail": ...}

    def tool_calls(self) -> list[ToolCall]:
        return [ToolCall(b["id"], b["name"], b.get("arguments")) for b in self.blocks if b.get("type") == "tool_call"]


class Thread(Protocol):
    def send(self, messages: list[dict], max_output_tokens: int, timeout_s: float) -> Reply: ...
    def close(self) -> None: ...


class Provider(Protocol):
    method: str                       # "fake", "api" or "cli"

    def configuration(self) -> dict: ...
    def open(self, attempt_id: str, system: str, tools: list[dict]) -> Thread: ...


def user_message(text: str) -> dict:
    return {"role": "user", "content": [{"type": "text", "text": text}]}


def assistant_message(blocks: list) -> dict:
    return {"role": "assistant", "content": list(blocks)}


def tool_results_message(results: list[dict]) -> dict:
    """results: dicts {"id", "text", "is_error"} in the order of the calls."""
    return {"role": "tool", "content": [{"type": "tool_result", "id": r["id"], "text": r["text"],
                                         "is_error": bool(r["is_error"])} for r in results]}
