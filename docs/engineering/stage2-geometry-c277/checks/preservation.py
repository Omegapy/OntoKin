#!/usr/bin/env python3
"""Compare the preserved paths of C277 between two committed revisions (TASK-033, REQ-007, REQ-040).

    python3 docs/engineering/stage2-geometry-c277/checks/preservation.py BASE CANDIDATE [--output FILE]

Reads only Git objects of the two commits (never the working tree) and reports:

* every directory of docs/engineering/ whose name ends in -c253 to -c276, unchanged or not;
* the other paths that must not change: GOAL.md, the product documents, the language design
  documents, the fixtures, the existing examples, .gitattributes and .gitignore;
* every existing file (present at BASE) that the candidate changes, by area, so that changed
  shared code and changed existing tests are listed and none goes unnoticed;
* that pyproject.toml still declares `dependencies = []`.

Exits 0 when no preserved path changed and the dependency list is empty.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
PRESERVED_FIXED = ("GOAL.md", "docs/product", "docs/language-design", "fixtures", ".gitattributes", ".gitignore")
EXISTING_EXAMPLES_NOTE = "every path of examples/ present at the base revision"
RECORD_DIR = re.compile(r"^docs/engineering/[^/]+-c(25[3-9]|26\d|27[0-6])$")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def unchanged(base: str, candidate: str, path: str) -> bool:
    return subprocess.run(["git", "diff", "--quiet", base, candidate, "--", path], cwd=ROOT).returncode == 0


def record_dirs(base: str) -> list:
    tops = {line.split("\t", 1)[1] for line in git("ls-tree", "-d", base, "docs/engineering/").splitlines()}
    return sorted(p for p in tops if RECORD_DIR.match(p))


def changed_existing(base: str, candidate: str) -> dict:
    out = {}
    for line in git("diff", "--name-status", "--no-renames", base, candidate).splitlines():
        status, path = line.split("\t", 1)
        if status != "A":
            out[path] = status
    return out


def area(path: str) -> str:
    if path.startswith("ontokin/authoring/"):
        return "interface (owned)"
    if path.startswith("ontokin/"):
        return "shared product code"
    if path.startswith("tests/"):
        return "existing test"
    if path.startswith("tools/"):
        return "tool"
    if path.startswith("docs/engineering/authoring-interface/") or path.startswith("docs/user-guide/"):
        return "interface documentation (owned, generated)"
    if path in ("STATUS.md", "docs/workflow/CURRENT.json"):
        return "shared record (integrator only)"
    return "other"


def dependencies_empty(candidate: str) -> bool:
    text = git("show", f"{candidate}:pyproject.toml")
    return re.search(r"^dependencies\s*=\s*\[\s*\]\s*$", text, re.M) is not None


def report(base: str, candidate: str) -> dict:
    base, candidate = git("rev-parse", base).strip(), git("rev-parse", candidate).strip()
    records = {path: unchanged(base, candidate, path) for path in record_dirs(base)}
    fixed = {path: unchanged(base, candidate, path) for path in PRESERVED_FIXED}
    existing_examples = sorted(line.split("\t", 1)[1] for line in
                               git("diff", "--name-status", "--no-renames", base, candidate, "--", "examples").splitlines()
                               if not line.startswith("A"))
    changed = changed_existing(base, candidate)
    by_area = {}
    for path, status in sorted(changed.items()):
        by_area.setdefault(area(path), []).append({"path": path, "status": status})
    result = {
        "schema": "ontokin.c277.preservation/1",
        "base": base,
        "candidate": candidate,
        "method": "git diff --quiet BASE CANDIDATE -- PATH on committed trees; the working tree is not read",
        "engineering_records_c253_to_c276": records,
        "other_preserved_paths": fixed,
        "existing_examples_changed": existing_examples,
        "existing_examples_rule": EXISTING_EXAMPLES_NOTE,
        "pyproject_dependencies_empty": dependencies_empty(candidate),
        "existing_files_changed_by_area": by_area,
    }
    result["passed"] = (all(records.values()) and all(fixed.values()) and not existing_examples
                        and result["pyproject_dependencies_empty"])
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base")
    parser.add_argument("candidate")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = report(args.base, args.candidate)
    text = json.dumps(result, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
