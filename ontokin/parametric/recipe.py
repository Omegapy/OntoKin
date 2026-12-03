"""Argument checking and recipe building for the constructors of SPECIFICATION.md, section 3.

Every constructor returns a ``Value`` whose payload is a plain, JSON-compatible recipe in metres
(binary64). Failures use the compiler's own ``fail`` with ``OKL-E-PARAMETRIC-*`` codes, so the
source location and the atomic refusal are the compiler's.
"""
from __future__ import annotations

import math
import re

from ..validator import fail
from ..values import INT, LENGTH, REAL, STRING, Type, Value, quantity_type
from . import (ANGULAR_STEPS, DIVISIONS, MAX_COORDINATE_M, MAX_KNOTS, MAX_OPENINGS, MAX_SECTIONS,
               MIN_KNOT_SPACING_M, MIN_REVOLVE_RADIUS_M, MAX_TRIANGLES_PER_GEOMETRY, PROFILE)
from .curves import norm, sub

# A section's joint (sections 4.3, 4.6 and 4.7); "smooth" is the default and is never written.
SECTION_JOINTS = ("smooth", "bounded", "knotwise", "square")

NAME = re.compile(r"[a-z][a-z0-9-]{0,63}")
LENGTH_T = quantity_type(LENGTH)
VEC3_LENGTH = Type("Vec3", element=LENGTH_T)
COLOR = Type("Color")
KNOT, PROFILE_T, SECTION, OPENING, MATERIAL, GEOMETRY = (
    Type("Knot"), Type("CubicProfile"), Type("Section"), Type("Opening"), Type("Material"), Type("Geometry"))
RESULT = {"knot": KNOT, "cubic_profile": PROFILE_T, "section": SECTION, "opening": OPENING,
          "material": MATERIAL, "revolve": GEOMETRY, "section_loft": GEOMETRY, "mirror": GEOMETRY}
CALLS = frozenset(RESULT)
FIXED = {"knot": 3, "opening": 5, "material": 4, "revolve": 6, "mirror": 5}


def _code(name: str) -> str:
    return {"knot": "OKL-E-PARAMETRIC-KNOT", "cubic_profile": "OKL-E-PARAMETRIC-PROFILE",
            "section": "OKL-E-PARAMETRIC-SECTION", "opening": "OKL-E-PARAMETRIC-OPENING",
            "material": "OKL-E-PARAMETRIC-MATERIAL", "revolve": "OKL-E-PARAMETRIC-REVOLVE",
            "section_loft": "OKL-E-PARAMETRIC-LOFT", "mirror": "OKL-E-PARAMETRIC-MIRROR"}[name]


def location(node) -> dict:
    return {"source_id": node.source_id, "start": node.start, "end": node.end}


def build(compiler, name, args, node, ctx):
    """Type-check the arguments and, when all are known, build the recipe."""
    if compiler.model.profile != PROFILE:
        fail("OKL-E-CAPABILITY-UNSUPPORTED", f"'{name}' requires an entry source of profile {PROFILE}.",
             node, phase="support", details={"constructor": name, "entry_profile": compiler.model.profile})
    if name in FIXED and len(args) != FIXED[name]:
        fail("OKL-E-TYPE", f"'{name}' requires {FIXED[name]} positional arguments; received {len(args)}.",
             node, phase="type")

    def arg(i, typ):
        if i >= len(args):
            fail("OKL-E-TYPE", f"'{name}' is missing argument {i + 1}.", node, phase="type")
        value = args[i]
        if typ.kind in {"Knot", "CubicProfile", "Section", "Opening", "Material", "Geometry"}:
            if value.type != typ:
                fail("OKL-E-TYPE", f"'{name}' argument {i + 1} requires {typ.kind}; received {value.type}.",
                     node.args[i], phase="type")
            return value
        return compiler.expect(value, typ, node.args[i])

    result = RESULT[name]
    if name == "knot":
        values = [arg(0, STRING), arg(1, VEC3_LENGTH), arg(2, STRING)]
    elif name == "cubic_profile":
        values = [arg(0, STRING)] + [arg(i, KNOT) for i in range(1, len(args))]
    elif name == "section":
        # An optional fourth argument names the section's joint (section 4.6, C279).
        if len(args) not in (3, 4):
            fail("OKL-E-TYPE", f"'section' requires 3 or 4 positional arguments; received {len(args)}.",
                 node, phase="type")
        values = [arg(0, STRING), arg(1, LENGTH_T), arg(2, PROFILE_T)] + ([arg(3, STRING)] if len(args) == 4 else [])
    elif name == "opening":
        values = [arg(i, STRING) for i in range(5)]
    elif name == "material":
        values = [arg(0, STRING), arg(1, COLOR), arg(2, REAL), arg(3, REAL)]
    elif name == "revolve":
        values = [arg(0, STRING), arg(1, STRING), arg(2, PROFILE_T), arg(3, INT), arg(4, INT), arg(5, MATERIAL)]
    elif name == "section_loft":
        if len(args) < 8:
            fail("OKL-E-TYPE", "'section_loft' requires six leading arguments and at least two sections.", node, phase="type")
        values = [arg(0, STRING), arg(1, STRING), arg(2, STRING), arg(3, INT), arg(4, INT), arg(5, MATERIAL)]
        seen_opening = False
        for i in range(6, len(args)):
            kind = args[i].type
            if kind == OPENING:
                seen_opening = True
                values.append(arg(i, OPENING))
            elif kind == SECTION and not seen_opening:
                values.append(arg(i, SECTION))
            else:
                fail("OKL-E-TYPE", "'section_loft' takes its sections, then its openings.", node.args[i], phase="type")
    else:
        values = [arg(0, STRING), arg(1, GEOMETRY), arg(2, STRING), arg(3, STRING), arg(4, STRING)]
    if ctx.abstract or not all(v.known for v in values):
        return Value(result)
    payload = _BUILDERS[name](values, node, _code(name))
    return Value(result, payload)


def _err(code, message, node, **details):
    fail(code, message, node, details=details)


def _name(value, node, code, what):
    if not NAME.fullmatch(value):
        _err(code, f"{what} must be 1 to 64 characters of a-z, 0-9 and '-', starting with a letter.", node,
             parameter=what, value=value)
    return value


def _length(value) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise OverflowError
    return number


def _knot(values, node, code):
    name = _name(values[0].value, node, code, "knot name")
    x, y, z = (_length(v.value) for v in values[1].value)
    if z != 0.0:
        _err(code, f"Knot '{name}' must lie in the profile plane: z is {z} m, required 0 m.", node,
             parameter="position.z", value=z, limit=0.0)
    for axis, coordinate in (("x", x), ("y", y)):
        if abs(coordinate) > MAX_COORDINATE_M:
            _err(code, f"Knot '{name}' {axis} is {coordinate} m; the limit is {MAX_COORDINATE_M} m.", node,
                 parameter=f"position.{axis}", value=coordinate, limit=MAX_COORDINATE_M)
    joint = values[2].value
    if joint not in ("smooth", "sharp", "bounded"):
        _err(code, f"Knot '{name}' joint must be 'smooth', 'sharp' or 'bounded'; received '{joint}'.", node,
             parameter="joint", value=joint)
    return {"name": name, "position_m": [x, y], "joint": joint}


def _cubic_profile(values, node, code):
    closure = values[0].value
    knots = [v.value for v in values[1:]]
    if closure not in ("open", "closed"):
        _err(code, f"A profile's closure must be 'open' or 'closed'; received '{closure}'.", node,
             parameter="closure", value=closure)
    low = 2 if closure == "open" else 3
    if not low <= len(knots) <= MAX_KNOTS:
        _err(code, f"A {closure} profile takes {low} to {MAX_KNOTS} knots; received {len(knots)}.", node,
             parameter="knots", value=len(knots), limit=[low, MAX_KNOTS])
    names = [k["name"] for k in knots]
    if len(set(names)) != len(names):
        _err(code, "Knot names must be unique within a profile.", node, parameter="knot names", value=names)
    pairs = list(zip(knots, knots[1:])) + ([(knots[-1], knots[0])] if closure == "closed" else [])
    for a, b in pairs:
        gap = norm(sub(a["position_m"], b["position_m"]))
        if gap < MIN_KNOT_SPACING_M:
            _err(code, f"Knots '{a['name']}' and '{b['name']}' are {gap} m apart; the minimum is "
                       f"{MIN_KNOT_SPACING_M} m.", node, parameter="knot spacing", value=gap, limit=MIN_KNOT_SPACING_M)
    return {"closure": closure, "knots": knots}


def _section(values, node, code):
    name = _name(values[0].value, node, code, "section name")
    station = _length(values[1].value)
    if abs(station) > MAX_COORDINATE_M:
        _err(code, f"Section '{name}' station is {station} m; the limit is {MAX_COORDINATE_M} m.", node,
             parameter="station", value=station, limit=MAX_COORDINATE_M)
    section = {"name": name, "station_m": station, "profile": values[2].value}
    if len(values) == 4:
        joint = values[3].value
        if joint not in SECTION_JOINTS:
            _err(code, f"Section '{name}' joint must be 'smooth', 'bounded', 'knotwise' or 'square'; received "
                 f"'{joint}'.", node, parameter="joint", value=joint)
        if joint != "smooth":
            # Written only when named, so that a source without the option keeps its recipe and bytes.
            section["joint"] = joint
    return section


def _opening(values, node, code):
    names = [_name(values[0].value, node, code, "opening name")] + [
        _name(v.value, node, code, label) for v, label in zip(values[1:], (
            "first section", "last section", "first knot", "last knot"))]
    return dict(zip(("name", "first_section", "last_section", "first_knot", "last_knot"), names))


def _material(values, node, code):
    name = _name(values[0].value, node, code, "material name")
    color = [float(c) for c in values[1].value]
    metallic, roughness = float(values[2].value), float(values[3].value)
    if color[3] != 1.0:
        _err(code, f"Material '{name}' must be opaque: alpha is {color[3]}, required 1.", node,
             parameter="base_color.alpha", value=color[3], limit=1.0)
    for label, factor in (("metallic", metallic), ("roughness", roughness)):
        if not 0.0 <= factor <= 1.0:
            _err(code, f"Material '{name}' {label} is {factor}; it must lie in [0, 1].", node,
                 parameter=label, value=factor, limit=[0.0, 1.0])
    return {"name": name, "base_color": color, "metallic": metallic, "roughness": roughness}


def _quality(value, bounds, node, code, label):
    if not bounds[0] <= value <= bounds[1]:
        _err("OKL-E-PARAMETRIC-QUALITY", f"{label} is {value}; it must lie in {bounds[0]} to {bounds[1]}.", node,
             parameter=label, value=value, limit=list(bounds))
    return value


def _kind(value, node):
    if value not in ("closed_solid", "open_surface"):
        _err("OKL-E-PARAMETRIC-KIND", f"The declared kind must be 'closed_solid' or 'open_surface'; received '{value}'.",
             node, parameter="kind", value=value)
    return value


def _revolve(values, node, code):
    name = _name(values[0].value, node, code, "geometry name")
    kind = _kind(values[1].value, node)
    profile = values[2].value
    expected = "closed" if kind == "closed_solid" else "open"
    if profile["closure"] != expected:
        _err("OKL-E-PARAMETRIC-KIND", f"A revolved {kind} requires a {expected} profile; received a "
             f"{profile['closure']} one.", node, parameter="kind", value=kind, profile_closure=profile["closure"])
    for k in profile["knots"]:
        if k["position_m"][0] < MIN_REVOLVE_RADIUS_M:
            _err(code, f"Knot '{k['name']}' has x = {k['position_m'][0]} m; a revolved profile needs x of at least "
                       f"{MIN_REVOLVE_RADIUS_M} m.", node, parameter="knot x", value=k["position_m"][0],
                 limit=MIN_REVOLVE_RADIUS_M, knot=k["name"])
    steps = _quality(values[3].value, ANGULAR_STEPS, node, code, "angular_steps")
    divisions = _quality(values[4].value, DIVISIONS, node, code, "segment_divisions")
    segments = len(profile["knots"]) - (0 if profile["closure"] == "closed" else 1)
    triangles = 2 * steps * segments * divisions
    if triangles > MAX_TRIANGLES_PER_GEOMETRY:
        fail("OKL-E-RESOURCE", f"'{name}' would deliver {triangles} triangles; the limit is "
             f"{MAX_TRIANGLES_PER_GEOMETRY}.", node, details={"triangles": triangles, "limit": MAX_TRIANGLES_PER_GEOMETRY})
    return {"kind": "parametric", "operation": "revolve", "name": name, "declared_kind": kind, "profile": profile,
            "quality": {"angular_steps": steps, "segment_divisions": divisions}, "material": values[5].value,
            "location": location(node)}


def _loft(values, node, code):
    name = _name(values[0].value, node, code, "geometry name")
    kind = _kind(values[1].value, node)
    caps = values[2].value
    if caps not in ("none", "first", "last", "both"):
        _err(code, f"caps must be 'none', 'first', 'last' or 'both'; received '{caps}'.", node, parameter="caps", value=caps)
    seg_div = _quality(values[3].value, DIVISIONS, node, code, "segment_divisions")
    sec_div = _quality(values[4].value, DIVISIONS, node, code, "section_divisions")
    sections = [v.value for v in values[6:] if v.type == SECTION]
    openings = [v.value for v in values[6:] if v.type == OPENING]
    if not 2 <= len(sections) <= MAX_SECTIONS:
        _err("OKL-E-PARAMETRIC-SECTION", f"A loft takes 2 to {MAX_SECTIONS} sections; received {len(sections)}.", node,
             parameter="sections", value=len(sections), limit=[2, MAX_SECTIONS])
    if len(openings) > MAX_OPENINGS:
        _err("OKL-E-PARAMETRIC-OPENING", f"A loft takes at most {MAX_OPENINGS} openings; received {len(openings)}.",
             node, parameter="openings", value=len(openings), limit=MAX_OPENINGS)
    names = [s["name"] for s in sections]
    if len(set(names)) != len(names):
        _err("OKL-E-PARAMETRIC-SECTION", "Section names must be unique within a loft.", node, parameter="section names", value=names)
    for a, b in zip(sections, sections[1:]):
        if not b["station_m"] > a["station_m"]:
            _err("OKL-E-PARAMETRIC-SECTION", f"Section stations must increase strictly: '{a['name']}' at "
                 f"{a['station_m']} m precedes '{b['name']}' at {b['station_m']} m.", node,
                 parameter="station", value=[a["station_m"], b["station_m"]])
    for s in sections[1:-1]:
        if s.get("joint") == "square":
            _err("OKL-E-PARAMETRIC-SECTION", f"Section '{s['name']}' names the square joint, which only the first or "
                 "the last section of a loft may name (section 4.7).", node, parameter="joint", value="square",
                 section=s["name"])
    first = sections[0]["profile"]
    signature = (first["closure"], [k["name"] for k in first["knots"]], [k["joint"] for k in first["knots"]])
    for s in sections[1:]:
        p = s["profile"]
        if (p["closure"], [k["name"] for k in p["knots"]], [k["joint"] for k in p["knots"]]) != signature:
            _err("OKL-E-PARAMETRIC-SECTION", f"Section '{s['name']}' must have the same closure, knot names and joints "
                 f"as section '{sections[0]['name']}'.", node, parameter="section profile", section=s["name"])
    closed = first["closure"] == "closed"
    if caps != "none" and not closed:
        _err(code, "Caps require closed section profiles.", node, parameter="caps", value=caps)
    if kind == "closed_solid" and (not closed or caps != "both" or openings):
        _err("OKL-E-PARAMETRIC-KIND", "A lofted closed_solid requires closed profiles, caps 'both' and no opening.",
             node, parameter="kind", value=kind, closure=first["closure"], caps=caps, openings=len(openings))
    if kind == "open_surface" and closed and caps == "both" and not openings:
        _err("OKL-E-PARAMETRIC-KIND", "A closed profile with caps 'both' and no opening bounds a solid: declare "
             "it 'closed_solid'.", node, parameter="kind", value=kind)
    knot_names = signature[1]
    segments = len(knot_names) - (0 if closed else 1)
    rects = []
    for o in openings:
        try:
            s0, s1 = names.index(o["first_section"]), names.index(o["last_section"])
            k0, k1 = knot_names.index(o["first_knot"]), knot_names.index(o["last_knot"])
        except ValueError:
            _err("OKL-E-PARAMETRIC-OPENING", f"Opening '{o['name']}' names a section or knot that the loft does not have.",
                 node, parameter="opening names", opening=o["name"])
        if not (0 < s0 < s1 < len(names) - 1):
            _err("OKL-E-PARAMETRIC-OPENING", f"Opening '{o['name']}' must lie between two inner sections in order, "
                 "away from the first and last section.", node, parameter="opening sections", opening=o["name"])
        if not (k0 < k1) or (not closed and not (0 < k0 and k1 < len(knot_names) - 1)):
            _err("OKL-E-PARAMETRIC-OPENING", f"Opening '{o['name']}' must lie between two knots in order"
                 + ("" if closed else ", away from the first and last knot") + ".", node,
                 parameter="opening knots", opening=o["name"])
        for other, (a0, a1, b0, b1) in rects:
            if not (s1 < a0 or a1 < s0 or k1 < b0 or b1 < k0):
                _err("OKL-E-PARAMETRIC-OPENING", f"Openings '{other}' and '{o['name']}' must be separated by at least "
                     "one section span or knot span.", node, parameter="opening separation", openings=[other, o["name"]])
        rects.append((o["name"], (s0, s1, k0, k1)))
    if len({o["name"] for o in openings}) != len(openings):
        _err("OKL-E-PARAMETRIC-OPENING", "Opening names must be unique within a loft.", node, parameter="opening names")
    cells = segments * seg_div * (len(sections) - 1) * sec_div
    cap_triangles = sum(segments * seg_div for which in ("first", "last") if caps in (which, "both"))
    triangles = 2 * cells + cap_triangles
    if triangles > MAX_TRIANGLES_PER_GEOMETRY:
        fail("OKL-E-RESOURCE", f"'{name}' would deliver {triangles} triangles; the limit is {MAX_TRIANGLES_PER_GEOMETRY}.",
             node, details={"triangles": triangles, "limit": MAX_TRIANGLES_PER_GEOMETRY})
    return {"kind": "parametric", "operation": "loft", "name": name, "declared_kind": kind, "caps": caps,
            "quality": {"segment_divisions": seg_div, "section_divisions": sec_div}, "material": values[5].value,
            "sections": sections, "openings": openings, "location": location(node)}


def _mirror(values, node, code):
    name = _name(values[0].value, node, code, "geometry name")
    source = values[1].value
    plane, boundary, join = values[2].value, values[3].value, values[4].value
    if source.get("kind") != "parametric" or source.get("operation") != "loft":
        _err(code, "mirror() takes a section_loft.", node, parameter="geometry")
    if source["declared_kind"] != "open_surface":
        _err(code, "mirror() takes an open_surface section_loft.", node, parameter="geometry", declared_kind=source["declared_kind"])
    if plane not in ("yz", "xz", "xy"):
        _err(code, f"plane must be 'yz', 'xz' or 'xy'; received '{plane}'.", node, parameter="plane", value=plane)
    if join not in ("smooth", "sharp"):
        _err(code, f"join must be 'smooth' or 'sharp'; received '{join}'.", node, parameter="join", value=join)
    axis = {"yz": 0, "xz": 1, "xy": 2}[plane]
    sections = source["sections"]
    knots = [k["name"] for k in sections[0]["profile"]["knots"]]
    closed = sections[0]["profile"]["closure"] == "closed"
    caps = source["caps"]
    if not closed and boundary in (knots[0], knots[-1]):
        index = knots.index(boundary)
        coordinates = [s["profile"]["knots"][index]["position_m"][axis] for s in sections] if axis < 2 else None
        if axis == 2 or any(c != 0.0 for c in coordinates):
            _err(code, f"Boundary '{boundary}' must lie in the {plane} plane at every section.", node,
                 parameter="boundary", value=boundary, plane=plane)
    elif boundary in (sections[0]["name"], sections[-1]["name"]):
        which = "first" if boundary == sections[0]["name"] else "last"
        station = sections[0 if which == "first" else -1]["station_m"]
        if caps in (which, "both") or axis != 2 or station != 0.0:
            _err(code, f"Boundary '{boundary}' must be an uncapped end section at station 0 m for the xy plane.", node,
                 parameter="boundary", value=boundary, plane=plane)
    else:
        _err(code, f"Boundary '{boundary}' must be the first or last knot of an open profile, or the first or last "
                   "section.", node, parameter="boundary", value=boundary)
    return {"kind": "parametric", "operation": "mirror", "name": name, "plane": plane, "boundary": boundary,
            "join": join, "source": source, "declared_kind": "open_surface", "location": location(node)}


_BUILDERS = {"knot": _knot, "cubic_profile": _cubic_profile, "section": _section, "opening": _opening,
             "material": _material, "revolve": _revolve, "section_loft": _loft, "mirror": _mirror}
