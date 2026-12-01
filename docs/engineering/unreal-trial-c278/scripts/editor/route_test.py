"""Capture route test on the falling box's crate (TASK-017; CAPTURE-ROUTE.md, "Route test").

Run unattended through scripts/host/run_editor.py with --launch exec-cmds and the environment:

    C278_MODE    kinematic: physics off; the engine moves the crate with a ProjectileMovementComponent
                 (gravity scale 0) and a RotatingMovementComponent, added in the editor world
                 inactive and activated at W_0 (Python cannot add components to an actor in the
                 simulation world: run route-kinematic-3);
                 physics: the crate simulates with gravity off on its body, damping 0, no collision,
                 and gets a linear and an angular velocity at W_0 (the dated entry of 2026-12-01)
    C278_INPUTS  the delivery directory holding falling-box/falling-box.glb and its sidecar
    C278_RECORD_S  recorded duration after W_0 in seconds (default 1.0)

One step per editor tick: import and configure in the editor world, Simulate In Editor, start Take
Recorder on the crate, start the motion at W_0, stop after the duration, read the take's keys, end
the simulation and quit. Results in C278_RUN_DIR: take-raw.json (every key), capture.json
(ontokin.c278.capture/1, with t = W_s + tau - W_0, where W_s is the world time of the first
tick in which the recorder reports STARTED: CAPTURE-ROUTE.md, revision of 2026-12-01), route-test.json (W_r, W_0, the prescribed
v and omega, the pose at t = 0 and the settings) and route-log.json.
"""
import os
import sys
import time
import traceback

import unreal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c278_capture as cap  # noqa: E402
import c278_convert as cv  # noqa: E402
import c278_scene as scene  # noqa: E402

MODE = os.environ["C278_MODE"]
INPUTS = os.environ["C278_INPUTS"]
RUN_DIR = os.environ["C278_RUN_DIR"]
RECORD_S = float(os.environ.get("C278_RECORD_S", "1.0"))
CASE = "falling-box"
V_CM_S = [20.0, 10.0, 5.0]
YAW_DEG_S = 45.0

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "done": False, "ticks_waited": 0}
info = {"mode": MODE, "case": CASE, "velocity_cm_s": V_CM_S, "yaw_rate_deg_s": YAW_DEG_S, "record_s": RECORD_S}


def log(message):
    state["log"].append({"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message})
    unreal.log("C278 route: " + message)


def s_setup():
    scene.blank_map()
    glb, sidecar, hashes = scene.load_case(INPUTS, CASE)
    info["inputs"] = hashes
    info["sidecar"] = sidecar
    placed = scene.import_scene(glb, CASE)
    parts = scene.find_parts(sidecar, placed)
    paths = scene.part_paths(sidecar)
    crate_key, floor_key = paths["crate"], paths["floor"]
    info["crate_key"] = crate_key
    crate, floor = parts[crate_key], parts[floor_key]
    for a in (crate, floor):
        scene.detach(a)
    crate_comp = scene.mesh_of(crate)
    info["crate_collision"] = scene.box_collision(crate_comp)
    scene.mesh_of(floor).set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    if MODE == "physics":
        scene.set_body(crate_comp, gravity=False, mass_kg=2.0, damping=0.0, inertia_conditioning=False)
        crate_comp.set_collision_enabled(unreal.CollisionEnabled.PHYSICS_ONLY)
        crate_comp.set_collision_response_to_all_channels(unreal.CollisionResponseType.ECR_IGNORE)
    else:
        crate_comp.set_mobility(unreal.ComponentMobility.MOVABLE)
        crate_comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        info["movement_components"] = add_movement(crate)
    info["crate_body_editor"] = scene.read_body(crate_comp)
    pose = next(o for o in sidecar["objects"] if o["path"] == "crate")["motion_binding"]["initial_world_pose"]
    info["pose_t0"] = {"source_translation_m": pose["translation"], "source_rotation_xyzw": pose["rotation_xyzw"],
                       "engine_location_cm": cv.position_to_engine(pose["translation"]),
                       "engine_rotation_xyzw": cv.quat_xyzw_source_to_engine_xyzw(pose["rotation_xyzw"])}
    log(f"configured {MODE}: crate {crate.get_actor_label()}, collision {info['crate_collision']['boxes']}")


def add_component(actor, cls):
    sds = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    handles = sds.k2_gather_subobject_data_for_instance(actor)
    params = unreal.AddNewSubobjectParams(parent_handle=handles[0], new_class=cls, blueprint_context=None)
    handle, reason = sds.add_new_subobject(params)
    if not unreal.SubobjectDataBlueprintFunctionLibrary.is_handle_valid(handle):
        raise RuntimeError(f"could not add {cls.__name__}: {reason}")
    return unreal.SubobjectDataBlueprintFunctionLibrary.get_object(unreal.SubobjectDataBlueprintFunctionLibrary.get_data(handle))


def add_movement(actor):
    pm = add_component(actor, unreal.ProjectileMovementComponent)
    pm.set_editor_property("auto_activate", False)
    pm.set_editor_property("projectile_gravity_scale", 0.0)
    pm.set_editor_property("initial_speed", 0.0)
    pm.set_editor_property("should_bounce", False)
    pm.set_editor_property("initial_velocity_in_local_space", False)
    pm.set_editor_property("velocity", unreal.Vector(*V_CM_S))
    rm = add_component(actor, unreal.RotatingMovementComponent)
    rm.set_editor_property("auto_activate", False)
    rm.set_editor_property("rotation_rate", unreal.Rotator(roll=0.0, pitch=0.0, yaw=YAW_DEG_S))
    return {"projectile": {k: repr(pm.get_editor_property(k)) for k in ("auto_activate", "projectile_gravity_scale", "initial_speed",
                                                                         "initial_velocity_in_local_space", "velocity")},
            "rotating": {k: repr(rm.get_editor_property(k)) for k in ("auto_activate", "rotation_rate", "rotation_in_local_space")}}


def s_simulate():
    cap.begin_simulate()
    log("editor_play_simulate requested")


def s_wait_world():
    world = cap.game_world()
    if world is None:
        return False
    found = cap.tagged_actors(world).get(info["crate_key"], [])
    if len(found) != 1:
        return False
    state["world"] = world
    state["crate"] = found[0]
    state["crate_label"] = found[0].get_actor_label()
    state["crate_path"] = found[0].get_path_name()
    log(f"simulation world {world.get_path_name()} with the crate {found[0].get_path_name()}")
    return True


def s_record():
    recorder, used = cap.start_take({info["crate_key"]: state["crate"]}, log)
    state["recorder"] = recorder
    info["take_settings"] = used
    info["W_r"] = cap.world_time(state["world"])
    log(f"recording started at W_r = {info['W_r']}")


def s_wait_started():
    """Log the recorder's state and the world time each tick until it reports STARTED, then wait 3 ticks more."""
    st = state["recorder"].get_state()
    now = cap.world_time(state["world"])
    state.setdefault("recorder_states", []).append([now, repr(st)])
    if st == unreal.TakeRecorderState.STARTED:
        if "W_s" not in info:
            info["W_s"] = now
            log(f"recorder STARTED first seen at world time {now}")
        state["after_started"] = state.get("after_started", 0) + 1
        return state["after_started"] > 3
    return False


def s_motion():
    actor = state["crate"]
    comp = scene.mesh_of(actor)
    v = unreal.Vector(*V_CM_S)
    if MODE == "physics":
        comp.set_simulate_physics(True)
        comp.set_physics_linear_velocity(v)
        comp.set_physics_angular_velocity_in_degrees(unreal.Vector(0.0, 0.0, YAW_DEG_S))
        info["crate_body_simulation"] = scene.read_body(comp)
        try:
            info["crate_mass_kg"] = comp.get_mass()
            info["crate_inertia_kg_cm2"] = scene.vec(comp.get_inertia_tensor())
        except Exception as exc:  # noqa: BLE001
            info["crate_mass_kg"] = f"unavailable: {exc}"
    else:
        pm = actor.get_component_by_class(unreal.ProjectileMovementComponent)
        rm = actor.get_component_by_class(unreal.RotatingMovementComponent)
        if pm is None or rm is None:
            raise RuntimeError("the movement components are missing in the simulation world")
        pm.set_editor_property("velocity", v)
        pm.activate(True)
        rm.activate(True)
        info["movement_active"] = [pm.is_active(), rm.is_active()]
    info["W_0"] = cap.world_time(state["world"])
    log(f"motion started at W_0 = {info['W_0']}")


def s_wait_end():
    if state["recorder"].get_state() != unreal.TakeRecorderState.STARTED:
        raise RuntimeError(f"the take stopped before the script stopped it: {state['recorder'].get_state()!r}")
    return cap.world_time(state["world"]) >= info["W_0"] + RECORD_S + 0.05


def s_stop():
    info["W_stop"] = cap.world_time(state["world"])
    sequence = state["recorder"].get_sequence()
    cap.stop_take()
    state["sequence"] = sequence
    log(f"recording stopped at {info['W_stop']}; sequence {sequence.get_path_name() if sequence else None}")


def s_wait_finalized():
    """The take's keys are written after stop_recording returns (run route-kinematic-4 read none in
    the next tick); wait for the recorder to leave its recording state and for 60 more ticks."""
    state["finalize_ticks"] = state.get("finalize_ticks", 0) + 1
    recorder_state = repr(state["recorder"].get_state())
    if state["finalize_ticks"] == 1 or state["finalize_ticks"] % 30 == 0:
        log(f"after stop: tick {state['finalize_ticks']}, recorder state {recorder_state}")
    return state["finalize_ticks"] >= 60


def s_export():
    sequence = state["sequence"]
    raw = cap.export_take(sequence)
    raw["recorder_state"] = repr(state["recorder"].get_state())
    cap.write_json(os.path.join(RUN_DIR, "take-raw.json"), raw)
    actor_label = state["crate_label"]
    channels = raw["bindings"].get(actor_label)
    if not channels:
        raise RuntimeError(f"no transform channels for the actor binding {actor_label}; bindings {list(raw['bindings'])}")
    samples = cap.samples_from_channels(channels)
    taus = [s["tau"] for s in samples]
    steps = sorted(b - a for a, b in zip(taus, taus[1:]))
    info["key_count"] = len(samples)
    info["key_interval_s"] = {"min": steps[0], "median": steps[len(steps) // 2], "max": steps[-1]} if steps else None
    track = []
    for s in samples:
        t = info["W_s"] + s["tau"] - info["W_0"]
        # float32 world times put the t = 0 key at -3.7e-9 s (route-physics-judged-1); -1e-6 s is far below a step.
        if t > -1e-6:
            track.append({"t": round(max(t, 0.0), 9), "p": s["p"], "q": s["q"]})
    capture = {"schema": "ontokin.c278.capture/1", "case": f"route-test-{MODE}", "run": os.path.basename(RUN_DIR),
               "engine": {"version": unreal.SystemLibrary.get_engine_version()}, "route": "take-recorder/1",
               "inputs": info["inputs"],
               "settings": {"physics_step_s": info["key_interval_s"]["median"] if info["key_interval_s"] else None,
                            "time_mapping": "t = W_s + tau - W_0 (CAPTURE-ROUTE.md, revision of 2026-12-01)",
                            "W_r": info["W_r"], "W_s": info["W_s"], "W_0": info["W_0"],
                            "take": info["take_settings"], "mode": MODE},
               "frame": {"length": "cm", "axes": "engine world: X forward, Y right, Z up, left-handed", "rotation": "quaternion [x, y, z, w]"},
               "time": {"unit": "s", "meaning": "the simulation time of the state that the sample holds; 0 is the state before the first step"},
               "tracked": [info["crate_key"]],
               "tracks": {info["crate_key"]: {"engine_object": state["crate_path"], "samples": track}}}
    cap.write_json(os.path.join(RUN_DIR, "capture.json"), capture)
    log(f"exported {len(samples)} keys, {len(track)} samples at t >= 0; key interval {info['key_interval_s']}")


def s_end():
    cap.end_simulate()
    log("end play requested")


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    info.pop("sidecar", None)
    info["recorder_states"] = state.get("recorder_states")
    cap.write_json(os.path.join(RUN_DIR, "route-test.json"), info)
    cap.write_json(os.path.join(RUN_DIR, "route-log.json"), {"ok": error is None, "error": error, "log": state["log"]})
    state["done"] = True
    unreal.SystemLibrary.quit_editor()


# Each entry runs once; a waiting entry returns False until its condition holds.
STEPS = [s_setup, s_simulate, s_wait_world, s_record, s_wait_started, s_motion, s_wait_end, s_stop, s_end, s_wait_finalized, s_export]
WAITING = {s_wait_world, s_wait_started, s_wait_end, s_wait_finalized}


def tick(_delta):
    # stop_recording pumps editor ticks while it runs, which re-entered this callback and ran the
    # next steps early (run route-kinematic-5); a re-entrant call does nothing.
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
            if state["ticks_waited"] > 3600:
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
log(f"registered; mode {MODE}")
