"""Runs inside Blender: report Blender's identity and make one trivial GLB export.

Invoked only through ``blender_env.command`` by ``record_blender_identity.py``:
``... --python blender_identity_probe.py -- OUTPUT_DIR``. It prints one line that starts
with ``C273-IDENTITY `` followed by JSON, and writes ``trivial.glb`` into OUTPUT_DIR.
The trivial scene is one cube; it is no part of the C273 assembly or of its design.
"""
import json
import platform
import sys
from pathlib import Path

import addon_utils
import bpy

out_dir = Path(sys.argv[sys.argv.index("--") + 1])


def enum_items(prop):
    try:
        return [item.identifier for item in prop.enum_items]
    except AttributeError:
        return None


def default_of(prop):
    if getattr(prop, "is_array", False):
        return list(prop.default_array)
    if prop.type == "ENUM":
        return sorted(prop.default_flag) if prop.is_enum_flag else prop.default
    return getattr(prop, "default", None)


gltf = {}
for module in addon_utils.modules():
    if module.__name__ == "io_scene_gltf2":
        gltf = {"module": module.__name__, "version": list(module.bl_info.get("version", ())),
                "blender": list(module.bl_info.get("blender", ())),
                "file": module.__file__}
enabled, loaded = addon_utils.check("io_scene_gltf2")

operator_props = []
for prop in bpy.ops.export_scene.gltf.get_rna_type().properties:
    if prop.identifier == "rna_type":
        continue
    row = {"id": prop.identifier, "type": prop.type}
    try:
        row["default"] = default_of(prop)
        json.dumps(row["default"])
    except (TypeError, ValueError):
        row["default"] = repr(row.get("default"))
    items = enum_items(prop) if prop.type == "ENUM" else None
    if items is not None:
        row["items"] = items
    operator_props.append(row)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=1.0)
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "trivial.glb"
result = bpy.ops.export_scene.gltf(filepath=str(target), export_format="GLB")
raw = target.read_bytes()

identity = {
    "version_string": bpy.app.version_string,
    "version": list(bpy.app.version),
    "version_file": list(bpy.app.version_file),
    "build_hash": bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes) else bpy.app.build_hash,
    "build_date": bpy.app.build_date.decode() if isinstance(bpy.app.build_date, bytes) else bpy.app.build_date,
    "build_time": bpy.app.build_time.decode() if isinstance(bpy.app.build_time, bytes) else bpy.app.build_time,
    "build_branch": bpy.app.build_branch.decode() if isinstance(bpy.app.build_branch, bytes) else bpy.app.build_branch,
    "build_commit_date": bpy.app.build_commit_date.decode() if isinstance(bpy.app.build_commit_date, bytes) else bpy.app.build_commit_date,
    "build_commit_time": bpy.app.build_commit_time.decode() if isinstance(bpy.app.build_commit_time, bytes) else bpy.app.build_commit_time,
    "build_platform": bpy.app.build_platform.decode() if isinstance(bpy.app.build_platform, bytes) else bpy.app.build_platform,
    "build_type": bpy.app.build_type.decode() if isinstance(bpy.app.build_type, bytes) else bpy.app.build_type,
    "background": bpy.app.background,
    "factory_startup": bpy.app.factory_startup,
    "python_version": sys.version,
    "python_version_info": list(sys.version_info[:3]),
    "python_executable": sys.executable,
    "python_flags_ignore_environment": sys.flags.ignore_environment,
    "dont_write_bytecode": sys.dont_write_bytecode,
    "sys_platform": sys.platform,
    "machine": platform.machine(),
    "mac_ver": platform.mac_ver()[0],
    "sys_path": list(sys.path),
    "addon_paths": list(addon_utils.paths()),
    "enabled_addons": sorted(bpy.context.preferences.addons.keys()),
    "gltf_exporter": dict(gltf, enabled=bool(enabled), loaded=bool(loaded)),
    "gltf_export_operator_properties": operator_props,
    "unit_settings_after_factory_empty": {
        "system": bpy.context.scene.unit_settings.system,
        "scale_length": bpy.context.scene.unit_settings.scale_length,
        "length_unit": bpy.context.scene.unit_settings.length_unit,
    },
    "scene_fps": [bpy.context.scene.render.fps, bpy.context.scene.render.fps_base],
    "scene_frame_range": [bpy.context.scene.frame_start, bpy.context.scene.frame_end],
    "trivial_export": {"operator_result": sorted(result), "bytes": len(raw),
                       "magic": raw[:4].decode("latin-1"),
                       "container_version": int.from_bytes(raw[4:8], "little"),
                       "declared_length": int.from_bytes(raw[8:12], "little")},
}
print("C273-IDENTITY " + json.dumps(identity, sort_keys=True))
