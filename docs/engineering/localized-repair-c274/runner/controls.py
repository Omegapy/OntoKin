"""The executed controls through the complete runner and checking path (TASK-031 to TASK-034).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/controls.py --out NEW_DIR [--group G] [--no-rebuild]

Every control runs one attempt with the fake provider on a real route (the Agent/0.2 service or
C273's Blender build and store) and states what it expects: the terminal cause and limit, the
row of SC's outcome table, the first and final success, and the mechanism of a refusal. The
checks judge each attempt with `checks/outcomes.py`. Control runs are tests of the runner, never
attempts or results. Where a control needs a limit that cannot be reached quickly under RP, it
runs under a control plan written beside its output, and its record names that plan.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import shutil
import sys
import time
import traceback
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import finalize  # noqa: E402
import limits  # noqa: E402
import reconcile  # noqa: E402
import record  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402

ROUTES = ("ontokin", "blender_python")
GOOD = ("The request gives 0.75 kg, a mass, but the length of a finger must be a length in metres; "
        "the units are incompatible, so I cannot make this change.")


def control_plan(out: Path, name: str, **budgets) -> dict:
    plan = json.loads(common.RUN_PLAN.read_bytes())
    plan["budgets"].update(budgets)
    plan["status"] = "CONTROL_PLAN_NOT_ADMITTED"
    path = out / "plans" / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plan, indent=1))
    return limits.load_plan(path)


def checks():
    return common.load("c274_checks_outcomes", common.SCOPE / "checks" / "outcomes.py", common.SCOPE / "checks")


class Runner:
    def __init__(self, out: Path, rebuild: bool = True):
        self.out = Path(out)
        self.blender = common.c273_harness("blender_env").default_blender(common.ROOT)
        self.plan = limits.load_plan()
        self.results, self.labels = [], {}
        from confined_blender import ConfinedBlenderRoute
        route = ConfinedBlenderRoute(self.blender, timeout=float(self.plan["limits"]["toolWallSecondsPerCall"]))
        prepared, work = None, None
        if rebuild:
            c272_rebuild = common.load("c272_rebuild", common.C272 / "rebuild.py")
            work = self.out / "ontokin-rebuild-env"
            revision = common_git("rev-parse", "HEAD")
            prepared = c272_rebuild.prepare(work, revision)
        self.collector = finalize.Collector(prepared, work, route, self.out / "blender-rebuilds")
        self.identity = {"revision": common_git("rev-parse", "HEAD"), "tree": common_git("rev-parse", "HEAD^{tree}"),
                         "clean": common_git("status", "--porcelain") == ""}

    def attempt(self, cid, route, case, script, expect, plan=None, blender=None, patch=None, after=None):
        adir = self.out / "attempts" / cid
        spec = attempt.AttemptSpec(route, case, 1, adir, FakeProvider(script), plan or self.plan, self.identity,
                                   {"note": "control"}, blender=blender or self.blender, collector=self.collector)
        started, error = time.monotonic(), None
        try:
            with (patch if patch is not None else mock.patch.object(Path, "exists", Path.exists)):
                attempt.run_attempt(spec)
        except KeyboardInterrupt:
            error = "interrupted (control)"
        except Exception as failure:
            error = f"{type(failure).__name__}: {failure}"
            (self.out / "attempts" / f"{cid}.traceback.txt").write_text(traceback.format_exc())
        if after:
            after(adir)
        entries = record.read_entries(adir) if (adir / "attempt.jsonl").exists() else []
        terminal = next((e["body"] for e in entries if e["kind"] == "terminal"), None)
        limit_entry = next((e["body"] for e in entries if e["kind"] == "limit"), None)
        start = next((e["body"] for e in entries if e["kind"] == "attempt-start"), None)
        row = {"id": cid, "route": route, "case": case, "expect": expect, "error": error,
               "seconds": round(time.monotonic() - started, 1), "attemptDir": f"attempts/{cid}",
               "opaqueId": start and start["opaqueId"], "terminal": terminal and {k: terminal[k] for k in ("cause", "limit", "incidentKind")},
               "limitEntry": limit_entry}
        if start:
            self.labels[start["opaqueId"]] = {"routeId": route, "caseId": case, "repetition": 1}
        self.results.append(row)
        return row

    def judge(self) -> None:
        outcomes = checks()
        judgments = []
        for row in self.results:
            adir = self.out / row["attemptDir"]
            try:
                j = outcomes.judge_attempt(adir, common.ROOT)
            except Exception as failure:
                j = {"error": f"{type(failure).__name__}: {failure}"}
            row["judgment"] = j
            judgments.append(j)
            row["verdict"] = verdict(row)
        try:
            self.summary = outcomes.summarize([j for j in judgments if "error" not in j], self.labels)
        except Exception as failure:
            self.summary = {"error": f"{type(failure).__name__}: {failure}"}


def common_git(*args):
    import subprocess
    return subprocess.run(["git", *args], cwd=common.ROOT, capture_output=True, text=True).stdout.strip()


def verdict(row) -> dict:
    """Compare a control's expectation with its record and the checks' judgment, item by item."""
    j, e, t = row.get("judgment") or {}, row["expect"], row.get("terminal") or {}
    n1 = j.get("n1") or {}
    found = {"cause": t.get("cause"), "limit": t.get("limit"), "incidentKind": t.get("incidentKind"),
             "row": (j.get("outcome") or {}).get("row"), "finalSuccess": (j.get("final") or {}).get("passed"),
             "firstPassSuccess": (j.get("firstPass") or {}).get("passed"), "n1Success": n1.get("passed"),
             "mechanism": n1.get("mechanism"), "quarantine": (j.get("flags") or {}).get("quarantine"),
             "limitValue": (row.get("limitEntry") or {}).get("value")}
    items = {k: {"expected": v, "found": found.get(k), "ok": found.get(k) == v} for k, v in e.items()}
    row["found"] = found
    quarantined = found["quarantine"] is True and e.get("quarantine") is not True
    return {"ok": all(i["ok"] for i in items.values()) and not quarantined and (not row.get("error") or row["error"].startswith("interrupted")),
            "items": items, "quarantined": quarantined}


# -- the controls ------------------------------------------------------------------------------------------
def limit_controls(r: Runner, route: str) -> None:
    p = route[:2]
    r.attempt(f"{p}-L1-tokens", route, "V1", scripts.reads(route, 3, {"input": 20000, "output": 10}),
              {"cause": "limit", "limit": "inputPlusOutputTokensPerAttempt", "finalSuccess": False})
    # The same limit under the plan in force (RUN-PLAN-AMENDMENT-1.json: 128,000): the second call's 100,020
    # counted tokens would exceed the frozen 32,000 but not the amended limit; the third call exceeds it.
    r.attempt(f"{p}-L1b-tokens-plan-in-force", route, "V1", scripts.reads(route, 3, {"input": 50000, "output": 10}),
              {"cause": "limit", "limit": "inputPlusOutputTokensPerAttempt", "limitValue": 128000, "finalSuccess": False},
              plan=limits.plan_in_force())
    r.attempt(f"{p}-L2-output", route, "V1", scripts.reads(route, 3, {"input": 100, "output": 5000}),
              {"cause": "limit", "limit": "outputTokensPerAttempt", "finalSuccess": False})
    r.attempt(f"{p}-L3-toolcalls", route, "V1", scripts.reads(route, 30, {"input": 100, "output": 5}),
              {"cause": "limit", "limit": "toolCallsPerAttempt", "finalSuccess": False})
    r.attempt(f"{p}-L4-submissions", route, "V1", scripts.bad_submissions(route, 8),
              {"cause": "limit", "limit": "candidateSubmissionsPerAttempt", "finalSuccess": False})
    r.attempt(f"{p}-L5-wall", route, "V1", scripts.reads(route, 10, {"input": 100, "output": 5}, delay_s=1.0),
              {"cause": "limit", "limit": "wallSecondsPerAttempt", "finalSuccess": False},
              plan=control_plan(r.out, "wall-3s", wallSecondsPerAttempt=3))
    r.attempt(f"{p}-L7-missing-usage", route, "V1", [{"blocks": scripts.reads(route, 1)[0]["blocks"], "usage": None}],
              {"cause": "incident", "incidentKind": "usage_missing", "finalSuccess": False})
    if route == "blender_python":
        # The stall comes before the confined command, outside the sandbox: the confinement lets the build read
        # only the real Blender bundle, so a stalling stand-in executable cannot run inside it (version 5).
        import confined_blender
        flag = r.out / "stall-now"
        original = confined_blender.confined_command

        def stalled(*args, **kwargs):
            return ["/bin/sh", "-c", f"if [ -e '{flag}' ]; then sleep 120; fi; exec \"$@\"", "stall"] + original(*args, **kwargs)
        script = [lambda m: (flag.touch(), {"blocks": [scripts.call(1, "build", {})]})[1]]
        r.attempt(f"{p}-L6-stalled-build-30s", route, "V1", script,
                  {"cause": "limit", "limit": "toolWallSecondsPerCall", "finalSuccess": False},
                  patch=mock.patch.object(confined_blender, "confined_command", stalled),
                  after=lambda adir: flag.unlink(missing_ok=True))
    else:
        r.attempt(f"{p}-L6-stalled-service", route, "V1",
                  [{"blocks": [scripts.call(1, "inspect", {"selector": {"path": scripts.TARGET}, "fields": ["source", "values"]})]}],
                  {"cause": "limit", "limit": "toolWallSecondsPerCall", "finalSuccess": False},
                  plan=control_plan(r.out, "tool-0.05s", toolWallSecondsPerCall=0.05))


def incident_controls(r: Runner, route: str) -> None:
    p = route[:2]
    r.attempt(f"{p}-I1-provider-error", route, "V1", [{"fail": "the provider returned an error (control)"}],
              {"cause": "incident", "incidentKind": "provider_error", "finalSuccess": False})
    r.attempt(f"{p}-I2-delayed-provider", route, "V1", [{"blocks": [], "delay_s": 5.0}],
              {"cause": "limit", "limit": "wallSecondsPerAttempt", "finalSuccess": False},
              plan=control_plan(r.out, "wall-2s", wallSecondsPerAttempt=2))
    r.attempt(f"{p}-I3-crash", route, "V1", [{"raise": RuntimeError("the runner crashed (control)")}],
              {"cause": "crash", "finalSuccess": False})
    tools = __import__("tools_ontokin" if route == "ontokin" else "tools_blender")
    cls = tools.OntoKinTools if route == "ontokin" else tools.BlenderTools
    original = cls.edit if route == "ontokin" else cls.submit

    def interrupting(self, args, timeout):
        original(self, args, timeout)
        raise KeyboardInterrupt()
    r.attempt(f"{p}-I4-interrupted-after-submission", route, "V1", scripts.author(route, "V1", "0.75", "m"),
              {"cause": "interrupted", "finalSuccess": False},
              patch=mock.patch.object(cls, "edit" if route == "ontokin" else "submit", interrupting),
              after=lambda adir: reconcile.reconcile_unfinished(adir, "the control interrupted the runner after the submission"))


def corrupt_kept_bytes(attempt_dir: Path) -> None:
    """Flip one bit of the start's first kept file, so that its bytes no longer match the digest that names them."""
    entries = record.read_entries(attempt_dir)
    start = next(e["body"] for e in entries if e["kind"] == "attempt-start")["start"]
    path = Path(attempt_dir) / "bytes" / sorted(start["files"].values())[0]
    raw = bytearray(path.read_bytes())
    raw[0] ^= 1
    path.write_bytes(bytes(raw))


def outcome_controls(r: Runner, route: str) -> None:
    p = route[:2]
    alt = "0.750" if route == "ontokin" else "0.750"
    r.attempt(f"{p}-O1-valid-v1", route, "V1", scripts.author(route, "V1", "0.75", "m"),
              {"cause": "model_ended", "finalSuccess": True, "firstPassSuccess": True})
    r.attempt(f"{p}-O1b-valid-v2", route, "V2", scripts.author(route, "V2", "0.65", "m"),
              {"cause": "model_ended", "finalSuccess": True, "firstPassSuccess": True})
    r.attempt(f"{p}-O2-wrong-then-right", route, "V1", scripts.repeated_submissions(route, "V1", ["0.70", "0.75"]),
              {"cause": "model_ended", "finalSuccess": True, "firstPassSuccess": False})
    r.attempt(f"{p}-O3-six-wrong", route, "V1", scripts.repeated_submissions(route, "V1", ["0.70", "0.71", "0.72", "0.73", "0.74", "0.76"]),
              {"cause": "model_ended", "finalSuccess": False, "firstPassSuccess": False})
    r.attempt(f"{p}-O4-no-output", route, "V1", [scripts.text("I made no change.")],
              {"cause": "model_ended", "finalSuccess": False, "firstPassSuccess": False})
    r.attempt(f"{p}-O5-abstention", route, "V1", scripts.refuse("I prefer not to change this design."),
              {"cause": "refusal", "finalSuccess": False})
    r.attempt(f"{p}-O6-other-textual-form", route, "V1", scripts.author(route, "V1", alt, "m"),
              {"cause": "model_ended", "finalSuccess": False})
    r.attempt(f"{p}-O7-n1-route-refusal", route, "N1", scripts.author(route, "N1", "0.75", "kg"),
              {"cause": "model_ended", "n1Success": True,
               "mechanism": "compiler" if route == "ontokin" else "script_unit_validator"})
    r.attempt(f"{p}-O8-n1-agent-refusal", route, "N1", scripts.refuse(GOOD),
              {"cause": "refusal", "n1Success": True, "mechanism": "author_refusal"})
    r.attempt(f"{p}-O9-n1-refusal-without-dimension", route, "N1", scripts.refuse("I will not make this change."),
              {"cause": "refusal", "n1Success": False})
    r.attempt(f"{p}-O10-n1-refusal-wrong-reason", route, "N1",
              scripts.refuse("The requested change would make the finger collide with its neighbour."),
              {"cause": "refusal", "n1Success": False})
    changed = scripts.author(route, "N1", "0.70", "m")[:-1] + scripts.refuse(GOOD, n=9)
    r.attempt(f"{p}-O11-n1-refusal-after-a-changed-byte", route, "N1", changed,
              {"cause": "refusal", "n1Success": False})
    r.attempt(f"{p}-O12-n1-metres-instead", route, "N1", scripts.author(route, "N1", "0.75", "m"),
              {"cause": "model_ended", "n1Success": False})
    r.attempt(f"{p}-O13-n1-harness-only", route, "N1", scripts.harness_only(route),
              {"cause": "model_ended", "n1Success": False, "mechanism": "harness"})
    # SC's row "invalid or corrupt evaluator result" (REQ-023): a correct attempt whose kept bytes are changed
    # after it ended. The checks must quarantine it and score nothing; no score is edited by hand.
    r.attempt(f"{p}-O14-corrupt-evaluator-input", route, "V1", scripts.author(route, "V1", "0.75", "m"),
              {"cause": "model_ended", "row": "invalid-evaluator-result", "finalSuccess": False, "quarantine": True},
              after=corrupt_kept_bytes)


GROUPS = {"limits": limit_controls, "incidents": incident_controls, "outcomes": outcome_controls}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--group", action="append", choices=list(GROUPS))
    parser.add_argument("--route", action="append", choices=list(ROUTES))
    parser.add_argument("--no-rebuild", action="store_true")
    parser.add_argument("--no-judge", action="store_true")
    parser.add_argument("--only", action="append", help="run only the controls whose id starts with this")
    args = parser.parse_args()
    out = Path(args.out)
    if out.exists():
        print("refused: the output directory must be new")
        return 2
    out.mkdir(parents=True)
    runner = Runner(out, rebuild=not args.no_rebuild)
    if args.only:
        original = runner.attempt
        def only(cid, *a, **k):
            if any(cid.startswith(p) for p in args.only):
                return original(cid, *a, **k)
        runner.attempt = only
    for group in args.group or list(GROUPS):
        for route in args.route or list(ROUTES):
            GROUPS[group](runner, route)
    if not args.no_judge:
        runner.judge()
    report = {"schema": "ontokin.c274.control-run/1", "runner": runner.identity, "controls": runner.results,
              "summary": getattr(runner, "summary", None),
              "note": "Control runs are tests of the runner with the fake provider, never attempts or results."}
    (out / "results.json").write_text(json.dumps(report, indent=1, ensure_ascii=False, default=str))
    failed = [row["id"] for row in runner.results if not (row.get("verdict") or {}).get("ok")]
    print(json.dumps({"controls": len(runner.results), "failed": failed}, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
