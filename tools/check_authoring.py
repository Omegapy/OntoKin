#!/usr/bin/env python3
"""Fast focused subset of checks for the concise authoring interface (C276, daily work only).

It runs the focused tests of the concise interface and its MCP adapter (tests/test_authoring_*.py)
and the render checks that need the pinned Blender 5.2.5
(docs/engineering/authoring-loop-c276/checks/test_render.py), and prints its duration.

It replaces neither tools/check_local.py nor any integration or release check. Where the pinned
renderer is absent, it names the render checks that it did not run and reports none of them as
passed. Standard library only; it installs nothing and writes nothing into the checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
NOT_A_REPLACEMENT = ("This focused subset replaces neither tools/check_local.py nor any integration or release "
                     "check; it is for daily work on the concise authoring interface only.")
RENDER_CHECKS = "docs/engineering/authoring-loop-c276/checks/test_render.py"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def renderer_available(path: Path) -> bool:
    sys.path.insert(0, str(ROOT))
    from ontokin.authoring.preview_settings import RENDERER
    return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == RENDERER["executable_sha256"]


def steps(python: str, with_render: bool) -> list[tuple[str, list[str]]]:
    plan = [("interface-and-adapter", [python, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_authoring_*.py"])]
    if with_render:
        plan.append(("render", [python, "-B", "-m", "unittest", "discover", "-s", str(Path(RENDER_CHECKS).parent),
                                "-p", Path(RENDER_CHECKS).name]))
    return plan


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true", help="print the steps and stop")
    parser.add_argument("--blender", type=Path, default=Path(os.environ.get("C276_BLENDER") or pinned_blender()))
    args = parser.parse_args(argv)
    print(NOT_A_REPLACEMENT, flush=True)
    with_render = renderer_available(args.blender)
    plan = steps(sys.executable, with_render)
    if not with_render:
        print(f"Not run: the render checks in {RENDER_CHECKS}, because the pinned Blender 5.2.5 is not at "
              f"{args.blender.name} beside the clone (or its SHA-256 differs). None of them is reported as passed.",
              flush=True)
    if args.list:
        for name, command in plan:
            print(f"{name}: {' '.join(command)}")
        return 0
    environment = dict(os.environ)
    environment["TMPDIR"] = os.path.realpath(environment.get("TMPDIR") or "/tmp") + os.sep
    environment["C276_BLENDER"] = str(args.blender)
    started, results = time.monotonic(), []
    for name, command in plan:
        step_started = time.monotonic()
        code = subprocess.run(command, cwd=ROOT, env=environment).returncode
        results.append((name, code, time.monotonic() - step_started))
    total = time.monotonic() - started
    for name, code, seconds in results:
        print(f"{name}: {'passed' if code == 0 else 'FAILED'} in {seconds:.1f} s")
    print(f"Focused subset: {'passed' if all(c == 0 for _, c, _ in results) else 'FAILED'} in {total:.1f} s"
          + ("" if with_render else " (render checks not run)"))
    print(NOT_A_REPLACEMENT)
    return 0 if all(code == 0 for _, code, _ in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
