"""Usage accounting by RP's frozen rule (TASK-022, contract section 6).

`input` counts every input token of a call once, cached and cache-creation tokens included;
`cached_input` is a subset of it; `output` includes reasoning once. Missing usage is None, never 0.
"""
from __future__ import annotations

from provider import Usage


def _int(value):
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def from_anthropic(raw: dict | None) -> Usage | None:
    """Map an Anthropic Messages usage object (as Claude Code's stream carries it)."""
    if not isinstance(raw, dict):
        return None
    uncached, created, read = _int(raw.get("input_tokens")), _int(raw.get("cache_creation_input_tokens") or 0), \
        _int(raw.get("cache_read_input_tokens") or 0)
    output = _int(raw.get("output_tokens"))
    details = raw.get("output_tokens_details") if isinstance(raw.get("output_tokens_details"), dict) else {}
    total_input = None if uncached is None or created is None or read is None else uncached + created + read
    return Usage(total_input, read, created, output, _int(details.get("thinking_tokens")))


def call_tokens(usage: Usage | None) -> int | None:
    if usage is None or not usage.complete:
        return None
    return usage.input + usage.output
