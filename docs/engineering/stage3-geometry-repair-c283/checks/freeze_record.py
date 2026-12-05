"""The freeze record of the candidate, before the first judged session (C283, TASK-024; REQ-019, REQ-020).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/freeze_record.py --write   # evidence/FREEZE.json
    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/freeze_record.py --check   # the files unchanged?

The record holds the SHA-256 of each prepared project's bundle, of each file of the criteria record, of the coverage matrix
and of each check script and session tool of the scope, the interface's identifier with its served hash
(``checks/interface_freeze.py``) and the budgets of REQ-020 (``sessions/launch_session.py``'s ``SESSIONS``). ``--check``
compares the files as they stand with the record and lists every difference, each with the owner's decision that permits it
(``DECIDED``); it exits 1 when a change has none. The decision record (REQ-019) shows the hashes unchanged, or names each
change with that decision.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = HERE.parents[3]
RECORD = SCOPE / "evidence/FREEZE.json"
PROJECTS = ("examples/authoring/closed-exterior/bundle.json", "examples/authoring/closed-exterior/main.ok",
            "examples/authoring/closed-exterior-engineering/bundle.json",
            "examples/authoring/instrument-enclosure-fine/bundle.json", "examples/authoring/instrument-enclosure-fine/main.ok")
CRITERIA = ("CRITERIA.md", "CONFIGURATIONS.md", "NONCAR-TASK.md", "CLOSING-REPAIR.md", "evidence/EXERCISE-DECLARATIONS.json",
            "evidence/BOUNDARIES.json")
MATRIX = ("COVERAGE.json", "COVERAGE.md")


def sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def files() -> dict:
    scripts = sorted(p for p in (SCOPE / "checks").glob("*.py")) + sorted(p for p in (SCOPE / "sessions").iterdir()
                                                                         if p.is_file() and p.suffix in (".py", ".md"))
    tools = [ROOT / "tools/parametric_boundary_check.py", ROOT / "tools/parametric_deviation_bound.py",
             ROOT / "tools/verify_parametric_glb.py", ROOT / "tools/parametric_shape_check.py"]
    out = {"projects": {p: sha(ROOT / p) for p in PROJECTS},
           "criteria": {c: sha(SCOPE / c) for c in CRITERIA},
           "matrix": {m: sha(SCOPE / m) for m in MATRIX},
           "scripts": {str(p.relative_to(SCOPE)): sha(p) for p in scripts},
           "tools": {str(p.relative_to(ROOT)): sha(p) for p in tools if p.exists()}}
    return out


def record() -> dict:
    freeze = load("interface_freeze", HERE / "interface_freeze.py").freeze()
    launcher = load("launch_session", SCOPE / "sessions/launch_session.py")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return {"schema": "ontokin.c283.freeze/1", "task": "TASK-024", "requirements": ["REQ-019", "REQ-020"],
            "written_at_code_revision_parent": head,
            "interface": {"identifier": freeze["interface"], "served_sha256": freeze["served_sha256"],
                          "parts_sha256": freeze["parts_sha256"], "tools": freeze["tools"],
                          "help_topics": freeze["help_topics"], "interface_code_sha256": freeze["interface_code_sha256"],
                          "launcher_refuses_another": launcher.FROZEN_SERVED_SHA256 == freeze["served_sha256"]},
            "budgets": {"model": launcher.MODEL, "effort": launcher.EFFORT, "sessions_authorized": launcher.SESSION_CEILING,
                        "sessions": {str(n): {k: s[k] for k in ("name", "projects", "store", "time_limit_s",
                                                                 "tool_call_limit", "tokens")}
                                     for n, s in launcher.SESSIONS.items()},
                        "contingency": launcher.CONTINGENCY},
            "files": files()}


# Each change after the freeze, with the owner's decision that permits it (OWNER-DECISIONS.md, by its section) or, for a
# file added after the sessions, what it is. ``--check`` names every change with its entry; a change with none fails.
EXERCISE_JUDGE = ("the owner's decision of 2026-12-05, about 17:22Z: \"Match by class (Recommended)\" "
                  "(OWNER-DECISIONS.md, \"The exercise judge's part names\"); the frozen judge's record is "
                  "evidence/EXERCISES-FROZEN-JUDGE.json")
RESULT_JUDGE = ("the owner's decision of 2026-12-05, about 18:23Z: \"Fix both, rerun (Recommended)\" "
                "(OWNER-DECISIONS.md, \"The result judge's two defects\"); the first run's record is "
                "evidence/RESULT-CHECKS-RUN-1.json")
WRITER = ("added after the sessions: a writer of a record from committed evidence; it adds no criterion, row, "
          "threshold, configuration or budget, and every outcome it states is read from a frozen check's record")
DECIDED = {
    ("scripts", "checks/exercises.py"): EXERCISE_JUDGE,
    ("scripts", "checks/test_checks.py"): EXERCISE_JUDGE + " (its focused tests)",
    ("scripts", "checks/result_checks.py"): RESULT_JUDGE,
    ("scripts", "checks/test_result_checks.py"): RESULT_JUDGE + " (its focused tests)",
    ("scripts", "checks/freeze_record.py"): ("both decisions above, which permit their change with the words "
                                             "\"`freeze_record.py --check` names the change with this decision\": "
                                             "``--check`` now names each change with its decision (DECIDED); ``--write`` "
                                             "and evidence/FREEZE.json are unchanged"),
    ("scripts", "checks/write_outputs.py"): WRITER + " (the outputs manifest, TASK-037)",
    ("scripts", "checks/write_revisions.py"): WRITER + " (the names of the judged views' revisions, TASK-033)",
    ("scripts", "checks/result_table.py"): WRITER + " (the result table, TASK-039)",
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        RECORD.write_text(json.dumps(record(), indent=1) + "\n", encoding="utf-8")
        print(RECORD.relative_to(ROOT))
        return 0
    frozen = json.loads(RECORD.read_text(encoding="utf-8"))
    now = record()
    changes = []
    for group_name, entries in frozen["files"].items():
        for name, value in entries.items():
            current = now["files"].get(group_name, {}).get(name)
            if current != value:
                changes.append({"group": group_name, "file": name, "frozen": value, "now": current})
        for name in sorted(set(now["files"].get(group_name, {})) - set(entries)):
            changes.append({"group": group_name, "file": name, "frozen": None, "now": now["files"][group_name][name]})
    for key in ("interface", "budgets"):
        if frozen[key] != now[key]:
            changes.append({"group": key, "frozen": frozen[key], "now": now[key]})
    for change in changes:
        change["decision"] = DECIDED.get((change["group"], change.get("file")))
    undecided = [c for c in changes if not c["decision"]]
    print(json.dumps({"unchanged": not changes, "every_change_has_its_decision": not undecided,
                      "changes": changes}, indent=1))
    return 0 if not undecided else 1


if __name__ == "__main__":
    sys.exit(main())
