"""C278 capture helpers inside the editor: Simulate In Editor and the Take Recorder route (TASK-017).

CAPTURE-ROUTE.md fixes the route and its settings. These helpers are called from Slate post-tick
callbacks only. They start and stop the recording, read the simulation world's time, and read
the recorded keys after the recording has stopped. They never read or write a tracked transform
while the simulation runs.
"""
import json
import math
import os

import unreal

TAG = "ontokin:"


def editor_world():
    return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()


def game_world():
    return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()


def world_time(world):
    return unreal.GameplayStatics.get_time_seconds(world)


def actors_in(world):
    return unreal.GameplayStatics.get_all_actors_of_class(world, unreal.Actor)


def tagged_actors(world):
    found = {}
    for actor in actors_in(world):
        for tag in actor.tags:
            text = str(tag)
            if text.startswith(TAG):
                found.setdefault(text[len(TAG):], []).append(actor)
    return found


def begin_simulate():
    unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_play_simulate()


def end_simulate():
    unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play()


def settings_of(obj, names):
    out = {}
    for name in names:
        try:
            value = obj.get_editor_property(name)
            out[name] = value if isinstance(value, (bool, int, float, str)) else repr(value)
        except Exception as exc:  # noqa: BLE001
            out[name] = f"unavailable: {type(exc).__name__}"
    return out


def start_take(actors_by_key, log):
    """Start Take Recorder on the given simulation-world actors with the settings of CAPTURE-ROUTE.md."""
    sources = unreal.new_object(unreal.TakeRecorderSources)
    for key, actor in actors_by_key.items():
        src = sources.add_source(unreal.TakeRecorderActorSource)
        src.set_editor_property("target", actor)
        src.set_editor_property("reduce_keys", False)
    params = unreal.TakeRecorderParameters()
    user = params.get_editor_property("user")
    user.set_editor_property("countdown_seconds", 0.0)
    user.set_editor_property("save_recorded_assets", False)
    user.set_editor_property("maximize_viewport", False)
    user.set_editor_property("engine_time_dilation", 1.0)
    user.set_editor_property("auto_lock", False)
    user.set_editor_property("stop_at_playback_end", False)
    # The timecode estimator can report a backward step when the game thread runs late, and a take
    # then stops as on a timecode rollover (run falling-box-run-1, one tick after STARTED).
    user.set_editor_property("stop_on_rollover", False)
    # A part that never moves kept no keys at all (runs falling-box-run-2 and pendulum-run-1);
    # redundant-track removal is off so that its constant pose stays in the take.
    user.set_editor_property("remove_redundant_tracks", False)
    params.set_editor_property("user", user)
    project = params.get_editor_property("project")
    project.set_editor_property("record_to_possessable", True)
    project.set_editor_property("start_at_current_timecode", False)
    project.set_editor_property("show_notifications", False)
    project.set_editor_property("record_sources_into_sub_sequences", False)
    # The parameter struct starts with an empty take folder, which start_recording refuses as
    # "/Game/ is not a valid asset path" (run route-kinematic-2); nothing is saved there.
    folder = unreal.DirectoryPath()
    folder.set_editor_property("path", "/Game/C278/Takes")
    project.set_editor_property("root_take_save_dir", folder)
    project.set_editor_property("take_save_dir", "{slate}_{take}")
    clock_names = [n for n in dir(unreal.UpdateClockSource) if n.isupper()]
    # TICK: the take follows the engine tick. PLAY_EVERY_FRAME left every key at the take's start
    # (runs route-kinematic-judged-2 and route-physics-judged-2). Under load the TICK timeline once
    # jumped seven frames ahead of the simulation (run pendulum-run-6); scripts/host/check_timeline.py
    # finds such a run, which is then invalid (CAPTURE-ROUTE.md).
    project.set_editor_property("recording_clock_source", unreal.UpdateClockSource.TICK)
    params.set_editor_property("project", project)
    # start_recording needs a base level sequence and a slate (run route-kinematic-1); the base
    # sequence is created in memory and never saved.
    meta = unreal.new_object(unreal.TakeMetaData)
    meta.set_slate("C278")
    meta.set_take_number(1)
    meta_notes = {"slate": "C278", "take_number": 1}
    # A take follows the timecode provider's rate unless told otherwise (TakeMetaData.h:
    # bFrameRateFromTimecode defaults to true), which gave 24 fps (run route-kinematic-7-diagnostic).
    meta.set_frame_rate_from_timecode(False)
    meta.set_frame_rate(unreal.FrameRate(60, 1))
    rate = meta.get_frame_rate()
    meta_notes["frame_rate"] = [rate.numerator, rate.denominator]
    meta_notes["frame_rate_from_timecode"] = meta.get_frame_rate_from_timecode()
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    sequence = tools.create_asset("C278TakeBase", "/Game/C278/Takes", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    # The take records at its sequence's display rate and steps the simulation at that rate while
    # it records: a default base sequence (24 fps) gave keys and steps of 1/24 s (run
    # route-kinematic-6). The trial's step is 1/60 s.
    sequence.set_display_rate(unreal.FrameRate(60, 1))
    recorder = unreal.TakeRecorderBlueprintLibrary.start_recording(sequence, sources, meta, params)
    used = {"user": settings_of(user, ["countdown_seconds", "save_recorded_assets", "maximize_viewport", "engine_time_dilation",
                                       "auto_lock", "stop_at_playback_end", "stop_on_rollover", "remove_redundant_tracks",
                                       "reduce_keys_tolerance"]),
            "project": settings_of(project, ["record_to_possessable", "start_at_current_timecode", "show_notifications",
                                             "record_sources_into_sub_sequences", "recording_clock_source", "take_save_dir",
                                             "root_take_save_dir"]),
            "reduce_keys": False, "clock_sources_available": clock_names, "base_sequence": sequence.get_path_name() if sequence else None,
            "meta_data": meta_notes}
    return recorder, used


def stop_take():
    unreal.TakeRecorderBlueprintLibrary.stop_recording()


def frame_time_seconds(frame_time, rate):
    ticks = frame_time.frame_number.value + frame_time.sub_frame
    return ticks * rate.denominator / rate.numerator


def export_take(sequence):
    """Every binding's transform keys: {binding name: {channel name: [[tau_s, value], ...]}} and the rates."""
    rate = sequence.get_tick_resolution()
    display = sequence.get_display_rate()
    out = {"tick_resolution": [rate.numerator, rate.denominator], "display_rate": [display.numerator, display.denominator],
           "sequence": sequence.get_path_name(), "bindings": {}}
    out["defaults"] = {}
    for binding in sequence.get_bindings():
        name = str(binding.get_display_name())
        channels, defaults = {}, {}
        for track in binding.get_tracks():
            if not isinstance(track, unreal.MovieScene3DTransformTrack):
                continue
            for section in track.get_sections():
                for channel in section.get_all_channels():
                    keys = channel.get_keys()
                    cname = str(channel.get_name())
                    channels[cname] = [
                        [frame_time_seconds(k.get_time(unreal.MovieSceneTimeUnit.TICK_RESOLUTION), rate), k.get_value()] for k in keys]
                    # The recorder adds a key only when the transform changes, and keeps the pose of a
                    # part that never moves as the section's default (MovieScene3DTransformTrackRecorder.h:
                    # ShouldAddNewKey, DefaultTransform).
                    defaults[cname] = channel.get_default() if channel.has_default() else None
        out["bindings"][name] = channels
        out["defaults"][name] = defaults
    return out


def sample_from_defaults(defaults):
    """The constant pose of a part that never moved, from its transform channels' default values."""
    names = {"x": "Location.X", "y": "Location.Y", "z": "Location.Z", "roll": "Rotation.X", "pitch": "Rotation.Y", "yaw": "Rotation.Z"}
    values = {}
    for short, full in names.items():
        match = [c for c in defaults if c == full or c.startswith(full + "_")]
        if len(match) != 1 or defaults[match[0]] is None:
            return None
        values[short] = defaults[match[0]]
    q = unreal.Rotator(roll=values["roll"], pitch=values["pitch"], yaw=values["yaw"]).quaternion()
    return {"p": [values["x"], values["y"], values["z"]], "q": [q.x, q.y, q.z, q.w]}


def samples_from_channels(channels):
    """Join the nine channels into samples {tau, p, q} where every channel has a key at the same time."""
    names = {"x": "Location.X", "y": "Location.Y", "z": "Location.Z", "roll": "Rotation.X", "pitch": "Rotation.Y", "yaw": "Rotation.Z"}
    maps = {}
    for short, full in names.items():
        # The installed build names the channels with a suffix, such as "Location.X_0" (run route-kinematic-4).
        match = [c for c in channels if c == full or c.startswith(full + "_")]
        if len(match) != 1:
            raise KeyError(f"channel {full} not recorded exactly once; channels: {sorted(channels)}")
        maps[short] = {round(t, 9): v for t, v in channels[match[0]]}
    times = sorted(set.intersection(*(set(m) for m in maps.values())))
    samples = []
    for tau in times:
        q = unreal.Rotator(roll=maps["roll"][tau], pitch=maps["pitch"][tau], yaw=maps["yaw"][tau]).quaternion()
        samples.append({"tau": tau, "p": [maps["x"][tau], maps["y"][tau], maps["z"][tau]], "q": [q.x, q.y, q.z, q.w]})
    return samples


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
