"""Assemble REPLAY.json, IDENTITY.json and RUNS.json from the judged runs (TASK-020, TASK-021, TASK-022).

Runs in OntoKin's environment after case_evidence.py:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/results_evidence.py \
        --runs ../OntoKin-local/c278/runs

It reads the replay runs' replay-setup.json, check-replay.json and check-identity.json, the case
runs' check-identity.json, and the evidence files written before it (IMPORT.json, COLLISION.json,
FALLING-BOX.json, PENDULUM.json, CAPTURE-ROUTE.json, UNREAL-DEPENDENCY.json). It tabulates the five
results of each run as TRD D10 defines them: import (REQ-013), physical reconstruction (the setup
checks of REQ-014 and REQ-015 with REQ-016), capture (REQ-018 with the motion checks of REQ-014 and
REQ-015), identity (REQ-020) and replay (REQ-019). It also records the failed replay run, which is
kept and not judged.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parents[1] / "evidence"
DECLARATIONS = HERE.parents[1] / "declarations"
# The simulated body of each case, whose engine report at the start of physics (W_0) is checked.
SIMULATED = {"falling-box": "unreal-falling-box/drop/crate", "pendulum": "unreal-pendulum/swing/pendulum/bar"}
# Relative tolerance of the setup checks: the engine reports mass and inertia in single precision.
SETUP_REL_TOL = 1e-6
# Replay runs that failed and are kept; each was rerun under another name (REQ-030).
FAILED_REPLAYS = {
    "replay-falling-box-final-1": {
        "outcome": "failed before playing: LevelSequenceActor.get_sequence_player is not exposed to Python in this build (AttributeError in replay_case.py's s_wait_world)",
        "rerun_as": "replay-falling-box-final-1b",
        "reason": "commit d3c7d4a6 changed only how replay_case.py obtains the player: it reads the actor's sequence_player property, with a player created in the simulation world as a fallback (script sha256 849a01d2... to e623a966...)",
        "log": "../OntoKin-local/c278/runs/replay-falling-box-final-1/replay-log.json and editor-stdout.log"},
}
CASES = {"falling-box": ["falling-box-final-1", "falling-box-final-2", "falling-box-final-3"],
         "pendulum": ["pendulum-final-1", "pendulum-final-2", "pendulum-final-3"]}
REPLAYS = {"falling-box-final-1": "replay-falling-box-final-1b", "falling-box-final-2": "replay-falling-box-final-2",
           "falling-box-final-3": "replay-falling-box-final-3", "pendulum-final-1": "replay-pendulum-final-1",
           "pendulum-final-2": "replay-pendulum-final-2", "pendulum-final-3": "replay-pendulum-final-3"}
CONTROL = "falling-box-control-final-1"
# The k-th judged run of each case is paired with the k-th judged calibration import (REQ-021).
IMPORTS = ["import-calibration-4", "import-calibration-5", "import-calibration-6"]
EARLIER = {
    "falling-box-run-1": "invalid: the take stopped itself on a timecode rollover one tick after it started",
    "falling-box-run-2": "passed its check; the Static floor recorded no key (fixed by making non-simulated parts Movable)",
    "falling-box-run-3": "passed; the floor still had no key (fixed by reading the take's default transform)",
    "falling-box-run-4": "passed; the same script version as falling-box-run-3",
    "falling-box-run-5": "passed; the same script version as falling-box-run-3",
    "falling-box-control-1": "passed its formula; superseded by falling-box-control-final-1 from the judged commit",
    "pendulum-run-1": "not checkable: the anchor recorded no key",
    "pendulum-run-2": "not checkable: the anchor recorded no key with redundant-track removal off",
    "pendulum-run-3": "failed: the hinge was not connected in the simulation world, and the bar fell freely",
    "pendulum-run-4": "hinge held; failed on angle (0.228 rad); equal to the judged runs",
    "pendulum-run-5": "hinge held; failed on angle; equal to pendulum-run-4",
    "pendulum-run-6": "invalid: the take's timeline jumped seven frames ahead of the identical simulation under load",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def declared(case: str, element: str, value: str):
    """The declared value of one part from the case's committed declaration."""
    record = load(DECLARATIONS / f"{case}.json")
    return next(v["declared"] for v in record["values"] if v.get("element_id") == element and v["value"].startswith(value))


def setup_check(case: str, run_dir: Path) -> dict:
    """The engine's report at W_0 of the simulated body's mass, inertia, damping and the world's gravity,
    against the declaration under the recorded conversion (inertia axes (x, z, y), kg m^2 to kg cm^2)."""
    setup = load(run_dir / "setup.json")
    element = SIMULATED[case]
    report = setup["simulation_report_at_W0"][element]
    mass = declared(case, element, "mass")
    ix, iy, iz = declared(case, element, "principal inertia")
    inertia = [ix * 1e4, iz * 1e4, iy * 1e4]
    gravity = [v for v in load(DECLARATIONS / f"{case}.json")["values"] if v["value"] == "gravity"][0]["declared"][1] * 100.0
    rel = lambda a, b: abs(a - b) <= SETUP_REL_TOL * abs(b)
    checks = {"mass": rel(report["mass_kg"], mass),
              "inertia": all(rel(a, b) for a, b in zip(report["inertia_kg_cm2"], inertia)),
              "damping_zero": report["body"]["linear_damping"] == 0.0 and report["body"]["angular_damping"] == 0.0,
              "gravity": abs(setup["world_gravity_simulation"]["global_gravity_z_cm_s2"] - gravity) <= 1e-9}
    return {"element": element, "engine": {"mass_kg": report["mass_kg"], "inertia_kg_cm2": report["inertia_kg_cm2"],
                                           "gravity_cm_s2": setup["world_gravity_simulation"]["global_gravity_z_cm_s2"]},
            "declared": {"mass_kg": mass, "inertia_kg_cm2": inertia, "gravity_cm_s2": gravity},
            "relative_tolerance": SETUP_REL_TOL, "checks": checks, "passed": all(checks.values())}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, required=True)
    args = parser.parse_args(argv)
    runs = args.runs
    ev = {name: load(EVIDENCE / f"{name}.json") for name in ("IMPORT", "COLLISION", "FALLING-BOX", "PENDULUM", "CAPTURE-ROUTE", "UNREAL-DEPENDENCY")}

    replay = {"schema": "ontokin.c278.replay/1", "task": "TASK-020", "route": "a level sequence built from the capture, physics off (collision off in the editor world; the simulation world's copies keep collision on), recorded by take-recorder/1 (CAPTURE-ROUTE.md, Replay route)",
              "tolerance": {"m": 0.001, "rad": 0.001}, "replays": []}
    for case_run, name in REPLAYS.items():
        r = runs / name
        setup, check, run = load(r / "replay-setup.json"), load(r / "check-replay.json"), load(r / "run.json")
        replay["replays"].append({"replay_run": name, "of_capture": case_run, "started_at_utc": run["started_at_utc"], "script_sha256": run["script_sha256"],
                                  "player": setup.get("player_source"), "physics_during_replay": setup.get("physics_during_replay"),
                                  "W_s": setup["W_s"], "W_0": setup["W_0"], "sequence_frames": setup["sequence_frames"], "check": check})
    replay["passed"] = all(x["check"]["passed"] for x in replay["replays"])
    replay["failed_runs"] = []
    for name, what in FAILED_REPLAYS.items():
        run = load(runs / name / "run.json")
        replay["failed_runs"].append({"run": name, "started_at_utc": run["started_at_utc"], "ended_at_utc": run["ended_at_utc"],
                                      "exit_code": run["exit_code"], "succeeded": run["succeeded"], "script_sha256": run["script_sha256"],
                                      "judged": False, **what})
    (EVIDENCE / "REPLAY.json").write_text(json.dumps(replay, indent=2) + "\n", encoding="utf-8")

    identity = {"schema": "ontokin.c278.identity/1", "task": "TASK-021",
                "rule": "every track belongs to exactly one source part and every tracked source part has exactly one track; tracks are keyed by the element ID (REFERENCE-AND-TOLERANCES.md, Identity)",
                "import": {"run": "import-calibration-4", "lookup": "evidence/IDENTITY-LOOKUP.json", "passed": ev["IMPORT"]["check"]["identity"]["passed"]},
                "case_imports": "each case run imports its GLB and finds every source part exactly once by its Interchange label and its delivered location before it simulates (c278_scene.find_parts raises otherwise)",
                "captures": {}, "replays": {}, "focused_test": "compare/test_compare.py Identity.test_cases"}
    for case_run in [*CASES["falling-box"], CONTROL, *CASES["pendulum"]]:
        identity["captures"][case_run] = load(runs / case_run / "check-identity.json")
    for case_run, name in REPLAYS.items():
        identity["replays"][name] = load(runs / name / "check-identity.json")
    identity["passed"] = identity["import"]["passed"] and all(x["passed"] for x in [*identity["captures"].values(), *identity["replays"].values()])
    (EVIDENCE / "IDENTITY.json").write_text(json.dumps(identity, indent=2) + "\n", encoding="utf-8")

    fb = {r["run"]: r for r in ev["FALLING-BOX"]["runs"]}
    pe = {r["run"]: r for r in ev["PENDULUM"]["runs"]}
    collision_ok = all(b.get("one_box_only") for b in ev["COLLISION"]["bodies"].values())
    table = []
    imports = {}
    for k, name in enumerate(IMPORTS):
        if name == "import-calibration-4":
            imports[name] = ev["IMPORT"]["check"]["passed"] and ev["IMPORT"]["mirror_control"]["passed"] is False
        else:
            rep = next(r for r in ev["IMPORT"]["repeat_runs"]["runs"] if r["run"] == name)
            imports[name] = rep["check_passed"] and rep["mirror_control_passed"] is False
    for case, names in CASES.items():
        for k, name in enumerate(names):
            rec = fb.get(name) or pe.get(name)
            setup = setup_check(case, runs / name)
            frames = ev["PENDULUM"]["engine_report"]["constraint_frames"]["passed"] if case == "pendulum" else None
            physical = collision_ok and setup["passed"] and (frames is not False)
            table.append({"case": case, "run": name, "started_at_utc": rec["started_at_utc"], "editor_sha256": rec["editor_sha256"],
                          "build_equals_dependency_record": rec["editor_sha256"] == ev["UNREAL-DEPENDENCY"]["engine"]["editor_executable_sha256"],
                          "calibration_import": IMPORTS[k],
                          "results": {"import": identity["captures"][name]["passed"] and imports[IMPORTS[k]],
                                      "physical_reconstruction": physical,
                                      "capture": rec["timeline"]["regular"] and rec["check"]["passed"],
                                      "identity": identity["captures"][name]["passed"] and identity["replays"][REPLAYS[name]]["passed"],
                                      "replay": [x for x in replay["replays"] if x["of_capture"] == name][0]["check"]["passed"]},
                          "setup_check": setup, "constraint_frames_passed": frames, "timeline_regular": rec["timeline"]["regular"],
                          "motion_check": {k: rec["check"].get(k) for k in ("passed", "worst", "period_s", "period_ref_s", "observed_amplitude_after_two_periods_rad")},
                          "tracks_sha256": rec["tracks_sha256"]})
    runs_record = {"schema": "ontokin.c278.runs/1", "task": "TASK-022",
                   "meaning": {"import": "the run's own judged calibration import passed with its mirror control failing (IMPORT.json: import-calibration-4, 5 or 6), and the case's parts were found and tracked by identity",
                               "physical_reconstruction": "TRD D10: the setup checks of REQ-014 and REQ-015 with REQ-016. One box proxy per body (COLLISION.json); the engine's report at W_0 of the simulated body's mass, inertia and damping and the world's gravity equals the declaration (setup_check); for the pendulum, the engine's report of the constraint's frames and axis (PENDULUM.json engine_report.constraint_frames, REQ-015 line 2)",
                               "capture": "TRD D10: REQ-018 with the motion checks of REQ-014 and REQ-015. The route recorded the case with a regular timeline (check_timeline.py), and the case's motion check passed (compare.py falling-box or pendulum)",
                               "identity": "the capture and its replay pass the identity check",
                               "replay": "the replay equals the capture within 0.001 m and 0.001 rad"},
                   "classification_note": "Tabulated as TRD D10 defines the five results, since review 1 (finding M1). The pendulum's reconstruction passes (proxy, mass, inertia, gravity, constraint frames) and its capture fails, because its angle check fails. The tabulation at 7cf09b9e and before counted the motion checks under physical reconstruction and showed the reverse; the stage 5 no-go is the same either way, because stage 5 needs reconstruction, capture and replay.",
                   "rows": table,
                   "earlier_case_runs": EARLIER,
                   "repeatability": {"falling_box_identical_tracks": ev["FALLING-BOX"]["identical_tracks"], "pendulum_identical_tracks": ev["PENDULUM"]["identical_tracks"],
                                     "largest_difference_between_runs": "0 for every compared quantity: the three captures of each case are identical"},
                   "control": {k: ev["FALLING-BOX"]["control"][k] for k in ("run", "exceeds_bound", "captured_difference_m", "predicted_difference_m", "stepping_term_m")},
                   "route_tests": [x for x in ev["CAPTURE-ROUTE"]["runs"] if "judged" in x["run"]]}
    for res in ("import", "physical_reconstruction", "capture", "identity", "replay"):
        runs_record.setdefault("passed_in_all_three", {})
        for case in CASES:
            runs_record["passed_in_all_three"][f"{case}:{res}"] = all(r["results"][res] for r in table if r["case"] == case)
    (EVIDENCE / "RUNS.json").write_text(json.dumps(runs_record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"replay_passed": replay["passed"], "identity_passed": identity["passed"], "passed_in_all_three": runs_record["passed_in_all_three"]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
