"""Check that a capture's timeline is regular where its simulated parts move (CAPTURE-ROUTE.md).

Runs in OntoKin's environment:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/check_timeline.py CAPTURE.json \
        [--until SECONDS] [--parts KEY ...]

A run is valid only if, from t = 0 to --until (default: the last sample), every listed part
(default: every part with more than one sample) has a sample at every step of the run's physics
step, with no gap and no duplicate time, and its positions or rotations change from each sample to
the next. A take whose timeline jumps relative to the simulation shows a gap, or a repeated state at
a shifted time. Run pendulum-run-6 jumped by seven frames after t = 2.53 s. Exit 0 if regular,
1 if not.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def check(capture: dict, until: float | None, parts: list[str] | None) -> dict:
    dt = float(capture["settings"]["physics_step_s"])
    out = {"physics_step_s": dt, "parts": {}, "regular": True}
    keys = parts or [k for k, v in capture["tracks"].items() if len(v["samples"]) > 1]
    for key in keys:
        samples = capture["tracks"][key]["samples"]
        end = until if until is not None else samples[-1]["t"]
        window = [s for s in samples if -1e-9 <= s["t"] <= end + 1e-9]
        expected = int(round(end / dt)) + 1
        gaps, repeats = [], []
        for a, b in zip(window, window[1:]):
            step = b["t"] - a["t"]
            if abs(step - dt) > 1e-6:
                gaps.append([a["t"], b["t"]])
            if a["p"] == b["p"] and a["q"] == b["q"]:
                repeats.append(b["t"])
        ok = not gaps and not repeats and len(window) == expected
        out["parts"][key] = {"samples_in_window": len(window), "expected": expected, "gaps": gaps[:10], "gap_count": len(gaps),
                             "unchanged_steps": repeats[:10], "unchanged_count": len(repeats), "regular": ok}
        out["regular"] &= ok
    out["until_s"] = until
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("capture", type=Path)
    parser.add_argument("--until", type=float)
    parser.add_argument("--parts", nargs="*")
    args = parser.parse_args(argv)
    result = check(json.loads(args.capture.read_text(encoding="utf-8")), args.until, args.parts)
    print(json.dumps(result, indent=1))
    return 0 if result["regular"] else 1


if __name__ == "__main__":
    sys.exit(main())
