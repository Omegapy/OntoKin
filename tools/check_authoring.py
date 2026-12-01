#!/usr/bin/env python3
"""Fast focused subset of checks for the concise authoring interface (C276, C277; daily work only).

It runs the focused tests of the concise interface and its MCP adapter (tests/test_authoring_*.py),
those of the parametric representation (tests/test_parametric_*.py and the independent checkers'
tests), and the render checks that need the pinned Blender 5.2.5: C277's checks of the corrected
framing (docs/engineering/stage2-geometry-c277/checks/test_render_framing.py), C277's normal comparison
by face and corner (test_render_normals.py) and C276's render
checks (docs/engineering/authoring-loop-c276/checks/test_render.py), whose file keeps its bytes. All
13 of C276's render checks pass under the corrected framing, so they decide the subset's verdict like
every other step (C277 review 1, O1; DEC-017 allowed reporting them apart, which proved unnecessary).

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
FRAMING_CHECKS = "docs/engineering/stage2-geometry-c277/checks/test_render_framing.py"
NORMAL_CHECKS = "docs/engineering/stage2-geometry-c277/checks/test_render_normals.py"
SEPARATE: dict = {}  # steps reported apart from the verdict; none since review 1, O1


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def renderer_available(path: Path) -> bool:
    sys.path.insert(0, str(ROOT))
    from ontokin.authoring.preview_settings import RENDERER
    return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == RENDERER["executable_sha256"]


def steps(python: str, with_render: bool) -> list[tuple[str, list[str]]]:
    plan = [("interface-and-adapter", [python, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_authoring_*.py"]),
            ("parametric", [python, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_*parametric*.py"])]
    if with_render:
        plan.append(("render-framing", [python, "-B", "-m", "unittest", "discover", "-s", str(Path(FRAMING_CHECKS).parent),
                                        "-p", Path(FRAMING_CHECKS).name]))
        plan.append(("render-normals", [python, "-B", "-m", "unittest", "discover", "-s", str(Path(NORMAL_CHECKS).parent),
                                        "-p", Path(NORMAL_CHECKS).name]))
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
        print(f"Not run: the render checks in {RENDER_CHECKS} and {FRAMING_CHECKS}, because the pinned Blender 5.2.5 is not at "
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
    counted = [(name, code) for name, code, _ in results if name not in SEPARATE]
    for name, code, seconds in results:
        note = f" ({SEPARATE[name]})" if name in SEPARATE else ""
        print(f"{name}: {'passed' if code == 0 else 'FAILED'} in {seconds:.1f} s{note}")
    verdict = all(code == 0 for _, code in counted)
    print(f"Focused subset: {'passed' if verdict else 'FAILED'} in {total:.1f} s"
          + ("" if with_render else " (render checks not run)"))
    print(NOT_A_REPLACEMENT)
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
