"""A model of the wheel arch's top curve under the knotwise section joint (C281, TASK-004; ARCH-CONSTRUCTION.md).

    python3 -I -B docs/engineering/stage3-arch-correction-c281/checks/arch_model.py --output evidence/ARCH-MODEL.json

Standard library only; it imports nothing of the product. It models the arch knot's iso-curve in the side
plane (z along the car, y up, both relative to the axle point at hub height) over the sections around one
arch: the neighbour before it, the five arch sections, and the neighbour after it, each with its arch knot
as the prepared components place it. The across-section tangent of the knot at an interior section is the
smooth rule's central difference, limited in each coordinate to the interval of specification section 4.6
(zero at a local extreme, otherwise between zero and three times the smaller adjacent difference), and
one-sided at the first and last sections; the curve between two sections is the cubic with handles a third
of the tangents away. The model applies the knot's own interval only, not the intervals of the knot's two
profile handles that the knotwise joint also respects (section 4.7); ARCH-CONSTRUCTION.md states this limit
and compares the model with the product's measured curve.

For C281's construction and for C280's, it records over a grid of tire radii R and crown clearances c (with
m = 20 mm) the smallest clearance of the top curve less the legs' clearance d - R, where
d = max(sin 72 deg * (R + c), R + m) for C281 and d = sin 72 deg * (R + c) for C280; and, near the crown
(|z| <= 0.2 (R + c)), the smallest distance from the axle less R + c. C281's construction keeps the first at
or above zero, so that the arch's smallest clearance is the legs' d - R, and the second at or above zero, so
that the top curve stays outside the circle of the crown.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

LEG_SINE = math.sin(math.radians(72))
KNOT_ANGLE, KNOT_REACH, END_HEIGHT = 37, 1.08, 0.45   # as checks/shell_source.py
NEIGHBOUR_KNOT_Y = 0.34          # the arch knot of the cowl, bumper, rear bumper and rear joint (m, fixed styling)
FRONT_OVERHANG = REAR_OVERHANG = 0.85
SAMPLES = 256


def limit(col, j, c):
    d0 = col[j][c] - col[j - 1][c]
    d1 = col[j + 1][c] - col[j][c]
    if d0 * d1 <= 0:
        return 0.0, 0.0
    m = 3 * min(abs(d0), abs(d1))
    return (0.0, m) if d1 > 0 else (-m, 0.0)


def pieces(col):
    n = len(col)
    tangents = []
    for j in range(n):
        if j in (0, n - 1):
            a, b = (col[0], col[1]) if j == 0 else (col[-2], col[-1])
            tangents.append([b[c] - a[c] for c in range(2)])
            continue
        t = []
        for c in range(2):
            lo, hi = limit(col, j, c)
            t.append(min(max((col[j + 1][c] - col[j - 1][c]) / 2, lo), hi))
        tangents.append(t)
    return [(col[j], [col[j][c] + tangents[j][c] / 3 for c in range(2)],
             [col[j + 1][c] - tangents[j + 1][c] / 3 for c in range(2)], col[j + 1]) for j in range(n - 1)]


def points(piece):
    for i in range(SAMPLES + 1):
        t = i / SAMPLES
        s = 1 - t
        yield [s ** 3 * piece[0][c] + 3 * s * s * t * piece[1][c] + 3 * s * t * t * piece[2][c] + t ** 3 * piece[3][c]
               for c in range(2)]


def arch_knots(R, c, m, form):
    r = R + c
    if form == "c280":
        return [(math.sin(math.radians(a)) * r, math.cos(math.radians(a)) * r) for a in (-72, -45, 0, 45, 72)]
    d = max(LEG_SINE * r, R + m)
    s = KNOT_REACH * math.sin(math.radians(KNOT_ANGLE)) * r
    k = KNOT_REACH * math.cos(math.radians(KNOT_ANGLE)) * r
    return [(-d, END_HEIGHT * r), (-s, k), (0.0, r), (s, k), (d, END_HEIGHT * r)]


def top_curve(R, c, m, form, front):
    """The four pieces of the top curve between the arch's first and last sections (metres)."""
    r = R + c
    y = NEIGHBOUR_KNOT_Y - R
    if front:   # the cowl at a - r - 120 mm; the bumper at a + front_overhang - 300 mm
        col = [(-r - 0.12, y)] + arch_knots(R, c, m, form) + [(FRONT_OVERHANG - 0.3, y)]
    else:       # the rear bumper 300 mm from the tail (the axle at rear_overhang); the rear joint at a + r + 120 mm
        col = [(0.3 - REAR_OVERHANG, y)] + arch_knots(R, c, m, form) + [(r + 0.12, y)]
    return pieces(col)[1:5]


def evaluate(R, c, m, form):
    r = R + c
    d = LEG_SINE * r if form == "c280" else max(LEG_SINE * r, R + m)
    out = {}
    for front in (True, False):
        far, near = None, None
        for piece in top_curve(R, c, m, form, front):
            for p in points(piece):
                dist = math.hypot(p[0], p[1])
                if abs(p[0]) > 0.2 * r:
                    v = dist - d
                    far = v if far is None or v < far else far
                else:
                    v = dist - r
                    near = v if near is None or v < near else near
        out["front" if front else "rear"] = {"top_minus_legs_m": far, "near_crown_minus_r_m": near}
    top_min = min(min(math.hypot(*p) for pc in top_curve(R, c, m, form, f) for p in points(pc)) for f in (True, False)) - R
    return {"legs_clearance_m": d - R, "top_smallest_clearance_m": top_min,
            "top_minus_legs_m": min(v["top_minus_legs_m"] for v in out.values()),
            "near_crown_minus_r_m": min(v["near_crown_minus_r_m"] for v in out.values()),
            "smallest_clearance_m": min(d - R, top_min)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    m = 0.02
    radii = [round(0.26 + 0.01 * i, 2) for i in range(13)]           # 260 to 380 mm
    crowns = [round(0.02 + 0.001 * i, 3) for i in range(121)]        # 20 to 140 mm
    record = {"schema": "ontokin.c281.arch-model/1", "model": __doc__.split("\n\n")[2].replace("\n", " "),
              "construction": {"leg_sine": LEG_SINE, "knot_angle_deg": KNOT_ANGLE, "knot_reach": KNOT_REACH,
                               "end_height": END_HEIGHT, "neighbour_knot_y_m": NEIGHBOUR_KNOT_Y,
                               "front_overhang_m": FRONT_OVERHANG, "rear_overhang_m": REAR_OVERHANG},
              "grid": {"tire_radius_m": [radii[0], radii[-1], 0.01], "crown_clearance_m": [crowns[0], crowns[-1], 0.001],
                       "minimum_clearance_m": m, "samples_per_piece": SAMPLES},
              "forms": {}}
    for form in ("c281", "c280"):
        worst_far, worst_near, worst_b2 = None, None, None
        for R in radii:
            for c in crowns:
                e = evaluate(R, c, m, form)
                far = (round(e["top_minus_legs_m"], 7), R, c)
                near = (round(e["near_crown_minus_r_m"], 9), R, c)
                b2 = (round(e["smallest_clearance_m"] - m, 7), R, c)
                worst_far = far if worst_far is None or far < worst_far else worst_far
                worst_near = near if worst_near is None or near < worst_near else worst_near
                worst_b2 = b2 if worst_b2 is None or b2 < worst_b2 else worst_b2
        samples = {f"R{round(R * 1000, 2)}-c{round(c * 1000)}": {k: round(v, 7) for k, v in evaluate(R, c, m, form).items()}
                   for R in (0.30750, 0.31595) for c in (0.02, 0.03, 0.045, 0.06, 0.08)}
        record["forms"][form] = {
            "smallest_top_minus_legs_m (|z| > 0.2 r)": {"value": worst_far[0], "at_R_m": worst_far[1], "at_c_m": worst_far[2]},
            "smallest_near_crown_minus_r_m (|z| <= 0.2 r)": {"value": worst_near[0], "at_R_m": worst_near[1], "at_c_m": worst_near[2]},
            "smallest_B2_margin_m (smallest clearance less m)": {"value": worst_b2[0], "at_R_m": worst_b2[1], "at_c_m": worst_b2[2]},
            "samples": samples}
    c281 = record["forms"]["c281"]
    record["passed"] = (c281["smallest_top_minus_legs_m (|z| > 0.2 r)"]["value"] >= 0
                        and c281["smallest_near_crown_minus_r_m (|z| <= 0.2 r)"]["value"] >= -1e-9
                        and c281["smallest_B2_margin_m (smallest clearance less m)"]["value"] >= -1e-9)
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "c281": {k: v for k, v in c281.items() if k != "samples"},
                      "c280_B2": record["forms"]["c280"]["smallest_B2_margin_m (smallest clearance less m)"]}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
