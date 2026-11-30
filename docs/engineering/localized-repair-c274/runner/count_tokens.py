"""Token counts of an attempt's pieces by the provider's own usage report (TASK-039, REQ-013).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/count_tokens.py --out NEW_DIR --authorized

The owner decided on 2026-11-29 that the workload is counted with neutral counting calls on the
subscription, because the subscription has no counting mechanism that asks for no completion.
For each route, four calls are made through the adapter exactly as a thread is started: the
route's composed system text and tools with a neutral message that asks only for the reply OK;
the same with the workspace listing and the starting design appended; and the same with one
representative tool response appended, twice. Differences of the reported input tokens give each
piece's count. The case requests are never sent; their bytes are estimated and labelled so. No
call asks the model to act on the design. Each call is recorded apart as setup.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from adapter import ClaudeCliProvider  # noqa: E402
import composer  # noqa: E402
from provider import Allowance, ToolOutcome, Verdict  # noqa: E402

NEUTRAL = ("This conversation only measures the size of the text below. Do not act on it and call no tool. "
           "Reply with the single word OK.")


class CountHooks:
    def __init__(self):
        self.usage, self.calls, self.blocks = [], 0, []

    def on_request(self, call, request_bytes):
        return Allowance(call > 1, 64, 120.0)

    def on_response(self, call, reply):
        self.calls += 1
        self.usage.append({"call": call, "raw": reply.usage_raw, "mapped": reply.usage.as_dict() if reply.usage else None,
                           "model": reply.model_identity})
        self.blocks = reply.blocks
        return Verdict(True, "counting call: one response only", execute_tools=False)

    def on_tool_call(self, call, tool_call):
        return ToolOutcome("not executed", True, stop=True)


def pieces(route: str, sizes_dir: Path | None) -> dict:
    comp = composer.compose("ontokin" if route == "ontokin" else "blender_python", "V1")
    first = comp.first_message
    request, rest = first.split("\n\nYour workspace holds", 1)
    pieces = {"workspace listing and starting design": "Your workspace holds" + rest, "case request (never sent)": request}
    reps = json.loads((sizes_dir / f"{route}.json").read_text()) if sizes_dir else {}
    pieces.update(reps)
    return comp, pieces


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--responses", required=True, help="a directory with ROUTE.json files of two representative tool responses")
    parser.add_argument("--authorized", action="store_true", help="the owner's decision of 2026-11-29 (task.json owner_decisions)")
    args = parser.parse_args()
    if not args.authorized:
        print("refused: the counting calls need the owner's recorded decision")
        return 2
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    claude = Path(shutil.which("claude"))
    results = {}
    for route in ("ontokin", "blender_python"):
        comp, parts = pieces(route, Path(args.responses))
        measured = {}
        plan = [("baseline", NEUTRAL)]
        plan.append(("workspace listing and starting design", NEUTRAL + "\n\n" + parts["workspace listing and starting design"]))
        for name, text in parts.items():
            if name.startswith("response:"):
                plan.append((name, NEUTRAL + "\n\n" + text))
        for label, message in plan:
            provider = ClaudeCliProvider(claude, out / "cli" / route, purpose=f"counting call: {label}")
            hooks = CountHooks()
            end = provider.run(f"{route}-{label.replace(' ', '-').replace(':', '')}", comp.system, message, comp.tools, hooks)
            first = hooks.usage[0] if hooks.usage else None
            measured[label] = {"messageBytes": len(message.encode()), "usage": first, "end": end.cause,
                               "inputTokens": first["mapped"]["input"] if first and first["mapped"] else None,
                               "outputTokens": first["mapped"]["output"] if first and first["mapped"] else None}
        base = measured["baseline"]["inputTokens"]
        derived = {}
        for label, row in measured.items():
            if label != "baseline" and row["inputTokens"] is not None and base is not None:
                piece = parts[label] if label in parts else None
                derived[label] = {"tokens": row["inputTokens"] - base, "bytes": len((piece or "").encode()) + 2}
        ratio = sum(v["bytes"] for v in derived.values()) / max(1, sum(v["tokens"] for v in derived.values()))
        derived["case request (never sent)"] = {"tokensEstimatedFromBytes": round(len(parts["case request (never sent)"].encode()) / ratio),
                                                "bytes": len(parts["case request (never sent)"].encode()),
                                                "label": "an estimate from bytes at the ratio of this route's counted pieces; not a count"}
        results[route] = {"firstRequestWithoutCaseRequest": measured["workspace listing and starting design"]["inputTokens"],
                          "baselineFixedPart": base, "calls": measured, "pieces": derived, "bytesPerToken": round(ratio, 3)}
    (out / "counts.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    print(json.dumps({r: {"baseline": v["baselineFixedPart"], "firstRequestWithoutCaseRequest": v["firstRequestWithoutCaseRequest"],
                          "pieces": v["pieces"], "bytesPerToken": v["bytesPerToken"]} for r, v in results.items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
