"""The freeze record of the comparison and its check (C284, TASK-025; REQ-014, REQ-024).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/checks/freeze.py build
    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/checks/freeze.py check [--root COPY] [--record FILE]

``build`` writes ``FREEZE.json``: by SHA-256, every file that a measured attempt, its scoring or its analysis runs or
reads (``FROZEN``: the product's ``ontokin/`` and ``pyproject.toml``, the two prepared projects, the scope's
assemblies, tasks, routes, runner, scorer, analysis, references and checks, the manifest, the protocol, the decision
rule, the analysis specification, the pilot plan, the starting states and the references' expected results, and the
two files of earlier scopes that the runner loads); the tools and interpreters (Blender 5.2.5, the Python
interpreter, the client) with their versions; the model and every setting with its state; the limits, repetitions
and order of the pilot; and, under ``runner``, the identities that ``runner/run_attempt.py --measured`` compares
before it starts a measured attempt (``common``, ``routes`` and ``tasks``, merged in that order).

``check`` computes everything again and names every difference from the record: a file changed, missing or added
under a frozen directory, a tool, a setting or an identity. Each difference gets its decision from
``FREEZE-CHANGES.json`` (a list of permitted changes, each with its path, its new SHA-256 and the owner's decision
that permits it; FREEZE.json does not contain it) or is ``not permitted``: a new freeze is needed. With ``--root``
it checks a copy of the frozen files; the tools and the runner's identities are then not computed (they need the
installed tools and the real checkout), and the check says so. Standard library and the scope only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/route-comparison-c284"
sys.path.insert(0, str(SCOPE / "runner"))
FREEZE_ID = "C284-FREEZE-2"
SUPERSEDES = {"freeze_id": "C284-FREEZE-1", "built_from": "605af04706504c46ed2cffd00762b3b61b70ce91", "why": "repair R006 (REPAIRS.md): under the label practice the analysis stated the rule's judgements; analysis/analyze.py, its test and ANALYSIS-SPEC.md changed before any measured attempt and before the reviewer's check, so a new freeze replaces the first (its rule 'change_after_freeze')"}
BASE = "6baa9228"
RULE_ADOPTED = {"commit": "c50fddd6", "answered_utc": "2026-12-06T04:30:18Z", "record": f"{S}/OWNER-DECISIONS.md"}
FROZEN_DIRECTORIES = ["ontokin", "examples/authoring/workbench", "examples/authoring/lamp-post",
                      f"{S}/assemblies", f"{S}/tasks", f"{S}/routes", f"{S}/runner", f"{S}/scorer", f"{S}/analysis",
                      f"{S}/references", f"{S}/checks"]
FROZEN_FILES = ["pyproject.toml", f"{S}/MANIFEST.json", f"{S}/PROTOCOL.md", f"{S}/DECISION-RULE.md",
                f"{S}/ANALYSIS-SPEC.md", f"{S}/PILOT-PLAN.json", f"{S}/evidence/START-STATES.json",
                f"{S}/evidence/REFERENCES.json", f"{S}/evidence/RECEIVED.json",
                "docs/engineering/stage3-geometry-repair-c283/checks/interface_freeze.py",
                "docs/engineering/localized-repair-c273/harness/staging.py"]
SKIP = ("__pycache__", ".DS_Store")
RULES = {
    "scorer": "Once a measured attempt exists, the scorer (c284-scorer/1) changes only by the owner's recorded decision, and the first result is kept (PROTOCOL section 11).",
    "earlier_verdicts": "A change of the scorer after a practice attempt was scored keeps the earlier verdicts under a name of their own beside the new ones. No such change was made: the 20 practice attempts were scored by c284-scorer/1, unchanged since, so there are no earlier verdicts to keep.",
    "change_after_freeze": "A change of any frozen file, tool, setting or identity after this record is named by checks/freeze.py check. It is permitted only by an entry of FREEZE-CHANGES.json that names the owner's decision; otherwise a new freeze is needed, and the reviewer's check is renewed.",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frozen_files(root: Path) -> dict[str, str]:
    out = {}
    for d in FROZEN_DIRECTORIES:
        for p in sorted((root / d).rglob("*")):
            if p.is_file() and not any(s in p.parts or p.name == s for s in SKIP) and p.suffix != ".pyc":
                out[p.relative_to(root).as_posix()] = sha256_file(p)
    for f in FROZEN_FILES:
        p = root / f
        out[f] = sha256_file(p) if p.is_file() else "missing"
    return dict(sorted(out.items()))


def tracked_but_unfrozen_check(files: dict) -> list[str]:
    """Files on disk under a frozen directory that git does not track (they would be frozen without review)."""
    listed = set(subprocess.run(["git", "ls-files", *FROZEN_DIRECTORIES, *FROZEN_FILES], cwd=ROOT, capture_output=True,
                                text=True).stdout.splitlines())
    return sorted(set(files) - listed)


def run(command: list[str]) -> str:
    return subprocess.run(command, capture_output=True, text=True, timeout=120).stdout.strip()


def tools() -> dict:
    import run_attempt as R
    blender = R.pinned_blender()
    client = run(["/usr/bin/which", "claude"]) if os.environ.get("PATH") else ""
    python = Path(sys.executable).resolve()
    return {"blender": {"version": run([str(blender), "--version"]).splitlines()[0] if blender.is_file() else "missing",
                        "executable_sha256": sha256_file(blender) if blender.is_file() else "missing",
                        "path": "beside the clone: OntoKin-local/tools/blender-5.2.5-macos-arm64"},
            "python": {"version": platform.python_version(), "implementation": platform.python_implementation(),
                       "executable_sha256": sha256_file(python), "path": "the clone's .venv"},
            "client": {"version": run([client, "--version"]) if client else "missing",
                       "executable_sha256": sha256_file(Path(client).resolve()) if client else "missing",
                       "path": "the owner's installation of Claude Code (labelled)"},
            "git": run(["git", "--version"]), "platform": f"{platform.system()} {platform.release()} {platform.machine()}"}


def settings() -> dict:
    import run_attempt as R
    plan = json.loads((SCOPE / "PILOT-PLAN.json").read_text(encoding="utf-8"))
    return {"model": {"value": R.MODEL, "state": "set by the runner (--model)"},
            "effort": {"value": R.EFFORT, "state": "set by the runner (--effort)"},
            "client_version": {"value": R.AUTHORIZED_CLIENT, "state": "the runner refuses any other"},
            "login": {"value": "the owner's subscription; no API key read or set", "state": "the runner's environment holds no key"},
            "tools": {"value": "the route's one MCP server, named design; --tools \"\"; --strict-mcp-config", "state": "set by the runner; any other tool or server is listed in the attempt's record"},
            "environment_switches": {"value": R.SWITCHES, "state": "set by the runner"},
            "output_cap_per_call": {"value": {"construction": R.LIMITS["construction"]["output_tokens"], "other_kinds": R.OTHER_LIMITS["output_tokens"]},
                                    "state": f"set by the runner ({R.OUTPUT_CAP})"},
            "permission_and_session": {"value": "--permission-prompts none, --restricted, --disable-slash-commands, --no-session-persistence, switchModelsOnFlag false, a new empty working directory", "state": "set by the runner"},
            "system_text_and_first_message": {"value": "tasks/SYSTEM.md and the task's statement, nothing added afterwards", "state": "set by the runner; their SHA-256 are in the manifest and the runner's identities"},
            "thinking": {"value": "adaptive, display updates, with a thinking-clearing context edit", "state": "the client's own; not controllable (RECEIVED.md)"},
            "sampling": {"value": "none sent; the service's defaults", "state": "not controllable (RECEIVED.md)"},
            "client_additions": {"value": "billing header block, Agent SDK line, # Environment message, metadata.user_id, the account's email address in a reminder", "state": "the client's own; not controllable; the values are not recorded (RECEIVED.md)"},
            "limits_of_a_measured_attempt": {"value": plan["limits_of_a_measured_attempt"], "state": "PILOT-PLAN.json; the owner kept the construction's tool-call limit at 50"},
            "runner_limits_equal_the_plan": {"value": {"construction": R.LIMITS["construction"], "other_kinds": R.OTHER_LIMITS} == plan["limits_of_a_measured_attempt"], "state": "checked"},
            "repetitions": {"value": plan["repetitions"], "state": "PILOT-PLAN.json"},
            "order": {"value": plan["order"], "sequence_sha256": hashlib.sha256(json.dumps(plan["sequence"], sort_keys=True).encode()).hexdigest(), "state": "PILOT-PLAN.json"},
            "served_interface": {"value": "ontokin.author/0.2", "served_sha256": R.FROZEN_SERVED_SHA256, "state": "C283's freeze, kept; the runner refuses another"}}


def runner_identities() -> dict:
    import run_attempt as R
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    client = run(["/usr/bin/which", "claude"])
    version = run([client, "--version"])
    blender = R.pinned_blender()
    per = {}
    for t in manifest["tasks"]:
        if t["set"] != "scored":
            continue
        for route in R.ROUTES:
            per[(t["id"], route)] = R.identities(route, t["id"], version, blender)
    keys = set().union(*(v.keys() for v in per.values()))
    common = {k: per[next(iter(per))][k] for k in sorted(keys)
              if all(k in v and v[k] == per[next(iter(per))][k] for v in per.values())}
    routes = {}
    for route in R.ROUTES:
        mine = [v for (t, r), v in per.items() if r == route]
        routes[route] = {k: mine[0][k] for k in sorted(keys - set(common))
                         if all(k in v and v[k] == mine[0][k] for v in mine)}
    tasks = {}
    for (task, route), v in per.items():
        rest = {k: x for k, x in sorted(v.items()) if k not in common and k not in routes[route]}
        tasks.setdefault(task, {})[route] = rest
    return {"common": common, "routes": routes, "tasks": tasks}


def build() -> dict:
    files = frozen_files(ROOT)
    revision = run(["git", "rev-parse", "HEAD"])
    plan = json.loads((SCOPE / "PILOT-PLAN.json").read_text(encoding="utf-8"))
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    rule_at_adoption = subprocess.run(["git", "show", f"{RULE_ADOPTED['commit']}:{S}/DECISION-RULE.md"], cwd=ROOT,
                                      capture_output=True).stdout
    return {"schema": "ontokin.c284.freeze/1", "freeze_id": FREEZE_ID, "supersedes": SUPERSEDES, "task": "TASK-025",
            "requirements": ["REQ-014", "REQ-024"],
            "repository": {"revision_built_from": revision, "base": BASE,
                           "ontokin_tree": run(["git", "rev-parse", f"{revision}:ontokin"]),
                           "ontokin_unchanged_from_base": run(["git", "diff", "--stat", BASE, revision, "--", "ontokin/"]) == "",
                           "pyproject_sha256": files["pyproject.toml"],
                           "untracked_under_frozen_paths": tracked_but_unfrozen_check(files)},
            "interface": {"identifier": "ontokin.author/0.2", "served_sha256": settings()["served_interface"]["served_sha256"]},
            "tools": tools(), "settings": settings(),
            "scored_variants": {t["id"]: {"statement_sha256": t["statement_sha256"], "path": t["path"]}
                                for t in manifest["tasks"] if t["set"] == "scored"},
            "pilot": {"plan_sha256": files[f"{S}/PILOT-PLAN.json"], "attempts": plan["attempts"],
                      "repetitions": plan["repetitions"], "limits": plan["limits_of_a_measured_attempt"]},
            "decision_rule": {**RULE_ADOPTED, "sha256": files[f"{S}/DECISION-RULE.md"],
                              "equals_the_adopted_text": hashlib.sha256(rule_at_adoption).hexdigest() == files[f"{S}/DECISION-RULE.md"]},
            "scorer": {"version": "c284-scorer/1", "sha256": files[f"{S}/scorer/scorer.py"]},
            "analysis": {"sha256": files[f"{S}/analysis/analyze.py"], "stats_sha256": files[f"{S}/analysis/stats.py"]},
            "runner": runner_identities(), "rules": RULES,
            "files": files, "file_count": len(files)}


def check(root: Path, freeze: dict, changes: list[dict]) -> dict:
    differences = []
    current = frozen_files(root)
    for path in sorted(set(freeze["files"]) | set(current)):
        before, after = freeze["files"].get(path), current.get(path)
        if before == after:
            continue
        what = "added" if before is None else ("missing" if after in (None, "missing") else "changed")
        differences.append({"kind": "file", "name": path, "what": what, "frozen": before, "now": after})
    whole = root.resolve() == ROOT.resolve()
    if whole:
        for name, now in (("tools", tools()), ("settings", settings()), ("runner", runner_identities())):
            if now != freeze[name]:
                for key in sorted(set(now) | set(freeze[name])):
                    if now.get(key) != freeze[name].get(key):
                        differences.append({"kind": name, "name": key, "what": "changed",
                                            "frozen": freeze[name].get(key), "now": now.get(key)})
    admits = None
    if whole:
        # The runner's own comparison, as --measured makes it, for every scored variant and route: hashes only.
        import run_attempt as R
        version = run([run(["/usr/bin/which", "claude"]), "--version"])
        admits = {f"{task} / {route}": R.compare_identities(R.identities(route, task, version, R.pinned_blender()),
                                                             R.frozen_identities(freeze, route, task))
                  for task in freeze["scored_variants"] for route in R.ROUTES}
        for name, problems in admits.items():
            for problem in problems:
                differences.append({"kind": "runner admission", "name": name, "what": problem, "frozen": None, "now": None})
    for d in differences:
        permit = next((c for c in changes if c.get("name") == d["name"] and c.get("now") == d["now"]), None)
        d["decision"] = f"permitted: {permit['decision']}" if permit else "not permitted: a new freeze is needed"
    return {"schema": "ontokin.c284.freeze-check/1", "freeze_id": freeze["freeze_id"],
            "checked": "the checkout" if whole else "a copy of the frozen files",
            "not_computed": [] if whole else ["tools", "settings", "runner identities (they need the installed tools and the real checkout)"],
            "runner_admits_every_scored_variant": None if admits is None else not any(admits.values()),
            "runner_comparisons": None if admits is None else len(admits),
            "files_frozen": len(freeze["files"]), "files_now": len(current), "permitted_changes_listed": len(changes),
            "differences": differences, "clean": not differences,
            "all_permitted": all(d["decision"].startswith("permitted") for d in differences)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("mode", choices=("build", "check"))
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--freeze", type=Path, default=SCOPE / "FREEZE.json")
    parser.add_argument("--changes", type=Path, default=SCOPE / "FREEZE-CHANGES.json")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    if args.mode == "build":
        record = build()
        args.freeze.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({"freeze_id": record["freeze_id"], "files": record["file_count"],
                          "untracked": record["repository"]["untracked_under_frozen_paths"],
                          "rule_equals_adopted": record["decision_rule"]["equals_the_adopted_text"],
                          "runner_limits_equal_the_plan": record["settings"]["runner_limits_equal_the_plan"]["value"],
                          "ontokin_unchanged_from_base": record["repository"]["ontokin_unchanged_from_base"]}, indent=1))
        return 0
    freeze = json.loads(args.freeze.read_text(encoding="utf-8"))
    changes = json.loads(args.changes.read_text(encoding="utf-8"))["permitted"] if args.changes.is_file() else []
    result = check(args.root, freeze, changes)
    text = json.dumps(result, indent=1, ensure_ascii=False)
    if args.root.resolve() != ROOT.resolve():
        text = text.replace(str(args.root.resolve()), "<copy>")
    if args.record:
        args.record.write_text(text + "\n", encoding="utf-8")
    print(text if len(text) < 6000 else json.dumps({k: result[k] for k in ("checked", "clean", "all_permitted")} | {
        "differences": [{k: d[k] for k in ("kind", "name", "what", "decision")} for d in result["differences"]]}, indent=1))
    return 0 if result["clean"] or result["all_permitted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
