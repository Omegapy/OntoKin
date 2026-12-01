"""First start of the installed editor (TASK-009): what the editor itself reports.

Run unattended inside the Unreal editor, never in OntoKin's environment:

    UnrealEditor PROJECT.uproject -ExecutePythonScript=".../probe.py" -unattended -nosplash -nosound -nocrashreports -stdout
    (scripts/host/run_editor.py writes this command)

The output path comes from the environment variable C278_OUT, or else is probe.json in C278_RUN_DIR,
which scripts/host/run_editor.py sets (a directory outside every checkout).
It records the engine version and build, the embedded Python, and whether each engine API that the
trial's scripts plan to use exists in this build, then quits the editor. It changes nothing.
"""
import json
import os
import platform
import sys
import traceback

import unreal

out = {"schema": "ontokin.c278.editor-probe/1"}
try:
    out["engine_version"] = unreal.SystemLibrary.get_engine_version()
    out["build_version"] = unreal.SystemLibrary.get_build_version() if hasattr(unreal.SystemLibrary, "get_build_version") else None
    out["python"] = {"version": sys.version, "executable": sys.executable, "platform": platform.platform()}
    out["project_directory_set"] = bool(unreal.Paths.project_dir())
    names = {
        "InterchangeManager": "InterchangeManager",
        "ImportAssetParameters": "ImportAssetParameters",
        "TakeRecorderBlueprintLibrary": "TakeRecorderBlueprintLibrary",
        "TakeRecorderSources": "TakeRecorderSources",
        "TakeRecorderActorSource": "TakeRecorderActorSource",
        "TakeRecorderParameters": "TakeRecorderParameters",
        "LevelEditorSubsystem": "LevelEditorSubsystem",
        "UnrealEditorSubsystem": "UnrealEditorSubsystem",
        "EditorActorSubsystem": "EditorActorSubsystem",
        "StaticMeshEditorSubsystem": "StaticMeshEditorSubsystem",
        "ProceduralMeshLibrary": "ProceduralMeshLibrary",
        "StaticMeshDescription": "StaticMeshDescription",
        "PhysicsConstraintComponent": "PhysicsConstraintComponent",
        "PhysicsConstraintActor": "PhysicsConstraintActor",
        "BodyInstance": "BodyInstance",
        "KBoxElem": "KBoxElem",
        "ChaosCacheManager": "ChaosCacheManager",
        "LevelSequence": "LevelSequence",
        "MovieSceneSequenceExtensions": "MovieSceneSequenceExtensions",
        "AutomationLibrary": "AutomationLibrary",
        "MaterialEditingLibrary": "MaterialEditingLibrary",
    }
    out["api"] = {k: hasattr(unreal, v) for k, v in names.items()}
    body = unreal.BodyInstance()
    props = {}
    for p in ("linear_damping", "angular_damping", "inertia_conditioning", "simulate_physics", "override_mass", "mass_in_kg_override",
              "com_nudge", "inertia_tensor_scale", "enable_gravity", "use_ccd"):
        try:
            props[p] = repr(body.get_editor_property(p))
        except Exception as e:  # noqa: BLE001
            props[p] = f"unavailable: {type(e).__name__}: {e}"
    out["body_instance_properties"] = props
    out["constraint_component_methods"] = sorted(m for m in dir(unreal.PhysicsConstraintComponent) if not m.startswith("_"))[:400]
    out["take_recorder_library"] = sorted(m for m in dir(getattr(unreal, "TakeRecorderBlueprintLibrary", object)) if not m.startswith("_"))
    out["enabled_plugins_query"] = None
    out["ok"] = True
except Exception:  # noqa: BLE001
    out["ok"] = False
    out["error"] = traceback.format_exc()
path = os.environ.get("C278_OUT")
if not path and os.environ.get("C278_RUN_DIR"):
    path = os.path.join(os.environ["C278_RUN_DIR"], "probe.json")
if path:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
unreal.log("C278 probe: " + json.dumps({k: out.get(k) for k in ("engine_version", "ok")}))
unreal.SystemLibrary.quit_editor()
