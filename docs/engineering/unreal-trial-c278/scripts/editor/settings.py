"""Read back the trial project's engine settings and the engine functions the trial uses (TASK-014).

Run unattended inside the Unreal editor through scripts/host/run_editor.py:

    run_editor.py --project .../C278Trial.uproject --script scripts/editor/settings.py \
        --run-dir ../OntoKin-local/c278/runs/NAME --expect settings.json --allow-shutdown-crash

It writes settings.json into the run directory: the physics, frame-rate and gravity settings as
the engine reports them for this project (MAPPING.json, engine side), and the signatures of the
engine functions that the import, render and capture scripts call, as this build documents them.
It changes nothing and then quits the editor.
"""
import json
import os
import traceback

import unreal

OUT = os.path.join(os.environ["C278_RUN_DIR"], "settings.json")


def props(obj, names):
    out = {}
    for name in names:
        try:
            value = obj.get_editor_property(name)
            out[name] = value if isinstance(value, (bool, int, float, str)) else repr(value)
        except Exception as exc:  # noqa: BLE001
            out[name] = f"unavailable: {type(exc).__name__}"
    return out


def doc(path):
    obj = unreal
    try:
        for part in path.split("."):
            obj = getattr(obj, part)
    except AttributeError:
        return None
    text = (getattr(obj, "__doc__", None) or "").strip()
    return text[:1200]


def engine_object():
    """The running editor engine (GEngine) or its class default object, whichever this build exposes."""
    for path in ("/Engine/Transient.UnrealEdEngine_0", "/Script/UnrealEd.Default__UnrealEdEngine",
                 "/Script/Engine.Default__GameEngine"):
        obj = unreal.find_object(None, path)
        if obj is not None:
            return path, obj
    return None, None


def section(name, fn):
    try:
        result[name] = fn()
    except Exception:  # noqa: BLE001
        result[name] = {"error": traceback.format_exc()[-1500:]}
        result["ok"] = False


result = {"schema": "ontokin.c278.engine-settings/1", "ok": True}
try:
    result["engine_version"] = unreal.SystemLibrary.get_engine_version()
    physics = unreal.get_default_object(unreal.PhysicsSettings)
    result["physics_settings"] = props(physics, [
        "default_gravity_z", "substepping", "substepping_async", "tick_physics_async", "async_fixed_time_step_size",
        "max_physics_delta_time", "max_substep_delta_time", "max_substeps", "enable_enhanced_determinism",
        "bounce_threshold_velocity", "friction_combine_mode", "restitution_combine_mode", "max_angular_velocity",
        "max_depenetration_velocity", "contact_offset_multiplier", "min_contact_offset", "max_contact_offset",
        "simulate_anim_physics_after_reset", "default_shape_complexity", "enable_shape_sharing", "enable_pcm",
        "enable_stabilization", "warn_missing_locks", "enable_2d_physics", "solver_options"])
except Exception:  # noqa: BLE001
    result["ok"] = False
    result["error"] = traceback.format_exc()


def _engine():
    path, engine = engine_object()
    out = {"object": path}
    if engine is not None:
        out.update(props(engine, ["use_fixed_frame_rate", "fixed_frame_rate", "smooth_frame_rate", "smoothed_frame_rate_range"]))
    return out


def _world():
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    out = {"path": world.get_path_name() if world else None}
    if world:
        out.update(props(world.get_world_settings(), ["global_gravity_set", "global_gravity_z", "world_gravity_z",
                                                      "enable_world_bounds_checks", "kill_z"]))
    return out


def _privacy():
    if not hasattr(unreal, "AnalyticsPrivacySettings"):
        return None
    return props(unreal.get_default_object(unreal.AnalyticsPrivacySettings), ["send_usage_data"])


section("engine_settings", _engine)
section("editor_world", _world)
section("analytics_privacy", _privacy)
try:
    result["functions"] = {name: doc(name) for name in [
        "InterchangeManager.get_interchange_manager_scripted", "InterchangeManager.create_source_data",
        "InterchangeManager.import_scene", "InterchangeManager.import_asset", "ImportAssetParameters",
        "LevelEditorSubsystem.new_level", "LevelEditorSubsystem.save_current_level", "LevelEditorSubsystem.load_level",
        "ProceduralMeshLibrary.get_section_from_static_mesh", "StaticMesh.get_num_sections",
        "MaterialEditingLibrary.get_scalar_parameter_names", "MaterialEditingLibrary.get_vector_parameter_names",
        "MaterialEditingLibrary.get_material_instance_scalar_parameter_value",
        "MaterialEditingLibrary.get_material_instance_vector_parameter_value",
        "SceneCaptureComponent2D.capture_scene", "RenderingLibrary.create_render_target2d",
        "RenderingLibrary.export_render_target", "AutomationLibrary.take_high_res_screenshot",
        "register_slate_post_tick_callback", "unregister_slate_post_tick_callback",
        "EditorActorSubsystem.spawn_actor_from_class", "BodySetup", "KAggregateGeom", "KBoxElem",
        "StaticMeshEditorSubsystem.add_simple_collisions", "StaticMeshEditorSubsystem.remove_collisions",
        "PrimitiveComponent.set_mass_override_in_kg", "PrimitiveComponent.get_inertia_tensor",
        "PhysicsConstraintComponent.set_constrained_components", "PhysicsConstraintComponent.set_angular_twist_limit",
        "LevelEditorSubsystem.editor_request_begin_play", "LevelEditorSubsystem.editor_play_simulate",
        "LevelEditorSubsystem.editor_request_end_play", "LevelEditorSubsystem.is_in_play_in_editor",
        "TakeRecorderBlueprintLibrary.start_recording", "TakeRecorderBlueprintLibrary.stop_recording",
        "TakeRecorderBlueprintLibrary.get_take_recorder_panel", "TakeRecorderPanel",
        "TakeRecorderActorSource.add_source", "TakeRecorderSources.add_source",
        "ChaosCacheManager", "ChaosCacheCollection",
        "MovieSceneSequenceExtensions.get_bindings", "MovieSceneBindingExtensions.get_tracks",
        "MovieSceneScriptingDoubleChannel.get_keys", "MovieSceneScriptingFloatChannel.get_keys",
        "MovieSceneSectionExtensions.get_all_channels"]}
except Exception:  # noqa: BLE001
    result["ok"] = False
    result["error_functions"] = traceback.format_exc()

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2)
unreal.log("C278 settings: " + json.dumps({"ok": result.get("ok")}))
unreal.SystemLibrary.quit_editor()
