"""The shape rows of the whole shell, computed from its named dimensions (C279, TASK-030, TASK-042).

``declaration(sidecar, dims)`` finds the shell's components in a semantic sidecar by their classes
(``front-body``, ``cabin``, ``rear-body`` of the entry unit), whatever names the model gave the parts, and
returns the declaration that ``tools/parametric_shape_check.py`` judges (rows E1, E2, B1, B2 and S1 of
C279's requirements). ``dims`` holds the evaluated named dimensions in metres: wheelbase, front_overhang,
rear_overhang, body_width, overall_height, ground_clearance, tire_radius, arch_crown_clearance and
arch_minimum_clearance. Every value judged is a declared source value, never a measured one.
"""
from __future__ import annotations

CLASSES = {"front": "front-body", "cabin": "cabin", "rear": "rear-body"}


def components(sidecar: dict) -> dict:
    found = {}
    for obj in sidecar["objects"]:
        cls = (obj.get("class") or "").rsplit("/", 1)[-1]
        for role, key in CLASSES.items():
            if cls == key and (obj.get("geometry") or {}).get("kind") == "parametric":
                found.setdefault(role, []).append(obj["path"])
    return found


def declaration(sidecar: dict, dims: dict) -> dict:
    found = components(sidecar)
    missing = [role for role in CLASSES if len(found.get(role, [])) != 1]
    if missing:
        raise ValueError(f"the shell needs exactly one component of each class; not so for {missing}: {found}")
    front, cabin, rear = found["front"][0], found["cabin"][0], found["rear"][0]
    length = dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"]
    rear_axle, front_axle = dims["rear_overhang"], dims["rear_overhang"] + dims["wheelbase"]
    radius = dims["tire_radius"]
    half = dims["body_width"] / 2
    arch = {"tire_radius_m": radius, "crown_clearance_m": dims["arch_crown_clearance"],
            "minimum_clearance_m": dims["arch_minimum_clearance"]}
    level = lambda name, obj, value, **where: {"name": name, "object": obj, "kind": "level", "axis": "y",  # noqa: E731
                                                "value_m": value, **where}
    at_most = lambda name, obj, axis, value: {"name": name, "object": obj, "kind": "at_most", "axis": axis,  # noqa: E731
                                              "value_m": value}
    return {
        "envelope": {"overall_length_m": length, "body_width_m": dims["body_width"],
                     "overall_height_m": dims["overall_height"], "ground_clearance_m": dims["ground_clearance"]},
        "runs": [
            level("the roof's centre line is level at the overall height", cabin, dims["overall_height"],
                  knot="top-centre", first_section="roof-rear", last_section="roof-front"),
            at_most("the cabin stays at or below the overall height", cabin, "y", dims["overall_height"]),
            at_most("the front body stays at or below its highest knot (the cowl, 900 mm)", front, "y", 0.900),
            at_most("the rear body stays at or below its highest knot (the rear joint, 960 mm)", rear, "y", 0.960),
            level("the front floor's edge is level at the ground clearance", front, dims["ground_clearance"],
                  knot="floor-centre", first_section="cowl", last_section="bumper"),
            level("the rear floor's edge is level at the ground clearance", rear, dims["ground_clearance"],
                  knot="floor-centre", first_section="rear-bumper", last_section="rear-joint"),
            at_most("the front body stays within the half width", front, "x", half),
            at_most("the cabin stays within the half width", cabin, "x", half),
            at_most("the rear body stays within the half width", rear, "x", half),
            at_most("the front body ends at the overall length", front, "z", length),
        ],
        "shared_boundaries": [
            {"name": "rear body and cabin at the rear joint", "a": {"object": rear, "section": "rear-joint"},
             "b": {"object": cabin, "section": "rear-joint"}},
            {"name": "cabin and front body at the cowl", "a": {"object": cabin, "section": "cowl"},
             "b": {"object": front, "section": "cowl"}},
        ],
        "arches": [
            {"name": "front arch", "object": front, "opening": "front-arch", "axle_m": [front_axle, radius], **arch},
            {"name": "rear arch", "object": rear, "opening": "rear-arch", "axle_m": [rear_axle, radius], **arch},
        ],
        "symmetry": {"objects": [front, cabin, rear], "plane": "yz"},
    }
