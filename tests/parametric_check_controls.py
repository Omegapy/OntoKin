"""The controls of C280's outline and closure rows O1, O2, G1 and G2 (TASK-012, REQ-009, REQ-011).

Pure data and small builders of sidecar documents, imported by the tests of
``tools/parametric_shape_check.py`` and by the scope's ``checks/check_controls.py``. It imports nothing
of ``ontokin``. Each control names the rows it must pass or fail, as the task's requirements declare:
a straight slope, a deliberately level roof, a genuine extremum and a declared crease pass; a tangent of a
tenth of the chord slope fails; a closure that meets the plane square passes G1 and G2 and its one-sided
form fails G2. C279's judged shell, the other bad control, is read from its kept delivery by the script.
"""
from __future__ import annotations

import copy

import parametric_section_cases as cases

CONTRACT = "ontokin.semantic-export/0.4"


def knot(name, x, y, joint="smooth"):
    return {"name": name, "position_m": [x, y], "joint": joint}


def section(name, z, knots, joint=None):
    out = {"name": name, "station_m": z, "profile": {"closure": "open", "knots": knots}}
    if joint is not None:
        out["joint"] = joint
    return out


def loft(sections, name="body"):
    return {"kind": "parametric", "operation": "loft", "name": name, "declared_kind": "open_surface", "caps": "none",
            "quality": {"segment_divisions": 8, "section_divisions": 8}, "sections": sections, "openings": [],
            "material": {"name": "clay", "base_color": [0.6, 0.6, 0.6, 1.0], "metallic": 0.0, "roughness": 0.6}}


def mirrored(source, boundary="top-centre"):
    return {"kind": "parametric", "operation": "mirror", "name": source["name"] + "-whole", "plane": "yz",
            "boundary": boundary, "join": "smooth", "declared_kind": "open_surface", "source": source}


def sidecar(*objects):
    return {"contract": CONTRACT, "program_revision": "sha256:control", "objects": [
        {"path": path, "geometry": geometry,
         "placement": {"frame": "world", "orientation_wxyz": [1.0, 0.0, 0.0, 0.0], "position_m": [0.0, 0.0, 0.0]}}
        for path, geometry in objects]}


def _top_loft(tops, joint="knotwise", stations=None, name="body"):
    """A half body whose top rises and falls through `tops`; the side and floor stay where they are."""
    stations = stations or [float(j) for j in range(len(tops))]
    sections = []
    for j, (z, y) in enumerate(zip(stations, tops)):
        sections.append(section(f"s{j}", z, [knot("top-centre", 0.0, y), knot("top-edge", 0.6, y),
                                             knot("side", 0.8, 0.5), knot("floor", 0.6, 0.2)],
                                joint if 0 < j < len(tops) - 1 else None))
    return loft(sections, name)


def _regions(path, n, name="body"):
    return {"regions": [{"name": name, "object": path, "sections": [f"s{j}" for j in range(1, n - 1)]}]}


def straight_slope():
    tops = [1.0, 1.1, 1.2, 1.3, 1.4]
    return sidecar(("body", _top_loft(tops))), {"outline": _regions("body", len(tops))}


def level_roof():
    tops = [1.0, 1.2, 1.4, 1.4, 1.4, 1.4]
    return sidecar(("body", _top_loft(tops))), {"outline": _regions("body", len(tops)), "runs": [
        {"name": "the roof stays level", "object": "body", "kind": "level", "axis": "y", "value_m": 1.4,
         "knot": "top-centre", "first_section": "s2", "last_section": "s5"}]}


def genuine_extremum():
    tops = [1.0, 1.2, 1.35, 1.2, 1.0]
    return sidecar(("body", _top_loft(tops))), {"outline": _regions("body", len(tops))}


def declared_crease():
    """Two components meet at a section where the top's slope changes from 0.2 to -0.3 per metre: a crease
    that the source declares by the component boundary. Each loft's boundary section is an end section."""
    rear = _top_loft([1.0, 1.2, 1.4], name="rear")
    front = _top_loft([1.4, 1.1, 0.8], stations=[2.0, 3.0, 4.0], name="front")
    return sidecar(("rear", rear), ("front", front)), {"outline": {"regions": [
        {"name": "rear", "object": "rear", "sections": ["s1"]},
        {"name": "front", "object": "front", "sections": ["s1"]}]}}


def tenth_of_the_chord():
    """Under `bounded`, an unrelated knot whose height steps by 5 mm and then 295 mm limits the section's
    vertical factor to 0.1, so the top keeps a slope of a tenth of its chord: small but not zero. The knots
    `top-edge` and `low` are sharp, so that every handle lies a third of the way along a straight segment
    and no handle column turns back, which would make the factor zero."""
    sections = []
    for j, (top, low) in enumerate(zip([1.0, 1.1, 1.2], [0.2, 0.205, 0.5])):
        sections.append(section(f"s{j}", float(j), [knot("top-centre", 0.0, top), knot("top-edge", 0.6, top, "sharp"),
                                                    knot("low", 0.8, low, "sharp"), knot("floor", 0.6, 0.1)],
                                "bounded" if j == 1 else None))
    return sidecar(("body", loft(sections))), {"outline": _regions("body", 3)}


def closure(end_joint):
    """Focused case 4 (unequal spacing and a closing end at the half gap), mirrored about x = 0, with its end
    section's joint `square` or the one-sided tangent of section 4.3."""
    case = next(c for c in cases.all_cases() if c["name"] == "unequal-spacing-and-end")
    source = copy.deepcopy(case["loft"])
    source["name"] = "rear"
    if end_joint == "square":
        source["sections"][0]["joint"] = cases.END
    else:
        source["sections"][0].pop("joint", None)
    names = [s["name"] for s in source["sections"]]
    return sidecar(("rear", mirrored(source))), {
        "outline": {"regions": [{"name": "tail", "object": "rear", "sections": names[1:-1]}]},
        "closures": [{"name": "tail closure", "object": "rear", "section": "end", "half_gap_m": cases.HALF_GAP}]}


# name -> (builder, rows that must pass, rows that must fail)
CONTROLS = {
    "straight slope": (straight_slope, ("O1", "O2"), ()),
    "level roof": (level_roof, ("O1", "O2", "E2"), ()),
    "genuine extremum": (genuine_extremum, ("O1", "O2"), ()),
    "declared crease": (declared_crease, ("O1", "O2"), ()),
    "tenth of the chord slope": (tenth_of_the_chord, (), ("O1",)),
    "square closure": (lambda: closure("square"), ("O1", "O2", "G1", "G2", "SI"), ()),
    "one-sided closure": (lambda: closure("one-sided"), ("G1",), ("G2",)),
}
