"""Render fixed views of a simulated case from its judged capture (REQ-024, TASK-018, TASK-019).

Run unattended through scripts/host/run_editor.py (default launch, -ExecCmds) with:

    C278_CASE      falling-box or pendulum
    C278_INPUTS    the delivery directory holding CASE/CASE.glb and its sidecar
    C278_CAPTURE   the judged capture.json whose motion is shown
    C278_TIMES     optional: comma-separated simulation times in seconds to render

The case is imported as in replay_case.py, with physics and collision off. A level sequence is
built from the capture's samples. Two lights and two scene captures are placed: a side view
across the motion's plane, and a three-quarter view. In Simulate In Editor the sequence is held
at each chosen time's frame, by a jump, and after two ticks each view is rendered, unlit and lit,
into C278_RUN_DIR/renders. The images show the captured motion as the engine draws it. They are
for visual inspection and are not measurements.
"""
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
import c278_scene as scene  # noqa: E402

CASE = os.environ["C278_CASE"]
INPUTS = os.environ["C278_INPUTS"]
CAPTURE = os.environ["C278_CAPTURE"]
RUN_DIR = os.environ["C278_RUN_DIR"]
DEFAULT_TIMES = {"falling-box": "0,0.2,0.4,0.5,0.7,1.0", "pendulum": "0,0.32,0.64,0.96,1.28,2.56"}
TIMES = [float(x) for x in os.environ.get("C278_TIMES", DEFAULT_TIMES[CASE]).split(",")]
FPS = 60
SIZE = (1280, 720)
WAIT_S = 40.0

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "done": False, "ticks": 0, "index": 0, "phase": "jump"}
info = {"case": CASE, "capture": CAPTURE, "times_s": TIMES, "images": []}


def log(message):
    state["log"].append({"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message})
    unreal.log("C278 render: " + message)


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
    scene.blank_map()
    glb, sidecar, hashes = scene.load_case(INPUTS, CASE)
    info["inputs"] = hashes
    parts = scene.find_parts(sidecar, scene.import_scene(glb, CASE))
    seq = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        f"C278Render_{CASE.replace('-', '_')}", "/Game/C278/Renders", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(FPS, 1))
    last, lo, hi = 0, [math.inf] * 3, [-math.inf] * 3
    for key in original["tracked"]:
        actor = parts[key]
        scene.detach(actor)
        comp = scene.mesh_of(actor)
        comp.set_mobility(unreal.ComponentMobility.MOVABLE)
        comp.set_simulate_physics(False)
        comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        section = seq.add_possessable(actor).add_track(unreal.MovieScene3DTransformTrack).add_section()
        samples = original["tracks"][key]["samples"]
        frames = [int(round(s["t"] * FPS)) for s in samples]
        section.set_range(0, max(frames) + 1)
        chans = channel_map(section)
        for f, s in zip(frames, samples):
            rot = unreal.Quat(*s["q"]).rotator()
            for name, value in {"Location.X": s["p"][0], "Location.Y": s["p"][1], "Location.Z": s["p"][2], "Rotation.X": rot.roll,
                                "Rotation.Y": rot.pitch, "Rotation.Z": rot.yaw, "Scale.X": 1.0, "Scale.Y": 1.0, "Scale.Z": 1.0}.items():
                chans[name].add_key(unreal.FrameNumber(f), value, 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE,
                                    unreal.MovieSceneKeyInterpolation.LINEAR)
            for i in range(3):
                lo[i], hi[i] = min(lo[i], s["p"][i]), max(hi[i], s["p"][i])
        last = max(last, max(frames))
    seq.set_playback_start(0)
    seq.set_playback_end(last + 1)
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    seq_actor = sub.spawn_actor_from_class(unreal.LevelSequenceActor, unreal.Vector(0, 0, 0))
    seq_actor.set_sequence(seq)
    state["seq_label"] = seq_actor.get_actor_label()
    state["keys"] = original["tracked"]
    sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=-50, yaw=30))
    fill = sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=35, yaw=-150))
    fill.get_component_by_class(unreal.DirectionalLightComponent).set_editor_property("intensity", 3.0)
    fill.get_component_by_class(unreal.DirectionalLightComponent).set_editor_property("cast_shadows", False)
    center = [(a + b) / 2 for a, b in zip(lo, hi)]
    extent = max(max(b - a for a, b in zip(lo, hi)), 60.0) + 60.0
    distance = extent * 3.0
    views = {"side": [0, -1, 0], "three-quarter": [-1, -1, 0.6]}
    state["capture_labels"] = {}
    for name, d in views.items():
        n = math.sqrt(sum(x * x for x in d))
        eye = unreal.Vector(*[c + distance * x / n for c, x in zip(center, d)])
        rot = unreal.MathLibrary.find_look_at_rotation(eye, unreal.Vector(*center))
        cap_actor = sub.spawn_actor_from_class(unreal.SceneCapture2D, eye, rot)
        comp = cap_actor.get_component_by_class(unreal.SceneCaptureComponent2D)
        comp.set_editor_property("fov_angle", 30.0)
        comp.set_editor_property("capture_every_frame", False)
        comp.set_editor_property("capture_on_movement", False)
        state["capture_labels"][name] = cap_actor.get_actor_label()
    info["framing"] = {"center_cm": center, "extent_cm": extent, "distance_cm": distance, "views": views, "fov_deg": 30.0}
    info["sequence_frames"] = last + 1
    log(f"setup: {last + 1} frames, framing {info['framing']}")


def s_simulate():
    cap.begin_simulate()


def s_wait_world():
    world = cap.game_world()
    if world is None:
        return False
    actors = {a.get_actor_label(): a for a in cap.actors_in(world)}
    if state["seq_label"] not in actors or any(l not in actors for l in state["capture_labels"].values()):
        return False
    state["world"] = world
    state["player"] = actors[state["seq_label"]].get_editor_property("sequence_player")
    state["captures"] = {v: actors[l].get_component_by_class(unreal.SceneCaptureComponent2D) for v, l in state["capture_labels"].items()}
    state["wait_until"] = time.monotonic() + WAIT_S
    return True


def s_wait_shaders():
    return time.monotonic() >= state["wait_until"]


def s_frames():
    """For each time: jump to its frame, wait two ticks, then render every view unlit and lit."""
    if state["index"] >= len(TIMES):
        return True
    t = TIMES[state["index"]]
    frame = min(int(round(t * FPS)), info["sequence_frames"] - 1)
    if state["phase"] == "jump":
        params = unreal.MovieSceneSequencePlaybackParams(frame=unreal.FrameTime(unreal.FrameNumber(frame)), time=0.0,
                                                         position_type=unreal.MovieScenePositionType.FRAME,
                                                         update_method=unreal.UpdatePositionMethod.JUMP)
        state["player"].set_playback_position(params)
        state["phase"], state["ticks"] = "wait", 0
        return False
    if state["phase"] == "wait":
        state["ticks"] += 1
        if state["ticks"] >= 2:
            state["phase"] = "render"
        return False
    folder = os.path.join(RUN_DIR, "renders")
    os.makedirs(folder, exist_ok=True)
    for view, comp in state["captures"].items():
        for kind, lighting in (("unlit", False), ("lit", True)):
            rt = unreal.RenderingLibrary.create_render_target2d(state["world"], SIZE[0], SIZE[1], unreal.TextureRenderTargetFormat.RTF_RGBA8)
            comp.set_editor_property("texture_target", rt)
            comp.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
            comp.set_editor_property("show_flag_settings", [unreal.EngineShowFlagsSetting(show_flag_name="Lighting", enabled=lighting)])
            comp.capture_scene()
            name = f"{CASE}-t{t:.2f}-{view}-{kind}.png"
            unreal.RenderingLibrary.export_render_target(state["world"], rt, folder, name)
            info["images"].append({"file": name, "t_s": t, "frame": frame, "view": view, "kind": kind})
    log(f"rendered t = {t} (frame {frame})")
    state["index"] += 1
    state["phase"] = "jump"
    return False


def s_end():
    cap.end_simulate()


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    cap.write_json(os.path.join(RUN_DIR, "render.json"), info)
    cap.write_json(os.path.join(RUN_DIR, "render-log.json"), {"ok": error is None, "error": error, "log": state["log"]})
    state["done"] = True
    unreal.SystemLibrary.quit_editor()


STEPS = [s_setup, s_simulate, s_wait_world, s_wait_shaders, s_frames, s_end]
WAITING = {s_wait_world, s_wait_shaders, s_frames}


def tick(_delta):
    if state["done"] or state.get("busy"):
        return
    state["busy"] = True
    try:
        if state["step"] >= len(STEPS):
            state["ticks_after"] = state.get("ticks_after", 0) + 1
            if state["ticks_after"] > 30:
                finish()
            return
        fn = STEPS[state["step"]]
        if fn in WAITING and not fn():
            return
        if fn not in WAITING:
            fn()
        state["step"] += 1
    except Exception:  # noqa: BLE001
        log("error: " + traceback.format_exc())
        try:
            cap.end_simulate()
        except Exception:  # noqa: BLE001
            pass
        finish(traceback.format_exc())
    finally:
        state["busy"] = False


state["handle"] = unreal.register_slate_post_tick_callback(tick)
log(f"registered; render {CASE}")
