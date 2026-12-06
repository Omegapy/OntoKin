#!/usr/bin/env python3
"""Write evidence/CHECKS.json: the routine driver's run beside main's recorded run, the other checks that the actual
changes require, and the notices of the long runs after the measured run (C285, TASK-022; REQ-022, REQ-024).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/checks.py \
        --candidate ../OntoKin-local/c285/checks/driver-REV --main ../OntoKin-local/c284/checks/driver-af00d6ce \
        --main-code-equals BASE --other FILE --notices FILE

It runs nothing itself. The comparison by test ID and reason is C283's (``checks/write_checks.py`` of
stage3-geometry-repair-c283, imported and unchanged, as C284's ``records/checks.py`` uses it): every test that passed
in the baseline run and does not pass here is a regression; every failure, error or skip here is matched with the
baseline's by test ID and, for a skip, by its reason, and one that the baseline does not show is new; the tests only
this run has must pass.

``--main`` is the baseline run and ``--main-code-equals`` the revision of main whose ``ontokin``, ``tools``, ``tests``
and ``examples`` it must equal. C285 changes none of these, and main's code is C284's final code, which C284's driver
ran at ``af00d6ce``; that run is the recorded run of the code that main has. The candidate's run must equal the final
candidate's code too (``git diff --quiet``), so that a later commit of records alone does not stale the run.
``--other`` is a JSON list of the other checks, each ``{"name", "revision", "command", "result", "detail", "log"}``
with ``"scope_test": true`` for a focused test; each log's SHA-256 is computed here. ``--notices`` is a JSON list of
the long runs after the measured run, each ``{"id", "run", "notice_at", "started_at", "note"}``.

``--main-documents`` is a log of the documentation verifier run on main's head. The baseline run predates C285's
requirements document, so its documents step passed; main's head carries that document and fails the step. A
documents step that fails here and not in the baseline run is main's known failure when its list of failures equals
the one main's head gives; then, and only then, the step does not count against the run.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C283 = ROOT / "docs/engineering/stage3-geometry-repair-c283/checks/write_checks.py"
CODE = ("ontokin", "tools", "tests", "examples", "pyproject.toml")


def c283():
    spec = importlib.util.spec_from_file_location("c283_write_checks", C283)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git_equal(a: str, b: str) -> bool:
    return subprocess.run(["git", "diff", "--quiet", a, b, "--", *CODE], cwd=ROOT).returncode == 0


def sha256(p: Path) -> str:
    return "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest()


def label(p: Path) -> str:
    local = (ROOT.parent.parent / "OntoKin-local").resolve()
    if not local.exists():
        local = (ROOT.parent / "OntoKin-local").resolve()
    return "../OntoKin-local/" + p.resolve().relative_to(local).as_posix()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--candidate", type=Path, required=True)
    ap.add_argument("--main", type=Path, required=True)
    ap.add_argument("--main-code-equals", required=True)
    ap.add_argument("--other", type=Path, required=True)
    ap.add_argument("--notices", type=Path, required=True)
    ap.add_argument("--main-documents", type=Path)
    args = ap.parse_args(argv)
    w = c283()
    base = w.run_record(args.main)
    mo = w.outcomes(args.main / "logs/unit-tests.log")
    main_equal = git_equal(base["revision"], args.main_code_equals)
    first = w.compare(args.candidate, mo, base)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    candidate_equal = git_equal(first["revision"], head)
    def failures(log: Path):
        text = log.read_text(encoding="utf-8")
        return json.loads(text[text.index("{"):])["failures"]

    documents = None
    if args.main_documents:
        here, there = failures(args.candidate / "logs/documents.log"), failures(args.main_documents)
        documents = {"main_head_log": label(args.main_documents), "main_head_log_sha256": sha256(args.main_documents),
                     "failures_here": here, "failures_on_main_head": there, "equal": here == there}
    others = [s for s in first["steps_failing_here_and_not_in_main"] if not (s == "documents" and documents and documents["equal"])]
    first_clean = not (first["new_failures_errors_or_skips"] or first["regressions"] or first["removed_tests"]
                       or others or first["added_tests"]["not_passing"])  # C283's rule, with main's head for documents
    driver_clean = first_clean and main_equal and candidate_equal
    other = json.loads(args.other.read_text(encoding="utf-8"))
    for o in other:
        log = Path(o["log"])
        o["log_sha256"] = sha256(log)
        o["log"] = label(log)
    runs = json.loads(args.notices.read_text(encoding="utf-8"))
    for r in runs:
        r["announced"] = bool(r.get("notice_at"))
        r["not_after_start"] = bool(r.get("notice_at") and r["notice_at"] <= r["started_at"])
    misses = [r["id"] for r in runs if not (r["announced"] and r["not_after_start"])]
    record = {
        "schema": "ontokin.c285.checks/1", "task": "TASK-022", "requirements": ["REQ-022", "REQ-024"],
        "final_candidate": head,
        "required": ("AGENTS.md's table for the actual changes: the routine driver (the scope adds programs and tests under "
                     "docs/engineering/measured-pilot-c285), the documentation verifier, the workflow check, the focused "
                     "tests of every tool the scope adds, and the freeze and admission checks of the frozen comparison. "
                     "Nothing under ontokin/, tools/, tests/, examples/ or pyproject.toml changed, so the unit suite and "
                     "conformance run inside the driver."),
        "driver": {"result": "passed" if driver_clean else "failed",
                   "command": f"TMPDIR=… C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python tools/check_local.py --timeout 14400 --output-dir {label(args.candidate)}",
                   "where": "a clean detached worktree of its own with its own environment (tools/bootstrap_local.py, profile python-verification)",
                   "candidate": first,
                   "candidate_code_equals_the_final_candidate": candidate_equal,
                   "documents_step_beside_main_head": documents,
                   "steps_failing_here_and_not_in_main_or_its_head": others,
                   "baseline": {"run_used": f"C284's driver run at {base['revision'][:8]} ({label(args.main)}), whose code equals main's",
                                "its_code_equals_main_at": args.main_code_equals, "code_equal": main_equal,
                                "run": {k: base[k] for k in ("revision", "profile", "started_at", "duration_seconds", "status",
                                                             "unit_tests", "unit_log_sha256", "steps_not_passed")},
                                "tests": len(mo),
                                "note": ("That run's two failures and three skips are main's known baseline, which C284's CHECKS.json "
                                         "matched with main's recorded run at 34faa7bb and its supplement at 6baa9228. It ran "
                                         "before the operating system was upgraded (Darwin 25.6.0); this run is on Darwin 27.2.0.")},
                   "rule": "AGENTS.md, 'Main's known failures never block a branch': only a new or worsened failure blocks"},
        "scope_tests_seen_to_run": [o for o in other if o.get("scope_test")],
        "other_checks": [o for o in other if not o.get("scope_test")],
        "notices": {"runs": runs, "misses": misses,
                    "rule": "REQ-024 line 4: before a long or visible run the owner is told in a message of its own what runs and for how long",
                    "scope": ("the long runs after the measured run; the measured run's notice is in evidence/NOTICES.json. The "
                              "runs before it are not audited here.")},
    }
    record["result"] = "passed" if (driver_clean and all(o["result"] in ("passed", "known baseline") for o in other)) else "failed"
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/", str(Path.home())):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    (SCOPE / "evidence/CHECKS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"result": record["result"], "driver": record["driver"]["result"],
                      "new": list(first["new_failures_errors_or_skips"]), "regressions": first["regressions"],
                      "added": first["added_tests"], "notice_misses": misses}, indent=1))
    return 0 if record["result"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
