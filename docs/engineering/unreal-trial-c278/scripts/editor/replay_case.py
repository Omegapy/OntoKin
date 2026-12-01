"""Replay one judged capture on the same bodies without simulating them (TASK-020; REFERENCE-AND-TOLERANCES.md, "Replay").

Run unattended through scripts/host/run_editor.py with --launch exec-cmds and the environment:

    C278_CASE      falling-box or pendulum
    C278_INPUTS    the delivery directory holding CASE/CASE.glb and its sidecar
    C278_CAPTURE   the judged capture.json to replay

The case is imported and its parts found as in run_case.py, with physics off and collision off on
every part, so that nothing is simulated. A level sequence is built in memory from the capture:
one possessable binding per tracked part and one transform key per captured sample, at frame
round(60 t) of a 60 fps sequence, with the engine quaternion turned into the engine's rotator.
The sequence plays in Simulate In Editor while the same route as the cases records the parts
(CAPTURE-ROUTE.md): Take Recorder, the time mapping t = W_s + tau - W_0, where W_0 is the world
time at which the sequence is placed at frame 0 and starts to play. Python does not touch a
tracked transform while the sequence plays.

Results in C278_RUN_DIR: replay.json (ontokin.c278.capture/1 of the replay), take-raw.json,
replay-setup.json (the physics state of each part during the replay) and replay-log.json.
"""
import json
import os
import sys
import time
import traceback

import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import c278_capture as cap  # noqa: E402
import c278_scene as scene  # noqa: E402

CASE = os.environ["C278_CASE"]
INPUTS = os.environ["C278_INPUTS"]
CAPTURE = os.environ["C278_CAPTURE"]
RUN_DIR = os.environ["C278_RUN_DIR"]
FPS = 60

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "done": False, "ticks_waited": 0}
setup = {"case": CASE, "replayed_capture": CAPTURE}


def log(message):
    state["log"].append({"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message})
    unreal.log("C278 replay: " + message)


def channel_map(section):
    out = {}
    for ch in section.get_all_channels():
        name = str(ch.get_name())
        for full in ("Location.X", "Location.Y", "Location.Z", "Rotation.X", "Rotation.Y", "Rotation.Z", "Scale.X", "Scale.Y", "Scale.Z"):
            if name == full or name.startswith(full + "_"):
                out[full] = ch
    return out


def s_setup():
    original = json.load(open(CAPTURE, "r", encoding="utf-8"))
    state["original"] = original
    setup["original_inputs"] = original["inputs"]
    scene.blank_map()
    glb, sidecar, hashes = scene.load_case(INPUTS, CASE)
    setup["inputs"] = hashes
    if hashes["glb_sha256"] != original["inputs"]["glb_sha256"]:
        raise RuntimeError("the capture was not made from this GLB")
    placed = scene.import_scene(glb, CASE)
    parts = scene.find_parts(sidecar, placed)
    state["keys"] = original["tracked"]
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    seq = tools.create_asset(f"C278Replay_{CASE.replace('-', '_')}", "/Game/C278/Replays", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(FPS, 1))
    last = 0
    setup["bodies"] = {}
    for key in state["keys"]:
        actor = parts[key]
        scene.detach(actor)
        comp = scene.mesh_of(actor)
        comp.set_mobility(unreal.ComponentMobility.MOVABLE)
        comp.set_simulate_physics(False)
        comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        binding = seq.add_possessable(actor)
        track = binding.add_track(unreal.MovieScene3DTransformTrack)
        section = track.add_section()
        samples = original["tracks"][key]["samples"]
        frames = [int(round(s["t"] * FPS)) for s in samples]
        if any(abs(f - s["t"] * FPS) > 1e-3 for f, s in zip(frames, samples)):
            raise RuntimeError(f"{key}: a captured time is not on a 1/60 s frame")
        section.set_range(0, max(frames) + 1)
        chans = channel_map(section)
        for f, s in zip(frames, samples):
            rot = unreal.Quat(*s["q"]).rotator()
            values = {"Location.X": s["p"][0], "Location.Y": s["p"][1], "Location.Z": s["p"][2],
                      "Rotation.X": rot.roll, "Rotation.Y": rot.pitch, "Rotation.Z": rot.yaw,
                      "Scale.X": 1.0, "Scale.Y": 1.0, "Scale.Z": 1.0}
            for name, value in values.items():
                chans[name].add_key(unreal.FrameNumber(f), value, 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE,
                                    unreal.MovieSceneKeyInterpolation.LINEAR)
        last = max(last, max(frames))
        setup["bodies"][key] = {"label": actor.get_actor_label(), "keys": len(samples), "body_editor": scene.read_body(comp)}
    seq.set_playback_start(0)
    seq.set_playback_end(last + 1)
    setup["sequence_frames"] = last + 1
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    seq_actor = sub.spawn_actor_from_class(unreal.LevelSequenceActor, unreal.Vector(0, 0, 0))
    seq_actor.set_sequence(seq)
    state["seq_actor_label"] = seq_actor.get_actor_label()
    state["seq"] = seq
    state["duration"] = last / FPS
    log(f"sequence of {last + 1} frames for {state['keys']}")


def s_simulate():
    cap.begin_simulate()


def s_wait_world():
    world = cap.game_world()
    if world is None:
        return False
    tagged = cap.tagged_actors(world)
    actors = {}
    for key in state["keys"]:
        found = tagged.get(key, [])
        if len(found) != 1:
            return False
        actors[key] = found[0]
    seq_actor = next((a for a in cap.actors_in(world) if a.get_actor_label() == state["seq_actor_label"]), None)
    if seq_actor is None:
        return False
    # LevelSequenceActor.get_sequence_player is not exposed to Python in this build (run
    # replay-falling-box-final-1); the actor's sequence_player property is read instead, or a player
    # is created in the simulation world.
    player = None
    try:
        player = seq_actor.get_editor_property("sequence_player")
        setup["player_source"] = "LevelSequenceActor.sequence_player"
    except Exception as exc:  # noqa: BLE001
        log(f"sequence_player unavailable: {exc}")
    if player is None:
        player, _actor = unreal.LevelSequencePlayer.create_level_sequence_player(world, state["seq"], unreal.MovieSceneSequencePlaybackSettings())
        setup["player_source"] = "LevelSequencePlayer.create_level_sequence_player in the simulation world"
    state["world"], state["actors"], state["player"] = world, actors, player
    state["labels"] = {k: a.get_actor_label() for k, a in actors.items()}
    state["paths"] = {k: a.get_path_name() for k, a in actors.items()}
    return True


def s_record():
    recorder, used = cap.start_take(state["actors"], log)
    state["recorder"] = recorder
    setup["take_settings"] = used
    setup["W_r"] = cap.world_time(state["world"])


def s_wait_started():
    st = state["recorder"].get_state()
    if st == unreal.TakeRecorderState.STARTED:
        if "W_s" not in setup:
            setup["W_s"] = cap.world_time(state["world"])
        state["after_started"] = state.get("after_started", 0) + 1
        return state["after_started"] > 3
    return False


def s_play():
    player = state["player"]
    params = unreal.MovieSceneSequencePlaybackParams(frame=unreal.FrameTime(unreal.FrameNumber(0)), time=0.0,
                                                     position_type=unreal.MovieScenePositionType.FRAME,
                                                     update_method=unreal.UpdatePositionMethod.JUMP)
    player.set_playback_position(params)
    player.play()
    setup["W_0"] = cap.world_time(state["world"])
    setup["physics_during_replay"] = {k: scene.read_body(scene.mesh_of(a)) for k, a in state["actors"].items()}
    log(f"sequence placed at frame 0 and playing at W_0 = {setup['W_0']}")


def s_wait_end():
    if state["recorder"].get_state() != unreal.TakeRecorderState.STARTED:
        raise RuntimeError(f"the take stopped before the script stopped it: {state['recorder'].get_state()!r}")
    return cap.world_time(state["world"]) >= setup["W_0"] + state["duration"] + 0.1


def s_stop():
    setup["W_stop"] = cap.world_time(state["world"])
    state["sequence"] = state["recorder"].get_sequence()
    cap.stop_take()


def s_end():
    cap.end_simulate()


def s_wait_finalized():
    state["finalize_ticks"] = state.get("finalize_ticks", 0) + 1
    return state["finalize_ticks"] >= 60


def s_export():
    raw = cap.export_take(state["sequence"])
    cap.write_json(os.path.join(RUN_DIR, "take-raw.json"), raw)
    tracks, notes = {}, {}
    for key in state["keys"]:
        channels = raw["bindings"].get(state["labels"][key])
        samples = []
        if channels:
            for s in cap.samples_from_channels(channels):
                samples.append({"t": round(setup["W_s"] + s["tau"] - setup["W_0"], 9), "p": s["p"], "q": s["q"]})
        kept = [dict(s, t=max(s["t"], 0.0)) for s in samples if s["t"] > -1e-6]
        before = [s for s in samples if s["t"] <= -1e-6]
        if (not kept or kept[0]["t"] > 0.0) and before:
            # The recorder keys only on change; with no key at t = 0, the state at t = 0 is that of the
            # last key before it (CAPTURE-ROUTE.md, "A part that never moves").
            kept = [dict(before[-1], t=0.0)] + kept
            notes[key] = "no key at t = 0: the last key before t = 0 holds the state at t = 0"
        if not kept:
            constant = cap.sample_from_defaults(raw["defaults"].get(state["labels"][key], {}))
            if constant is None:
                raise RuntimeError(f"{key}: neither keys nor default values in the take")
            kept = [dict(constant, t=0.0)]
            notes[key] = "no key in the take: the part never moved, and its pose is the take's default transform, given at t = 0"
        tracks[key] = {"engine_object": state["paths"][key], "samples": kept}
    taus = sorted({round(s["tau"], 9) for key in state["keys"] if raw["bindings"].get(state["labels"][key])
                   for s in cap.samples_from_channels(raw["bindings"][state["labels"][key]])})
    steps = sorted(b - a for a, b in zip(taus, taus[1:]))
    replay = {"schema": "ontokin.c278.capture/1", "case": f"replay-{CASE}", "run": os.path.basename(RUN_DIR),
              "engine": {"version": unreal.SystemLibrary.get_engine_version()}, "route": "take-recorder/1", "inputs": setup["inputs"],
              "settings": {"physics_step_s": steps[len(steps) // 2] if steps else None, "simulated": False,
                           "time_mapping": "t = W_s + tau - W_0, W_0 the world time at which the sequence is placed at frame 0 and plays",
                           "W_r": setup["W_r"], "W_s": setup["W_s"], "W_0": setup["W_0"], "W_stop": setup["W_stop"],
                           "take": setup["take_settings"], "replayed_capture": CAPTURE},
              "frame": {"length": "cm", "axes": "engine world: X forward, Y right, Z up, left-handed", "rotation": "quaternion [x, y, z, w]"},
              "time": {"unit": "s", "meaning": "the replayed state's time on the original capture's timeline"},
              "tracked": state["keys"], "tracks": tracks, "notes": notes}
    cap.write_json(os.path.join(RUN_DIR, "replay.json"), replay)
    log(f"exported {[len(t['samples']) for t in tracks.values()]} samples; notes {notes}")


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    cap.write_json(os.path.join(RUN_DIR, "replay-setup.json"), setup)
    cap.write_json(os.path.join(RUN_DIR, "replay-log.json"), {"ok": error is None, "error": error, "log": state["log"]})
    state["done"] = True
    unreal.SystemLibrary.quit_editor()


STEPS = [s_setup, s_simulate, s_wait_world, s_record, s_wait_started, s_play, s_wait_end, s_stop, s_end, s_wait_finalized, s_export]
WAITING = {s_wait_world, s_wait_started, s_wait_end, s_wait_finalized}


def tick(_delta):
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
log(f"registered; replay {CASE} from {os.path.basename(os.path.dirname(CAPTURE))}")
