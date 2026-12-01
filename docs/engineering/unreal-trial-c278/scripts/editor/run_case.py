"""Build, simulate and record one case: the falling box or the pendulum (TASK-016, TASK-018, TASK-019).

Run unattended through scripts/host/run_editor.py with --launch exec-cmds and the environment:

    C278_CASE           falling-box or pendulum
    C278_INPUTS         the delivery directory holding CASE/CASE.glb and its sidecar
    C278_GRAVITY_M_S2   optional: |g| for the control run (REQ-017); the sidecar's gravity otherwise
    C278_EXTRA_S        optional: seconds recorded after the case's duration (default 0.1)
    C278_DIAGNOSTIC_SUBSTEPS  optional, diagnostic only (not judged): turn on the engine's physics
                        substepping with this many substeps of 1/(60 n) s per frame

Everything the case needs comes from the revision-bound sidecar and the committed trial
declaration (declarations/CASE.json, REQ-011): parts, poses, sizes, sites and the hinge from the
sidecar; simulation, mass, collision proxies, damping and the hinge's enforcement from the
declaration. The script sets them in the editor world with physics off, reads back what the
engine reports (collision, mass, inertia, body settings, gravity, the constraint), starts
Simulate In Editor, records with the route of CAPTURE-ROUTE.md (Take Recorder, 60 fps, the
mapping t = W_s + tau - W_0), turns physics on at W_0 and stops after the case's duration.

Results in C278_RUN_DIR: setup.json (the engine's report, for COLLISION.json and the checks),
take-raw.json (every key), capture.json (ontokin.c278.capture/1) and case-log.json.
"""
import hashlib
import json
import math
import os
import sys
import time
import traceback

import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import c278_capture as cap  # noqa: E402
import c278_convert as cv  # noqa: E402
import c278_scene as scene  # noqa: E402

CASE = os.environ["C278_CASE"]
INPUTS = os.environ["C278_INPUTS"]
RUN_DIR = os.environ["C278_RUN_DIR"]
GRAVITY = os.environ.get("C278_GRAVITY_M_S2")
EXTRA_S = float(os.environ.get("C278_EXTRA_S", "0.1"))
SUBSTEPS = os.environ.get("C278_DIAGNOSTIC_SUBSTEPS")
DECLARATION = os.path.join(HERE, "..", "..", "declarations", f"{CASE}.json")

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "done": False, "ticks_waited": 0}
setup = {"case": CASE, "gravity_override_m_s2": GRAVITY}


def log(message):
    state["log"].append({"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message})
    unreal.log("C278 case: " + message)


def declared(decl, part, prefix):
    for v in decl["values"]:
        if v.get("part", "").split(" ")[0] == part and v["value"].startswith(prefix):
            return v.get("declared")
    return None


def quat_rotate_xyzw(q, v):
    return cv.quat_xyzw_rotate(q, v)


def constraint_report(comp):
    inst = comp.get_editor_property("constraint_instance")
    out = {}
    for name in ("pos1", "pri_axis1", "sec_axis1", "pos2", "pri_axis2", "sec_axis2"):
        try:
            out[name] = scene.vec(inst.get_editor_property(name))
        except Exception as exc:  # noqa: BLE001
            out[name] = f"unavailable: {type(exc).__name__}"
    try:
        profile = inst.get_editor_property("profile_instance")
        out["disable_collision"] = profile.get_editor_property("disable_collision")
        cone = profile.get_editor_property("cone_limit")
        twist = profile.get_editor_property("twist_limit")
        linear = profile.get_editor_property("linear_limit")
        out["twist"] = {"motion": repr(twist.get_editor_property("twist_motion")), "limit_deg": twist.get_editor_property("twist_limit_degrees")}
        out["swing1"] = {"motion": repr(cone.get_editor_property("swing1_motion")), "limit_deg": cone.get_editor_property("swing1_limit_degrees")}
        out["swing2"] = {"motion": repr(cone.get_editor_property("swing2_motion")), "limit_deg": cone.get_editor_property("swing2_limit_degrees")}
        out["linear"] = {k: repr(linear.get_editor_property(k)) for k in ("x_motion", "y_motion", "z_motion")}
    except Exception as exc:  # noqa: BLE001
        out["profile"] = f"unavailable: {type(exc).__name__}: {exc}"
    return out


def s_setup():
    scene.blank_map()
    if SUBSTEPS:
        physics = unreal.get_default_object(unreal.PhysicsSettings)
        physics.set_editor_property("substepping", True)
        physics.set_editor_property("max_substep_delta_time", 1.0 / (60.0 * int(SUBSTEPS)))
        physics.set_editor_property("max_substeps", int(SUBSTEPS))
        setup["diagnostic_substepping"] = {k: physics.get_editor_property(k) for k in ("substepping", "max_substep_delta_time", "max_substeps")}
    glb, sidecar, hashes = scene.load_case(INPUTS, CASE)
    decl_bytes = open(DECLARATION, "rb").read()
    decl = json.loads(decl_bytes)
    hashes["declaration_sha256"] = "sha256:" + hashlib.sha256(decl_bytes).hexdigest()
    setup["inputs"] = hashes
    state["sidecar"], state["decl"] = sidecar, decl
    placed = scene.import_scene(glb, CASE)
    parts = scene.find_parts(sidecar, placed)
    paths = scene.part_paths(sidecar)
    state["keys"] = {path: paths[path] for path in decl["parts"]}
    setup["tracked"] = sorted(state["keys"].values())
    g = float(GRAVITY) if GRAVITY is not None else math.hypot(*sidecar["scene"]["gravity_m_per_s2"])
    setup["gravity_m_s2"] = g
    setup["duration_s"] = float(sidecar["scene"]["duration_seconds"])
    world = cap.editor_world()
    ws = world.get_world_settings()
    ws.set_editor_property("global_gravity_set", True)
    ws.set_editor_property("global_gravity_z", -100.0 * g)
    setup["world_gravity_editor"] = {"global_gravity_set": ws.get_editor_property("global_gravity_set"),
                                     "global_gravity_z_cm_s2": ws.get_editor_property("global_gravity_z")}
    setup["bodies"] = {}
    state["simulated"] = []
    for path, key in state["keys"].items():
        actor = parts[key]
        scene.detach(actor)
        comp = scene.mesh_of(actor)
        entry = {"element_id": key, "label": actor.get_actor_label()}
        simulated = bool(declared(decl, path, "simulated dynamically"))
        proxy = declared(decl, path, "collision proxy")
        if proxy is not None:
            entry["collision"] = scene.box_collision(comp)
            want = list(cv.size_to_engine(proxy["size"]))
            got = entry["collision"]["boxes"][0]["size_cm"] if entry["collision"]["boxes"] else None
            entry["collision_declared_cm"] = {"size": want, "center": list(cv.position_to_engine(proxy["center"]))}
            if got is None or max(abs(a - b) for a, b in zip(got, want)) > 0.01:
                raise RuntimeError(f"{key}: engine box {got} is not the declared proxy {want}")
        elif path == "pendulum":
            entry["collision"] = scene.box_collision(comp)
            entry["collision_note"] = "the anchor has no declared proxy; a box fitted to its mesh gives the constraint a body, and the constraint disables collision with the bar"
        if simulated:
            damping = declared(decl, path, "linear and angular damping") or {"linear": 0.0, "angular": 0.0}
            if damping["linear"] != damping["angular"]:
                raise RuntimeError("different linear and angular damping are not handled")
            scene.set_body(comp, gravity=True, mass_kg=declared(decl, path, "mass"), damping=float(damping["linear"]), inertia_conditioning=False)
            comp.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
            state["simulated"].append(key)
        else:
            # Not simulated, and Movable: Take Recorder records no key at all for a Static actor
            # (run falling-box-run-2, the floor). A Movable body that does not simulate is
            # kinematic and as immovable in a contact as a static one.
            comp.set_mobility(unreal.ComponentMobility.MOVABLE)
            comp.set_simulate_physics(False)
            comp.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
        entry["body_editor"] = scene.read_body(comp)
        setup["bodies"][key] = entry
    if CASE == "pendulum":
        build_hinge(parts, sidecar, decl)
    log(f"configured {CASE}: simulated {state['simulated']}, gravity {setup['gravity_m_s2']} m/s^2")


def build_hinge(parts, sidecar, decl):
    joint = next(j for j in sidecar["joints"] if j["path"] == "pendulum.swing")
    sites = {s["path"]: s for s in sidecar["sites"]}
    objs = {o["path"]: o for o in sidecar["objects"]}
    anchor_pose = objs["pendulum"]["motion_binding"]["initial_world_pose"]
    parent_site = sites[joint["parent_site"]]["pose"]["position_m"]
    pivot_src = [anchor_pose["translation"][i] + quat_rotate_xyzw(anchor_pose["rotation_xyzw"], parent_site)[i] for i in range(3)]
    axis_src = quat_rotate_xyzw(anchor_pose["rotation_xyzw"], joint["axis_in_parent_site"])
    pivot = cv.position_to_engine(pivot_src)
    axis = cv.direction_to_engine(axis_src)
    # The constraint's twist axis is its frame's X axis; turn X onto the mapped hinge axis.
    rot = unreal.MathLibrary.make_rot_from_x(unreal.Vector(*axis))
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = sub.spawn_actor_from_class(unreal.PhysicsConstraintActor, unreal.Vector(*pivot), rot)
    comp = actor.get_component_by_class(unreal.PhysicsConstraintComponent)
    anchor = scene.mesh_of(parts["/".join(objs["pendulum"]["element_id"])])
    bar = scene.mesh_of(parts["/".join(objs["pendulum.bar"]["element_id"])])
    limit = math.degrees(joint["limits_rad"][1])
    if abs(joint["limits_rad"][0] + joint["limits_rad"][1]) > 1e-12:
        raise RuntimeError("an asymmetric hinge limit is not handled")
    comp.set_angular_twist_limit(unreal.AngularConstraintMotion.ACM_LIMITED, limit)
    comp.set_angular_swing1_limit(unreal.AngularConstraintMotion.ACM_LOCKED, 0.0)
    comp.set_angular_swing2_limit(unreal.AngularConstraintMotion.ACM_LOCKED, 0.0)
    comp.set_linear_x_limit(unreal.LinearConstraintMotion.LCM_LOCKED, 0.0)
    comp.set_linear_y_limit(unreal.LinearConstraintMotion.LCM_LOCKED, 0.0)
    comp.set_linear_z_limit(unreal.LinearConstraintMotion.LCM_LOCKED, 0.0)
    inst = comp.get_editor_property("constraint_instance")
    profile = inst.get_editor_property("profile_instance")
    profile.set_editor_property("disable_collision", True)
    inst.set_editor_property("profile_instance", profile)
    comp.set_editor_property("constraint_instance", inst)
    comp.set_constrained_components(anchor, "", bar, "")
    state["constraint_actor_label"] = actor.get_actor_label()
    setup["hinge"] = {"pivot_source_m": pivot_src, "axis_source": axis_src, "pivot_engine_cm": list(pivot), "axis_engine": list(axis),
                      "constraint_rotation_deg": {"roll": rot.roll, "pitch": rot.pitch, "yaw": rot.yaw}, "limit_deg": limit,
                      "initial_angle_rad": joint["initial_rad"], "editor_report": constraint_report(comp)}


def s_simulate():
    cap.begin_simulate()
    log("editor_play_simulate requested")


def s_wait_world():
    world = cap.game_world()
    if world is None:
        return False
    tagged = cap.tagged_actors(world)
    actors = {}
    for key in setup["tracked"]:
        found = tagged.get(key, [])
        if len(found) != 1:
            return False
        actors[key] = found[0]
    state["world"], state["actors"] = world, actors
    state["labels"] = {key: a.get_actor_label() for key, a in actors.items()}
    state["paths"] = {key: a.get_path_name() for key, a in actors.items()}
    ws = world.get_world_settings()
    setup["world_gravity_simulation"] = {"global_gravity_set": ws.get_editor_property("global_gravity_set"),
                                         "global_gravity_z_cm_s2": ws.get_editor_property("global_gravity_z")}
    log(f"simulation world {world.get_path_name()}; tracked {state['labels']}")
    return True


def s_record():
    recorder, used = cap.start_take(state["actors"], log)
    state["recorder"] = recorder
    setup["take_settings"] = used
    setup["W_r"] = cap.world_time(state["world"])
    log(f"recording started at W_r = {setup['W_r']}")


def s_wait_started():
    st = state["recorder"].get_state()
    now = cap.world_time(state["world"])
    state.setdefault("recorder_states", []).append([now, repr(st)])
    if st == unreal.TakeRecorderState.STARTED:
        if "W_s" not in setup:
            setup["W_s"] = now
            log(f"recorder STARTED first seen at world time {now}")
        state["after_started"] = state.get("after_started", 0) + 1
        return state["after_started"] > 3
    return False


def connect_hinge_in_simulation():
    """set_constrained_components in the editor world does not carry into the simulation world's copy:
    the bar fell freely there and the constraint's frames lay at the world pivot (run pendulum-run-3).
    The copy is connected again to the simulation-world anchor and bar, before physics turns on,
    while the bar still holds its delivered pose, so that the frames are computed from that pose."""
    constraint = next((a for a in cap.actors_in(state["world"]) if a.get_actor_label() == state["constraint_actor_label"]), None)
    if constraint is None:
        raise RuntimeError("the constraint actor is missing in the simulation world")
    comp = constraint.get_component_by_class(unreal.PhysicsConstraintComponent)
    keys = {o["path"]: "/".join(o["element_id"]) for o in state["sidecar"]["objects"]}
    anchor = scene.mesh_of(state["actors"][keys["pendulum"]])
    bar = scene.mesh_of(state["actors"][keys["pendulum.bar"]])
    comp.set_constrained_components(anchor, "", bar, "")
    return comp


def s_physics_on():
    if CASE == "pendulum":
        state["constraint_comp"] = connect_hinge_in_simulation()
        setup["hinge"]["simulation_report_before_physics"] = constraint_report(state["constraint_comp"])
    for key in state["simulated"]:
        comp = scene.mesh_of(state["actors"][key])
        comp.set_simulate_physics(True)
    setup["W_0"] = cap.world_time(state["world"])
    report = {}
    for key, actor in state["actors"].items():
        comp = scene.mesh_of(actor)
        entry = {"body": scene.read_body(comp)}
        if key in state["simulated"]:
            entry["mass_kg"] = comp.get_mass()
            entry["inertia_kg_cm2"] = scene.vec(comp.get_inertia_tensor())
            entry["center_of_mass_cm"] = scene.vec(comp.get_center_of_mass())
            entry["linear_velocity_cm_s"] = scene.vec(comp.get_physics_linear_velocity())
            entry["angular_velocity_deg_s"] = scene.vec(comp.get_physics_angular_velocity_in_degrees())
        report[key] = entry
    setup["simulation_report_at_W0"] = report
    if CASE == "pendulum":
        setup["hinge"]["simulation_report"] = constraint_report(state["constraint_comp"])
    log(f"physics on at W_0 = {setup['W_0']}")


def s_wait_end():
    if state["recorder"].get_state() != unreal.TakeRecorderState.STARTED:
        raise RuntimeError(f"the take stopped before the script stopped it: {state['recorder'].get_state()!r} at {cap.world_time(state['world'])}")
    return cap.world_time(state["world"]) >= setup["W_0"] + setup["duration_s"] + EXTRA_S


def s_stop():
    setup["W_stop"] = cap.world_time(state["world"])
    state["sequence"] = state["recorder"].get_sequence()
    cap.stop_take()
    log(f"recording stopped at {setup['W_stop']}")


def s_end():
    cap.end_simulate()
    log("end play requested")


def s_wait_finalized():
    state["finalize_ticks"] = state.get("finalize_ticks", 0) + 1
    return state["finalize_ticks"] >= 60


def s_export():
    raw = cap.export_take(state["sequence"])
    cap.write_json(os.path.join(RUN_DIR, "take-raw.json"), raw)
    tracks, notes = {}, {}
    for key in setup["tracked"]:
        channels = raw["bindings"].get(state["labels"][key])
        if not channels:
            raise RuntimeError(f"no transform channels for {key} ({state['labels'][key]}); bindings {list(raw['bindings'])}")
        samples = []
        for s in cap.samples_from_channels(channels):
            samples.append({"t": round(setup["W_s"] + s["tau"] - setup["W_0"], 9), "p": s["p"], "q": s["q"]})
        kept = [dict(s, t=max(s["t"], 0.0) if s["t"] > -1e-6 else s["t"]) for s in samples if s["t"] > -1e-6]
        if not kept:
            before = [s for s in samples if s["t"] <= -1e-6]
            if before:
                kept = before[-1:]
                notes[key] = "no key at t >= 0: the part did not move; its last key before t = 0 is kept"
            else:
                constant = cap.sample_from_defaults(raw["defaults"].get(state["labels"][key], {}))
                if constant is None:
                    raise RuntimeError(f"{key}: neither keys nor default values in the take")
                kept = [dict(constant, t=0.0)]
                notes[key] = "no key in the take: the part never moved, and its pose is the take's default transform, given at t = 0"
        tracks[key] = {"engine_object": state["paths"][key], "samples": kept}
    taus = sorted({round(s["tau"], 9) for key in setup["tracked"] for s in cap.samples_from_channels(raw["bindings"][state["labels"][key]])})
    steps = sorted(b - a for a, b in zip(taus, taus[1:]))
    setup["key_interval_s"] = {"min": steps[0], "median": steps[len(steps) // 2], "max": steps[-1]} if steps else None
    capture = {"schema": "ontokin.c278.capture/1",
               "case": (CASE if GRAVITY is None else f"{CASE}-control") + (f"-diagnostic-substeps-{SUBSTEPS}" if SUBSTEPS else ""),
               "run": os.path.basename(RUN_DIR), "engine": {"version": unreal.SystemLibrary.get_engine_version()},
               "route": "take-recorder/1", "inputs": setup["inputs"],
               "settings": {"physics_step_s": setup["key_interval_s"]["median"], "gravity_m_s2": setup["gravity_m_s2"],
                            "world_gravity_simulation": setup["world_gravity_simulation"],
                            "time_mapping": "t = W_s + tau - W_0 (CAPTURE-ROUTE.md, revision of 2026-12-01)",
                            "W_r": setup["W_r"], "W_s": setup["W_s"], "W_0": setup["W_0"], "W_stop": setup["W_stop"],
                            "take": setup["take_settings"], "bodies": {k: v.get("body_editor") for k, v in setup["bodies"].items()},
                            "fixed_frame_rate": "60 Hz (project config, and the take's frame rate while it records)",
                            "substepping": setup.get("diagnostic_substepping", False), "async_physics": False},
               "frame": {"length": "cm", "axes": "engine world: X forward, Y right, Z up, left-handed", "rotation": "quaternion [x, y, z, w]"},
               "time": {"unit": "s", "meaning": "the simulation time of the state that the sample holds; 0 is the state before the first step"},
               "tracked": setup["tracked"], "tracks": tracks, "notes": notes}
    cap.write_json(os.path.join(RUN_DIR, "capture.json"), capture)
    log(f"exported: {[len(t['samples']) for t in tracks.values()]} samples; key interval {setup['key_interval_s']}; notes {notes}")


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    setup["recorder_states"] = state.get("recorder_states")
    cap.write_json(os.path.join(RUN_DIR, "setup.json"), setup)
    cap.write_json(os.path.join(RUN_DIR, "case-log.json"), {"ok": error is None, "error": error, "log": state["log"]})
    state["done"] = True
    unreal.SystemLibrary.quit_editor()


STEPS = [s_setup, s_simulate, s_wait_world, s_record, s_wait_started, s_physics_on, s_wait_end, s_stop, s_end, s_wait_finalized, s_export]
WAITING = {s_wait_world, s_wait_started, s_wait_end, s_wait_finalized}


def tick(_delta):
    # stop_recording pumps editor ticks while it runs; a re-entrant call does nothing (run route-kinematic-5).
    if state["done"] or state.get("busy"):
        return
    state["busy"] = True
    try:
        _tick()
    finally:
        state["busy"] = False


def _tick():
    try:
        if state["step"] >= len(STEPS):
            state["ticks_waited"] += 1
            if state["ticks_waited"] > 30:
                finish()
            return
        fn = STEPS[state["step"]]
        result = fn()
        if fn in WAITING and not result:
            state["ticks_waited"] += 1
            if state["ticks_waited"] > 6000:
                raise RuntimeError(f"{fn.__name__} did not finish")
            return
        state["ticks_waited"] = 0
        state["step"] += 1
    except Exception:  # noqa: BLE001
        log("error: " + traceback.format_exc())
        try:
            cap.end_simulate()
        except Exception:  # noqa: BLE001
            pass
        finish(traceback.format_exc())


state["handle"] = unreal.register_slate_post_tick_callback(tick)
log(f"registered; case {CASE}")
