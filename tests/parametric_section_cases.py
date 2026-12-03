"""The focused cases of C280's new section option (TASK-009, REQ-007, REQ-012).

Pure data, imported by the scope's evaluation script, by the tests of the option and by the tests of the
independent tools. It imports nothing. Each case is a loft recipe in the form of the semantic sidecar
(``operation: loft`` with sections, knots and joints; lengths in metres), written from RH4's list of
focused cases before any candidate construction was evaluated on it:

1. a sloping upper outline beside a lower transition into a flat run;
2. a genuine extremum of the top outline and a deliberately level roof;
3. adjoining profile patches whose first derivatives at their common knot must agree;
4. unequal section spacing together with an end case that represents the shell's closing ends;
5. a simple non-car loft that uses the new option.

Interior sections name the section joint ``INTERIOR`` and a closing end section names ``END``; the
evaluation substitutes each candidate rule for them. ``RH4_EXAMPLE`` is RH4's numerical example as a
control: under ``bounded`` the upper outline's vertical tangent at the middle section is zero.

``judged`` names, for each case, what the evaluation reports on: knots whose iso-curves are judged for
their slope at the sections (rows O1 and O2 of the task's requirements), the knot whose adjoining patches
must agree, level runs that must stay level, and whether the case is mirrored about the plane x = 0 with
the end section closing on it.
"""
from __future__ import annotations

import copy

INTERIOR = "knotwise"
END = "square"
HALF_GAP = 0.00025        # metres: half of the declared 0.5 mm slot of a closing end
# The tessellation quality (segment and section divisions) that each case's source declares when it is
# delivered. It is a setting, not a tolerance: as C277's setting S1 says, it is chosen for each specimen so
# that the mesh bound T2 (1.0 mm) holds. The evaluation of the cases themselves uses no tessellation.
# Raised on 2026-12-02 (TASK-014) from the placeholder 16 x 16, at which the car-scale cases' bounds are
# 1.3 to 4.8 mm; the instrument cover keeps 16 x 16 (0.09 mm).
CAR_SCALE_QUALITY = (48, 48)
CORNER_STEP = 0.000005    # metres: the closing end's shoulder stands this far outboard (see case 4)


def knot(name, x, y, joint="bounded"):
    return {"name": name, "position_m": [x, y], "joint": joint}


def section(name, z, knots, joint=None):
    out = {"name": name, "station_m": z, "profile": {"closure": "open", "knots": knots}}
    if joint is not None:
        out["joint"] = joint
    return out


def loft(name, sections, quality=(16, 16)):
    return {"kind": "parametric", "operation": "loft", "name": name, "declared_kind": "open_surface",
            "caps": "none", "quality": {"segment_divisions": quality[0], "section_divisions": quality[1]},
            "sections": sections, "openings": [],
            "material": {"name": "clay", "base_color": [0.62, 0.6, 0.57, 1.0], "metallic": 0.0, "roughness": 0.55}}


def _interior(sections):
    """Name INTERIOR on every interior section."""
    for s in sections[1:-1]:
        s["joint"] = INTERIOR
    return sections


# 1. A sloping upper outline beside a lower transition into a flat run. The top rises evenly by 0.1 m
#    per section; the foot is level over the first three sections and then rises. At section s2 the foot
#    leaves its level run, so under `bounded` the section's vertical factor is zero and the top is
#    forced level there although it rises through it.
def _sloping_beside_flat_run():
    top = [1.0, 1.1, 1.2, 1.3, 1.4]
    foot = [0.2, 0.2, 0.2, 0.3, 0.4]
    sections = [section(f"s{j}", float(j), [knot("top-centre", 0.0, top[j], "smooth"),
                                            knot("top-edge", 0.4, top[j]),
                                            knot("side", 0.7, 0.6),
                                            knot("foot", 0.7, foot[j], "smooth")]) for j in range(5)]
    return {"name": "sloping-beside-flat-run", "rh4_item": 1, "loft": loft("case-1", _interior(sections), CAR_SCALE_QUALITY),
            "judged": {"outline_knots": ["top-centre", "top-edge", "foot"],
                       "expected_slopes": {"top-centre": {"s1": 0.1, "s2": 0.1, "s3": 0.1}},
                       "level_runs": [{"knot": "foot", "first": "s0", "last": "s2", "y": 0.2}],
                       "mirrored": False}}


# 2. A genuine extremum of the top outline and a deliberately level roof. The top rises to a level roof
#    over s2 to s4, dips to s5, peaks at s6 and falls to s7. The roof must stay level (no point above
#    1.4 m between s2 and s4), the extrema at s5 and s6 keep a level tangent, and the sloping sections
#    s1 keeps its slope.
def _extremum_and_level_roof():
    top = [1.0, 1.3, 1.4, 1.4, 1.4, 1.2, 1.35, 1.1]
    sections = [section(f"s{j}", float(j), [knot("top-centre", 0.0, top[j], "smooth"),
                                            knot("top-edge", 0.5, top[j]),
                                            knot("side", 0.8, 0.7),
                                            knot("foot", 0.8, 0.2, "smooth")]) for j in range(8)]
    return {"name": "extremum-and-level-roof", "rh4_item": 2, "loft": loft("case-2", _interior(sections), CAR_SCALE_QUALITY),
            "judged": {"outline_knots": ["top-centre", "top-edge"],
                       "level_runs": [{"knot": "top-centre", "first": "s2", "last": "s4", "y": 1.4},
                                      {"knot": "top-edge", "first": "s2", "last": "s4", "y": 1.4}],
                       "extrema": {"top-centre": ["s5", "s6"]},
                       "mirrored": False}}


# 3. Adjoining profile patches whose first derivatives at their common knot must agree. The knot `mid`
#    rises evenly across the sections, while its lower neighbour `low` moves up and down, so the
#    profile tangent at `mid`, and with it the heights of mid's two Bézier handles, change from section
#    to section in a way that its own height does not. The two patches that meet along mid's iso-curve
#    must have equal first derivatives there.
def _adjoining_patches():
    mid = [0.8, 0.85, 0.9, 0.95, 1.0]
    low = [0.2, 0.6, 0.3, 0.6, 0.2]
    sections = [section(f"s{j}", 0.5 * j, [knot("top", 0.0, 1.1, "smooth"),
                                           knot("mid", 0.5, mid[j]),
                                           knot("low", 0.9, low[j]),
                                           knot("foot", 1.0, 0.1, "smooth")]) for j in range(5)]
    return {"name": "adjoining-patches", "rh4_item": 3, "loft": loft("case-3", _interior(sections), CAR_SCALE_QUALITY),
            "judged": {"outline_knots": ["mid"], "common_knot": "mid", "mirrored": False}}


# 4. Unequal section spacing and an end case that represents the shell's closing ends. The stations
#    are 0, 0.12, 0.30, 0.95 and 1.60 m. Section `end` is a closing end: a thin profile at the half gap
#    of the declared slot from the centre plane x = 0, except the top-centre knot, which lies on the
#    plane as the mirror boundary. The shoulder of the end stands CORNER_STEP further out, so that the
#    top-edge knot at the corner of the level crown is not at an extreme in both coordinates
#    (specification section 4.6). The loft is mirrored about x = 0 with the boundary `top-centre`.
def _unequal_spacing_and_end():
    z = [0.0, 0.12, 0.30, 0.95, 1.60]
    top = [0.84, 0.90, 0.94, 0.95, 0.95]
    edge_x = [HALF_GAP, 0.62, 0.70, 0.75, 0.75]
    side_x = [HALF_GAP + CORNER_STEP, 0.80, 0.86, 0.90, 0.90]
    side_y = [0.60, 0.62, 0.64, 0.64, 0.64]
    floor_x = [HALF_GAP, 0.50, 0.60, 0.65, 0.65]
    floor_y = [0.24, 0.18, 0.15, 0.14, 0.14]
    names = ["end", "tail", "bumper", "deck", "joint"]
    sections = [section(names[j], z[j], [knot("top-centre", 0.0, top[j], "smooth"),
                                         knot("top-edge", edge_x[j], top[j]),
                                         knot("side", side_x[j], side_y[j]),
                                         knot("floor", floor_x[j], floor_y[j], "smooth")]) for j in range(5)]
    _interior(sections)
    sections[0]["joint"] = END
    return {"name": "unequal-spacing-and-end", "rh4_item": 4, "loft": loft("case-4", sections, CAR_SCALE_QUALITY),
            "judged": {"outline_knots": ["top-centre", "top-edge", "side", "floor"],
                       "level_runs": [{"knot": "top-centre", "first": "deck", "last": "joint", "y": 0.95}],
                       "mirrored": True, "mirror": {"plane": "yz", "boundary": "top-centre"},
                       "end_section": "end", "half_gap_m": HALF_GAP}}


# 5. A simple non-car loft that uses the new option: a cover over an instrument, an open arch-shaped
#    profile from one foot over the crown to the other, lofted along its length. The crown rises evenly;
#    the shoulders are level over the first three sections and then rise, so under `bounded` the crown
#    would be forced level at s2.
def _non_car_cover():
    crown = [0.060, 0.065, 0.070, 0.075, 0.080]
    shoulder = [0.050, 0.050, 0.050, 0.055, 0.060]
    sections = [section(f"s{j}", 0.05 * j, [knot("left-foot", -0.10, 0.0, "smooth"),
                                            knot("left-shoulder", -0.08, shoulder[j]),
                                            knot("crown", 0.0, crown[j]),
                                            knot("right-shoulder", 0.08, shoulder[j]),
                                            knot("right-foot", 0.10, 0.0, "smooth")]) for j in range(5)]
    return {"name": "non-car-cover", "rh4_item": 5, "loft": loft("case-5", _interior(sections)),
            "judged": {"outline_knots": ["crown", "left-shoulder", "right-shoulder"],
                       "expected_slopes": {"crown": {"s1": 0.1, "s2": 0.1, "s3": 0.1}},
                       "level_runs": [{"knot": "left-shoulder", "first": "s0", "last": "s2", "y": 0.05}],
                       "mirrored": False}}


# RH4's example as a control: an upper outline with heights [0, 1, 2] beside a feature with heights
# [0, 0, 0.1], across three sections.
def _rh4_example():
    upper = [0.0, 1.0, 2.0]
    lower = [0.0, 0.0, 0.1]
    sections = [section(f"s{j}", float(j), [knot("upper", 0.0, upper[j], "smooth"),
                                            knot("lower", 1.0, lower[j], "smooth")]) for j in range(3)]
    return {"name": "rh4-example", "rh4_item": None, "control": True, "loft": loft("rh4", _interior(sections), CAR_SCALE_QUALITY),
            "judged": {"outline_knots": ["upper"], "expected_slopes": {"upper": {"s1": 1.0}},
                       "bounded_vertical_tangent_at_s1": 0.0, "mirrored": False}}


CASES = [_sloping_beside_flat_run(), _extremum_and_level_roof(), _adjoining_patches(),
         _unequal_spacing_and_end(), _non_car_cover()]
CONTROLS = [_rh4_example()]


def all_cases():
    """Fresh copies of the five cases and the control."""
    return copy.deepcopy(CASES + CONTROLS)
