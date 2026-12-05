"""C283 TASK-034 (REQ-024): the judged GLB as Blender 5.2.5 reads it.

    Blender --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 \
        --python docs/engineering/stage3-geometry-repair-c283/checks/blender_reading.py -- FILE.glb OUT.json

Blender's own glTF importer (default settings) imports the GLB into an empty scene. For every mesh object: its name, the
node's ``extras.ontokin`` identity as the importer keeps it (the object's custom property ``ontokin``), its world
bounding box from its evaluated vertices, and its material as the importer builds it: the Principled BSDF's base color,
metallic, roughness, alpha, emission color and strength, transmission weight, and the material's render method.
Runs inside Blender's Python only.
"""
import json
import sys

import bpy


def plain(value):
    """An ID property (group or array) as plain JSON."""
    if hasattr(value, "to_dict"):
        return {k: plain(v) for k, v in value.to_dict().items()}
    if hasattr(value, "to_list"):
        return [plain(v) for v in value.to_list()]
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value


def socket(node, name):
    s = node.inputs.get(name)
    if s is None or s.is_linked:
        return None
    v = s.default_value
    return list(v) if hasattr(v, "__len__") else float(v)


def material_reading(material):
    if material is None:
        return None
    out = {"name": material.name, "render_method": getattr(material, "surface_render_method", None),
           "blend_method": getattr(material, "blend_method", None)}
    principled = next((n for n in (material.node_tree.nodes if material.use_nodes else [])
                       if n.type == "BSDF_PRINCIPLED"), None)
    if principled is not None:
        out.update(base_color=socket(principled, "Base Color"), metallic=socket(principled, "Metallic"),
                   roughness=socket(principled, "Roughness"), alpha=socket(principled, "Alpha"),
                   emission_color=socket(principled, "Emission Color"),
                   emission_strength=socket(principled, "Emission Strength"),
                   transmission=socket(principled, "Transmission Weight"))
    return out


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    glb, out = argv[0], argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=glb)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    meshes, nodes = [], []
    for obj in bpy.context.scene.objects:
        identity = plain(obj.get("ontokin")) if obj.get("ontokin") is not None else None
        if identity is not None:
            nodes.append({"name": obj.name, "identity": identity})
        if obj.type != "MESH":
            continue
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        world = [evaluated.matrix_world @ v.co for v in mesh.vertices]
        box_min = [min(p[i] for p in world) for i in range(3)] if world else None
        box_max = [max(p[i] for p in world) for i in range(3)] if world else None
        evaluated.to_mesh_clear()
        meshes.append({"name": obj.name, "parent": obj.parent.name if obj.parent else None, "identity": identity,
                       "vertices": len(world), "box_min": box_min, "box_max": box_max,
                       "materials": [material_reading(slot.material) for slot in obj.material_slots]})
    record = {"glb": glb.rsplit("/", 1)[-1], "blender_version": bpy.app.version_string,
              "importer": "io_import_scene_gltf2 (default settings)", "axis_note":
              "Blender's importer converts glTF's +Y up to Blender's +Z up: (x, y, z) in glTF is (x, -z, y) in Blender",
              "meshes": meshes, "nodes": nodes}
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=1)
    print(json.dumps({"meshes": len(meshes), "nodes": len(nodes), "blender": bpy.app.version_string}))


main()
