"""C278 scene helpers inside the editor: import a delivered object and find its parts (TASK-017 on).

The same route as import_case.py (TASK-015, run import-calibration-4): an unsaved blank map, an
Interchange scene import of the delivered GLB after its SHA-256 is checked against the sidecar's
binding, and an identity lookup by the GLB node name as Interchange labels it, confirmed by
location. import_case.py keeps its own copy so that its recorded run stays reproducible.
"""
import hashlib
import json
import math
import os
import re
import sys

import unreal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c278_convert as cv  # noqa: E402

TAG = "ontokin:"


def vec(v):
    return [v.x, v.y, v.z]


def load_case(inputs, case):
    glb = os.path.join(inputs, case, f"{case}.glb")
    sidecar_path = os.path.join(inputs, case, f"{case}.semantic.json")
    data = open(glb, "rb").read()
    sidecar = json.load(open(sidecar_path, "r", encoding="utf-8"))
    digest = "sha256:" + hashlib.sha256(data).hexdigest()
    if digest != sidecar["binding"]["artifact"]["sha256"]:
        raise RuntimeError(f"GLB {digest} is not the sidecar's bound artifact")
    return glb, sidecar, {"glb_sha256": digest,
                          "sidecar_sha256": "sha256:" + hashlib.sha256(open(sidecar_path, "rb").read()).hexdigest()}


def blank_map():
    if not unreal.EditorLoadingAndSavingUtils.new_blank_map(False):
        raise RuntimeError("new_blank_map failed")


def level_actors():
    return unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()


def import_scene(glb, case):
    manager = unreal.InterchangeManager.get_interchange_manager_scripted()
    params = unreal.ImportAssetParameters()
    params.set_editor_property("is_automated", True)
    before = {a.get_path_name() for a in level_actors()}
    if not manager.import_scene(f"/Game/C278/{case.replace('-', '_')}/Imported", unreal.InterchangeManager.create_source_data(glb), params):
        raise RuntimeError("import_scene returned False")
    return [a for a in level_actors() if a.get_path_name() not in before]


def interchange_label(node_name):
    return re.sub(r"[^A-Za-z0-9_]", "_", node_name)


def find_parts(sidecar, placed):
    """{element ID: actor} for every source part, tagged 'ontokin:<ID>'; raises if any part is not found exactly once."""
    by_label = {}
    for a in placed:
        if a.get_component_by_class(unreal.StaticMeshComponent) is not None:
            by_label.setdefault(a.get_actor_label(), []).append(a)
    parts, problems = {}, []
    for obj in sidecar["objects"]:
        key = "/".join(obj["element_id"])
        want = cv.position_to_engine(obj["motion_binding"]["initial_world_pose"]["translation"])
        confirmed = [a for a in by_label.get(interchange_label(obj["path"]), []) if math.dist(vec(a.get_actor_location()), want) <= 0.1]
        if len(confirmed) != 1:
            problems.append({"element_id": key, "confirmed": len(confirmed)})
            continue
        actor = confirmed[0]
        actor.tags = [t for t in actor.tags if not str(t).startswith(TAG)] + [unreal.Name(TAG + key)]
        parts[key] = actor
    if problems:
        raise RuntimeError(f"identity problems: {problems}")
    return parts


def part_paths(sidecar):
    return {obj["path"]: "/".join(obj["element_id"]) for obj in sidecar["objects"]}


def detach(actor):
    actor.detach_from_actor(unreal.DetachmentRule.KEEP_WORLD, unreal.DetachmentRule.KEEP_WORLD, unreal.DetachmentRule.KEEP_WORLD)


def mesh_of(actor):
    return actor.get_component_by_class(unreal.StaticMeshComponent)


def box_collision(component):
    """Give the component's static mesh exactly one box collision element fitted by the engine, and return it."""
    mesh = component.get_editor_property("static_mesh")
    sub = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    sub.remove_collisions(mesh)
    sub.add_simple_collisions(mesh, unreal.ScriptCollisionShapeType.BOX)
    return read_collision(component)


def read_collision(component):
    mesh = component.get_editor_property("static_mesh")
    body = mesh.get_editor_property("body_setup")
    geom = body.get_editor_property("agg_geom")
    boxes = []
    for b in geom.get_editor_property("box_elems"):
        r = b.get_editor_property("rotation")
        boxes.append({"center_cm": vec(b.get_editor_property("center")),
                      "rotation_deg": {"roll": r.roll, "pitch": r.pitch, "yaw": r.yaw},
                      "size_cm": [b.get_editor_property("x"), b.get_editor_property("y"), b.get_editor_property("z")]})
    counts = {name: len(geom.get_editor_property(name)) for name in ("box_elems", "sphere_elems", "sphyl_elems", "convex_elems")}
    trace = body.get_editor_property("collision_trace_flag")
    return {"static_mesh": mesh.get_path_name(), "boxes": boxes, "element_counts": counts, "collision_trace_flag": repr(trace)}


def set_body(component, *, gravity=True, mass_kg=None, damping=0.0, inertia_conditioning=False):
    """Body settings in the editor world, before the simulation; physics stays off until the case turns it on."""
    component.set_mobility(unreal.ComponentMobility.MOVABLE)
    body = component.get_editor_property("body_instance")
    body.set_editor_property("inertia_conditioning", inertia_conditioning)
    body.set_editor_property("enable_gravity", gravity)
    body.set_editor_property("linear_damping", damping)
    body.set_editor_property("angular_damping", damping)
    body.set_editor_property("simulate_physics", False)
    if mass_kg is not None:
        body.set_editor_property("override_mass", True)
        body.set_editor_property("mass_in_kg_override", float(mass_kg))
    component.set_editor_property("body_instance", body)


def read_body(component):
    body = component.get_editor_property("body_instance")
    out = {}
    for name in ("simulate_physics", "enable_gravity", "linear_damping", "angular_damping", "inertia_conditioning",
                 "override_mass", "mass_in_kg_override", "use_ccd"):
        try:
            value = body.get_editor_property(name)
            out[name] = value if isinstance(value, (bool, int, float)) else repr(value)
        except Exception as exc:  # noqa: BLE001
            out[name] = f"unavailable: {type(exc).__name__}"
    out["collision_enabled"] = repr(component.get_collision_enabled())
    out["mobility"] = repr(component.get_editor_property("mobility"))
    return out
