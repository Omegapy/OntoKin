#!/usr/bin/env python3
"""Hash every preserved path of C284 at a Git revision, or compare two revisions (C284, TASK-004 and TASK-027).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/preservation.py baseline REV --output FILE
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/preservation.py compare BASELINE.json REV

The preserved paths are the plan's (PLAN-20261206-F7AFD82A, project baseline). Each path's digest is the SHA-256 of
the sorted lines "<sha256 of the file's bytes>  <path>" for every file under it, read from Git's objects at the
revision, so the working tree does not enter. ``compare`` exits 1 when a path differs, and names it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PRESERVED = [
    *(f"docs/engineering/localized-repair-c{n}" for n in (253, 255, 256, 257, 258, 260, 261, 265, 266, 267, 268, 269,
                                                           270, 271, 272, 273, 274, 275)),
    "docs/engineering/authoring-loop-c276", "docs/engineering/stage2-geometry-c277", "docs/engineering/unreal-trial-c278",
    "docs/engineering/stage3-first-shell-c279", "docs/engineering/stage3-shell-correction-c280",
    "docs/engineering/stage3-arch-correction-c281", "docs/engineering/stage3-static-exterior-c282",
    "docs/engineering/stage3-geometry-repair-c283", "docs/engineering/direction-20261130", "docs/workflow/tasks/C283",
    *(f"examples/authoring/{n}" for n in (
        "arch-corrected-shell", "arch-corrected-shell-engineering", "body-section", "closed-exterior",
        "closed-exterior-engineering", "compact-car-shell", "corrected-shell", "corrected-shell-engineering",
        "curved-panel", "design-targets", "exterior-material-set", "instrument-enclosure", "instrument-enclosure-fine",
        "instrument-housing", "material-set", "rack-100", "second-object", "section-option-cover", "static-assembly",
        "static-exterior", "static-exterior-engineering", "wheel-tire")),
    "GOAL.md",
]


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def digests(rev: str) -> dict:
    commit = git("rev-parse", f"{rev}^{{commit}}").decode().strip()
    out = {}
    for path in PRESERVED:
        listing = git("ls-tree", "-r", "-z", commit, "--", path).split(b"\0")
        lines = []
        for entry in filter(None, listing):
            meta, name = entry.split(b"\t", 1)
            blob = meta.split()[2].decode()
            lines.append(f"{hashlib.sha256(git('cat-file', 'blob', blob)).hexdigest()}  {name.decode()}")
        lines.sort()
        out[path] = {"files": len(lines), "sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest()}
    return {"revision": commit, "paths": out}


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("baseline"); b.add_argument("rev"); b.add_argument("--output")
    c = sub.add_parser("compare"); c.add_argument("baseline"); c.add_argument("rev")
    a = ap.parse_args()
    if a.cmd == "baseline":
        data = {"record": "C284 preservation baseline (TASK-004)", "method": __doc__.split("\n\n")[2].replace("\n", " "),
                **digests(a.rev)}
        text = json.dumps(data, indent=2) + "\n"
        if a.output:
            Path(a.output).write_text(text)
        print(hashlib.sha256(json.dumps(data["paths"], sort_keys=True).encode()).hexdigest())
        return 0
    base = json.loads(Path(a.baseline).read_text())
    now = digests(a.rev)
    diff = [p for p in PRESERVED if base["paths"].get(p) != now["paths"][p]]
    print(json.dumps({"baseline": base["revision"], "candidate": now["revision"], "paths": len(PRESERVED),
                      "differing": diff}, indent=2))
    return 1 if diff else 0


if __name__ == "__main__":
    sys.exit(main())
