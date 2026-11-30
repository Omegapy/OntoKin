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
import reconcile  # noqa: E402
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
                                     "routeManifestSha256": common.sha256((common.C273 / "blender_route" / "MANIFEST.json").read_bytes()),
                                     "confinement": _confinement()},
                  "ontokin": {"implementation": _implementation(OntoKinTools)}},
        "checks": {"oracleSha256": common.sha256((common.C255 / "oracle.py").read_bytes()),
                   "checksDigest": common.file_set_digest({p.name: common.sha256(p.read_bytes())
                                                           for p in sorted((common.SCOPE / "checks").glob("*.py"))})},
        "model": provider_config,
        "interpreter": interpreter(),
    }


CODE = ["docs/engineering/localized-repair-c274/runner", "docs/engineering/localized-repair-c274/checks",
        "docs/engineering/localized-repair-c274/inputs", "docs/engineering/localized-repair-c274/RUN-PLAN-AMENDMENT-1.json",
        "docs/engineering/localized-repair-c253/RUN-PLAN.json", "docs/engineering/localized-repair-c255",
        "docs/engineering/localized-repair-c272", "docs/engineering/localized-repair-c273/harness",
        "docs/engineering/localized-repair-c273/checks", "docs/engineering/localized-repair-c273/blender_route",
        "docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json", "ontokin", "pyproject.toml"]


def _confinement() -> dict:
    import confined_blender
    return confined_blender.identity()


def interpreter() -> dict:
    """The Python that runs the runner, the checks and the OntoKin service's child process (review 1, M5)."""
    import platform
    import sysconfig
    binary = Path(sys.executable).resolve()
    library = Path(sysconfig.get_config_var("LIBDIR") or "") / (sysconfig.get_config_var("LDLIBRARY") or "")
    framework = Path(sys.base_prefix) / "Python"                       # a framework build's shared library (review 2, N14)
    library = framework if framework.is_file() else library
    return {"implementation": platform.python_implementation(), "version": platform.python_version(),
            "binarySha256": common.sha256(binary.read_bytes()), "binaryBytes": binary.stat().st_size,
            "librarySha256": common.sha256(library.read_bytes()) if library.is_file() else None,
            "library": library.name if library.is_file() else None,
            "system": platform.system(), "release": platform.release(), "machine": platform.machine()}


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


RESULT_OVERHEAD_TOKENS = 100     # the client's wrapper of one tool result, generously


def upper_bound(plan: dict, attempts: int) -> dict:
    """An upper bound of what the run can consume on the cli method (review 1, M4; trial contract version 5, section 4).

    The limits are checked after each call, so one call can take an attempt past them. With the client's output
    capped per call at the attempt's output limit (CLAUDE_CODE_MAX_OUTPUT_TOKENS), an attempt's output stays below
    twice its limit. Its counted tokens stay below the limit plus one further call: that call's input repeats the
    conversation, which the limit bounds, plus the results of at most the attempt's tool calls, each at most
    MAX_RESPONSE bytes (a token is at least one byte) with the client's wrapper; its output is at most the cap.
    The expected use is far lower (WORKLOAD.md); this is the bound that the ceiling is compared against.
    """
    from workspace import MAX_RESPONSE
    lim = plan["limits"]
    tokens, output, calls = lim["inputPlusOutputTokensPerAttempt"], lim["outputTokensPerAttempt"], lim["toolCallsPerAttempt"]
    per_attempt = tokens + (tokens + calls * (MAX_RESPONSE + RESULT_OVERHEAD_TOKENS)) + output
    return {"countedTokens": attempts * per_attempt, "countedTokensPerAttempt": per_attempt,
            "outputTokens": attempts * 2 * output, "outputTokensPerAttempt": 2 * output, "attempts": attempts,
            "rule": "per attempt: limit + (limit + tool calls x (response bound + wrapper)) + output cap; output below twice its limit"}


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
    for key in ("runner", "plan", "inputs", "tools", "checks", "interpreter"):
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
    boundary = access_boundary.run(out / "access-boundary")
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


def _collector(out: Path, plan: dict, revision: str):
    blender = common.c273_harness("blender_env").default_blender(common.ROOT)
    c272_rebuild = common.load("c272_rebuild", common.C272 / "rebuild.py")
    env = out / "ontokin-rebuild-env"
    if env.exists():                      # a continued run prepares its own rebuild environment beside the first
        env = out / f"ontokin-rebuild-env-{int(time.time())}"
    prepared = c272_rebuild.prepare(env, revision)
    from confined_blender import ConfinedBlenderRoute
    route_build = ConfinedBlenderRoute(blender, timeout=float(plan["limits"]["toolWallSecondsPerCall"]))
    return blender, finalize.Collector(prepared, env, route_build, out / "blender-rebuilds")


def _state_path(out: Path) -> Path:
    return out / "run-state.json"


def _save_state(out: Path, state: dict) -> None:
    """Written after every change, so that an interrupted run can be reconciled from it (review 1, M6)."""
    tmp = out / "run-state.json.tmp"
    tmp.write_text(json.dumps(state, indent=1, default=str))
    tmp.replace(_state_path(out))
    (out / "labels.json").write_text(json.dumps({s["opaqueId"]: {k: s[k] for k in ("routeId", "caseId", "repetition")}
                                                 for s in state["slots"] if s.get("opaqueId")}, indent=1))


def _preflight_or_refuse(admission_path: str, provider_kind: str, out: Path, label: str):
    admission = json.loads(Path(admission_path).read_bytes())
    provider, kind = provider_for(provider_kind, out)
    started = time.monotonic()
    check = preflight(admission, provider, kind, out / label)
    (out / f"{label}.json").write_text(json.dumps({k: v for k, v in check.items()}, indent=1, default=str))
    return admission, provider, kind, check, time.monotonic() - started


def _run_slots(out: Path, state: dict, provider, kind: str, check: dict) -> None:
    plan = limits.plan_in_force()
    identity = {"revision": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"), "clean": True}
    blender, collector = _collector(out, plan, identity["revision"])
    tool_identity = check["measured"]["tools"]
    for slot in state["slots"]:
        if slot.get("state") is not None:
            continue
        route, case = slot["routeId"], slot["caseId"]
        opaque = attempt.new_opaque()
        slot.update({"opaqueId": opaque, "state": "started", "runner": identity})
        _save_state(out, state)
        if kind == "fake":
            provider = FakeProvider({opaque: frozen_edit_script(route, case)})
        spec = attempt.AttemptSpec(route, case, slot["repetition"], out / "attempts" / opaque, provider, plan, identity,
                                   tool_identity, blender=blender, opaque_id=opaque, collector=collector)
        t0 = time.monotonic()
        result = attempt.run_attempt(spec)
        slot.update({"state": "finished", "terminal": result["terminal"]["cause"], "chainOk": result["chain"]["ok"],
                     "seconds": round(time.monotonic() - t0, 1)})
        _save_state(out, state)
        print(f"{slot['n']:2d}/36 {route:15s} {case} rep {slot['repetition']}: {result['terminal']['cause']}", flush=True)


def _reconcile_slots(out: Path, state: dict) -> list[dict]:
    """Every started attempt without its terminal entry is reconciled; a collector cut off is finished."""
    done = []
    plan = limits.plan_in_force()
    collector = None
    for slot in state["slots"]:
        if slot.get("state") != "started":
            continue
        adir = out / "attempts" / slot["opaqueId"]
        found = {"opaqueId": slot["opaqueId"], "n": slot["n"]}
        lines = (adir / "attempt.jsonl").read_bytes().splitlines() if (adir / "attempt.jsonl").exists() else []
        if not any(json.loads(line).get("kind") == "attempt-start" for line in lines if line.strip()):
            # Interrupted before its attempt-start entry, during the route's setup: no request was sent and the attempt's
            # clock had not started, so it never started. Its directory is kept as found; the slot runs again under a new
            # identifier (review 2, M7).
            state.setdefault("abandoned", []).append({"n": slot["n"], "opaqueId": slot["opaqueId"], "recordLines": len(lines),
                                                       "reason": "interrupted during setup, before the attempt-start entry"})
            slot.update({"state": None, "opaqueId": None})
            found["result"] = "never started: interrupted during setup; the slot is free"
        else:
            found["reconciled"] = reconcile.reconcile_unfinished(adir)
            if collector is None:
                _, collector = _collector(out, plan, git("rev-parse", "HEAD"))
            found["collector"] = reconcile.finish_collection(adir, collector)
            entries = [json.loads(l) for l in (adir / "attempt.jsonl").read_bytes().splitlines()]
            terminal = next(e["body"] for e in entries if e["kind"] == "terminal")
            slot.update({"state": "finished", "terminal": terminal["cause"], "chainOk": True, "seconds": None,
                         "reconciled": True})
        done.append(found)
    state.setdefault("reconciliations", []).append({"at": common.utc_now(), "slots": done})
    _save_state(out, state)
    return done


def _finish(out: Path, state: dict, admission_path: str, kind: str, check: dict, preflight_s: float) -> dict:
    labels = {s["opaqueId"]: {k: s[k] for k in ("routeId", "caseId", "repetition")} for s in state["slots"] if s.get("opaqueId")}
    rows = [dict(s) for s in state["slots"] if s.get("state") == "finished"]
    outcomes = common.load("c274_checks_outcomes", common.SCOPE / "checks" / "outcomes.py", common.SCOPE / "checks")
    judgments = []
    for row in rows:                       # judged under opaque identifiers only; labels are joined in summarize()
        judgment = outcomes.judge_attempt(out / "attempts" / row["opaqueId"], common.ROOT)
        judgments.append(judgment)
        (out / "attempts" / row["opaqueId"] / "judgment.json").write_text(json.dumps(judgment, indent=1, default=str))
    summary = outcomes.summarize(judgments, labels)      # component scores are locked here, before the join below
    for row, judgment in zip(rows, judgments):
        row.update(attempt_states(row, judgment))
    not_run = [{**{k: s[k] for k in ("n", "routeId", "caseId", "repetition")}, "state": "not_run"}
               for s in state["slots"] if s.get("state") != "finished"]
    tables = {"schema": "ontokin.c274.trial-results/2", "kind": FAKE_NOTE if kind == "fake" else "measured run",
              "admission": {"path": str(admission_path), "sha256": common.sha256(Path(admission_path).read_bytes())},
              "runner": rows[0]["runner"] if rows else None, "preflightSeconds": round(preflight_s, 1),
              "preflight": check["checks"], "attempts": rows, "notRun": not_run,
              "byRouteAndCase": route_case_states(rows + not_run), "summary": summary,
              "reconciliations": state.get("reconciliations", []), "abandonedBeforeStart": state.get("abandoned", []),
              "complete": not not_run,
              "populationInterval": None,
              "populationIntervalReason": "one public assembly family; repetitions are not independent assemblies (RP analysis.uncertainty)"}
    (out / "results.json").write_text(json.dumps(tables, indent=1, default=str))
    return tables


def run(args) -> int:
    out = Path(args.out).resolve()   # relative paths are resolved once, here (review 1, M2)
    if out.exists():
        print("refused: the output directory must be new; a run never replaces another run's records")
        return 2
    out.mkdir(parents=True)
    admission, provider, kind, check, preflight_s = _preflight_or_refuse(args.admission, args.provider, out, "preflight")
    if check["problems"]:
        print(json.dumps({"refused": True, "problems": check["problems"]}, indent=1))
        return 3
    state = {"schema": "ontokin.c274.run-state/1", "kind": kind, "admission": str(args.admission),
             "slots": [{**slot, "state": None} for slot in schedule()]}
    _save_state(out, state)
    _run_slots(out, state, provider, kind, check)
    tables = _finish(out, state, args.admission, kind, check, preflight_s)
    print(json.dumps({"attempts": len(tables["attempts"]), "results": str(out / "results.json")}, indent=1))
    return 0


def reconcile_run(args) -> int:
    """An interrupted run: reconcile its cut-off attempt, judge what ran, and mark the rest not_run (review 1, M6)."""
    out = Path(args.out).resolve()
    state = json.loads(_state_path(out).read_bytes())
    found = _reconcile_slots(out, state)
    check = json.loads((out / "preflight.json").read_bytes())
    tables = _finish(out, state, state["admission"], state["kind"], check, 0.0)
    print(json.dumps({"reconciled": found, "finished": len(tables["attempts"]), "notRun": len(tables["notRun"]),
                      "results": str(out / "results.json")}, indent=1, default=str))
    return 0


def continue_run(args) -> int:
    """Continue an interrupted run: verify again, reconcile, run the slots not yet started, judge all (review 1, M6).

    An interrupted attempt keeps its record and its place in its denominator (trial contract, section 11); it is
    never run again by this command. A rerun of an attempt is the owner's decision under the run plan.
    """
    out = Path(args.out).resolve()
    state = json.loads(_state_path(out).read_bytes())
    if str(args.admission) != state["admission"] or args.provider != state["kind"]:
        print("refused: a run continues with its own admission record and provider")
        return 2
    label = f"preflight-continue-{len(state.get('reconciliations', [])) + 1}"
    admission, provider, kind, check, preflight_s = _preflight_or_refuse(args.admission, args.provider, out, label)
    if check["problems"]:
        print(json.dumps({"refused": True, "problems": check["problems"]}, indent=1))
        return 3
    _reconcile_slots(out, state)
    _run_slots(out, state, provider, kind, check)
    tables = _finish(out, state, args.admission, kind, check, preflight_s)
    print(json.dumps({"attempts": len(tables["attempts"]), "complete": tables["complete"],
                      "results": str(out / "results.json")}, indent=1))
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
    rc = sub.add_parser("reconcile", help="close an interrupted run: reconcile, judge what ran, mark the rest not_run")
    rc.add_argument("--out", required=True)
    c = sub.add_parser("continue", help="continue an interrupted run with its own admission record and provider")
    c.add_argument("--admission", required=True)
    c.add_argument("--provider", choices=["fake", "cli"], required=True)
    c.add_argument("--out", required=True)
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
    if args.command == "reconcile":
        return reconcile_run(args)
    if args.command == "continue":
        return continue_run(args)
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
