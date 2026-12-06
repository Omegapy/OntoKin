"""Write evidence/CHECKS.json: the routine driver's run at the candidate beside main's recorded run, the other checks
that the actual changes require, and the notices of the long or visible runs (C284, TASK-028; REQ-030).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/checks.py \
        --candidate ../OntoKin-local/c284/checks/driver-REV --main ../OntoKin-local/c283/checks/driver-34faa7bb \
        --main-code-equals BASE --other FILE

It runs nothing itself. The comparison by test ID and reason is C283's (``checks/write_checks.py`` of
stage3-geometry-repair-c283, imported and unchanged: ``outcomes``, ``run_record`` and ``compare``): every test that
passed in main's run and does not pass here is a regression; every failure, error or skip here is matched with main's
by test ID and, for a skip, by its reason, and one that main does not show is new; the tests only this run has must
pass. ``--main`` is the recorded run used for main and ``--main-code-equals`` the revision whose ``ontokin``, ``tools``,
``tests`` and ``examples`` it must equal; ``--main-supplement`` is a verbose log of single tests run once at main's
current head (``--main-supplement-revision``), whose outcome replaces the recorded run's for those tests only, labelled
as such (AGENTS: "run main once if none is recorded"); the candidate's must equal the final candidate's too (``git diff --quiet``),
so that a later commit of records alone does not stale the run. ``--other`` is a JSON list of the other checks, each
``{"name", "revision", "command", "result", "detail", "log"}``; each log's SHA-256 is computed here.

The notices come from ``evidence/NOTICES.json``: each long or visible run with the time of its notice and of its start.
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
CODE = ("ontokin", "tools", "tests", "examples")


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
    try:
        return "../OntoKin-local/" + p.resolve().relative_to((ROOT.parent.parent / "OntoKin-local").resolve()).as_posix()
    except ValueError:
        return "../OntoKin-local/" + p.resolve().relative_to((ROOT.parent / "OntoKin-local").resolve()).as_posix()


def notices() -> dict:
    record = json.loads((SCOPE / "evidence/NOTICES.json").read_text(encoding="utf-8"))
    rows = []
    for r in record["runs"]:
        at, start = r.get("notice_at"), r.get("started_at")
        rows.append({"id": r["id"], "run": r["run"][:160], "notice_at": at, "started_at": start,
                     "announced": bool(at), "not_after_start": bool(at and start and at <= start),
                     "note": r.get("miss") or r.get("notice_note") or ""})
    misses = [r["id"] for r in rows if not (r["announced"] and r["not_after_start"])]
    return {"result": "passed with one recorded miss" if misses == ["N000"] else ("passed" if not misses else "failed"),
            "misses": misses, "runs": rows,
            "limit": ("The session record keeps the tool calls with their times but not every text message of this session, so a "
                      "notice's time is, from N010 on, the time its run's command began, immediately after the message of "
                      "its own that announced it; equal times mean that order, not a missing notice."),
            "rule": "each long or visible run announced in a message of its own before it started (OWNER-DECISIONS.md, 'Long and visible runs')"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--candidate", type=Path, required=True)
    ap.add_argument("--main", type=Path, required=True)
    ap.add_argument("--main-code-equals", required=True)
    ap.add_argument("--other", type=Path, required=True)
    ap.add_argument("--main-supplement", type=Path)
    ap.add_argument("--main-supplement-revision")
    args = ap.parse_args(argv)
    w = c283()
    base = w.run_record(args.main)
    mo = w.outcomes(args.main / "logs/unit-tests.log")
    main_equal = git_equal(base["revision"], args.main_code_equals)
    supplement = None
    if args.main_supplement:
        extra = {t.removeprefix("tests."): o for t, o in w.outcomes(args.main_supplement).items()}  # run from the root
        supplement = {"revision": args.main_supplement_revision, "log": label(args.main_supplement),
                      "log_sha256": sha256(args.main_supplement),
                      "tests": {t: {"recorded_run": mo.get(t), "main_head": o} for t, o in extra.items()},
                      "why": "main's head carries records written after its recorded run (C283's closing), which a test that reads the real catalogs sees"}
        mo = {**mo, **extra}
    first = w.compare(args.candidate, mo, base)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    candidate_equal = git_equal(first["revision"], head)
    driver_clean = first["clean"] and main_equal and candidate_equal
    other = json.loads(args.other.read_text(encoding="utf-8"))
    for o in other:
        log = Path(o["log"])
        o["log_sha256"] = sha256(log)
        o["log"] = label(log)
    note = notices()
    record = {
        "schema": "ontokin.c284.checks/1", "task": "TASK-028", "requirement": "REQ-030", "final_candidate": head,
        "required": "AGENTS.md's table for the actual changes: the routine driver (records, checks and tools under the scope; two new examples), the documentation verifier, the workflow check, and the focused tests of every tool the scope adds. The runtime did not change (nothing under ontokin/), so the unit suite and conformance run inside the driver.",
        "driver": {"result": "passed" if driver_clean else "failed",
                   "command": f"TMPDIR=… C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python tools/check_local.py --timeout 14400 --output-dir {label(args.candidate)}",
                   "candidate": first,
                   "candidate_code_equals_the_final_candidate": candidate_equal,
                   "baseline": {"recorded_run_used": f"main's recorded run at {base['revision'][:8]} ({label(args.main)}, C283's --full run)",
                                "its_code_equals": args.main_code_equals, "code_equal": main_equal,
                                "main_run": {k: base[k] for k in ("revision", "profile", "started_at", "duration_seconds", "status",
                                                                  "unit_tests", "unit_log_sha256", "steps_not_passed")},
                                "tests": len(mo), "supplement_at_main_head": supplement,
                                "note": "main's run used the --full profile; this run the default core profile. Steps that only --full runs are not compared; the unit suite and the core steps are the same commands."},
                   "rule": "AGENTS.md, 'Main's known failures never block a branch': only a new or worsened failure blocks"},
        "scope_tests_seen_to_run": [o for o in other if o.get("scope_test")],
        "other_checks": [o for o in other if not o.get("scope_test")],
        "notices": note,
    }
    record["result"] = "passed" if (driver_clean and all(o["result"] == "passed" for o in other)
                                    and note["result"] != "failed") else "failed"
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/", str(Path.home())):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    (SCOPE / "evidence/CHECKS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"result": record["result"], "driver": record["driver"]["result"],
                      "new": list(first["new_failures_errors_or_skips"]), "regressions": first["regressions"],
                      "added": first["added_tests"], "notices": note["result"]}, indent=1))
    return 0 if record["result"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
