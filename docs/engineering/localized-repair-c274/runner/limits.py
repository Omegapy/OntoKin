"""One counter for each admitted limit (TASK-022, contract section 4).

The limits are read from the plan in force, RP or its reviewed amendment, by path and SHA-256,
and from no constant here.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from common import RUN_PLAN, ROOT, sha256
from provider import Usage

COUNTED = ("inputPlusOutputTokensPerAttempt", "outputTokensPerAttempt", "toolCallsPerAttempt",
           "candidateSubmissionsPerAttempt", "wallSecondsPerAttempt", "toolWallSecondsPerCall")
CARRIED = ("ontokinOperationsPerInvocation", "ontokinTimeMsPerInvocation", "humanCorrections", "networkInTrial")


def _label(path: Path) -> str:
    path = Path(path).resolve()
    # A control plan outside the checkout is named by its absolute path so that the checks can read it;
    # such records stay outside every checkout, and published summaries replace host paths.
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


def load_plan(plan_path: Path = RUN_PLAN, amendment_path: Path | None = None) -> dict:
    raw = Path(plan_path).read_bytes()
    budgets = dict(json.loads(raw)["budgets"])
    amendment = None
    if amendment_path is not None:
        araw = Path(amendment_path).read_bytes()
        changes = json.loads(araw).get("budgets", {})
        for name, change in changes.items():
            if name not in budgets:
                raise ValueError(f"the amendment changes an unknown budget {name}")
            budgets[name] = change["new"]
        amendment = {"path": _label(amendment_path), "sha256": sha256(araw)}
    missing = [n for n in COUNTED + CARRIED if n not in budgets]
    if missing:
        raise ValueError(f"the plan in force lacks {missing}")
    return {"path": _label(plan_path), "sha256": sha256(raw), "amendment": amendment,
            "limits": {n: budgets[n] for n in COUNTED}, "carried": {n: budgets[n] for n in CARRIED}}


def plan_in_force() -> dict:
    """RUN-PLAN.json with the owner's reviewed amendment, the plan that a measured run uses."""
    from common import AMENDMENT
    return load_plan(RUN_PLAN, AMENDMENT)


class Counters:
    def __init__(self, limits: dict):
        self.limits = limits
        self.tokens: int | None = 0
        self.output: int | None = 0
        self.tool_calls = 0
        self.submissions = 0
        self.calls = 0
        self.started: float | None = None

    def start(self) -> None:
        self.started = time.monotonic()

    def elapsed(self) -> float:
        return 0.0 if self.started is None else time.monotonic() - self.started

    def remaining_wall(self) -> float:
        return self.limits["wallSecondsPerAttempt"] - self.elapsed()

    def remaining_output(self) -> int:
        return max(0, self.limits["outputTokensPerAttempt"] - (self.output or 0))

    def tool_timeout(self) -> float:
        return max(0.0, min(float(self.limits["toolWallSecondsPerCall"]), self.remaining_wall()))

    def add_usage(self, usage: Usage | None) -> str | None:
        """Add one call's usage; returns 'missing', 'over:NAME', 'at:NAME' or None."""
        self.calls += 1
        if usage is None or not usage.complete:
            self.tokens = self.output = None
            return "missing"
        if self.tokens is None or self.output is None:
            return "missing"
        self.tokens += usage.input + usage.output
        self.output += usage.output
        for name, value in (("inputPlusOutputTokensPerAttempt", self.tokens), ("outputTokensPerAttempt", self.output)):
            if value > self.limits[name]:
                return f"over:{name}"
        for name, value in (("inputPlusOutputTokensPerAttempt", self.tokens), ("outputTokensPerAttempt", self.output)):
            if value == self.limits[name]:
                return f"at:{name}"
        return None

    def snapshot(self) -> dict:
        return {"tokens": self.tokens, "outputTokens": self.output, "toolCalls": self.tool_calls,
                "submissions": self.submissions, "elapsedS": round(self.elapsed(), 6)}
