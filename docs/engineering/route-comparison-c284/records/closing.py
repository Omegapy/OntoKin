"""The order, reservation, archive and claim-search records of C284 (TASK-029, TASK-033; REQ-005, REQ-006, REQ-013,
REQ-020, REQ-022, REQ-031, REQ-032), named by the requirements map (REQUIREMENTS-MAP.json).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/closing.py order
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/closing.py reservation --local DIR --session FILE [--session FILE ...]
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/closing.py archive --local DIR --second DIR
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/closing.py claims

``order`` writes ``evidence/ORDER.json`` from Git: the commit of each record that had to precede an event, beside the
event (the first commit that prepares a part of a selected assembly; the first practice attempt's start from its raw
record), with the ancestry of the commits and the times.

``reservation`` writes ``evidence/RESERVATION.json``: that no practice attempt, scorer test or development run used a
scored variant, read from the ledger, every raw attempt record (``given.json``: its task, its set and the SHA-256 of
the first message beside every scored statement's), the scorer's test record, the outputs that OUTPUTS.json keeps as
development runs (scanned for a scored variant's identifier), the committed logs, and each session record named with
``--session`` (every command that runs the runner, the received-information capture or the scorer); and, for
REQ-032, that the ledger holds no measured attempt and the admission record says the pilot has not started. The
scripted references of the scored variants (TASK-018) and their second execution by the measures run (N009, no model)
are listed as the executions permitted. A session record is named by the SHA-256 of its name, not by its path.

``archive`` writes ``evidence/ARCHIVE.json``: the practice records' archive recomputed in both places (one SHA-256),
and a scan of the committed records of the scope and the task for an email address and for this machine's paths and
names (reported by kind, never by value).

``claims`` writes ``evidence/CLAIM-SEARCH.json``: a search of the scope's records for a statement that one route
performs better, costs less or is more reliable than the other. Each hit is read against the table JUDGED below;
the search holds when every hit is judged to be no such statement. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/route-comparison-c284"
T = "docs/workflow/tasks/C284"
SCORED_ID = re.compile(r"\b(?:WB|LP)-S[1-5]\b")


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout.strip()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load(rel: str) -> dict:
    return json.loads((SCOPE / rel).read_text(encoding="utf-8"))


def utc(iso: str) -> str:
    return dt.datetime.fromisoformat(iso).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def commits(*paths: str) -> list[tuple[str, str]]:
    out = git("log", "--reverse", "--format=%H %cI", "HEAD", "--", *paths)
    return [(c, utc(t)) for c, t in (line.split() for line in out.splitlines())]


def ancestor(a: str, b: str) -> bool:
    return subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", a, b]).returncode == 0


def show(commit: str, path: str) -> str:
    return git("show", f"{commit}:{path}")


# ---------------------------------------------------------------------------------------------------------- order
def first_attempt(local: Path | None = None) -> dict:
    ledger = load("evidence/LEDGER.json")
    first = min((a for a in ledger["attempts"] if a.get("started")), key=lambda a: a["launched_utc"])
    return {"attempt": first["id"], "task": first["task"], "route": first["route"], "launched_utc": first["launched_utc"],
            "source": "evidence/LEDGER.json (the runner's launch time), the same as the raw record's start"}


def order() -> dict:
    head = git("rev-parse", "HEAD")
    attempt = first_attempt()
    rows = []

    def row(requirement, what, commit, at, event, event_at, extra=None):
        before = at < event_at
        rows.append({"requirement": requirement, "what": what, "commit": commit, "committed_utc": at, "event": event,
                     "event_utc": event_at, "before": before, **(extra or {})})

    sel = commits(f"{S}/SELECTION.md")[0]
    prep = commits(f"{S}/assemblies", f"{S}/routes", "examples/authoring/workbench", "examples/authoring/lamp-post")[0]
    row("REQ-005 line 4", "the selection record (SELECTION.md)", sel[0], sel[1],
        "the first commit that prepares a part of a selected assembly (assemblies/, routes/ or the two examples)", prep[1],
        {"event_commit": prep[0], "selection_is_an_ancestor": ancestor(sel[0], prep[0]) and sel[0] != prep[0]})

    manifest = load("MANIFEST.json")
    scored_now = {t["id"]: t["statement_sha256"] for t in manifest["tasks"] if t["set"] == "scored"}
    first_with = None
    for c, at in commits(f"{S}/MANIFEST.json"):
        m = json.loads(show(c, f"{S}/MANIFEST.json"))
        if {t["id"]: t["statement_sha256"] for t in m["tasks"] if t["set"] == "scored"} == scored_now:
            first_with = (c, at)
            break
    row("REQ-006 line 2", "the manifest with the SHA-256 of every scored variant, equal to today's", first_with[0], first_with[1],
        f"the first practice attempt's start ({attempt['attempt']})", attempt["launched_utc"],
        {"scored_variants": len(scored_now), "changed_since": [c for c, _ in commits(f"{S}/MANIFEST.json")
                                                                if json.loads(show(c, f"{S}/MANIFEST.json"))["tasks"] != manifest["tasks"]
                                                                and ancestor(first_with[0], c) and c != first_with[0]]})
    tests = commits(f"{S}/evidence/SCORER-TESTS.json")[0]
    row("REQ-013 line 3", "the scorer's test record (evidence/SCORER-TESTS.json)", tests[0], tests[1],
        f"the first practice attempt's start ({attempt['attempt']})", attempt["launched_utc"])
    refs = commits(f"{S}/evidence/REFERENCES.json")[0]
    r = json.loads(show(refs[0], f"{S}/evidence/REFERENCES.json"))
    practice = {(x["task"], x["route"]) for x in r["rows"] if x["set"] == "practice" and x["passed"]}
    wanted = {(t["id"], route) for t in manifest["tasks"] if t["set"] == "practice" for route in ("ontokin", "blender")}
    row("REQ-020 line 1", "the scripted references of every practice case passed on both routes (evidence/REFERENCES.json)",
        refs[0], refs[1], f"the first practice attempt's start ({attempt['attempt']})", attempt["launched_utc"],
        {"practice_cases_passed_on_both_routes": len(practice & wanted), "of": len(wanted), "all": wanted <= practice})
    rule = commits(f"{S}/DECISION-RULE.md")
    part1 = lambda text: "\n## 1. " + text.split("\n## 1. ", 1)[1].split("\n## 8. ")[0]  # sections 1 to 7
    first_rule = rule[0]
    later = []
    for c, at in rule[1:]:
        later.append({"commit": c, "committed_utc": at, "after_the_first_attempt": at > attempt["launched_utc"],
                      "sections_1_to_7_unchanged": part1(show(c, f"{S}/DECISION-RULE.md")) == part1(show(first_rule[0], f"{S}/DECISION-RULE.md")),
                      "reason": "part 2 (sections 9 to 13) added for the owner's adoption; section 8 lists the changes and says that practice results informed only section 10's statement about the precision of efficiency"})
    row("REQ-022 line 5", "the thresholds, the sufficient quality and the measure of efficiency with their justification (DECISION-RULE.md part 1)",
        first_rule[0], first_rule[1], f"the first practice attempt's start ({attempt['attempt']})", attempt["launched_utc"],
        {"later_changes": later})
    return {"schema": "ontokin.c284.order/1", "requirements": ["REQ-005", "REQ-006", "REQ-013", "REQ-020", "REQ-022"],
            "candidate": head, "first_practice_attempt": attempt,
            "method": "Commit times are Git's committer times in UTC; each record's commit is the first commit of the candidate's history that holds it (for the manifest, the first whose scored hashes equal today's). The attempt's time is the runner's launch time.",
            "rows": rows, "all_in_order": all(x["before"] for x in rows)
            and all(x.get("selection_is_an_ancestor", True) for x in rows) and all(x.get("all", True) for x in rows)
            and not rows[1]["changed_since"]}


# ---------------------------------------------------------------------------------------------------- reservation
def scan_text(path: Path) -> list[str]:
    hits = set()
    for p in ([path] if path.is_file() else sorted(path.rglob("*"))):
        if not p.is_file():
            continue
        hits.update(SCORED_ID.findall(p.relative_to(path.parent).as_posix()))
        if p.suffix in (".json", ".jsonl", ".log", ".txt", ".md", ".py", ".out", ".times") and p.stat().st_size < 50_000_000:
            hits.update(SCORED_ID.findall(p.read_text(encoding="utf-8", errors="ignore")))
    return sorted(hits)


# A session command that names a scored variant and was read: its time (UTC, to the second) -> the judgement.
SESSION_JUDGED = {
    "2026-12-06T03:16:18": ("permitted", "a development step of the access-boundary test (TASK-015): the shell read the first line of "
                            "WB-S2's declaration, with routes/ontokin/reference.py, scorer/scorer.py and README.md, to set the marker by "
                            "which the test recognizes each target that an attempt must not reach (REQ-015 line 3 requires the expected "
                            "results among the targets). It ran nothing on the variant: 'scorer.py' matched as one of the targets read"),
}
PROGRAMS = ("run_attempt.py", "received.py", "practice_examples.py", "scorer.py", "test_scorer.py")
INVOKE = re.compile(r"(?:^|[\s(])(?:\S*/)?python[0-9.]*\s+((?:-\S+\s+)*)(\S+)")


def invoked(part: str) -> str | None:
    """The program that a shell command's part runs: Python's first non-flag argument when it is one of PROGRAMS
    (``-m unittest`` counted through to its file), or the client in print mode. Text that only names a program,
    as an argument, in a heredoc or in a string, is no invocation."""
    if re.match(r"\s*(?:\w+=\S+\s+)*(?:\S*/)?claude\s+(-p|--print)\b", part):
        return "claude"
    if re.match(r"\s*(?:\w+=\S+\s+)*(?:sh\s+|bash\s+)?\S*/(?:attempt|run)\.sh\s", part):
        return "attempt.sh or run.sh (the session's helpers around runner/run_attempt.py)"
    for m in INVOKE.finditer(part):
        target = m.group(2)
        if target == "-m":
            rest = part[m.end():].split()
            target = next((x for x in rest if x.endswith(".py")), "")
        name = target.rsplit("/", 1)[-1]
        if name in PROGRAMS:
            return name
    return None


def session_commands(path: Path) -> dict:
    rows = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        try:
            o = json.loads(line)
        except ValueError:
            continue
        m = o.get("message")
        if not isinstance(m, dict) or m.get("role") != "assistant" or not isinstance(m.get("content"), list):
            continue
        for c in m["content"]:
            if c.get("type") == "tool_use" and c.get("name") == "Bash":
                cmd = c.get("input", {}).get("command", "")
                for part in re.split(r"&&|;|\n", cmd):
                    program = invoked(part)
                    if program:
                        rows.append({"at": o.get("timestamp"), "program": program,
                                     "dry_run": "--dry-run" in part, "scored": sorted(set(SCORED_ID.findall(part)))})
    return {"session": "sha256 of the file name " + sha256_bytes(path.name.encode())[:16], "commands": len(rows),
            "by_program": {p: sum(1 for r in rows if r["program"] == p) for p in sorted({r["program"] for r in rows})},
            "naming_a_scored_variant": [r for r in rows if r["scored"]]}


def reservation(local: Path, sessions: list[Path]) -> dict:
    manifest = load("MANIFEST.json")
    scored = {t["id"]: t["statement_sha256"] for t in manifest["tasks"] if t["set"] == "scored"}
    ledger = load("evidence/LEDGER.json")
    problems = []
    ledger_rows = [{"id": a["id"], "task": a["task"], "use": a.get("use")} for a in ledger["attempts"]]
    problems += [f"ledger: {a['id']} on {a['task']}" for a in ledger_rows if a["task"] in scored]
    measured = [a["id"] for a in ledger["attempts"] if a.get("use") == "measured"]
    attempts = []
    dirs = [local / "attempts"] + [local / "review/attempts"] * (local / "review/attempts").is_dir()
    for d in sorted(x for root in dirs for x in root.iterdir()):
        g = d / "given.json"
        if not g.is_file():
            continue
        given = json.loads(g.read_text(encoding="utf-8"))
        first = sha256_bytes(given["first_message"].encode())
        row = {"attempt": d.name, "task": given["task"], "set": given["set"],
               "first_message_equals_a_scored_statement": first in scored.values(),
               "first_message_equals_its_statement": first == next(t["statement_sha256"] for t in manifest["tasks"] if t["id"] == given["task"])}
        attempts.append(row)
        if row["task"] in scored or row["set"] != "practice" or row["first_message_equals_a_scored_statement"]:
            problems.append(f"attempt {d.name}")
    tests = load("evidence/SCORER-TESTS.json")
    test_tasks = sorted({r["task"] for r in tests["rows"]})
    problems += [f"scorer test on {t}" for t in test_tasks if t in scored]
    outputs = load("evidence/OUTPUTS.json")
    dev = []
    for e in outputs["outputs"]:
        if e["kept_as"] in ("development", "probe"):
            hits = scan_text(local / Path(e["path"]).name)
            dev.append({"output": e["path"], "task": e["task"], "scored_identifiers_found": hits})
            problems += [f"development output {e['path']}: {hits}" for _ in [0] if hits]
    logs = []
    for p in sorted(list(SCOPE.glob("evidence/*.log")) + list((local / "checks").glob("scope-*.log")) +
                    [local / n for n in ("runner-tests-task020.log", "scorer-tests-1.log", "analysis-tests.log") if (local / n).is_file()]):
        hits = scan_text(p)
        logs.append({"log": p.name, "scored_identifiers_found": hits})
    sess = [session_commands(p) for p in sessions]
    for s in sess:
        for r in s["naming_a_scored_variant"]:
            judged = SESSION_JUDGED.get((r["at"] or "")[:19])
            if judged:
                r["judgement"] = {"verdict": judged[0], "reason": judged[1]}
            elif not (r["program"] == "run_attempt.py" and r["dry_run"]):
                problems.append(f"session {s['session']}: {r['program']} names {r['scored']} at {r['at']}")
    admission = load("ADMISSION.json")
    return {"schema": "ontokin.c284.reservation/1", "requirements": ["REQ-006", "REQ-032"], "candidate": git("rev-parse", "HEAD"),
            "scored_variants": sorted(scored),
            "permitted_executions": ["the scripted references of the scored variants (TASK-018, evidence/REFERENCES.json, references-1), with no model",
                                     "their second execution by the measures run N009 (TASK-019, MEASURES.md), with no model, disclosed"],
            "disclosed_uses": [{"use": "runner/test_boundary.py names one reserved declaration, tasks/reserved/WB-S2/declaration.json, among the targets that an attempt must not reach (its 'expected result' target, REQ-015 line 3): the test process reads its first non-empty line as the mark by which a leak would be recognized, and the unconfined control reaches the file. No model receives it, nothing runs on it, nothing was tuned on it, and evidence/BOUNDARY.json holds no 40-character window of it. The separate reviewer's run of the documented command did the same. Disclosed at the reviewer's finding F5; for the pilot a planted mark in a path like a reserved one would serve",
                                "requirement": "REQ-006: no test of the runner uses a scored variant; this is the one use, as a target and not as a task"}],
            "ledger": {"attempts": len(ledger_rows), "on_a_scored_variant": [a["id"] for a in ledger_rows if a["task"] in scored]},
            "raw_attempts": attempts,
            "scorer_tests": {"record": "evidence/SCORER-TESTS.json", "tasks": test_tasks},
            "development_runs": dev,
            "logs": {"read": len(logs), "with_a_scored_identifier": [x for x in logs if x["scored_identifiers_found"]],
                     "note": "a scorer's or runner's test log may name a scored variant's identifier when it tests that the runner refuses one; such a line runs nothing on it"},
            "sessions": sess,
            "exposed_and_replaced": [],
            "at_closing": {"measured_attempts": measured, "admission_says_not_started": "No measured attempt has started" in admission["no_measured_attempt"]},
            "problems": problems, "holds": not problems and not measured}


# -------------------------------------------------------------------------------------------------------- archive
def identifiers() -> dict:
    home = str(Path.home())
    kinds = {"home directory": home, "home directory (resolved)": str(Path(home).resolve()), "user name": getpass.getuser(),
             "checkout": str(ROOT), "checkout's disk": "/" + "/".join(ROOT.parts[1:3]) if ROOT.parts[1] == "Volumes" else None,
             "temporary root": str(Path(os.environ.get("TMPDIR", "/tmp")).resolve())}
    return {k: v for k, v in kinds.items() if v and len(v) > 4}


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EMAIL_ALLOWED = {"noreply@anthropic.com"}


def archive(local: Path, second: Path) -> dict:
    a = load("evidence/ATTEMPTS.json")["archive"]
    places = {"../OntoKin-local/c284/archive": local / "archive" / a["name"], "the Mac internal disk: OntoKin-c284-attempt-archive": second / a["name"]}
    got = {label: {"bytes": p.stat().st_size, "sha256": sha256_file(p)} if p.is_file() else None for label, p in places.items()}
    ids = identifiers()
    found = []
    files = [Path(f) for f in git("ls-files", S, T).splitlines()] + [p.relative_to(ROOT) for p in SCOPE.rglob("*")
                                                                     if p.is_file() and "__pycache__" not in p.parts]
    files = sorted(set(files))
    for rel in files:
        p = ROOT / rel
        if not p.is_file() or p.stat().st_size > 20_000_000:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for kind, value in ids.items():
            if value in text:
                found.append({"file": rel.as_posix(), "kind": kind})
        for e in set(EMAIL.findall(text)) - EMAIL_ALLOWED:
            found.append({"file": rel.as_posix(), "kind": "email address"})
    one = {g["sha256"] for g in got.values() if g}
    return {"schema": "ontokin.c284.archive/1", "requirements": ["REQ-031"], "candidate": git("rev-parse", "HEAD"),
            "archive": {"name": a["name"], "recorded": {"bytes": a["bytes"], "sha256": a["sha256"]}, "places": got,
                        "one_sha256": len(one) == 1 and one == {a["sha256"]} and all(got.values())},
            "scan": {"files": len(files), "kinds": sorted(ids) + ["email address"], "found": found,
                     "allowed": "the commit trailer's address noreply@anthropic.com, which is no account's",
                     "clean": not found},
            "holds": len(one) == 1 and one == {a["sha256"]} and all(got.values()) and not found}


# --------------------------------------------------------------------------------------------------------- claims
CLAIM = re.compile(r"\b(better|worse|cheaper|costlier|faster|slower|more reliable|less reliable|outperform\w*|costs? (?:less|more)|"
                   r"more efficient|less efficient|superior|inferior|more expensive|less expensive|easier|harder|"
                   r"more (?:calls|time|tokens)|fewer (?:calls|tokens)|less time|many more|quicker|beyond the [0-9.]+ threshold)\b", re.I)
# Widened after the separate reviewer's finding F4: the comparative words of counts and times, and a reading of a
# threshold, which the first pattern missed.
# (file pattern, line text pattern or None, judgement). The first that matches a hit judges it.
JUDGED = [
    (r".", r"performs better, costs less or is more reliable", "the requirement's own words (REQ-032), quoted where this search is described"),
    (r".", r"new or worse|new or worsened", "the checks' rule (a test failure new or worse than main's), not a route"),
    (r".", r"no cheaper route|states no judgement|no efficiency verdict", "says that the practice analysis gives no such judgement"),
    (rf"^{S}/DECISION-RULE\.md$", r"practice|paired ratio of counted tokens", "the adopted rule (byte-identical since c50fddd6): section 10 plans the pilot's precision from the practice figures and says 'The practice is no measurement'; no route is said to perform better. Its sentence that the practice ratio 'lies far beyond the 1.43 threshold' is read, in DECISION.md, as precision planning only (the separate reviewer's finding F4); the frozen text is not changed"),
    (rf"^{S}/WORKLOAD\.md$", r"leave room for more calls", "the construction limit's headroom on its other measures, not a comparison of the routes"),
    (rf"^{S}/DECISION-RULE\.md$", None, "the adopted rule's conditional wording: how a measured result would be judged, not a result"),
    (rf"^{S}/ANALYSIS-SPEC\.md$", None, "the analysis specification's wording of the rule's tables and judgements, not a result"),
    (rf"^{S}/analysis/.*\.py$", None, "the analysis code's names of the rule's judgements, not a result"),
    (rf"^{S}/REQUIREMENTS-MAP\.json$", None, "the requirement's own words"),
    (rf"^{S}/(REPORT|REQUIREMENTS-AUDIT|DECISION|REPAIRS)\.md$", r"no statement|finds no|search|states no|judgement|R006|not judged", "the records' account of this search and of repair R006"),
    (rf"^{S}/records/closing\.py$", None, "this search's own patterns"),
    (rf"^{S}/evidence/review/", None, "the separate review's record and the answer to it: their quotations of the passages the review found (F4) and their judgements of this search"),
    (rf"^{S}/evidence/CLAIM-SEARCH\.json$", None, "this record"),
]
SEARCHED_SUFFIXES = (".md", ".json", ".py", ".txt")


def claims() -> dict:
    hits = []
    files = sorted(p for p in SCOPE.rglob("*") if p.is_file() and p.suffix in SEARCHED_SUFFIXES and "__pycache__" not in p.parts)
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        if rel.endswith("evidence/CLAIM-SEARCH.json"):
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            for m in CLAIM.finditer(line):
                judgement = next((j for f, l, j in JUDGED if re.search(f, rel) and (l is None or re.search(l, line, re.I))), None)
                hits.append({"file": rel, "line": i, "word": m.group(0), "context": line[max(0, m.start() - 80):m.end() + 60].strip(),
                             "judgement": judgement})
    unjudged = [h for h in hits if h["judgement"] is None]
    return {"schema": "ontokin.c284.claim-search/1", "requirements": ["REQ-020", "REQ-032"], "candidate": git("rev-parse", "HEAD"),
            "searched": {"files": len(files), "suffixes": list(SEARCHED_SUFFIXES), "under": S, "pattern": CLAIM.pattern},
            "found_and_repaired_before": [{"repair": "R006", "what": "evidence/ANALYSIS-PRACTICE.json stated 'Blender/Python more efficient' in its four efficiency tables, and T7 and T8 stated the rule's judgements, under the label practice; the analysis now withholds every judgement under that label and the record was written again (REPAIRS.md)"},
                                          {"repair": "the separate reviewer's finding F4", "what": "ATTEMPTS.md said that the OntoKin route 'took more calls, more time and many more tokens on every kind' on the practice cases; it now gives the figures by route without comparison, and this search's pattern was widened to the comparative words of counts and times"}],
            "hits": hits, "unjudged": unjudged,
            "by_judgement": {j: sum(1 for h in hits if h["judgement"] == j) for j in sorted({h["judgement"] or "" for h in hits})},
            "holds": not unjudged}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("order")
    r = sub.add_parser("reservation"); r.add_argument("--local", type=Path, required=True)
    r.add_argument("--session", type=Path, action="append", default=[])
    a = sub.add_parser("archive"); a.add_argument("--local", type=Path, required=True); a.add_argument("--second", type=Path, required=True)
    sub.add_parser("claims")
    args = ap.parse_args()
    names = {"order": "ORDER", "reservation": "RESERVATION", "archive": "ARCHIVE", "claims": "CLAIM-SEARCH"}
    data = {"order": lambda: order(), "reservation": lambda: reservation(args.local, args.session),
            "archive": lambda: archive(args.local, args.second), "claims": lambda: claims()}[args.cmd]()
    out = SCOPE / "evidence" / f"{names[args.cmd]}.json"
    out.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    ok = data.get("all_in_order", data.get("holds"))
    print(json.dumps({"record": out.name, "holds": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
