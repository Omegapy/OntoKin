"""Read the solver and contact settings that the judged runs left at the engine's defaults (REQ-011).

Run unattended through scripts/host/run_editor.py (default launch, -ExecCmds):

    run_editor.py --project .../C278Trial.uproject --script scripts/editor/solver_settings.py \
        --run-dir ../OntoKin-local/c278/runs/NAME --expect solver-settings.json --allow-shutdown-crash

run_case.py sets only these on the pendulum's constraint: twist limited to the declared limit,
swing and linear motion locked, and collision between the two bodies off. On each simulated body it
sets damping 0, inertia conditioning off, a mass override and gravity. Everything else stays at the
engine's defaults:
- the constraint's projection, softness, stiffness, damping and break settings;
- the solver's iteration counts;
- the bodies' solver settings;
- friction and restitution, from the default physical material.
This script reads those defaults in the same build and project, from a newly spawned
PhysicsConstraintActor, a new BodyInstance, the physics settings and the engine's default physical
material. It changes nothing in the project and writes solver-settings.json into C278_RUN_DIR.
"""
import json
import os
import re
import traceback

import unreal

OUT = os.path.join(os.environ["C278_RUN_DIR"], "solver-settings.json")


def property_names(value):
    """The editor properties that the engine's own documentation of the type lists (run solver-settings-1
    showed that dir() does not list a struct's properties)."""
    return re.findall(r"- ``(\w+)`` \(", type(value).__doc__ or "")


def dump(value, depth=0):
    """A plain-data copy of an engine struct's or object's editor properties, three levels deep."""
    if isinstance(value, (bool, int, float, str)) or value is None:
        return value
    if isinstance(value, unreal.EnumBase):
        return str(value.name)
    if isinstance(value, (list, tuple)) or type(value).__name__.startswith("Array"):
        return [dump(v, depth + 1) for v in list(value)[:20]]
    if depth >= 3:
        return repr(value)
    out = {}
    for name in property_names(value):
        try:
            out[name] = dump(value.get_editor_property(name), depth + 1)
        except Exception as exc:  # noqa: BLE001
            out[name] = f"unavailable: {type(exc).__name__}"
    return out if out else repr(value)


result = {"schema": "ontokin.c278.solver-settings/1"}
try:
    result["engine_version"] = unreal.SystemLibrary.get_engine_version()
    physics = unreal.get_default_object(unreal.PhysicsSettings)
    result["physics_settings_solver_options"] = dump(physics.get_editor_property("solver_options"))
    for name in ("default_shape_complexity", "friction_combine_mode", "restitution_combine_mode", "bounce_threshold_velocity",
                 "contact_offset_multiplier", "min_contact_offset", "max_contact_offset", "enable_pcm", "enable_stabilization",
                 "max_depenetration_velocity", "max_angular_velocity"):
        try:
            result.setdefault("physics_settings", {})[name] = dump(physics.get_editor_property(name))
        except Exception as exc:  # noqa: BLE001
            result.setdefault("physics_settings", {})[name] = f"unavailable: {type(exc).__name__}"
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False)
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actor = sub.spawn_actor_from_class(unreal.PhysicsConstraintActor, unreal.Vector(0, 0, 0), unreal.Rotator())
    comp = actor.get_component_by_class(unreal.PhysicsConstraintComponent)
    result["constraint_profile_default"] = dump(comp.get_editor_property("constraint_instance").get_editor_property("profile_instance"))
    result["body_instance_default"] = dump(unreal.BodyInstance())
    material = None
    for path in ("/Engine/EngineMaterials/DefaultPhysicalMaterial.DefaultPhysicalMaterial", "/Engine/EngineMaterials/PhysMat_Default"):
        material = unreal.load_asset(path)
        if material is not None:
            result["default_physical_material_path"] = path
            break
    result["default_physical_material"] = dump(material) if material is not None else None
    result["physical_material_class_default"] = dump(unreal.get_default_object(unreal.PhysicalMaterial))
    result["ok"] = True
except Exception:  # noqa: BLE001
    result["ok"] = False
    result["error"] = traceback.format_exc()
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=1)
unreal.log("C278 solver settings: " + json.dumps({"ok": result.get("ok")}))
unreal.SystemLibrary.quit_editor()
