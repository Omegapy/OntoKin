"""Build the design into a GLB in Blender (the Blender/Python route's build).

    Blender --background ... --python route/build.py -- --entry assembly.py --out OUTPUT_DIR

Runs the design file (``assembly.py``), which imports the part functions from ``route/parts.py`` and lists its parts
in ``PARTS``; makes one Blender object for each part, named by its key, with the part's mesh and material and with
the custom properties ``part_key``, ``part_class`` and ``part_values``; and exports the scene to
``OUTPUT_DIR/assembly.glb`` (Y up, metres; the custom properties become each node's ``extras``). Prints one line for
each part with its bounds in millimetres.

A value that a part rejects, or two parts with the same key, is the build's refusal: one line
``C273-REFUSAL {json}`` with the part, the parameter and the message, exit status 1 and nothing written. Any other
error in the design is a failed build with its traceback.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import traceback

REFUSAL = "C273-REFUSAL "


def refuse(body: dict) -> None:
    print(REFUSAL + json.dumps(body, sort_keys=True))
    sys.stdout.flush()
    sys.exit(1)


def arguments() -> tuple[str, Path]:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    entry, out = argv[argv.index("--entry") + 1], Path(argv[argv.index("--out") + 1])
    return entry, out


def load_parts(closure: Path, entry: str) -> list:
    sys.path.insert(0, str(closure / "route"))
    import common
    source = (closure / entry).read_text(encoding="utf-8")
    namespace = {"__name__": "design", "__file__": entry}
    try:
        exec(compile(source, entry, "exec"), namespace)
    except common.PartError as error:
        refuse({"code": "invalid-value", "part": error.key, "parameter": error.parameter, "message": error.message})
    parts = namespace.get("PARTS")
    if not isinstance(parts, list) or not all(isinstance(p, common.Part) for p in parts):
        raise TypeError(f"{entry} must define PARTS as a list of parts made by the functions of route/parts.py")
    seen = set()
    for p in parts:
        if p.key in seen:
            refuse({"code": "duplicate-key", "part": p.key, "parameter": "key",
                    "message": f"two parts have the key {p.key}; every part's key must be unique"})
        seen.add(p.key)
    return parts


def build(parts: list, out: Path) -> None:
    import bpy
    import parts as supplied
    bpy.ops.wm.read_factory_settings(use_empty=True)
    materials = {}
    for p in parts:
        spec = supplied.MATERIALS[p.part_class]
        if spec["name"] not in materials:
            material = bpy.data.materials.new(spec["name"])
            material.use_nodes = True
            shader = material.node_tree.nodes["Principled BSDF"]
            shader.inputs["Base Color"].default_value = spec["base_color"]
            shader.inputs["Metallic"].default_value = spec["metallic"]
            shader.inputs["Roughness"].default_value = spec["roughness"]
            materials[spec["name"]] = material
        # Blender is Z-up and the exporter writes Y-up: (x, y, z) in the design's frame is (x, -z, y) in Blender.
        vertices = [(x / 1000.0, -z / 1000.0, y / 1000.0) for x, y, z in p.vertices]
        mesh = bpy.data.meshes.new(p.key)
        mesh.from_pydata(vertices, [], [tuple(f) for f in p.faces])
        mesh.update()
        mesh.materials.append(materials[spec["name"]])
        obj = bpy.data.objects.new(p.key, mesh)
        bpy.context.scene.collection.objects.link(obj)
        obj["part_key"] = p.key
        obj["part_class"] = p.part_class
        obj["part_values"] = {k: v for k, v in p.values.items()}
    out.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(out / "assembly.glb"), export_format="GLB", export_extras=True,
                              export_yup=True, export_apply=False)


def report(parts: list) -> None:
    print(f"built {len(parts)} parts")
    for p in parts:
        lo = [min(v[i] for v in p.vertices) for i in range(3)]
        hi = [max(v[i] for v in p.vertices) for i in range(3)]
        bounds = ", ".join(f"{axis} {a:g} to {b:g}" for axis, a, b in zip("XYZ", lo, hi))
        print(f"part {p.key} ({p.part_class}): {bounds} mm")


def main() -> int:
    entry, out = arguments()
    closure = Path(__file__).resolve().parent.parent
    try:
        parts = load_parts(closure, entry)
        build(parts, out)
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc(limit=-3, file=sys.stdout)
        return 1
    report(parts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
