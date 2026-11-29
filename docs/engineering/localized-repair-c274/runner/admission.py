"""Write the trial admission record beside the unchanged run plan (TASK-044, REQ-032).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/admission.py --schedule-run RUN_DIR_OR_SUMMARY --out TRIAL-ADMISSION.json

It fills every field that RUN-PLAN.json leaves null for the two-route run, binds every input to
an exact version (the launch command's own `bindings()`), answers each blocking requirement of
`executionAdmission`, and states one decision with its limits. Admission starts no attempt.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402
import limits  # noqa: E402
import qualify_trial  # noqa: E402


EVIDENCE = HERE.parent / "evidence"


def _json(path: Path):
    try:
        return json.loads(path.read_bytes())
    except (OSError, ValueError):
        return None


def measured_readers(recorded: dict) -> dict:
    """The reader's identity measured at this revision, file by file, beside C273's recorded identity."""
    measured = {path: common.sha256((common.ROOT / path).read_bytes()) for path in sorted(recorded)}
    return {"files": measured, "equalToC273": measured == recorded,
            "c273": "docs/engineering/localized-repair-c273/ADMISSION.json"}


def blocking_states(schedule: dict) -> list[dict]:
    """Each blocking requirement's state from the committed evidence: met, partly met or unmet, with a note."""
    controls = _json(EVIDENCE / "controls" / "RUNNER-CONTROLS.json") or {}
    parity = _json(EVIDENCE / "controls" / "PARITY-THROUGH-RUNNER.json") or {}
    access = _json(EVIDENCE / "controls" / "ACCESS-BOUNDARY.json") or {}
    package = _json(EVIDENCE / "c273-package" / "PACKAGE-RUN.json") or {}
    boundary = _json(HERE.parent / "checks" / "results" / "boundary-controls.json") or {}
    toy = _json(EVIDENCE / "toy-task" / "TOY-TASK.json")
    controls_ok = bool(controls.get("controls")) and all(c.get("passed") for c in controls["controls"])
    parity_ok = bool(parity.get("controls")) and all(c.get("passed") for c in parity["controls"])
    attempts = schedule.get("attempts") or []
    schedule_ok = len(attempts) == 36 and all(a.get("state") in ("passed", "failed") for a in attempts)
    preflight = {c["check"]: c["state"] for c in schedule.get("preflight") or []}
    oracle = controls_ok and parity_ok and package.get("passed") is True and boundary.get("allPassed") is True
    return [
        {"state": "partly met" if oracle else "unmet",
         "note": ("for this family and this host; every positive, adversarial, parity and boundary control passed and C273's "
                  "package passed again, but on the OntoKin route the time tolerance is not observable apart (limits)") if oracle
                 else "a control, the package or a boundary control did not pass",
         "evidence": ["CONTROLS.md", "evidence/controls/", "evidence/c273-package/", "checks/results/boundary-controls.json"]},
        {"state": "met" if controls_ok and schedule_ok and access.get("passed") else "unmet",
         "note": "for this family and this host; the runner has run no measured attempt",
         "evidence": ["runner/", "evidence/controls/", "evidence/schedule-run/"]},
        {"state": "met" if toy and (common.SCOPE / "RUN-PLAN-AMENDMENT-1.json").exists() else "unmet",
         "note": "under RUN-PLAN-AMENDMENT-1.json, with the limits below",
         "evidence": ["EXECUTION-CONTRACT.md", "evidence/toy-task/TOY-TASK.json", "RUN-PLAN-AMENDMENT-1.json"]},
        {"state": "met" if preflight.get("Blender executable") == "passed" else "unmet", "note": "for this host",
         "evidence": ["../localized-repair-c273/evidence/BLENDER-DEPENDENCY.json", "evidence/schedule-run/ (preflight)"]},
        {"state": "met" if preflight.get("bindings: inputs") == "passed" else "unmet",
         "note": "the equivalence of the packs is judged by the independent review",
         "evidence": ["inputs/INPUTS.json", "this record's routeInputs and routeRoster"]},
        {"state": "unmet", "note": "it blocks an advantage study only, not this qualification", "evidence": []}]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--schedule-run", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    from adapter import ClaudeCliProvider
    provider = ClaudeCliProvider(Path(shutil.which("claude")), Path("/tmp"))
    configuration = provider.configuration()
    bindings = qualify_trial.bindings(configuration)
    rp = json.loads(common.RUN_PLAN.read_bytes())
    c273 = json.loads((common.C273 / "ADMISSION.json").read_bytes())
    plan = limits.plan_in_force()
    inputs = json.loads(common.INPUTS.read_bytes())
    source = Path(args.schedule_run)
    schedule = json.loads((source / "results.json" if source.is_dir() else source).read_bytes())
    admitted_revision = qualify_trial.git("rev-parse", "HEAD")
    admitted_tree = qualify_trial.git("rev-parse", "HEAD^{tree}")
    states = blocking_states(schedule)
    readers = {route: measured_readers(c273["routes"][route]["artifactReaderIdentity"]) for route in ("ontokin", "blender_python")}
    doc = {
        "schema": "ontokin.c274.trial-admission/1",
        "beside": {"runPlan": {"path": "docs/engineering/localized-repair-c253/RUN-PLAN.json",
                               "sha256": common.sha256(common.RUN_PLAN.read_bytes()), "unchanged": True},
                   "c273Admission": {"path": "docs/engineering/localized-repair-c273/ADMISSION.json",
                                     "sha256": common.sha256((common.C273 / "ADMISSION.json").read_bytes()), "unchanged": True}},
        "admittedRevision": admitted_revision,
        "admittedTree": admitted_tree,
        "reviewedRevision": None,
        "reviewedRevisionNote": "Filled by a records-only commit after the independent review (REQ-033) confirms the candidate",
        "decision": "admitted",
        "decisionStatement": ("Admitted for the two-route qualification of C253's cases V1, V2 and N1 on the one public, previously used "
                              "keyed-rack family, on the owner's Mac, with claude-opus-5-5 reached through Claude Code on the owner's "
                              "subscription, under RUN-PLAN.json with RUN-PLAN-AMENDMENT-1.json, subject to the independent review "
                              "of this candidate. Admission starts no attempt."),
        "planInForce": {"runPlan": plan["path"], "runPlanSha256": plan["sha256"], "amendment": plan["amendment"],
                        "limits": plan["limits"], "carried": plan["carried"]},
        "model": {"provider": f"Anthropic, reached through the Claude Code client (claude {configuration['clientVersion']}) on the owner's subscription",
                  "immutableSnapshotId": configuration["model"],
                  "servingFingerprint": None,
                  "reasoningSetting": {"effort": configuration["effort"], "thinking": "adaptive, always on for this model; display set by the client to 'updates'"},
                  "temperature": None, "topP": None, "seed": None,
                  "configuration": configuration, "configurationSha256": common.sha256(common.canonical(configuration)),
                  "singleModelForAllRoutes": True, "freshContextPerAttempt": True},
        "nullReasons": {"servingFingerprint": "not returned on this method (EXECUTION-FACTS.md)",
                        "temperature": "not settable on this method; amended to 'not settable' (RUN-PLAN-AMENDMENT-1.json)",
                        "topP": "not settable on this method; amended to 'not settable'",
                        "seed": "unsupported on this method; RP's seedPolicy forbids inventing one"},
        "routeInputs": {
            "neutralTaskSheetSha256": inputs["taskSheet"]["sha256"],
            "syntaxReferencePackSha256": {"ontokin": inputs["packs"]["ontokin"]["sha256"],
                                          "blender_python": inputs["packs"]["blender_python"]["sha256"], "openusd_native": None},
            "toolDefinitionsSha256": {r: inputs["toolDefinitions"][r]["sha256"] for r in common.ROUTES},
            "equivalentStartingSourceSha256": {"ontokin": c273["routes"]["ontokin"]["equivalentStartingSourceSha256"],
                                               "blender_python": c273["routes"]["blender_python"]["equivalentStartingSourceSha256"],
                                               "openusd_native": None},
            "startingWorkspaces": inputs["startingDesigns"],
            "toolsAndDependencyClosure": {"ontokin": {"implementation": bindings["tools"]["ontokin"]["implementation"],
                                                      "rebuild": "C272's clean rebuild from the run's revision, installed alone as a wheel"},
                                          "blender_python": bindings["tools"]["blender_python"], "openusd_native": None},
            "artifactReaderIdentity": {"ontokin": readers["ontokin"], "blender_python": readers["blender_python"],
                                       "trialChecks": bindings["checks"], "openusd_native": None}},
        "routeRoster": {"qualifiedRoutes": ["ontokin", "blender_python"],
                        "openusd_native": "unavailable and unqualified for this run; OpenUSD tools exist on the owner's Mac (OPENUSD-INVENTORY.json) but no route is assessed"},
        "bindings": bindings,
        "blockingRequirementStates": "each state is met, partly met or unmet; its note narrows it",
        "blockingRequirements": [dict(requirement=rp["executionAdmission"]["blockingRequirements"][i], **states[i]) for i in range(6)],
        "scheduleTest": {"run": "evidence/schedule-run/", "kind": schedule["kind"], "attempts": len(schedule["attempts"]),
                         "revision": schedule["runner"]["revision"],
                         "states": sorted({a["state"] for a in schedule["attempts"]})},
        "authorization": {"measuredRun": None,
                          "note": "Not given in this scope. The launch command refuses a run with --provider cli until the owner's authorization of the measured run is recorded here, with the following scope's selection."},
        "limits": [
            "One public, previously used assembly family, three cases; no advantage claim is eligible (RP population).",
            "Seven sampled times; different exporters on the two routes, so a difference is a result of the complete workflows.",
            "A deterministic balanced order; order effects are a limitation.",
            "The client adds to every thread two system lines, an environment message and, on the subscription, the account's email address; isolation from the account identity is not established (EXECUTION-CONTRACT.md).",
            "Sampling settings cannot be set; the model samples with its defaults, and nothing implies that two executions are identical.",
            "No serving fingerprint: the serving infrastructure behind the fixed model ID can change between attempts.",
            "The client is started with its output per call capped at the attempt's output limit (CLAUDE_CODE_MAX_OUTPUT_TOKENS; it sends max_tokens 8,000), and the runner enforces the limits after each call.",
            "The frozen literal form is scored: a correct change written in another form fails (D09).",
            "Model output and thinking per call on the task are not measured before the run.",
            "The exact bytes that the client sends to the provider in a real run stay inside the client; what it adds was established once, by the capture on a local recorder, and isolation holds only as far as that capture shows (EXECUTION-CONTRACT.md).",
            "Retries, queueing and errors inside the client are visible only as far as its event stream reports them.",
            "A model-request entry's maxOutputTokens is the runner's allowance for the call; the client sends the cap set at its start as its max_tokens.",
            "On the OntoKin route the time tolerance of 1e-6 s is not observable apart: the reader samples the delivery at the requested times, so a stored time beyond the limit still passes (checks/results/boundary-controls.json, B-O3).",
            "First-submission success means different things on the two routes: the Blender thread can build before its first submission, while OntoKin's first edit is its first checked candidate (TRIAL-CONTRACT.md 3.1). A comparison of first-pass success must state it (review 1, N4).",
            "OntoKin's accepted edit response is about 30 KB, shortened to 12,000 bytes, and repeats in every later call's input (about 7,300 tokens), so the token limit binds sooner on that route (WORKLOAD.md; review 1, N4).",
            "The limits are checked after each call; the call that exhausts a limit is consumed whole. The run's upper bound is therefore 19,958,400 counted tokens, not 36 times the limit (TRIAL-CONTRACT.md section 4, version 5).",
            "Every Blender build runs under the sandbox profile runner/blender.sb; on the OntoKin route no tool runs code that the thread writes (TRIAL-CONTRACT.md section 12, version 5).",
            "A bridged tool call that the client sends but that cannot be matched to a reported response within 20 s gets an error and is not counted as a tool call; calls of one response run in their arrival order (review 1, N2).",
            "The client's per-attempt files (its argument vector, stream, result and error log) are kept beside the record but are not bound by its hash chain, and the client's additions were captured once, not again before each run (review 1, N9, N10).",
            "Admission starts no attempt; no model has worked on any case."]}
    Path(args.out).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(args.out, common.sha256(Path(args.out).read_bytes()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
