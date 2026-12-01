"""Import one delivered object into a new level, measure it, tag its identity and render it (TASK-015).

Run unattended inside the Unreal editor through scripts/host/run_editor.py, with the environment:

    C278_CASE    the object's name: calibration, falling-box or pendulum
    C278_INPUTS  the delivery directory holding CASE/CASE.glb and CASE/CASE.semantic.json

It reads only the delivered GLB and its sidecar (REQ-011) and uses only what the engine ships
(REQ-009). The steps run one per editor tick, from a Slate post-tick callback, so that the editor
can finish asynchronous work, such as shader compilation, between them:

1. check that the GLB's SHA-256 equals the sidecar's binding, then open a new blank map, which is
   never saved: LevelEditorSubsystem.new_level could not save a level in this build and the editor
   then crashed in SaveWorld (run import-calibration-1), so every run imports again from the GLB;
2. import the GLB with Interchange (import_scene) into /Game/C278/CASE/Imported;
3. record every actor the import placed, then measure each part: the actor's world location
   (cm) and rotation (engine quaternion x, y, z, w), its mesh's vertices and normals in the actor's
   local frame (cm), and its material's parameters;
4. find each source part's actor by its GLB node name as Interchange labels it (every character
   other than a letter, a digit or '_' becomes '_', so the node 'rig.arm' becomes the actor
   'rig_arm'; run import-calibration-3), confirmed by its location against the delivered pose and
   by being the only such actor, and tag it 'ontokin:<element-id>';
5. wait, then render fixed views with scene captures, unlit (the Lighting show flag off) and lit
   (a key light with shadows and a fill light without), twice, 20 seconds apart; the base-color
   capture source gave blank images in this build (run import-calibration-3);
6. write the results into C278_RUN_DIR and quit, saving nothing in the project.

Results: import-measurement.json (ontokin.c278.import-measurement/1, read by compare/compare.py
import), identity-lookup.json, import-actors.json, import-log.json and renders/*.png.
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c278_convert as cv  # noqa: E402

CASE = os.environ["C278_CASE"]
INPUTS = os.environ["C278_INPUTS"]
RUN_DIR = os.environ["C278_RUN_DIR"]
GLB = os.path.join(INPUTS, CASE, f"{CASE}.glb")
SIDECAR = os.path.join(INPUTS, CASE, f"{CASE}.semantic.json")
ROOT = f"/Game/C278/{CASE.replace('-', '_')}"
IMPORTED = f"{ROOT}/Imported"
TAG = "ontokin:"
WAIT_BEFORE_RENDER_S = 40.0
WAIT_BETWEEN_RENDERS_S = 20.0
RENDER_SIZE = (1280, 720)

state = {"step": 0, "t0": time.monotonic(), "log": [], "handle": None, "wait_until": None, "done": False}
out = {"actors": [], "measurement": None, "lookup": None}


def log(message):
    entry = {"t_s": round(time.monotonic() - state["t0"], 3), "step": state["step"], "message": message}
    state["log"].append(entry)
    unreal.log("C278 import: " + message)


def write(name, data):
    with open(os.path.join(RUN_DIR, name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def vec(v):
    return [v.x, v.y, v.z]


def quat_xyzw(q):
    return [q.x, q.y, q.z, q.w]


def world():
    return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()


def actors():
    return unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()


# -- steps ------------------------------------------------------------------------------------------
def step_level():
    data = open(GLB, "rb").read()
    out["sidecar"] = json.load(open(SIDECAR, "r", encoding="utf-8"))
    digest = "sha256:" + hashlib.sha256(data).hexdigest()
    bound = out["sidecar"]["binding"]["artifact"]["sha256"]
    out["glb_sha256"] = digest
    out["sidecar_sha256"] = "sha256:" + hashlib.sha256(open(SIDECAR, "rb").read()).hexdigest()
    if digest != bound:
        raise RuntimeError(f"GLB {digest} is not the sidecar's bound artifact {bound}")
    ok = unreal.EditorLoadingAndSavingUtils.new_blank_map(False)
    w = world()
    log(f"new_blank_map: {bool(ok)}, world {w.get_path_name() if w else None}; GLB {digest} equals the sidecar's binding")
    if not ok:
        raise RuntimeError("new_blank_map failed")
    out["world"] = w.get_path_name() if w else None
    out["before_import"] = sorted(a.get_path_name() for a in actors())
    log("actors before the import: " + ", ".join(a.get_actor_label() for a in actors()))


def step_import():
    manager = unreal.InterchangeManager.get_interchange_manager_scripted()
    source = unreal.InterchangeManager.create_source_data(GLB)
    params = unreal.ImportAssetParameters()
    params.set_editor_property("is_automated", True)
    ok = manager.import_scene(IMPORTED, source, params)
    log(f"import_scene {IMPORTED}: {ok}")
    if not ok:
        raise RuntimeError("import_scene returned False")


def describe(actor):
    t = actor.get_actor_transform()
    parent = actor.get_attach_parent_actor()
    comps = []
    for c in actor.get_components_by_class(unreal.SceneComponent):
        entry = {"class": c.get_class().get_name(), "name": c.get_name()}
        rt = c.get_relative_transform()
        entry["relative"] = {"location": vec(rt.translation), "rotation_xyzw": quat_xyzw(rt.rotation), "scale": vec(rt.scale3d)}
        if isinstance(c, unreal.StaticMeshComponent):
            mesh = c.get_editor_property("static_mesh")
            entry["static_mesh"] = mesh.get_path_name() if mesh else None
            mat = c.get_material(0)
            entry["material_0"] = mat.get_path_name() if mat else None
        comps.append(entry)
    return {"path": actor.get_path_name(), "label": actor.get_actor_label(), "class": actor.get_class().get_name(),
            "parent": parent.get_actor_label() if parent else None,
            "location_cm": vec(t.translation), "rotation_xyzw": quat_xyzw(t.rotation), "scale": vec(t.scale3d),
            "tags": [str(x) for x in actor.tags], "components": comps}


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
        parent = material.get_editor_property("parent")
        result["parent"] = parent.get_path_name() if parent else None
    pbr = {}
    if "BaseColorFactor" in result["vector"]:
        pbr["baseColorFactor"] = result["vector"]["BaseColorFactor"]
    if "MetallicFactor" in result["scalar"]:
        pbr["metallicFactor"] = result["scalar"]["MetallicFactor"]
    if "RoughnessFactor" in result["scalar"]:
        pbr["roughnessFactor"] = result["scalar"]["RoughnessFactor"]
    result["pbr"] = pbr or None
    return result


def measure_actor(actor):
    comp = actor.get_component_by_class(unreal.StaticMeshComponent)
    mesh = comp.get_editor_property("static_mesh")
    actor_t = actor.get_actor_transform()
    comp_t = comp.get_world_transform()
    vertices, normals = [], []
    for section in range(mesh.get_num_sections(0)):
        verts, _tris, norms, _uvs, _tangents = unreal.ProceduralMeshLibrary.get_section_from_static_mesh(mesh, 0, section)
        for v in verts:
            w = unreal.MathLibrary.transform_location(comp_t, v)
            vertices.append(vec(unreal.MathLibrary.inverse_transform_location(actor_t, w)))
        for n in norms:
            w = unreal.MathLibrary.transform_direction(comp_t, n)
            normals.append(vec(unreal.MathLibrary.inverse_transform_direction(actor_t, w)))
    mat = material_values(comp.get_material(0))
    return {"engine_object": actor.get_path_name(), "label": actor.get_actor_label(),
            "location_cm": vec(actor_t.translation), "rotation_xyzw": quat_xyzw(actor_t.rotation), "scale": vec(actor_t.scale3d),
            "component_relative": {"location": vec(comp.get_relative_transform().translation),
                                   "rotation_xyzw": quat_xyzw(comp.get_relative_transform().rotation),
                                   "scale": vec(comp.get_relative_transform().scale3d)},
            "static_mesh": mesh.get_path_name(), "vertices_local_cm": vertices, "normals_local": normals,
            "material": mat["pbr"] if mat else None, "material_detail": mat}


def interchange_label(node_name):
    return re.sub(r"[^A-Za-z0-9_]", "_", node_name)


def step_measure():
    new = [a for a in actors() if a.get_path_name() not in set(out["before_import"])]
    out["actors"] = [describe(a) for a in new]
    log(f"{len(new)} actors placed by the import: " + ", ".join(sorted(a.get_actor_label() for a in new)))
    sidecar = out["sidecar"]
    by_label = {}
    for a in new:
        if a.get_component_by_class(unreal.StaticMeshComponent) is not None:
            by_label.setdefault(a.get_actor_label(), []).append(a)
    parts, lookup, problems = {}, {}, []
    for obj in sidecar["objects"]:
        key = "/".join(obj["element_id"])
        node = obj["geometry_binding"]["node"]
        want = cv.position_to_engine(obj["motion_binding"]["initial_world_pose"]["translation"])
        label = interchange_label(obj["path"])
        candidates = by_label.get(label, [])
        confirmed = [a for a in candidates if math.dist(vec(a.get_actor_location()), want) <= 0.1]
        if len(confirmed) != 1:
            problems.append({"element_id": key, "glb_node_name": obj["path"], "expected_label": label,
                             "candidates": [a.get_actor_label() for a in candidates],
                             "confirmed": len(confirmed)})
            continue
        actor = confirmed[0]
        actor.tags = [t for t in actor.tags if not str(t).startswith(TAG)] + [unreal.Name(TAG + key)]
        parts[key] = measure_actor(actor)
        lookup[key] = {"engine_object": actor.get_path_name(), "label": actor.get_actor_label(), "glb_node": node,
                       "glb_node_name": obj["path"],
                       "matched_by": "the only actor labelled as Interchange labels the GLB node name, confirmed by location within 0.1 cm of the delivered pose"}
    out["measurement"] = {"schema": "ontokin.c278.import-measurement/1", "case": CASE,
                          "accepted_revision": sidecar["binding"]["accepted_program_revision"],
                          "accepted_revision_basis": "read from the sidecar whose bound artifact SHA-256 equals the imported GLB's, checked in the editor",
                          "glb_sha256": out["glb_sha256"], "sidecar_sha256": out["sidecar_sha256"],
                          "engine": {"version": unreal.SystemLibrary.get_engine_version()}, "parts": parts}
    out["lookup"] = {"schema": "ontokin.c278.identity-lookup/1", "case": CASE, "lookup": lookup, "problems": problems,
                     "tag_prefix": TAG}
    log(f"measured {len(parts)} parts; identity problems: {len(problems)}")


def bounds_of(actor_list):
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    for a in actor_list:
        origin, extent = a.get_actor_bounds(False)
        for i, (o, e) in enumerate(zip(vec(origin), vec(extent))):
            lo[i], hi[i] = min(lo[i], o - e), max(hi[i], o + e)
    return [(l + h) / 2 for l, h in zip(lo, hi)], max(h - l for l, h in zip(lo, hi))


def step_render_setup():
    w = world()
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    measured = [unreal.find_object(None, p["engine_object"]) for p in out["measurement"]["parts"].values()]
    measured = [a for a in measured if a is not None]
    center, size = bounds_of(measured)
    light = sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=-50, yaw=30))
    fill = sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=35, yaw=-150))
    fill_comp = fill.get_component_by_class(unreal.DirectionalLightComponent)
    fill_comp.set_editor_property("intensity", 3.0)
    fill_comp.set_editor_property("cast_shadows", False)
    distance = max(size, 1.0) * 3.5
    views = {"front": [-1, 0, 0], "side": [0, -1, 0], "top": [0, 0, 1], "three-quarter": [-1, -1, 0.8]}
    state["captures"] = []
    for name, d in views.items():
        n = math.sqrt(sum(x * x for x in d))
        eye = unreal.Vector(*[c + distance * x / n for c, x in zip(center, d)])
        rot = unreal.MathLibrary.find_look_at_rotation(eye, unreal.Vector(*center))
        if name == "top":
            rot = unreal.Rotator(roll=0, pitch=-90, yaw=0)
        cap = sub.spawn_actor_from_class(unreal.SceneCapture2D, eye, rot)
        comp = cap.get_component_by_class(unreal.SceneCaptureComponent2D)
        comp.set_editor_property("fov_angle", 30.0)
        comp.set_editor_property("capture_every_frame", False)
        comp.set_editor_property("capture_on_movement", False)
        state["captures"].append((name, cap, comp))
    out["render_setup"] = {"center_cm": center, "size_cm": size, "distance_cm": distance, "fov_deg": 30.0,
                           "views": views, "lights": [{"class": "DirectionalLight", "pitch": -50, "yaw": 30, "shadows": True},
                                                      {"class": "DirectionalLight", "pitch": 35, "yaw": -150, "intensity": 3.0, "shadows": False}],
                           "size_px": RENDER_SIZE}
    out["helper_actors"] = [light.get_path_name(), fill.get_path_name()] + [c[1].get_path_name() for c in state["captures"]]
    log(f"render setup: center {center}, size {size:.1f} cm, distance {distance:.1f} cm")


def render(pass_name):
    w = world()
    folder = os.path.join(RUN_DIR, "renders")
    os.makedirs(folder, exist_ok=True)
    files = []
    for source_name, lighting in (("unlit", False), ("lit", True)):
        for view, _cap, comp in state["captures"]:
            rt = unreal.RenderingLibrary.create_render_target2d(w, RENDER_SIZE[0], RENDER_SIZE[1],
                                                                 unreal.TextureRenderTargetFormat.RTF_RGBA8)
            comp.set_editor_property("texture_target", rt)
            comp.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
            comp.set_editor_property("show_flag_settings", [unreal.EngineShowFlagsSetting(show_flag_name="Lighting", enabled=lighting)])
            comp.capture_scene()
            name = f"{CASE}-{view}-{source_name}-{pass_name}.png"
            unreal.RenderingLibrary.export_render_target(w, rt, folder, name)
            files.append(name)
    log(f"render pass {pass_name}: {len(files)} images")
    return files


def finish(error=None):
    if state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(state["handle"])
        state["handle"] = None
    if out.get("measurement") is not None:
        write("import-measurement.json", out["measurement"])
    if out.get("lookup") is not None:
        write("identity-lookup.json", out["lookup"])
    write("import-actors.json", {"case": CASE, "world": out.get("world"), "before_import": out.get("before_import"),
                                 "imported_to": IMPORTED, "actors": out["actors"],
                                 "render_setup": out.get("render_setup"), "renders": out.get("renders")})
    write("import-log.json", {"case": CASE, "ok": error is None, "error": error, "log": state["log"]})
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
        if index == len(STEPS):
            out["renders"] = {"pass-1": render("pass-1")}
            state["step"] += 1
            state["wait_until"] = now + WAIT_BETWEEN_RENDERS_S
            return
        if index == len(STEPS) + 1:
            out["renders"]["pass-2"] = render("pass-2")
            finish()
    except Exception:  # noqa: BLE001
        log("error: " + traceback.format_exc())
        finish(traceback.format_exc())


state["handle"] = unreal.register_slate_post_tick_callback(tick)
log(f"registered; case {CASE}")
