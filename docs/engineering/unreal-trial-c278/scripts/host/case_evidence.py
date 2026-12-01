"""Assemble COLLISION.json, FALLING-BOX.json and PENDULUM.json from the judged case runs (TASK-016, 018, 019).

Runs in OntoKin's environment:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/case_evidence.py \
        --runs ../OntoKin-local/c278/runs --inputs ../OntoKin-local/c278/inputs/delivery-1

It reads each judged run's setup.json (the engine's report), capture.json, check-*.json and
check-timeline.json, and the delivered sidecars. It writes the three evidence files in
evidence/, quoting the engine's report and the checks without changing them. The judged runs are
named below; the runs before them are listed in CAPTURE-ROUTE.json and OUTPUTS.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parents[1] / "evidence"
sys.path.insert(0, str(HERE.parents[1] / "compare"))
sys.path.insert(0, str(HERE.parents[1] / "reference"))
import compare as cmp  # noqa: E402
import references as ref  # noqa: E402

FALLING = ["falling-box-final-1", "falling-box-final-2", "falling-box-final-3"]
CONTROL = "falling-box-control-final-1"
PENDULUM = ["pendulum-final-1", "pendulum-final-2", "pendulum-final-3"]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def tracks_sha(capture: dict) -> str:
    return hashlib.sha256(json.dumps(capture["tracks"], sort_keys=True).encode()).hexdigest()


def strip(check: dict) -> dict:
    return {k: v for k, v in check.items() if k != "rows"}


def size_to_engine(size):
    a, b, c = size
    return [100 * a, 100 * c, 100 * b]


def run_record(runs: Path, name: str, kind: str) -> dict:
    r = runs / name
    run = load(r / "run.json")
    setup = load(r / "setup.json")
    capture = load(r / "capture.json")
    return {"run": name, "location": f"../OntoKin-local/c278/runs/{name}", "started_at_utc": run["started_at_utc"],
            "ended_at_utc": run["ended_at_utc"], "script_sha256": run["script_sha256"], "editor_sha256": run["editor_sha256"],
            "developer_tools": run.get("developer_tools"), "W_r": setup["W_r"], "W_s": setup["W_s"], "W_0": setup["W_0"],
            "W_stop": setup["W_stop"], "physics_step_s": capture["settings"]["physics_step_s"],
            "samples": {k: len(v["samples"]) for k, v in capture["tracks"].items()}, "capture_notes": capture.get("notes"),
            "tracks_sha256": tracks_sha(capture), "timeline": load(r / "check-timeline.json"),
            "check": strip(load(r / f"check-{kind}.json"))}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--inputs", type=Path, required=True)
    args = parser.parse_args(argv)
    runs = args.runs

    collision = {"schema": "ontokin.c278.collision/1", "task": "TASK-016", "source_runs": [FALLING[0], PENDULUM[0]], "bodies": {}}
    for case, name in (("falling-box", FALLING[0]), ("pendulum", PENDULUM[0])):
        setup = load(runs / name / "setup.json")
        sidecar = load(args.inputs / case / f"{case}.semantic.json")
        sizes = {"/".join(o["element_id"]): o["geometry"]["size"] for o in sidecar["objects"]}
        for key, body in setup["bodies"].items():
            boxes = body.get("collision", {}).get("boxes", [])
            visual = size_to_engine(sizes[key])
            entry = {"case": case, "engine_report": body.get("collision"), "declared_proxy_cm": body.get("collision_declared_cm"),
                     "visual_mesh_size_cm": visual, "body_in_editor": body.get("body_editor"),
                     "body_at_W0": setup["simulation_report_at_W0"].get(key)}
            if boxes:
                got = boxes[0]["size_cm"]
                entry["proxy_vs_visual_max_cm"] = max(abs(a - b) for a, b in zip(got, visual))
                if body.get("collision_declared_cm"):
                    entry["proxy_vs_declared_max_cm"] = max(abs(a - b) for a, b in zip(got, body["collision_declared_cm"]["size"]))
            entry["one_box_only"] = body.get("collision", {}).get("element_counts") == {"box_elems": 1, "sphere_elems": 0, "sphyl_elems": 0, "convex_elems": 0}
            if "collision_note" in body:
                entry["note"] = body["collision_note"]
            collision["bodies"][key] = entry
    (EVIDENCE / "COLLISION.json").write_text(json.dumps(collision, indent=2) + "\n", encoding="utf-8")

    fb_runs = [run_record(runs, n, "falling-box") for n in FALLING]
    control = run_record(runs, CONTROL, "falling-box")
    setup = load(runs / FALLING[0] / "setup.json")
    crate = "unreal-falling-box/drop/crate"
    n_cap, c_cap = load(runs / FALLING[0] / "capture.json"), load(runs / CONTROL / "capture.json")
    def y_at(cap, t):
        return next(p[1] for tt, p, _ in cmp.source_samples(cap, crate) if abs(tt - t) < 1e-6)
    t = 0.40
    yn, yc = y_at(n_cap, t), y_at(c_cap, t)
    bound = ref.free_fall_tolerance(9.81, 1 / 60, t)
    falling = {"schema": "ontokin.c278.falling-box/1", "task": "TASK-018", "engine_report": {
        "mass_kg": setup["simulation_report_at_W0"][crate]["mass_kg"], "inertia_kg_cm2": setup["simulation_report_at_W0"][crate]["inertia_kg_cm2"],
        "collision": setup["bodies"][crate]["collision"], "world_gravity_simulation": setup["world_gravity_simulation"],
        "declared": {"mass_kg": 2.0, "inertia_kg_cm2_engine_axes": [170.8333, 216.6667, 254.1667], "proxy_cm": [30.0, 25.0, 20.0], "gravity_cm_s2": -981.0}},
        "runs": fb_runs, "identical_tracks": len({r["tracks_sha256"] for r in fb_runs}) == 1,
        "control": {**control, "requirement": "at t = 0.40 s the control differs from the 9.81 reference by more than the bound; predicted difference 0.392 m",
                    "y_control_m": yc, "y_normal_m": yn, "ref_9_81_m": ref.free_fall_height(1.10, 0.0, 9.81, t),
                    "control_minus_ref_9_81_m": yc - ref.free_fall_height(1.10, 0.0, 9.81, t), "bound_m": bound,
                    "exceeds_bound": abs(yc - ref.free_fall_height(1.10, 0.0, 9.81, t)) > bound,
                    "captured_difference_m": yc - yn, "predicted_difference_m": 0.5 * (9.81 - 4.905) * t * t,
                    "stepping_term_m": 0.5 * (9.81 - 4.905) * (1 / 60) * t},
        "result": None}
    falling["result"] = ("passed" if all(r["check"]["passed"] and r["timeline"]["regular"] for r in fb_runs)
                         and control["check"]["passed"] and falling["control"]["exceeds_bound"] else "failed")
    (EVIDENCE / "FALLING-BOX.json").write_text(json.dumps(falling, indent=2) + "\n", encoding="utf-8")

    p_runs = [run_record(runs, n, "pendulum") for n in PENDULUM]
    psetup = load(runs / PENDULUM[0] / "setup.json")
    sidecar = load(args.inputs / "pendulum" / "pendulum.semantic.json")
    sites = {s["path"]: s["pose"]["position_m"] for s in sidecar["sites"]}
    report = psetup["hinge"]["simulation_report_before_physics"]
    declared_pos1 = [100 * sites["pendulum.pivot"][0], 100 * sites["pendulum.pivot"][2], 100 * sites["pendulum.pivot"][1]]
    declared_pos2 = [100 * sites["pendulum.bar.top"][0], 100 * sites["pendulum.bar.top"][2], 100 * sites["pendulum.bar.top"][1]]
    frames = {"declared_pos1_cm": declared_pos1, "engine_pos1_cm": report["pos1"],
              "pos1_error_m": math.dist(declared_pos1, report["pos1"]) / 100,
              "declared_pos2_cm": declared_pos2, "engine_pos2_cm": report["pos2"],
              "pos2_error_m": math.dist(declared_pos2, report["pos2"]) / 100,
              "declared_axis_engine": psetup["hinge"]["axis_engine"], "engine_pri_axis1": report["pri_axis1"], "engine_pri_axis2": report["pri_axis2"],
              "axis1_error_rad": math.acos(max(-1.0, min(1.0, sum(a * b for a, b in zip(psetup["hinge"]["axis_engine"], report["pri_axis1"]))))),
              "axis2_note": "pri_axis2 is in the bar's frame; the bar is turned 30 degrees about the hinge axis, which leaves that axis unchanged",
              "axis2_error_rad": math.acos(max(-1.0, min(1.0, sum(a * b for a, b in zip(psetup["hinge"]["axis_engine"], report["pri_axis2"]))))),
              "limits": {k: report[k] for k in ("twist", "swing1", "swing2", "linear")}, "disable_collision": report["disable_collision"],
              "tolerance": {"m": 0.001, "rad": 0.001}}
    frames["passed"] = frames["pos1_error_m"] <= 0.001 and frames["pos2_error_m"] <= 0.001 and frames["axis1_error_rad"] <= 0.001 and frames["axis2_error_rad"] <= 0.001
    pendulum = {"schema": "ontokin.c278.pendulum/1", "task": "TASK-019",
                "engine_report": {"bar_mass_kg": psetup["simulation_report_at_W0"]["unreal-pendulum/swing/pendulum/bar"]["mass_kg"],
                                  "bar_inertia_kg_cm2": psetup["simulation_report_at_W0"]["unreal-pendulum/swing/pendulum/bar"]["inertia_kg_cm2"],
                                  "constraint_frames": frames, "hinge": {k: psetup["hinge"][k] for k in ("pivot_source_m", "axis_source", "pivot_engine_cm", "axis_engine", "limit_deg", "initial_angle_rad")},
                                  "world_gravity_simulation": psetup["world_gravity_simulation"]},
                "runs": p_runs, "identical_tracks": len({r["tracks_sha256"] for r in p_runs}) == 1, "result": None}
    pendulum["result"] = "passed" if frames["passed"] and all(r["check"]["passed"] and r["timeline"]["regular"] for r in p_runs) else "failed"
    (EVIDENCE / "PENDULUM.json").write_text(json.dumps(pendulum, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"collision_bodies": len(collision["bodies"]), "falling_box": falling["result"], "pendulum": pendulum["result"],
                      "pendulum_frames_passed": frames["passed"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
