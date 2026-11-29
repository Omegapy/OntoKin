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


def preflight(admission: dict, provider, kind: str, out: Path) -> dict:
    problems = []
    if git("status", "--porcelain"):
        problems.append("the checkout has changes; a run needs a clean tree")
    admitted_revision = admission.get("admittedRevision")
    if not admitted_revision:
        problems.append("the admission record names no admitted revision")
    elif subprocess.run(["git", "merge-base", "--is-ancestor", admitted_revision, "HEAD"], cwd=common.ROOT).returncode != 0:
        problems.append("the admitted revision is not an ancestor of the checkout's head")
    measured = bindings(provider.configuration())
    for key in ("runner", "plan", "inputs", "tools", "checks"):
        if admission.get("bindings", {}).get(key) is None:
            problems.append(f"the admission record has no {key}")
        else:
            problems += compare(admission["bindings"][key], measured[key], key)
    if measured["tools"]["blender_python"]["executableSha256"] != measured["tools"]["blender_python"]["recordedExecutableSha256"]:
        problems.append("the Blender executable differs from C273's dependency record")
    admitted_model = admission.get("bindings", {}).get("model")
    if kind == "cli":
        if admission.get("decision") != "admitted":
            problems.append("the admission record does not admit the run")
        if not (admission.get("authorization") or {}).get("measuredRun"):
            problems.append("no authorization of the measured run is recorded (REQ-007)")
        problems += compare(admitted_model, measured["model"], "model")
    boundary = access_boundary.run(out / "preflight" / "access-boundary")
    if not boundary["passed"]:
        problems.append("the access-boundary tests did not pass")
    nulls = [k for k, v in (admission.get("model") or {}).items() if v is None and k not in admission.get("nullReasons", {})]
    if nulls:
        problems.append(f"null model fields without a recorded reason: {nulls}")
    return {"problems": problems, "measured": measured, "boundaryPassed": boundary["passed"]}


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
    prepared = c272_rebuild.prepare(out / "ontokin-rebuild-env", check["measured"]["runner"]["revision"])
    route_build = common.c273_harness("route").BlenderRoute(blender, timeout=float(plan["limits"]["toolWallSecondsPerCall"]))
    collector = finalize.Collector(prepared, out / "ontokin-rebuild-env", route_build, out / "blender-rebuilds")
    identity = {"revision": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"), "clean": True}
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
    summary = outcomes.summarize(judgments, labels)
    tables = {"schema": "ontokin.c274.trial-results/1", "kind": FAKE_NOTE if kind == "fake" else "measured run",
              "admission": {"path": str(args.admission), "sha256": common.sha256(Path(args.admission).read_bytes())},
              "runner": identity, "preflightSeconds": round(preflight_s, 1), "attempts": rows, "summary": summary,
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
