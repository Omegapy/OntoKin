"""Runs inside Blender: the checking worker's probe scene for the GLB reader (C273 TASK-015).

A labelled **test fixture**, never route evidence. Five probe objects with their own names,
sizes, positions and motions; it is not the keyed-rack assembly and holds no part of the Blender
design. Its purpose is to show the reader Blender's actual conventions: a three-level hierarchy,
sampled translation and rotation channels, a static rotation, a 32 x 16 UV sphere built from
explicit lists, float32 colors and custom properties shaped like the contract's records.

Invoked through ``harness/blender_env.command``:
``... --python probe_scene.py -- OUTPUT_DIR``. It writes ``OUTPUT_DIR/probe.glb`` with the
exporter settings of contract section 3.3 and prints one line ``C273-CHECKS-PROBE `` followed by
JSON with the authored values: each object's Blender world matrix at the seven observation
frames, its local mesh vertices, its material color and its custom properties.
"""
import json
import math
import sys
from pathlib import Path

import bpy

_args = sys.argv[sys.argv.index("--") + 1:]
out_dir = Path(_args[0])
out_dir.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps, scene.render.fps_base = 24, 1.0
scene.frame_start, scene.frame_end = 0, 48
scene.frame_set(0)
FRAMES = (0, 6, 12, 18, 24, 36, 48)
SETTINGS = {"export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
            "export_animations": True, "export_animation_mode": "ACTIVE_ACTIONS", "export_force_sampling": True,
            "export_frame_step": 1, "export_frame_range": True, "export_anim_slide_to_zero": False,
            "export_optimize_animation_size": False, "export_texcoords": False, "export_normals": True,
            "export_materials": "EXPORT", "export_cameras": False, "export_lights": False}


def material(name, rgba):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = rgba
    return mat


def box(name, size):
    """A box centred on its origin, eight corners and six quads in a fixed order."""
    hx, hy, hz = (s / 2 for s in size)
    verts = [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz),
             (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    mesh = bpy.data.meshes.new(name + "-mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    return obj


def sphere(name, radius, segments=32, rings=16):
    """A UV sphere as explicit lists in a fixed order: top pole, rings, bottom pole."""
    verts = [(0.0, 0.0, radius)]
    for ring in range(1, rings):
        polar = math.pi * ring / rings
        for seg in range(segments):
            azimuth = 2.0 * math.pi * seg / segments
            verts.append((radius * math.sin(polar) * math.cos(azimuth),
                          radius * math.sin(polar) * math.sin(azimuth), radius * math.cos(polar)))
    verts.append((0.0, 0.0, -radius))
    bottom = len(verts) - 1
    faces = [(0, 1 + seg, 1 + (seg + 1) % segments) for seg in range(segments)]
    for ring in range(rings - 2):
        a, b = 1 + ring * segments, 1 + (ring + 1) * segments
        faces += [(a + seg, b + seg, b + (seg + 1) % segments, a + (seg + 1) % segments) for seg in range(segments)]
    last = 1 + (rings - 2) * segments
    faces += [(last + seg, bottom, last + (seg + 1) % segments) for seg in range(segments)]
    mesh = bpy.data.meshes.new(name + "-mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    for poly in mesh.polygons:
        poly.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    return obj


grey = material("probe-grey", (0.45, 0.45, 0.5, 1.0))
blue = material("probe-blue", (0.2, 0.6, 0.9, 1.0))
amber = material("probe-amber", (0.9, 0.55, 0.1, 1.0))

carrier = box("probe.carrier", (0.5, 0.3, 0.2))
carrier.location = (-2.0, 1.0, 0.5)
carrier.data.materials.append(grey)
joint = sphere("probe.joint", 0.1)
joint.parent = carrier
joint.location = (0.25, 0.0, 0.1)
joint.data.materials.append(blue)
lever = box("probe.lever", (0.4, 0.04, 0.04))
lever.parent = joint
lever.rotation_mode = "QUATERNION"
lever.data.materials.append(amber)
post = box("probe.post", (0.1, 0.1, 1.0))
post.location = (1.5, -0.5, 0.0)
post.rotation_euler = (0.0, 0.0, math.radians(30.0))
post.data.materials.append(grey)
cap = sphere("probe.cap", 0.05)
cap.parent = post
cap.location = (0.0, 0.0, 0.55)
cap.data.materials.append(blue)

# Motion. The carrier slides along Blender X; the lever turns about Blender -Y about the centre of
# its -X face, which stays at the joint's origin, from 0 to 60 degrees over frames 0 to 24, then holds.
for frame, x in ((0, -2.0), (48, -1.0)):
    carrier.location.x = x
    carrier.keyframe_insert("location", index=0, frame=frame)
for frame in range(0, 49):
    theta = math.radians(60.0) * min(frame, 24) / 24
    lever.location = (0.2 * math.cos(theta), 0.0, 0.2 * math.sin(theta))
    half = -theta / 2.0
    lever.rotation_quaternion = (math.cos(half), 0.0, math.sin(half), 0.0)
    lever.keyframe_insert("location", frame=frame)
    lever.keyframe_insert("rotation_quaternion", frame=frame)
for obj in (carrier, lever):
    for fcurve in obj.animation_data.action.fcurves:
        for point in fcurve.keyframe_points:
            point.interpolation = "LINEAR"

RECORDS = {
    "probe.carrier": {"key": ["probe", "checks", "carrier"], "definition": "probe-box",
                      "parameters": {"size": {"value": [0.5, 0.3, 0.2], "unit": "m"}},
                      "primitive": {"kind": "box", "size_m": [0.5, 0.3, 0.2]},
                      "placement": {"frame": "world", "position_m": [-2.0, 1.0, 0.5], "rotation_wxyz": [1.0, 0.0, 0.0, 0.0]},
                      "appearance_rgba": [0.45, 0.45, 0.5, 1.0], "sites": []},
    "probe.joint": {"key": ["probe", "checks", "carrier", "joint"], "definition": "probe-ball",
                    "parameters": {"radius": {"value": 0.1, "unit": "m"}},
                    "primitive": {"kind": "sphere", "radius_m": 0.1}, "appearance_rgba": [0.2, 0.6, 0.9, 1.0],
                    "sites": [{"key": ["probe", "checks", "carrier", "joint", "centre"], "position_m": [0.0, 0.0, 0.0],
                               "rotation_wxyz": [1.0, 0.0, 0.0, 0.0]}]},
    "probe.lever": {"key": ["probe", "checks", "carrier", "joint", "lever"], "definition": "probe-box",
                    "parameters": {"length": {"value": 0.4, "unit": "m"}},
                    "primitive": {"kind": "box", "size_m": [0.4, 0.04, 0.04]}, "appearance_rgba": [0.9, 0.55, 0.1, 1.0],
                    "sites": [{"key": ["probe", "checks", "carrier", "joint", "lever", "end"], "position_m": [-0.2, 0.0, 0.0],
                               "rotation_wxyz": [1.0, 0.0, 0.0, 0.0]}]},
    "probe.post": {"key": ["probe", "checks", "post"], "definition": "probe-box",
                   "parameters": {"height": {"value": 1.0, "unit": "m"}, "flag": True, "none_value": None},
                   "primitive": {"kind": "box", "size_m": [0.1, 0.1, 1.0]},
                   "placement": {"frame": "world", "position_m": [1.5, -0.5, 0.0],
                                 "rotation_wxyz": [math.cos(math.radians(15.0)), 0.0, 0.0, math.sin(math.radians(15.0))]},
                   "appearance_rgba": [0.45, 0.45, 0.5, 1.0], "sites": []},
    "probe.cap": {"key": ["probe", "checks", "post", "cap"], "definition": "probe-ball",
                  "parameters": {"radius": {"value": 0.05, "unit": "m"}},
                  "primitive": {"kind": "sphere", "radius_m": 0.05}, "appearance_rgba": [0.2, 0.6, 0.9, 1.0], "sites": []},
}
for name, record in RECORDS.items():
    bpy.data.objects[name]["assembly"] = record
SCENE_RECORD = {"key": ["probe", "checks"], "units": {"length": "m", "time": "s", "angle": "rad", "mass": "kg"},
                "duration_s": 2, "gravity_mps2": [0.0, 0.0, 0.0], "gravity_frame": "world",
                "actions": [{"key": ["probe", "checks", "slide"], "kind": "move", "object": ["probe", "checks", "carrier"],
                             "velocity_mps": [0.5, 0.0, 0.0], "frame": "world", "duration_s": 2}],
                "events": [{"time_s": 0, "mode": "sequence", "start": [["probe", "checks", "slide"]]}]}
scene["assembly"] = SCENE_RECORD

objects = ("probe.carrier", "probe.joint", "probe.lever", "probe.post", "probe.cap")
log = {"settings": SETTINGS, "frames": list(FRAMES), "fps": 24, "objects": {}, "scene_record": SCENE_RECORD,
       "note": "C273 checking worker probe scene; a test fixture, not the assembly and no part of the design"}
for name in objects:
    obj = bpy.data.objects[name]
    worlds = {}
    for frame in FRAMES:
        scene.frame_set(frame)
        worlds[str(frame)] = [list(row) for row in obj.matrix_world]
    scene.frame_set(0)
    principled = obj.data.materials[0].node_tree.nodes["Principled BSDF"]
    log["objects"][name] = {
        "parent": obj.parent.name if obj.parent else None,
        "world_matrices_blender": worlds,
        "local_vertices_blender": [list(v.co) for v in obj.data.vertices],
        "polygons": len(obj.data.polygons),
        "material": obj.data.materials[0].name,
        "base_color": list(principled.inputs["Base Color"].default_value),
        "record": obj["assembly"].to_dict(),
    }
scene.frame_set(0)
target = out_dir / "probe.glb"
result = bpy.ops.export_scene.gltf(filepath=str(target), **SETTINGS)
log["export"] = {"result": sorted(result), "bytes": target.stat().st_size}
print("C273-CHECKS-PROBE " + json.dumps(log, sort_keys=True))
