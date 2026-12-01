"""C278 editor library: setup and orchestration inside the Unreal Engine 5.8.4 editor.

Python here sets up scenes and orchestrates runs; it never samples transforms during a simulation
(REQ-018). It reads only the delivered GLB, its sidecar and the trial declaration (REQ-011), and
uses only what the engine ships (REQ-009). Every engine API that it calls is checked by
probe.py first; what Epic's documentation says is not relied on until a run in the installed
build shows it.
"""
import json
import os
import sys

import unreal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c278_convert as cv  # noqa: E402

TAG_PREFIX = "ontokin:"


# -- files ----------------------------------------------------------------------------------------
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def log(message):
    unreal.log("C278: " + message)


def engine_info():
    return {"version": unreal.SystemLibrary.get_engine_version()}


# -- identity ---------------------------------------------------------------------------------------
def element_id_string(obj):
    return "/".join(obj["element_id"])


def actor_element_id(actor):
    for tag in actor.tags:
        text = str(tag)
        if text.startswith(TAG_PREFIX):
            return text[len(TAG_PREFIX):]
    return None


def level_actors():
    return unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()


def mesh_component(actor):
    comps = actor.get_components_by_class(unreal.StaticMeshComponent)
    return comps[0] if comps else None


def build_lookup(sidecar, actors):
    """Source element ID -> engine actor, through the GLB node that the sidecar binds to each part.

    The importer names an actor after its GLB node; the node name is the part's source path, which
    the sidecar binds to the element ID. The match is then confirmed by the actor's world location
    against the part's delivered pose, so that the lookup rests neither on a display name alone nor
    on an identifier that the engine generated. Each matched actor gets the tag 'ontokin:<ID>'.
    """
    by_label = {}
    for a in actors:
        by_label.setdefault(a.get_actor_label(), []).append(a)
    lookup, problems = {}, []
    for obj in sidecar["objects"]:
        node = obj.get("geometry_binding", {}).get("node")
        name = obj["path"]
        candidates = [a for a in by_label.get(name, []) if mesh_component(a) is not None]
        pose = obj["motion_binding"]["initial_world_pose"]
        want = cv.position_to_engine(pose["translation"])
        confirmed = []
        for a in candidates:
            loc = a.get_actor_location()
            if ((loc.x - want[0]) ** 2 + (loc.y - want[1]) ** 2 + (loc.z - want[2]) ** 2) ** 0.5 <= 0.1:
                confirmed.append(a)
        if len(confirmed) != 1:
            problems.append({"element_id": element_id_string(obj), "glb_node": node, "candidates": len(candidates), "confirmed": len(confirmed)})
            continue
        actor = confirmed[0]
        actor.tags = [t for t in actor.tags if not str(t).startswith(TAG_PREFIX)] + [unreal.Name(TAG_PREFIX + element_id_string(obj))]
        lookup[element_id_string(obj)] = {"engine_object": actor.get_path_name(), "label": actor.get_actor_label(), "glb_node": node}
    return lookup, problems
