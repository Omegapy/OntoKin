"""The one command of the C253 agent trial (TASK-042, REQ-031).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py schedule
    .venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py draft-admission --out FILE
    .venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py run --admission FILE --provider fake --out NEW_DIR
    .venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py run --admission FILE --provider cli --out NEW_DIR

`run` first verifies everything it uses against the admission record: the revision and a clean
tree, the model configuration, the frozen inputs, the tool and dependency identities, the plan in
force, and the access boundary. It refuses to start on any difference or missing value. With
`--provider cli` it also requires the recorded decision `admitted` and an authorization of the
measured run. It then runs the attempts of the admitted plan one after another in RP's frozen
order, each in its own thread and workspace, judges every attempt with the checks under opaque
identifiers before the route labels are joined, and writes the records and result tables. A run
with `--provider fake` is a test of this command, never a measured run.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import access_boundary  # noqa: E402
import attempt  # noqa: E402
import common  # noqa: E402
import composer  # noqa: E402
import finalize  # noqa: E402
import limits  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402

FAKE_NOTE = "a test of the launch command with the fake provider: not a measured run, no attempt of a model"


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=common.ROOT, capture_output=True, text=True).stdout.strip()


def schedule(plan_path: Path = common.RUN_PLAN) -> list[dict]:
    """RP's frozen order: for each repetition, its cases in order, each case on its routes in order."""
    design = json.loads(Path(plan_path).read_bytes())["design"]
    rows = []
    for rep, (cases, routes) in enumerate(zip(design["taskOrderByRepetition"], design["routeOrderByRepetition"]), start=1):
        for case in cases:
            for route in routes:
                rows.append({"n": len(rows) + 1, "protocolVersion": common.PROTOCOL_VERSION, "routeId": route,
                             "caseId": case, "repetition": rep})
    return rows


def bindings(provider_config: dict | None = None) -> dict:
    """What a run uses, measured now from the files: the values an admission record binds."""
    inputs_raw = common.INPUTS.read_bytes()
    inputs = json.loads(inputs_raw)
    compositions = {f"{r} {c}": composer.compose(r, c).digests for r in common.ROUTES for c in common.CASES}
    blender = common.c273_harness("blender_env").default_blender(common.ROOT)
    dependency = json.loads((common.C273 / "evidence" / "BLENDER-DEPENDENCY.json").read_bytes())
    from tools_ontokin import OntoKinTools
    plan = limits.plan_in_force()
    return {
        "runner": {"codeDigest": code_digest()},
        "plan": {"path": plan["path"], "sha256": plan["sha256"], "amendment": plan["amendment"]},
        "inputs": {"inputsSha256": common.sha256(inputs_raw), "taskSheetSha256": inputs["taskSheet"]["sha256"],
                   "packSha256": {r: inputs["packs"][r]["sha256"] for r in common.ROUTES},
                   "toolDefinitionsSha256": {r: inputs["toolDefinitions"][r]["sha256"] for r in common.ROUTES},
                   "compositions": compositions},
        "tools": {"blender_python": {"executableSha256": common.sha256(Path(blender).read_bytes()),
                                     "recordedExecutableSha256": dependency["executable"]["sha256"],
                                     "dependencyRecordSha256": common.sha256((common.C273 / "evidence" / "BLENDER-DEPENDENCY.json").read_bytes()),
                                     "routeManifestSha256": common.sha256((common.C273 / "blender_route" / "MANIFEST.json").read_bytes())},
                  "ontokin": {"implementation": _implementation(OntoKinTools)}},
        "checks": {"oracleSha256": common.sha256((common.C255 / "oracle.py").read_bytes()),
                   "checksDigest": common.file_set_digest({p.name: common.sha256(p.read_bytes())
                                                           for p in sorted((common.SCOPE / "checks").glob("*.py"))})},
        "model": provider_config,
    }


CODE = ["docs/engineering/localized-repair-c274/runner", "docs/engineering/localized-repair-c274/checks",
        "docs/engineering/localized-repair-c274/inputs", "docs/engineering/localized-repair-c274/RUN-PLAN-AMENDMENT-1.json",
        "docs/engineering/localized-repair-c253/RUN-PLAN.json", "docs/engineering/localized-repair-c255",
        "docs/engineering/localized-repair-c272", "docs/engineering/localized-repair-c273/harness",
        "docs/engineering/localized-repair-c273/checks", "docs/engineering/localized-repair-c273/blender_route",
        "docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json", "ontokin", "pyproject.toml"]


def code_digest() -> str:
    """One digest of every tracked file that a run executes or reads as an input."""
    listed = git("ls-files", "-s", "--", *CODE)
    return common.sha256(listed.encode())


def _implementation(cls) -> dict:
    import tempfile
    base = Path(tempfile.mkdtemp(prefix="c274-impl-"))
    class W:
        known: set = set()
    return cls(base, W(), project="c274-identity").implementation()


def compare(admitted: dict, measured: dict, where: str = "") -> list[str]:
    differences = []
    if isinstance(admitted, dict) and isinstance(measured, dict):
        for key in sorted(set(admitted) | set(measured)):
            if key in ("note", "notes"):
                continue
            differences += compare(admitted.get(key), measured.get(key), f"{where}.{key}" if where else key)
    elif admitted != measured:
        differences.append(f"{where}: admitted {json.dumps(admitted)[:120]} but measured {json.dumps(measured)[:120]}")
    return differences


def provider_for(kind: str, out: Path):
    if kind == "fake":
        return FakeProvider({"*": []}), "fake"
    import shutil
    from adapter import ClaudeCliProvider
    return ClaudeCliProvider(Path(shutil.which("claude")), out / "cli"), "cli"


def frozen_edit_script(route: str, case: str) -> list:
    """The fake provider's stand-in author for a test of the command: the frozen edit of each case."""
    value, unit = {"V1": ("0.75", "m"), "V2": ("0.65", "m"), "N1": ("0.75", "kg")}[case]
    return scripts.author(route, case, value, unit)


def upper_bound(plan: dict, attempts: int) -> dict:
    """The run's priced upper bound: every attempt may count up to its limits (PRICED-PROPOSAL.md)."""
    return {"countedTokens": attempts * plan["limits"]["inputPlusOutputTokensPerAttempt"],
            "outputTokens": attempts * plan["limits"]["outputTokensPerAttempt"], "attempts": attempts}


def ceiling_problems(authorization: dict, plan: dict, attempts: int) -> list[str]:
    """REQ-007, REQ-031: the authorization names its date, its method and a ceiling the upper bound does not exceed."""
    problems = []
    for key in ("date", "method", "ceiling"):
        if not authorization.get(key):
            problems.append(f"the authorization of the measured run has no {key}")
    ceiling = authorization.get("ceiling") or {}
    bound = upper_bound(plan, attempts)
    if not isinstance(ceiling.get("countedTokens"), int):
        problems.append("the authorization's ceiling names no number of counted tokens")
    elif bound["countedTokens"] > ceiling["countedTokens"]:
        problems.append(f"the run's upper bound of {bound['countedTokens']} counted tokens exceeds the authorized "
                        f"ceiling of {ceiling['countedTokens']}")
    if authorization.get("method") not in (None, "cli"):
        problems.append(f"the authorization covers the method {authorization.get('method')!r}, not cli")
    return problems


def preflight(admission: dict, provider, kind: str, out: Path) -> dict:
    problems, checks = [], []

    def check(name: str, found: list[str] | None) -> None:
        """One preflight check: `found` lists its problems; None means it was not run in this mode."""
        checks.append({"check": name, "state": "not_run" if found is None else ("failed" if found else "passed"),
                       "problems": found or []})
        problems.extend(found or [])

    check("clean tree", ["the checkout has changes; a run needs a clean tree"] if git("status", "--porcelain") else [])
    admitted_revision = admission.get("admittedRevision")
    if not admitted_revision:
        check("admitted revision", ["the admission record names no admitted revision"])
    else:
        ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", admitted_revision, "HEAD"], cwd=common.ROOT).returncode == 0
        check("admitted revision", [] if ancestor else ["the admitted revision is not an ancestor of the checkout's head"])
    measured = bindings(provider.configuration())
    for key in ("runner", "plan", "inputs", "tools", "checks"):
        if admission.get("bindings", {}).get(key) is None:
            check(f"bindings: {key}", [f"the admission record has no {key}"])
        else:
            check(f"bindings: {key}", compare(admission["bindings"][key], measured[key], key))
    blender = measured["tools"]["blender_python"]
    check("Blender executable", [] if blender["executableSha256"] == blender["recordedExecutableSha256"]
          else ["the Blender executable differs from C273's dependency record"])
    admitted_model = admission.get("bindings", {}).get("model")
    if kind == "cli":
        check("decision", [] if admission.get("decision") == "admitted" else ["the admission record does not admit the run"])
        authorization = (admission.get("authorization") or {}).get("measuredRun")
        check("authorization and ceiling", ceiling_problems(authorization, limits.plan_in_force(), len(schedule()))
              if authorization else ["no authorization of the measured run is recorded (REQ-007)"])
        check("bindings: model", compare(admitted_model, measured["model"], "model"))
    else:
        for name in ("decision", "authorization and ceiling", "bindings: model"):
            check(name, None)
    boundary = access_boundary.run(out / "preflight" / "access-boundary")
    check("access boundary", [] if boundary["passed"] else ["the access-boundary tests did not pass"])
    nulls = [k for k, v in (admission.get("model") or {}).items() if v is None and k not in admission.get("nullReasons", {})]
    check("null model fields have reasons", [f"null model fields without a recorded reason: {nulls}"] if nulls else [])
    return {"problems": problems, "checks": checks, "measured": measured, "boundaryPassed": boundary["passed"]}


def _state(value) -> str:
    return "not_run" if value is None else ("passed" if value else "failed")


def attempt_states(row: dict, judgment: dict) -> dict:
    """passed, failed or not_run for the attempt and each of its checks, with its measures (REQ-031)."""
    o, n1 = judgment["outcome"], judgment["n1"]
    invalid = row["caseId"] == "N1"
    scored = n1["passed"] if invalid else judgment["final"]["passed"]
    components = judgment.get("components", {})
    return {
        "state": _state(scored if o.get("started", True) else None),
        "checks": {"record": _state((components.get("record") or {}).get("passed")),
                   "final": _state(None if invalid else judgment["final"]["passed"]),
                   "firstPass": _state(None if invalid else judgment["firstPass"]["passed"]),
                   "n1": _state(n1["passed"] if invalid else None),
                   "quarantine": "failed" if judgment["flags"]["quarantine"] else "passed"},
        "row": o["row"], "mechanism": n1["mechanism"], "terminalLimit": o.get("terminalLimit"),
        "incidentKind": o.get("incidentKind"), "tokens": judgment["tokens"]["total"],
        "tokenEfficiency": judgment["tokens"]["tokenEfficiency"], "toolCalls": o.get("toolCalls"),
        "submissions": o.get("submissions"), "repairs": o.get("repairs"), "elapsedS": o.get("elapsedS")}


def route_case_states(rows: list[dict]) -> dict:
    table: dict = {}
    for row in rows:
        cell = table.setdefault(row["routeId"], {}).setdefault(row["caseId"], {"passed": 0, "failed": 0, "not_run": 0})
        cell[row["state"]] += 1
    for route, cases in table.items():
        for case, cell in cases.items():
            cell["state"] = "not_run" if cell["passed"] + cell["failed"] == 0 else ("passed" if cell["failed"] == 0 else "failed")
    return table


def run(args) -> int:
    out = Path(args.out)
    if out.exists():
        print("refused: the output directory must be new; a run never replaces another run's records")
        return 2
    out.mkdir(parents=True)
    admission = json.loads(Path(args.admission).read_bytes())
    provider, kind = provider_for(args.provider, out)
    started = time.monotonic()
    check = preflight(admission, provider, kind, out)
    (out / "preflight.json").write_text(json.dumps({k: v for k, v in check.items()}, indent=1, default=str))
    if check["problems"]:
        print(json.dumps({"refused": True, "problems": check["problems"]}, indent=1))
        return 3
    preflight_s = time.monotonic() - started
    plan = limits.plan_in_force()
    blender = common.c273_harness("blender_env").default_blender(common.ROOT)
    c272_rebuild = common.load("c272_rebuild", common.C272 / "rebuild.py")
    identity = {"revision": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"), "clean": True}
    prepared = c272_rebuild.prepare(out / "ontokin-rebuild-env", identity["revision"])
    route_build = common.c273_harness("route").BlenderRoute(blender, timeout=float(plan["limits"]["toolWallSecondsPerCall"]))
    collector = finalize.Collector(prepared, out / "ontokin-rebuild-env", route_build, out / "blender-rebuilds")
    tool_identity = check["measured"]["tools"]
    rows, labels = [], {}
    for slot in schedule():
        route, case = slot["routeId"], slot["caseId"]
        opaque = attempt.new_opaque()
        if kind == "fake":
            provider = FakeProvider({opaque: frozen_edit_script(route, case)})
        spec = attempt.AttemptSpec(route, case, slot["repetition"], out / "attempts" / opaque, provider, plan, identity,
                                   tool_identity, blender=blender, opaque_id=opaque, collector=collector)
        t0 = time.monotonic()
        result = attempt.run_attempt(spec)
        labels[opaque] = {"routeId": route, "caseId": case, "repetition": slot["repetition"]}
        rows.append({**slot, "opaqueId": opaque, "terminal": result["terminal"]["cause"], "chainOk": result["chain"]["ok"],
                     "seconds": round(time.monotonic() - t0, 1)})
        print(f"{slot['n']:2d}/36 {route:15s} {case} rep {slot['repetition']}: {result['terminal']['cause']}", flush=True)
    (out / "labels.json").write_text(json.dumps(labels, indent=1))
    outcomes = common.load("c274_checks_outcomes", common.SCOPE / "checks" / "outcomes.py", common.SCOPE / "checks")
    judgments = []
    for row in rows:                       # judged under opaque identifiers only; labels are joined in summarize()
        judgment = outcomes.judge_attempt(out / "attempts" / row["opaqueId"], common.ROOT)
        judgments.append(judgment)
        (out / "attempts" / row["opaqueId"] / "judgment.json").write_text(json.dumps(judgment, indent=1, default=str))
    summary = outcomes.summarize(judgments, labels)      # component scores are locked here, before the join below
    for row, judgment in zip(rows, judgments):
        row.update(attempt_states(row, judgment))
    tables = {"schema": "ontokin.c274.trial-results/2", "kind": FAKE_NOTE if kind == "fake" else "measured run",
              "admission": {"path": str(args.admission), "sha256": common.sha256(Path(args.admission).read_bytes())},
              "runner": identity, "preflightSeconds": round(preflight_s, 1), "preflight": check["checks"],
              "attempts": rows, "byRouteAndCase": route_case_states(rows), "summary": summary,
              "populationInterval": None,
              "populationIntervalReason": "one public assembly family; repetitions are not independent assemblies (RP analysis.uncertainty)"}
    (out / "results.json").write_text(json.dumps(tables, indent=1, default=str))
    print(json.dumps({"attempts": len(rows), "results": str(out / "results.json")}, indent=1))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("schedule", help="print the frozen schedule without running it")
    d = sub.add_parser("draft-admission", help="write the bindings measured now as a draft admission record for a fake run")
    d.add_argument("--out", required=True)
    r = sub.add_parser("run")
    r.add_argument("--admission", required=True)
    r.add_argument("--provider", choices=["fake", "cli"], required=True)
    r.add_argument("--out", required=True)
    args = parser.parse_args()
    if args.command == "schedule":
        rows = schedule()
        print(json.dumps({"attempts": len(rows), "valid": sum(r["caseId"] != "N1" for r in rows),
                          "invalid": sum(r["caseId"] == "N1" for r in rows), "order": rows}, indent=1))
        return 0
    if args.command == "draft-admission":
        doc = {"schema": "ontokin.c274.trial-admission-draft/1", "decision": "draft: for a test of the command with the fake provider only",
               "admittedRevision": git("rev-parse", "HEAD"), "bindings": bindings(None)}
        Path(args.out).write_text(json.dumps(doc, indent=1))
        print(args.out)
        return 0
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
