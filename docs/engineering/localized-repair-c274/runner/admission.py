"""Write the trial admission record beside the unchanged run plan (TASK-044, REQ-032).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/admission.py --schedule-run RUN_DIR --out TRIAL-ADMISSION.json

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
    schedule = json.loads((Path(args.schedule_run) / "results.json").read_bytes())
    admitted_revision = qualify_trial.git("rev-parse", "HEAD")
    doc = {
        "schema": "ontokin.c274.trial-admission/1",
        "beside": {"runPlan": {"path": "docs/engineering/localized-repair-c253/RUN-PLAN.json",
                               "sha256": common.sha256(common.RUN_PLAN.read_bytes()), "unchanged": True},
                   "c273Admission": {"path": "docs/engineering/localized-repair-c273/ADMISSION.json",
                                     "sha256": common.sha256((common.C273 / "ADMISSION.json").read_bytes()), "unchanged": True}},
        "admittedRevision": admitted_revision,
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
            "artifactReaderIdentity": {"ontokin": c273["routes"]["ontokin"]["artifactReaderIdentity"],
                                       "blender_python": c273["routes"]["blender_python"]["artifactReaderIdentity"],
                                       "trialChecks": bindings["checks"], "openusd_native": None}},
        "routeRoster": {"qualifiedRoutes": ["ontokin", "blender_python"],
                        "openusd_native": "unavailable and unqualified for this run; OpenUSD tools exist on the owner's Mac (OPENUSD-INVENTORY.json) but no route is assessed"},
        "bindings": bindings,
        "blockingRequirementStates": "each state is met, partly met or unmet; its note narrows it",
        "blockingRequirements": [
            {"requirement": rp["executionAdmission"]["blockingRequirements"][0], "state": "met", "note": "for this family and this host", "evidence": ["CONTROLS.md", "checks/results/boundary-controls.json", "evidence/c273-package/"]},
            {"requirement": rp["executionAdmission"]["blockingRequirements"][1], "state": "met", "note": "for this family and this host; the runner has run no measured attempt", "evidence": ["runner/", "evidence/controls/", "evidence/schedule-run/"]},
            {"requirement": rp["executionAdmission"]["blockingRequirements"][2], "state": "met", "note": "under RUN-PLAN-AMENDMENT-1.json, with the limits below", "evidence": ["EXECUTION-CONTRACT.md", "evidence/toy-task/TOY-TASK.json", "RUN-PLAN-AMENDMENT-1.json"]},
            {"requirement": rp["executionAdmission"]["blockingRequirements"][3], "state": "met", "note": "for this host", "evidence": ["../localized-repair-c273/evidence/BLENDER-DEPENDENCY.json", "the launch command's preflight"]},
            {"requirement": rp["executionAdmission"]["blockingRequirements"][4], "state": "met", "note": "the equivalence of the packs is judged by the independent review", "evidence": ["inputs/INPUTS.json", "this record's routeInputs and routeRoster"]},
            {"requirement": rp["executionAdmission"]["blockingRequirements"][5], "state": "unmet", "note": "it blocks an advantage study only, not this qualification", "evidence": []}],
        "scheduleTest": {"run": "evidence/schedule-run/", "kind": schedule["kind"], "attempts": len(schedule["attempts"])},
        "authorization": {"measuredRun": None,
                          "note": "Not given in this scope. The launch command refuses a run with --provider cli until the owner's authorization of the measured run is recorded here, with the following scope's selection."},
        "limits": [
            "One public, previously used assembly family, three cases; no advantage claim is eligible (RP population).",
            "Seven sampled times; different exporters on the two routes, so a difference is a result of the complete workflows.",
            "A deterministic balanced order; order effects are a limitation.",
            "The client adds to every thread two system lines, an environment message and, on the subscription, the account's email address; isolation from the account identity is not established (EXECUTION-CONTRACT.md).",
            "Sampling settings cannot be set; the model samples with its defaults, and nothing implies that two executions are identical.",
            "No serving fingerprint: the serving infrastructure behind the fixed model ID can change between attempts.",
            "The client sets max_tokens itself; the runner enforces the output limit after each call.",
            "The frozen literal form is scored: a correct change written in another form fails (D09).",
            "Model output and thinking per call on the task are not measured before the run.",
            "Admission starts no attempt; no model has worked on any case."]}
    Path(args.out).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(args.out, common.sha256(Path(args.out).read_bytes()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
