"""Runs inside Blender: export a trivial probe scene to observe the exporter's conventions.

C273 TASK-008. The probe scene is not the keyed-rack assembly and contains no part of the
Blender design: three objects with other names, sizes, positions and motions. It is built
here only so that the common data contract can state the exporter's conventions from an
observation: axis and unit conversion, hierarchy, mesh topology, custom properties as
extras, animation clips and sample times, colors and repeatability.

Invoked through ``blender_env.command``: ``... --python exporter_probe.py -- OUTPUT_DIR``.
Writes ``probe-<variant>.glb`` for each export variant and prints one line that starts with
``C273-PROBE `` followed by JSON describing what was authored and what Blender accepted.
"""
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy

_args = sys.argv[sys.argv.index("--") + 1:]
out_dir = Path(_args[0])
# "bmesh" builds the probe sphere with bmesh.ops.create_uvsphere instead of explicit lists;
# it is kept as the witness of the varying face order that the observation records.
BMESH_SPHERE = "bmesh" in _args[1:]
out_dir.mkdir(parents=True, exist_ok=True)
log = {"authored": {}, "custom_property_trials": {}, "exports": {}, "sphere_construction": "bmesh.ops.create_uvsphere" if BMESH_SPHERE else "explicit vertex and face lists (Mesh.from_pydata)"}

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps, scene.render.fps_base = 24, 1.0
scene.frame_start, scene.frame_end = 0, 48
scene.frame_set(0)


def material(name, rgba):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = rgba
    return mat


def box(name, size):
    mesh = bpy.data.meshes.new(name + "-mesh")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x, v.co.y, v.co.z = v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    return obj


def uv_sphere_lists(radius, segments=32, rings=16):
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
    return verts, faces


def sphere(name, radius):
    mesh = bpy.data.meshes.new(name + "-mesh")
    if BMESH_SPHERE:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=radius)
        bm.to_mesh(mesh)
        bm.free()
    else:
        verts, faces = uv_sphere_lists(radius)
        mesh.from_pydata(verts, [], faces)
        mesh.validate()
    for poly in mesh.polygons:
        poly.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    return obj


grey = material("probe-grey", (0.45, 0.45, 0.5, 1.0))
blue = material("probe-blue", (0.2, 0.6, 0.9, 1.0))

base = box("probe.base", (0.4, 0.2, 0.1))
base.location = (1.0, 2.0, 3.0)
base.data.materials.append(grey)
ball = sphere("probe.ball", 0.25)
ball.parent = base
ball.location = (0.5, 0.0, 0.0)
ball.data.materials.append(blue)
arm = box("probe.arm", (0.3, 0.05, 0.05))
arm.parent = ball
arm.location = (0.15, 0.0, 0.0)
arm.rotation_mode = "XYZ"
arm.data.materials.append(blue)
log["authored"] = {
    "probe.base": {"location": [1.0, 2.0, 3.0], "box_size": [0.4, 0.2, 0.1]},
    "probe.ball": {"parent": "probe.base", "location": [0.5, 0.0, 0.0], "uv_sphere": [32, 16, 0.25]},
    "probe.arm": {"parent": "probe.ball", "location": [0.15, 0.0, 0.0], "box_size": [0.3, 0.05, 0.05],
                  "rotation": "about Blender -Y from 0 to 30 degrees over frames 0 to 24, then constant"},
    "probe.base motion": "location z from 3.0 to 3.4 over frames 0 to 48 (linear)",
    "fps": 24, "frame_range": [0, 48],
}

# Motion: the base rises; the arm turns about Blender -Y, i.e. rotation_euler.y = -angle.
for frame, z in ((0, 3.0), (48, 3.4)):
    base.location.z = z
    base.keyframe_insert("location", index=2, frame=frame)
for frame, degrees in ((0, 0.0), (24, 30.0), (48, 30.0)):
    arm.rotation_euler.y = -math.radians(degrees)
    arm.keyframe_insert("rotation_euler", index=1, frame=frame)
for obj in (base, arm):
    for fcurve in obj.animation_data.action.fcurves:
        for point in fcurve.keyframe_points:
            point.interpolation = "LINEAR"
log["authored"]["actions"] = {obj.name: obj.animation_data.action.name for obj in (base, arm)}


def trial(target, key, value):
    try:
        target[key] = value
        stored = target[key]
        log["custom_property_trials"][f"{target.name}:{key}"] = {"accepted": True, "stored_type": type(stored).__name__,
                                                                  "readback": stored.to_dict() if hasattr(stored, "to_dict") else (stored.to_list() if hasattr(stored, "to_list") else stored)}
    except Exception as error:  # Record exactly what Blender refuses.
        log["custom_property_trials"][f"{target.name}:{key}"] = {"accepted": False, "error": f"{type(error).__name__}: {error}"}


trial(base, "record", {"key": "probe/base", "length": {"value": 0.65, "unit": "m"},
                       "vector_m": [0.0, -0.6, 0.0], "degrees": 45, "tint": [0.2, 0.6, 0.9, 1.0],
                       "flag": True, "empty_list": [], "none_value": None})
trial(base, "groups", [{"name": "pivot", "position_m": [0.0, 0.0, 0.0]}, {"name": "base", "position_m": [-0.325, 0.0, 0.0]}])
trial(base, "strings", ["probe", "base"])
trial(base, "text", "probe/base")
trial(base, "_underscore", 1)
trial(base.data, "mesh_record", {"kind": "box"})
trial(grey, "material_record", {"kind": "grey"})
trial(scene, "scene_record", {"key": "probe/scene", "duration_s": 2.0, "gravity_mps2": [0.0, 0.0, 0.0]})

VARIANTS = {
    "active-actions": {"export_animation_mode": "ACTIVE_ACTIONS"},
    "scene": {"export_animation_mode": "SCENE"},
    "actions": {"export_animation_mode": "ACTIONS"},
}
COMMON = {"export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
          "export_animations": True, "export_force_sampling": True, "export_frame_step": 1,
          "export_frame_range": True, "export_anim_slide_to_zero": False,
          "export_optimize_animation_size": False, "export_texcoords": False, "export_normals": True,
          "export_materials": "EXPORT", "export_cameras": False, "export_lights": False}
for name, extra in VARIANTS.items():
    target = out_dir / f"probe-{name}.glb"
    settings = dict(COMMON, **extra)
    result = bpy.ops.export_scene.gltf(filepath=str(target), **settings)
    log["exports"][name] = {"settings": settings, "result": sorted(result), "bytes": target.stat().st_size}
print("C273-PROBE " + json.dumps(log, sort_keys=True, default=str))
