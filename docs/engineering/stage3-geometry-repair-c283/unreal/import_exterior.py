"""Import the judged exterior's GLB into the Unreal editor through C278's route and inspect it (C283, TASK-034, REQ-024).

C283's copy of C282's ``unreal/import_exterior.py``, which keeps its bytes; only its C282 names, paths and schemas
are renamed to C283's. C282's note follows. C282's copy of C281's ``unreal/import_shell.py``, which keeps its bytes (itself C280's copy): its C281 names,
paths and schemas renamed to C282's, the body's classes made the exterior's five panels, and two readings added to
each material: the blend mode of its base material, and its emissive factor where the material has one (for the
glazing and the lamps, REQ-031). Its code is otherwise unchanged.

Runs unattended inside the installed Unreal Engine 5.8.4 editor, started by ``run_import.py`` through C278's
``run_editor.py`` with ``--launch exec-cmds``: the Interchange route (``import_scene`` on an unsaved blank map), one
step per tick, the identity tagging, and C278's declared conversion (``c278_convert``, imported unchanged). The body's
extents (the five panels) are judged under the declared conversion, and a mirrored conversion is the control that
must fail. No physics case is run; four lit captures are taken.

Environment: C283_INPUTS, a directory with exterior.glb and exterior.semantic.json; C278_RUN_DIR, set by the host.
Results in the run directory: import-exterior.json, identity-lookup.json, import-log.json and renders/*.png.
"""
import hashlib
import json
import math
import os
import re
import sys
import time
import traceback

import unreal

C278_EDITOR = os.environ["C278_EDITOR_SCRIPTS"]
sys.path.insert(0, C278_EDITOR)
import c278_convert as cv  # noqa: E402  (C278's declared conversion, unchanged)

INPUTS = os.environ["C283_INPUTS"]
RUN_DIR = os.environ["C278_RUN_DIR"]
GLB = os.path.join(INPUTS, "exterior.glb")
SIDECAR = os.path.join(INPUTS, "exterior.semantic.json")
IMPORTED = "/Game/C283/Exterior/Imported"
TAG = "ontokin:"
BODY_CLASSES = ("hood", "cabin", "rear-quarter", "front-bumper", "rear-bumper")
WAIT_BEFORE_RENDER_S = 40.0
RENDER_SIZE = (1280, 720)

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "wait_until": None, "done": False}
out = {"actors": [], "result": None, "lookup": None}


def log(message):
    state["log"].append({"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message})
    unreal.log("C283 import: " + message)


def write(name, data):
    with open(os.path.join(RUN_DIR, name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def vec(v):
    return [v.x, v.y, v.z]


def world():
    return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()


def actors():
    return unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()


def interchange_label(node_name):
    return re.sub(r"[^A-Za-z0-9_]", "_", node_name)


def material_values(material):
    if material is None:
        return None
    result = {"path": material.get_path_name(), "class": material.get_class().get_name(), "scalar": {}, "vector": {}}
    if isinstance(material, unreal.MaterialInstanceConstant):
        lib = unreal.MaterialEditingLibrary
        for name in lib.get_scalar_parameter_names(material):
            result["scalar"][str(name)] = lib.get_material_instance_scalar_parameter_value(material, name)
        for name in lib.get_vector_parameter_names(material):
            c = lib.get_material_instance_vector_parameter_value(material, name)
            result["vector"][str(name)] = [c.r, c.g, c.b, c.a]
        try:
            overrides = material.get_editor_property("base_property_overrides")
            result["two_sided_override"] = {"override": overrides.get_editor_property("override_two_sided"),
                                            "two_sided": overrides.get_editor_property("two_sided")}
        except Exception as error:  # noqa: BLE001 - reported as observed
            result["two_sided_override"] = f"not readable: {error}"
    try:
        result["blend_mode"] = str(material.get_base_material().get_editor_property("blend_mode"))
    except Exception as error:  # noqa: BLE001 - reported as observed
        result["blend_mode"] = f"not readable: {error}"
    return {"path": result["path"], "base_color": result["vector"].get("BaseColorFactor"),
            "emissive": result["vector"].get("EmissiveFactor"), "blend_mode": result["blend_mode"],
            "metallic": result["scalar"].get("MetallicFactor"), "roughness": result["scalar"].get("RoughnessFactor"),
            "two_sided": result.get("two_sided_override"), "detail": result}


def step_level():
    data = open(GLB, "rb").read()
    out["sidecar"] = json.load(open(SIDECAR, "r", encoding="utf-8"))
    digest = hashlib.sha256(data).hexdigest()
    bound = out["sidecar"]["glb"]["sha256"].split(":")[-1]
    out["glb_sha256"] = "sha256:" + digest
    out["sidecar_sha256"] = "sha256:" + hashlib.sha256(open(SIDECAR, "rb").read()).hexdigest()
    if digest != bound:
        raise RuntimeError(f"GLB {digest} is not the sidecar's bound artifact {bound}")
    ok = unreal.EditorLoadingAndSavingUtils.new_blank_map(False)
    if not ok:
        raise RuntimeError("new_blank_map failed")
    out["before_import"] = sorted(a.get_path_name() for a in actors())
    log(f"new blank map; GLB {digest[:12]} equals the sidecar's binding")


def step_import():
    manager = unreal.InterchangeManager.get_interchange_manager_scripted()
    source = unreal.InterchangeManager.create_source_data(GLB)
    params = unreal.ImportAssetParameters()
    params.set_editor_property("is_automated", True)
    if not manager.import_scene(IMPORTED, source, params):
        raise RuntimeError("import_scene returned False")
    log("import_scene: True")


def bounds_cm(actor_list):
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    for a in actor_list:
        origin, extent = a.get_actor_bounds(False)
        for i, (o, e) in enumerate(zip(vec(origin), vec(extent))):
            lo[i], hi[i] = min(lo[i], o - e), max(hi[i], o + e)
    return lo, hi


def mirrored(position_engine):
    return [position_engine[0], -position_engine[1], position_engine[2]]


def step_measure():
    new = [a for a in actors() if a.get_path_name() not in set(out["before_import"])]
    sidecar = out["sidecar"]
    by_label = {}
    for a in new:
        if a.get_component_by_class(unreal.StaticMeshComponent) is not None:
            by_label.setdefault(a.get_actor_label(), []).append(a)
    lookup, problems, mirrored_misses, parts = {}, [], 0, {}
    body_actors = []
    for obj in sidecar["objects"]:
        geometry = obj.get("geometry") or {}
        if geometry.get("kind") in (None, "empty"):
            continue
        key = "/".join(obj["element_id"])
        want = cv.position_to_engine(obj["placement"]["position_m"])
        candidates = by_label.get(interchange_label(obj["path"]), [])
        confirmed = [a for a in candidates if math.dist(vec(a.get_actor_location()), want) <= 0.1]
        mirror_hits = [a for a in candidates if math.dist(vec(a.get_actor_location()), mirrored(want)) <= 0.1]
        if len(mirror_hits) != 1:
            mirrored_misses += 1
        if len(confirmed) != 1:
            problems.append({"element_id": key, "path": obj["path"], "candidates": len(candidates), "confirmed": len(confirmed)})
            continue
        actor = confirmed[0]
        actor.tags = [t for t in actor.tags if not str(t).startswith(TAG)] + [unreal.Name(TAG + key)]
        comp = actor.get_component_by_class(unreal.StaticMeshComponent)
        mesh = comp.get_editor_property("static_mesh")
        materials = [material_values(comp.get_material(i)) for i in range(comp.get_num_materials())]
        sections = mesh.get_num_sections(0)
        triangles = sum(len(unreal.ProceduralMeshLibrary.get_section_from_static_mesh(mesh, 0, s)[1]) // 3 for s in range(sections))
        parts[key] = {"path": obj["path"], "label": actor.get_actor_label(), "location_cm": vec(actor.get_actor_location()),
                      "expected_location_cm": want, "sections": sections, "triangles": triangles, "materials": materials,
                      "source_materials": [r for r in _source_materials(geometry)], "class": obj.get("class")}
        lookup[key] = {"engine_object": actor.get_path_name(), "label": actor.get_actor_label(), "glb_node_name": obj["path"]}
        if (obj.get("class") or "").rsplit("/", 1)[-1] in BODY_CLASSES:
            body_actors.append(actor)
    lo, hi = bounds_cm(body_actors) if body_actors else ([None] * 3, [None] * 3)
    # The declared conversion (C278): source (x, y, z) m -> engine (100 x, 100 z, 100 y) cm.
    extents = {"length_m": (hi[1] - lo[1]) / 100, "width_m": (hi[0] - lo[0]) / 100, "height_m": hi[2] / 100,
               "lowest_m": lo[2] / 100, "engine_bounds_cm": {"min": lo, "max": hi}} if body_actors else None
    out["result"] = {"schema": "ontokin.c283.unreal-import/1", "glb_sha256": out["glb_sha256"],
                     "sidecar_sha256": out["sidecar_sha256"], "program_revision": sidecar.get("program_revision"),
                     "engine_version": unreal.SystemLibrary.get_engine_version(), "parts": parts, "extents": extents,
                     "identity_problems": problems,
                     "mirrored_control": {"conversion": "engine Y negated", "objects_not_found": mirrored_misses,
                                          "fails_as_it_should": mirrored_misses > 0},
                     "imported_actors": len(new)}
    out["lookup"] = {"schema": "ontokin.c283.identity-lookup/1", "lookup": lookup, "problems": problems, "tag_prefix": TAG}
    log(f"measured {len(parts)} parts; identity problems {len(problems)}; extents {extents and {k: round(v, 4) for k, v in extents.items() if isinstance(v, float)}}")


def _source_materials(geometry):
    recipe = geometry.get("source") if geometry.get("operation") == "mirror" else geometry
    material = (recipe or {}).get("material")
    return [material] if material else []


def step_render_setup():
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    measured = [unreal.find_object(None, v["engine_object"]) for v in out["lookup"]["lookup"].values()]
    measured = [a for a in measured if a is not None]
    lo, hi = bounds_cm(measured)
    center = [(a + b) / 2 for a, b in zip(lo, hi)]
    size = max(b - a for a, b in zip(lo, hi))
    sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=-50, yaw=30))
    fill = sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=35, yaw=-150))
    fill.get_component_by_class(unreal.DirectionalLightComponent).set_editor_property("intensity", 3.0)
    distance = max(size, 1.0) * 3.0
    views = {"front": [0, 1, 0.15], "side": [-1, 0, 0.1], "rear": [0, -1, 0.15], "three-quarter": [-1, 1, 0.6]}
    state["captures"] = []
    for name, d in views.items():
        n = math.sqrt(sum(x * x for x in d))
        eye = unreal.Vector(*[c + distance * x / n for c, x in zip(center, d)])
        rot = unreal.MathLibrary.find_look_at_rotation(eye, unreal.Vector(*center))
        cap = sub.spawn_actor_from_class(unreal.SceneCapture2D, eye, rot)
        comp = cap.get_component_by_class(unreal.SceneCaptureComponent2D)
        comp.set_editor_property("fov_angle", 30.0)
        comp.set_editor_property("capture_every_frame", False)
        comp.set_editor_property("capture_on_movement", False)
        state["captures"].append((name, comp))
    out["render_setup"] = {"center_cm": center, "size_cm": size, "distance_cm": distance, "views": views}
    log("render setup")


def render():
    w = world()
    folder = os.path.join(RUN_DIR, "renders")
    os.makedirs(folder, exist_ok=True)
    files = []
    for view, comp in state["captures"]:
        rt = unreal.RenderingLibrary.create_render_target2d(w, RENDER_SIZE[0], RENDER_SIZE[1], unreal.TextureRenderTargetFormat.RTF_RGBA8)
        comp.set_editor_property("texture_target", rt)
        comp.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
        comp.capture_scene()
        name = f"exterior-{view}-lit.png"
        unreal.RenderingLibrary.export_render_target(w, rt, folder, name)
        files.append(name)
    return files


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    if out.get("result") is not None:
        out["result"]["render_setup"] = out.get("render_setup")
        out["result"]["renders"] = out.get("renders")
        write("import-exterior.json", out["result"])
    if out.get("lookup") is not None:
        write("identity-lookup.json", out["lookup"])
    write("import-log.json", {"ok": error is None, "error": error, "log": state["log"]})
    state["done"] = True
    unreal.SystemLibrary.quit_editor()


STEPS = [step_level, step_import, step_measure, step_render_setup]


def tick(_delta):
    if state["done"]:
        return
    try:
        now = time.monotonic()
        if state["wait_until"] is not None and now < state["wait_until"]:
            return
        state["wait_until"] = None
        index = state["step"]
        if index < len(STEPS):
            STEPS[index]()
            state["step"] += 1
            if STEPS[index] is step_render_setup:
                state["wait_until"] = now + WAIT_BEFORE_RENDER_S
            return
        out["renders"] = render()
        finish()
    except Exception:  # noqa: BLE001
        log("error: " + traceback.format_exc())
        finish(traceback.format_exc())


state["handle"] = unreal.register_slate_post_tick_callback(tick)
log("registered")
