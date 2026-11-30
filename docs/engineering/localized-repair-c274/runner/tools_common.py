"""What a route's tools return to the attempt loop (TASK-019, TASK-020)."""
from __future__ import annotations

import dataclasses


@dataclasses.dataclass
class ToolRun:
    text: str                          # unbounded text for the thread; the loop bounds it
    is_error: bool = False
    timed_out: bool = False
    exchanges: list = dataclasses.field(default_factory=list)   # {operation, request, response, status}
    candidate: dict | None = None      # appendix A `candidate` body without toolCallId/submissionNumber/derivedFrom
    accepted: dict | None = None       # appendix A `accepted` body
    reconciliation: dict | None = None
    uncertain: bool = False            # a submission whose outcome was not observed
