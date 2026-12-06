"""The expected geometry of C284's two assemblies, from their specifications alone (TASK-009, TASK-010).

This module depends on neither route: it imports no OntoKin module and no Blender module, and it computes
what ``workbench/SPEC.md`` and ``lamp-post/SPEC.md`` state: the named dimensions, the derived values, each
occurrence's class and its expected bounds and base bounds in millimetres, and the specification's validity
rule. The scorer's expected results and the task declarations are written from it. Standard library only.
"""
from __future__ import annotations

import math

WORKBENCH = {"length": 1600.0, "depth": 700.0, "height": 900.0, "top_thickness": 40.0, "leg_size": 60.0,
             "inset": 50.0, "rail_height": 80.0, "rail_thickness": 25.0, "shelf_height": 150.0,
             "shelf_thickness": 20.0}
LAMP_POST = {"pole_height": 3000.0, "crossbar_length": 1200.0, "pole_radius": 50.0, "lantern_radius": 90.0,
             "base_radius": 180.0, "base_height": 120.0, "crossbar_size": 60.0, "lantern_height": 220.0,
             "lantern_margin": 100.0}
NAMED = {"workbench": WORKBENCH, "lamp-post": LAMP_POST}

# The occurrences of the assembled state: role -> (class, fixed values that tell the occurrence apart)
WORKBENCH_ROLES = {
    "top": ("top", {}),
    "leg_front_left": ("leg", {"x_side": -1, "z_side": 1}),
    "leg_front_right": ("leg", {"x_side": 1, "z_side": 1}),
    "leg_back_left": ("leg", {"x_side": -1, "z_side": -1}),
    "leg_back_right": ("leg", {"x_side": 1, "z_side": -1}),
    "rail_front": ("rail-long", {"z_side": 1}),
    "rail_back": ("rail-long", {"z_side": -1}),
    "rail_left": ("rail-short", {"x_side": -1}),
    "rail_right": ("rail-short", {"x_side": 1}),
    "shelf": ("shelf", {}),
}
LAMP_POST_ROLES = {
    "base": ("base", {}),
    "pole": ("pole", {}),
    "crossbar": ("crossbar", {}),
    "lantern_minus_z": ("lantern", {"side": -1}),
    "lantern_middle": ("lantern", {"side": 0}),
    "lantern_plus_z": ("lantern", {"side": 1}),
}
ROLES = {"workbench": WORKBENCH_ROLES, "lamp-post": LAMP_POST_ROLES}
TAPERED_FOOT_DEFAULT = 40.0
# The specifications' "values bound to" columns: class -> (part parameter, assembly value) pairs; the fixed values of
# ROLES and a replacement's own values are literals.
BINDINGS = {
    "workbench": {
        "top": (("length", "length"), ("depth", "depth"), ("thickness", "top_thickness"), ("elevation", "leg_length")),
        "leg": (("size", "leg_size"), ("length", "leg_length"), ("span_x", "span_x"), ("span_z", "span_z")),
        "rail-long": (("run", "inner_x"), ("height", "rail_height"), ("thickness", "rail_thickness"), ("top", "leg_length"),
                      ("span_z", "span_z")),
        "rail-short": (("run", "inner_z"), ("height", "rail_height"), ("thickness", "rail_thickness"), ("top", "leg_length"),
                       ("span_x", "span_x")),
        "shelf": (("length", "inner_x"), ("depth", "inner_z"), ("thickness", "shelf_thickness"), ("elevation", "shelf_height")),
    },
    "lamp-post": {
        "base": (("radius", "base_radius"), ("height", "base_height")),
        "pole": (("radius", "pole_radius"), ("length", "pole_height"), ("elevation", "base_height")),
        "crossbar": (("length", "crossbar_length"), ("size", "crossbar_size"), ("elevation", "crossbar_elevation")),
        "lantern": (("radius", "lantern_radius"), ("height", "lantern_height"), ("mount", "mount"), ("station", "station")),
    },
}
BINDINGS["workbench"]["leg-tapered"] = BINDINGS["workbench"]["leg"]
BINDINGS["lamp-post"]["lantern-cone"] = BINDINGS["lamp-post"]["lantern"]
MIN_EXTENT = 0.1      # mm: both routes reject an extent below this
MIN_RADIUS = 1.0      # mm: a revolved profile keeps at least this radius
ANGULAR_STEPS = 48


def derived(assembly: str, d: dict) -> dict:
    if assembly == "workbench":
        span_x = d["length"] - 2 * d["inset"] - d["leg_size"]
        span_z = d["depth"] - 2 * d["inset"] - d["leg_size"]
        return {"leg_length": d["height"] - d["top_thickness"], "span_x": span_x, "span_z": span_z,
                "inner_x": span_x - d["leg_size"], "inner_z": span_z - d["leg_size"]}
    crossbar_elevation = d["base_height"] + d["pole_height"]
    return {"crossbar_elevation": crossbar_elevation, "mount": crossbar_elevation + d["crossbar_size"],
            "station": d["crossbar_length"] / 2 - d["lantern_margin"]}


def box(x0, x1, y0, y1, z0, z1) -> dict:
    b = [[x0, y0, z0], [x1, y1, z1]]
    return {"bounds": b, "base_bounds": [[x0, y0, z0], [x1, y0, z1]]}


def revolved(radius_max: float, rim: float, y0: float, height: float, cz: float = 0.0) -> dict:
    """Bounds of a profile turned in 48 steps (the first at +X): the largest radius is reached on ±X and ±Z."""
    return {"bounds": [[-radius_max, y0, cz - radius_max], [radius_max, y0 + height, cz + radius_max]],
            "base_bounds": [[-rim, y0, cz - rim], [rim, y0, cz + rim]]}


def part(assembly: str, cls: str, d: dict, fixed: dict, extra: dict | None = None) -> dict:
    """The expected values and geometry of one occurrence of class ``cls`` in the assembly ``d``."""
    v = {**d, **derived(assembly, d)}
    extra = extra or {}
    if assembly == "workbench":
        if cls == "top":
            values = {"length": v["length"], "depth": v["depth"], "thickness": v["top_thickness"], "elevation": v["leg_length"]}
            g = box(-values["length"] / 2, values["length"] / 2, values["elevation"], values["elevation"] + values["thickness"],
                    -values["depth"] / 2, values["depth"] / 2)
        elif cls in ("leg", "leg-tapered"):
            values = {"size": v["leg_size"], "length": v["leg_length"], "span_x": v["span_x"], "span_z": v["span_z"], **fixed}
            cx, cz, s = fixed["x_side"] * v["span_x"] / 2, fixed["z_side"] * v["span_z"] / 2, v["leg_size"]
            g = box(cx - s / 2, cx + s / 2, 0.0, v["leg_length"], cz - s / 2, cz + s / 2)
            if cls == "leg-tapered":
                foot = extra.get("foot", TAPERED_FOOT_DEFAULT)
                values["foot"] = foot
                g["base_bounds"] = [[cx - foot / 2, 0.0, cz - s / 2], [cx + foot / 2, 0.0, cz + s / 2]]
        elif cls == "rail-long":
            values = {"run": v["inner_x"], "height": v["rail_height"], "thickness": v["rail_thickness"],
                      "top": v["leg_length"], "span_z": v["span_z"], **fixed}
            cz = fixed["z_side"] * v["span_z"] / 2
            g = box(-v["inner_x"] / 2, v["inner_x"] / 2, v["leg_length"] - v["rail_height"], v["leg_length"],
                    cz - v["rail_thickness"] / 2, cz + v["rail_thickness"] / 2)
        elif cls == "rail-short":
            values = {"run": v["inner_z"], "height": v["rail_height"], "thickness": v["rail_thickness"],
                      "top": v["leg_length"], "span_x": v["span_x"], **fixed}
            cx = fixed["x_side"] * v["span_x"] / 2
            g = box(cx - v["rail_thickness"] / 2, cx + v["rail_thickness"] / 2, v["leg_length"] - v["rail_height"],
                    v["leg_length"], -v["inner_z"] / 2, v["inner_z"] / 2)
        elif cls == "shelf":
            values = {"length": v["inner_x"], "depth": v["inner_z"], "thickness": v["shelf_thickness"],
                      "elevation": v["shelf_height"]}
            g = box(-v["inner_x"] / 2, v["inner_x"] / 2, v["shelf_height"], v["shelf_height"] + v["shelf_thickness"],
                    -v["inner_z"] / 2, v["inner_z"] / 2)
        else:
            raise KeyError(cls)
    else:
        if cls == "base":
            values = {"radius": v["base_radius"], "height": v["base_height"]}
            g = revolved(v["base_radius"], v["base_radius"], 0.0, v["base_height"])
        elif cls == "pole":
            values = {"radius": v["pole_radius"], "length": v["pole_height"], "elevation": v["base_height"]}
            g = revolved(v["pole_radius"], v["pole_radius"], v["base_height"], v["pole_height"])
        elif cls == "crossbar":
            values = {"length": v["crossbar_length"], "size": v["crossbar_size"], "elevation": v["crossbar_elevation"]}
            s = v["crossbar_size"]
            g = box(-s / 2, s / 2, v["crossbar_elevation"], v["crossbar_elevation"] + s,
                    -v["crossbar_length"] / 2, v["crossbar_length"] / 2)
        elif cls in ("lantern", "lantern-cone"):
            values = {"radius": v["lantern_radius"], "height": v["lantern_height"], "mount": v["mount"],
                      "station": v["station"], **fixed}
            rim = (0.6 if cls == "lantern" else 0.5) * v["lantern_radius"]
            g = revolved(v["lantern_radius"], rim, v["mount"], v["lantern_height"], fixed["side"] * v["station"])
        else:
            raise KeyError(cls)
    lo, hi = g["bounds"]
    return {"class": cls, "values": values, **g, "place": [(a + b) / 2 for a, b in zip(lo, hi)]}


def state(assembly: str, d: dict, roles: dict) -> dict:
    """The expected occurrences: role -> part, for roles given as role -> (class, fixed, extra)."""
    return {role: part(assembly, cls, d, fixed, extra) for role, (cls, fixed, extra) in roles.items()}


def violations(assembly: str, d: dict, roles: dict) -> list:
    """The specification's validity rule: every extent at least 0.1 mm and every outer radius at least 1 mm."""
    found = []
    for role, (cls, fixed, extra) in roles.items():
        p = part(assembly, cls, d, fixed, extra)
        lo, hi = p["bounds"]
        for axis, (a, b) in zip("XYZ", zip(lo, hi)):
            if b - a < MIN_EXTENT:
                found.append(f"{role}: extent along {axis} is {b - a:g} mm")
        blo, bhi = p["base_bounds"]
        if cls == "leg-tapered" and bhi[0] - blo[0] < MIN_EXTENT:
            found.append(f"{role}: foot is {bhi[0] - blo[0]:g} mm")
        if assembly == "lamp-post" and cls != "crossbar":
            r = p["values"]["radius"]
            rims = {"base": [r, 0.7 * r], "pole": [r], "lantern": [0.6 * r, r, 0.5 * r], "lantern-cone": [0.5 * r, r]}[cls]
            if min(rims) < MIN_RADIUS:
                found.append(f"{role}: a profile radius is {min(rims):g} mm, below {MIN_RADIUS:g} mm")
    return found


def assembled_roles(assembly: str) -> dict:
    return {role: (cls, fixed, {}) for role, (cls, fixed) in ROLES[assembly].items()}


if __name__ == "__main__":
    import json
    for name in NAMED:
        print(name, json.dumps({r: p["place"] for r, p in state(name, NAMED[name], assembled_roles(name)).items()}))
    print(math.isclose(1, 1))
