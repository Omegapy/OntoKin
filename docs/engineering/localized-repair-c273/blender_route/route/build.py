"""Build the keyed-rack assembly in Blender and export it as glTF binary: the route's build command.

Run it from the closure's directory (``assembly.py`` beside ``route/``) with the recorded Blender
and the C273 recipe:

    BLENDER --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 \\
      --python-expr "import sys; sys.dont_write_bytecode = True" \\
      --python route/build.py -- --entry assembly.py --out OUTPUT_DIR

In this order: OUTPUT_DIR must exist and be empty; the entry is read and the route's unit check
runs on its quantities, before any scene is built and before anything is written (a refused
length prints one ``C273-REFUSAL`` line and stops); then the scene is built from Blender's
factory-empty state with the definitions and the entry, the actions are keyed, and Blender's glTF
exporter writes ``OUTPUT_DIR/assembly.glb`` with fixed settings.

Exit status: 0 built; 3 refused by the unit check; 2 a bad command line, entry or OUTPUT_DIR;
1 any other error (Blender's ``--python-exit-code 1``).
"""
import argparse
import runpy
import sys
from pathlib import Path

import bpy

CLOSURE = Path(__file__).resolve().parents[1]
if str(CLOSURE) not in sys.path:
    sys.path.insert(0, str(CLOSURE))

from route import definitions, quantities, unit_check  # noqa: E402  (needs the closure on sys.path)

OUTPUT = "assembly.glb"
FPS = 24
EXPORT_SETTINGS = {
    "export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
    "export_animations": True, "export_animation_mode": "ACTIVE_ACTIONS",
    "export_force_sampling": True, "export_frame_step": 1, "export_frame_range": True,
    "export_anim_slide_to_zero": False, "export_optimize_animation_size": False,
    "export_texcoords": False, "export_normals": True, "export_materials": "EXPORT",
    "export_cameras": False, "export_lights": False,
}
RECORD_UNITS = {"length": "m", "time": "s", "angle": "rad", "mass": "kg"}


def fail(message):
    print(f"route/build.py: {message}", file=sys.stderr, flush=True)
    sys.exit(2)


def arguments():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(prog="route/build.py",
                                     description="Build and export the keyed-rack assembly.")
    parser.add_argument("--entry", required=True, help="the closure's entry, assembly.py")
    parser.add_argument("--out", required=True, help="an existing, empty output directory")
    return parser.parse_args(argv)


def scalar(value, where):
    if isinstance(value, (tuple, list)):
        raise quantities.EntryError(f"{where} must be a number, not a vector")
    return value


def vector3(value, where):
    if not (isinstance(value, tuple) and len(value) == 3):
        raise quantities.EntryError(f"{where} must be a vector of three numbers")
    return value


def rgba(value, where):
    if not (isinstance(value, (tuple, list)) and len(value) == 4
            and all(isinstance(c, (int, float)) and 0.0 <= c <= 1.0 for c in value)):
        raise quantities.EntryError(f"{where} must be four numbers from 0 to 1")
    return tuple(float(c) for c in value)


def frames(seconds, where):
    """A time on the scene's frame grid, as a frame number."""
    count = round(seconds * FPS)
    if abs(seconds * FPS - count) > 1e-9:
        raise quantities.EntryError(f"{where} is not a whole number of frames at {FPS} per second")
    return count


def read(entry):
    """The entry's assembly with every quantity in base units, ready for the definitions."""
    q = quantities.magnitude
    scene = entry["SCENE"]
    racks = {}
    for name, rack in entry["RACKS"].items():
        fingers = {}
        for mount, own in rack.get("fingers", {}).items():
            path = f'{name}.fingers["{mount}"]'
            strays = [parameter for parameter in own if parameter not in ("length", "tint")]
            if strays:
                raise quantities.EntryError(f"{path} has no parameters {strays}")
            fingers[mount] = {}
            if "length" in own:
                fingers[mount]["length"] = scalar(q(own["length"], "length", f"{path}.length"),
                                                  f"{path}.length")
            if "tint" in own:
                fingers[mount]["tint"] = rgba(own["tint"], f"{path}.tint")
        racks[name] = {
            "location": vector3(q(rack["location"], "length", f"{name}.location"),
                                f"{name}.location"),
            "size": vector3(q(rack["size"], "length", f"{name}.size"), f"{name}.size"),
            "finger_length": scalar(q(rack["finger_length"], "length", f"{name}.finger_length"),
                                    f"{name}.finger_length"),
            "mounts": {mount: vector3(q(offset, "length", f'{name}.mounts["{mount}"]'),
                                      f'{name}.mounts["{mount}"]')
                       for mount, offset in rack["mounts"].items()},
            "fingers": fingers,
        }
    actions = {}
    for name, action in entry["ACTIONS"].items():
        where = f"ACTIONS[{name!r}]"
        duration = scalar(q(action["duration"], "time", f"{where}.duration"), f"{where}.duration")
        if duration <= 0.0:
            raise quantities.EntryError(f"{where}.duration must be positive")
        if action["kind"] == "tween":
            value, unit = quantities.split(action["target"], f"{where}.target")
            rack_name, mount = action["hinge"]
            if rack_name not in racks or mount not in racks[rack_name]["mounts"]:
                raise quantities.EntryError(f"{where} names no finger's hinge: {action['hinge']!r}")
            actions[name] = {"kind": "tween", "hinge": (rack_name, mount),
                             "target": {"value": float(scalar(value, f"{where}.target")),
                                        "unit": unit},
                             "target_rad": q(action["target"], "angle", f"{where}.target"),
                             "duration_s": duration}
        elif action["kind"] == "move":
            if action["object"] not in racks or action["frame"] != "world":
                raise quantities.EntryError(f"{where} can only move a rack in the world frame")
            actions[name] = {"kind": "move", "object": action["object"],
                             "velocity": vector3(q(action["velocity"], "velocity",
                                                   f"{where}.velocity"), f"{where}.velocity"),
                             "duration_s": duration}
        else:
            raise quantities.EntryError(f"{where} has the unknown kind {action['kind']!r}")
    events = []
    for index, event in enumerate(entry["EVENTS"]):
        where = f"EVENTS[{index}]"
        if event["mode"] != "sequence":
            raise quantities.EntryError(f"{where} has the unknown mode {event['mode']!r}")
        strays = [name for name in event["start"] if name not in actions]
        if strays:
            raise quantities.EntryError(f"{where} starts unknown actions {strays}")
        events.append({"time_s": scalar(q(event["time"], "time", f"{where}.time"), where),
                       "mode": "sequence", "start": list(event["start"])})
    return {
        "key": [str(part) for part in scene["key"]],
        "duration_s": scalar(q(scene["duration"], "time", "SCENE.duration"), "SCENE.duration"),
        "gravity": vector3(q(scene["gravity"], "acceleration", "SCENE.gravity"), "SCENE.gravity"),
        "racks": racks, "actions": actions, "events": events,
    }


def linear(obj, name):
    """Give the object's keys linear interpolation and its action the assembly action's name."""
    action = obj.animation_data.action
    action.name = name
    for fcurve in action.fcurves:
        for point in fcurve.keyframe_points:
            point.interpolation = "LINEAR"
        fcurve.update()


def unanimated(obj, name):
    if obj.animation_data is not None and obj.animation_data.action is not None:
        raise RuntimeError(f"{name} would animate {obj.name}, which another action animates")
    return obj


def tween(finger, target, start, length, frame_end, name):
    """Turn the finger's hinge at a constant rate from its angle to ``target``, then hold it.

    The blade turns about the pivot, so its location follows an arc: its pose is keyed at every
    frame of the scene.
    """
    unanimated(finger.blade.obj, name)
    initial = finger.angle
    for frame in range(frame_end + 1):
        progress = min(max((frame - start) / length, 0.0), 1.0)
        finger.pose(initial + (target - initial) * progress)
        finger.key_pose(frame)
    linear(finger.blade.obj, name)


def move(rack, velocity, start, length, frame_end, name):
    """Move a rack at a constant velocity in the world for ``length`` frames from ``start``."""
    obj = unanimated(rack.obj, name)
    origin = tuple(obj.location)
    for frame in sorted({0, start, min(start + length, frame_end), frame_end}):
        elapsed = min(max(frame - start, 0), length) / FPS
        obj.location = tuple(o + v * elapsed for o, v in zip(origin, velocity))
        obj.keyframe_insert("location", frame=frame)
    linear(obj, name)


def build(assembly):
    """Build the scene from Blender's factory-empty state and key its actions."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps, scene.render.fps_base = FPS, 1.0
    frame_end = frames(assembly["duration_s"], "SCENE.duration")
    scene.frame_start, scene.frame_end = 0, frame_end
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.gravity = assembly["gravity"]

    key = assembly["key"]
    racks = {name: definitions.Rack(scene, key, name, **parameters)
             for name, parameters in assembly["racks"].items()}

    records = []
    for name, action in assembly["actions"].items():
        if action["kind"] == "tween":
            rack_name, mount = action["hinge"]
            records.append({"key": [*key, name], "kind": "tween",
                            "joint": racks[rack_name].fingers[mount].hinge_key,
                            "target": action["target"], "duration_s": action["duration_s"]})
        else:
            records.append({"key": [*key, name], "kind": "move",
                            "object": racks[action["object"]].key,
                            "velocity_mps": list(action["velocity"]), "frame": "world",
                            "duration_s": action["duration_s"]})

    for event in assembly["events"]:
        start = frames(event["time_s"], "an event's time")
        for name in event["start"]:
            action = assembly["actions"][name]
            length = frames(action["duration_s"], f"the duration of {name}")
            if action["kind"] == "tween":
                rack_name, mount = action["hinge"]
                tween(racks[rack_name].fingers[mount], action["target_rad"], start, length,
                      frame_end, name)
            else:
                move(racks[action["object"]], action["velocity"], start, length, frame_end, name)

    scene[definitions.RECORD] = {
        "key": key,
        "units": RECORD_UNITS,
        "duration_s": assembly["duration_s"],
        "gravity_mps2": list(assembly["gravity"]),
        "gravity_frame": "world",
        "actions": records,
        "events": [{"time_s": event["time_s"], "mode": event["mode"],
                    "start": [[*key, name] for name in event["start"]]}
                   for event in assembly["events"]],
    }
    scene.frame_set(0)
    return scene


def export(scene, out):
    target = out / OUTPUT
    result = bpy.ops.export_scene.gltf(filepath=str(target), **EXPORT_SETTINGS)
    if result != {"FINISHED"}:
        raise RuntimeError(f"the glTF exporter returned {sorted(result)}")
    written = sorted(path.name for path in out.iterdir())
    if written != [OUTPUT]:
        raise RuntimeError(f"OUTPUT_DIR holds {written}, not only {OUTPUT}")
    print(f"route/build.py: wrote {OUTPUT}, {target.stat().st_size} bytes, "
          f"{len(scene.objects)} objects, frames {scene.frame_start} to {scene.frame_end}",
          flush=True)


def main():
    args = arguments()
    out = Path(args.out).resolve()
    if not out.is_dir() or any(out.iterdir()):
        fail(f"OUTPUT_DIR must be an existing, empty directory: {args.out}")
    entry_path = Path(args.entry).resolve()
    if CLOSURE not in entry_path.parents or not entry_path.is_file():
        fail(f"the entry must be a file of the closure: {args.entry}")
    try:
        entry = runpy.run_path(str(entry_path), run_name="assembly")
        refusal = unit_check.check(entry)
        if refusal is None:
            assembly = read(entry)
    except quantities.EntryError as error:
        fail(f"the entry cannot be used: {error}")
    except KeyError as error:
        fail(f"the entry lacks {error}")
    if refusal is not None:
        print(unit_check.refusal_line(refusal), flush=True)
        sys.exit(unit_check.REFUSED_STATUS)
    export(build(assembly), out)


if __name__ == "__main__":
    main()
