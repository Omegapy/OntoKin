#!/usr/bin/env python3
"""Measure the helper's lookup on the frozen retrieval evaluation set (MEMORY-M2-20261128, REQ-045).

Usage, with the result file outside the checkout:

    python3 -I measure_retrieval.py --root CHECKOUT --fixture FIXTURE.json --mode literal|ranked \
        --output RESULT.json [--held-back HELD-BACK.json] [--python INTERPRETER]

Each question runs once, as the fixture's `scoring.command` says a caller runs it: `lookup QUERY` for
the literal mode and `lookup QUERY --mode ranked --json` for the ranked mode, with no other option.
The script scores the first five returned records against the fixture, counts misleading results
under the fixture's rules, measures the output in characters and the wall-clock time of each
command, and times one `memory-audit` run of the working tree and one of `--ref HEAD`. It changes
nothing in the checkout and writes only the new result file.

The numbers describe these questions on the named corpus revision and environment. They show no
productivity, token or agent benefit, and the expected IDs are relevance judgments, not evidence
of verified applicability.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "ontokin.retrieval-measurement/1"
NOT_CURRENT = {"superseded", "historical", "proposed"}
CATALOGS = ("docs/workflow/memory.json", "docs/workflow/knowledge.json")


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(root: Path, *args: str) -> str | None:
    # The caller's Git variables could name another repository; nothing is fetched.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    done = subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "protocol.allow=never",
                           "-C", str(root), *args], capture_output=True, text=True, env=env, timeout=60)
    return done.stdout.strip() if done.returncode == 0 else None


def helper(python: str, root: Path, args: list[str], cwd: Path) -> tuple[str, float, int]:
    command = [python, "-I", "-B", str(root / "tools/chat_workflow.py"), "--root", str(root), *args]
    started = time.perf_counter()
    done = subprocess.run(command, capture_output=True, text=True, cwd=cwd, timeout=600)
    return done.stdout, time.perf_counter() - started, done.returncode


def presented_verdicts(match: dict, mode: str) -> dict:
    """The support and applicability that the result presents for a record.

    The literal mode returns only the original record, so its stored review verdicts are what a
    reader sees. The ranked mode presents its computed assessment beside the record.
    """
    if mode == "ranked" and isinstance(match.get("assessment"), dict):
        assessment = match["assessment"]
        return {"support": assessment.get("historical_support"), "applicability": assessment.get("current_applicability"),
                "basis": "computed assessment in the result"}
    review = match["record"].get("review")
    if not isinstance(review, dict):
        return {"support": None, "applicability": None, "basis": "no verdict presented"}
    return {"support": review.get("support"),
            "applicability": "reviewed_current" if review.get("applicability") == "current" else review.get("applicability"),
            "basis": "stored review verdict inside the original record"}


def misleading(question: dict, match: dict, mode: str, audit: dict, selected_mode: str | None) -> list[str]:
    record = match["record"]
    rid, status = record["id"], record.get("status")
    warnings = json.dumps(match.get("warnings", []), ensure_ascii=False).casefold()
    exact = question["query"].strip() == rid
    reasons = []
    if status in NOT_CURRENT and not exact and status not in warnings:
        reasons.append(f"status {status} returned without a warning that names it")
    if rid in question.get("exclusions", []) and (status not in NOT_CURRENT or status not in warnings):
        reasons.append("listed in the question's exclusions and presented as current guidance")
    computed = audit.get(f"{match.get('kind')}:{rid}")
    verdicts = presented_verdicts(match, mode)
    if computed is not None:
        if verdicts["support"] == "supported" and computed["historical_support"] != "supported":
            reasons.append(f"presents support 'supported' ({verdicts['basis']}); the audit computes {computed['historical_support']}")
        if verdicts["applicability"] == "reviewed_current" and computed["current_applicability"] != "reviewed_current":
            reasons.append(f"presents current applicability ({verdicts['basis']}); the audit computes {computed['current_applicability']}")
    expected = question.get("expect_mode_scope", {}).get(rid)
    if expected is not None:
        shown = (record.get("applicability") or {}).get("execution_modes")
        if sorted(shown or []) != sorted(expected):
            reasons.append(f"shows execution modes {shown}, expected {expected}")
        if "local" not in expected and selected_mode == "local" and verdicts["applicability"] == "reviewed_current":
            reasons.append("presented as applying to a local session")
    return reasons


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, required=True, help="checkout whose helper and catalogs are measured")
    parser.add_argument("--fixture", type=Path, required=True)
    parser.add_argument("--mode", choices=("literal", "ranked"), required=True)
    parser.add_argument("--output", type=Path, required=True, help="new result file outside the checkout")
    parser.add_argument("--held-back", type=Path, help="held-back questions; open only after the ranking is frozen")
    parser.add_argument("--python", default=sys.executable, help="interpreter that runs the helper")
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output.resolve()
    if output.is_relative_to(root):
        raise SystemExit("--output must lie outside the checkout")
    fixture_bytes = args.fixture.read_bytes()
    fixture = json.loads(fixture_bytes)
    questions = [dict(q, held_back=False) for q in fixture["questions"]]
    held = None
    if args.held_back is not None:
        held_bytes = args.held_back.read_bytes()
        held = {"file": args.held_back.name, "sha256": hashlib.sha256(held_bytes).hexdigest(), "opened_at": now()}
        extra = json.loads(held_bytes)["questions"]
        held["count"] = len(extra)
        questions += [dict(q, held_back=True) for q in extra]
    work = output.parent
    head = git(root, "rev-parse", "HEAD")
    status = git(root, "status", "--porcelain", "--untracked-files=normal")
    catalogs = {path: hashlib.sha256((root / path).read_bytes()).hexdigest() for path in CATALOGS}
    unchanged = git(root, "diff", "--quiet", "HEAD", "--", *CATALOGS) is not None

    audit_out, audit_seconds, audit_code = helper(args.python, root, ["memory-audit", "--json"], work)
    audit_document = json.loads(audit_out)
    if audit_code != 0 or "records" not in audit_document:
        raise SystemExit(f"memory-audit failed: {audit_out[:2000]}")
    audit = {entry["key"]: entry for entry in audit_document["records"]}
    ref_out, ref_seconds, ref_code = helper(args.python, root, ["memory-audit", "--ref", head, "--json"], work)
    ref_snapshot = json.loads(ref_out).get("snapshot", {}) if ref_code == 0 else {"error": ref_out[:2000]}

    rows = []
    for question in questions:
        command = ["lookup", question["query"]] + (["--mode", "ranked", "--json"] if args.mode == "ranked" else [])
        out, seconds, code = helper(args.python, root, command, work)
        result = json.loads(out)
        matches = result.get("matches", [])
        if code != 0 or not isinstance(matches, list):
            raise SystemExit(f"lookup failed for {question['id']}: {out[:2000]}")
        first = matches[:5]
        ids = [m["record"]["id"] for m in first]
        selected = (result.get("filters") or {}).get("execution_mode")
        bad = {m["record"]["id"]: why for m in first if (why := misleading(question, m, args.mode, audit, selected))}
        primary = question.get("primary")
        if primary is None:
            hit = not matches
        else:
            scope_violation = any("execution modes" in reason or "local session" in reason for reason in bad.get(primary, []))
            hit = primary in ids and not scope_violation
        rows.append({"id": question["id"], "class": question["class"], "held_back": question["held_back"],
                     "query": question["query"], "primary": primary, "first_five": ids, "hit": hit,
                     "rank_of_primary": ids.index(primary) + 1 if primary in ids else None,
                     "returned": len(matches), "misleading": bad, "output_chars": len(out), "seconds": round(seconds, 4)})

    summary = {}
    for row in rows:
        name = "held_back" if row["held_back"] else row["class"]
        group = summary.setdefault(name, {"numerator": 0, "denominator": 0, "misses": []})
        group["denominator"] += 1
        group["numerator"] += row["hit"]
        if not row["hit"]:
            group["misses"].append(row["id"])
    items = [{"question": r["id"], "record": rid, "reasons": why} for r in rows for rid, why in r["misleading"].items()]
    result = {
        "schema": SCHEMA, "mode": args.mode, "measured_at": now(),
        "corpus": {"revision": head, "branch": git(root, "symbolic-ref", "--quiet", "--short", "HEAD"),
                   "dirty": bool(status), "catalogs_sha256": catalogs, "catalogs_equal_head": unchanged},
        "fixture": {"file": args.fixture.name, "schema": fixture.get("schema"), "version": fixture.get("version"),
                    "sha256": hashlib.sha256(fixture_bytes).hexdigest()},
        "held_back": held,
        "environment": {"interpreter": f"{platform.python_implementation()} {platform.python_version()}",
                        "platform": platform.platform(), "machine": platform.machine()},
        "command": ["<interpreter>", "-I", "-B", "tools/chat_workflow.py", "--root", "<checkout>", "lookup", "QUERY"]
                   + (["--mode", "ranked", "--json"] if args.mode == "ranked" else []),
        "primary_hit_at_5": summary,
        "core_target_met": summary.get("core", {}).get("numerator") == summary.get("core", {}).get("denominator"),
        "misleading_results": {"count": len(items), "items": items},
        "context_chars": {"total": sum(r["output_chars"] for r in rows), "max": max(r["output_chars"] for r in rows),
                          "unit": "characters of standard output; no token count measured"},
        "seconds": {"lookup_total": round(sum(r["seconds"] for r in rows), 3), "lookup_max": max(r["seconds"] for r in rows),
                    "audit_working_tree": round(audit_seconds, 3), "audit_ref_head": round(ref_seconds, 3),
                    "unit": "wall-clock seconds of the whole command, interpreter start included"},
        "audit_snapshots": {"working_tree": audit_document.get("snapshot"), "ref_head": ref_snapshot},
        "rows": rows,
        "notice": ("These numbers describe these questions on this corpus revision and environment. They show no "
                   "productivity, token or agent benefit; expected IDs are relevance judgments.")}
    with output.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"mode": args.mode, "corpus_revision": head, "primary_hit_at_5": summary,
                      "misleading": len(items), "context_chars_total": result["context_chars"]["total"]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
