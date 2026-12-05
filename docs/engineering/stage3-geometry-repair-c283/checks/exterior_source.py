"""The corrected static exterior's source, written from one table (C283, TASK-008, TASK-014; REQ-008, REQ-015, DEC-005).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/exterior_source.py [--check] [--starting]

This scope's copy of C282's generator ``docs/engineering/stage3-static-exterior-c282/checks/exterior_source.py``,
which keeps its bytes. It writes, from the same tables:

- ``examples/authoring/closed-exterior-engineering/main.ok``: the host's assembled copy of the whole exterior, every
  component placed in the assembly and bound to the car's named dimensions and paint (REQ-016);
- ``examples/authoring/closed-exterior/main.ok`` (with ``--starting``): the corrected starting project of the model's
  sessions, whose entry declares the prepared components as placeable classes, the named dimensions and the paint,
  and one assembly object with no component (REQ-021).

The one change against C282's exterior is the closing repair of DEC-005 (CLOSING-REPAIR.md gives the reasons and the
probe that selected it): each bumper component places, beside its closure strip, a floor closure part of one shared
class (``FloorClosure``, form ``floor-shared``; the front bumper at its closing station, the rear one turned half a
turn about the vertical axis). It is a section loft over the bumper's last four sections (from the bumper section,
300 mm from the closing station, to the closing section), with the bumper's section joints, knot joint and section
divisions, whose open profile runs straight across the centre plane from the left half's ``floor-centre`` knot to the
right half's. Its two edges are therefore the iso-curves of the two halves' ``floor-centre`` knots, sampled at the same
places, so that the floor's slit between the halves is closed from the bumper section through the lower rounding to
the closing section. The probe's other forms stay in this file (``FORM``). Everything else is C282's: the panels,
the glazing, the lamps, the closure strips and the wheels.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
ENGINEERING_FILE = ROOT / "examples/authoring/closed-exterior-engineering/main.ok"
STARTING_FILE = ROOT / "examples/authoring/closed-exterior/main.ok"

KNOTS = ("top-centre", "top-edge", "shoulder", "side", "arch", "rocker", "floor-outer", "floor-centre")
CROWNED = ("top-centre", "crown") + KNOTS[1:]
JOINT = "bounded"                      # C279's knot joint, every knot
INTERIOR = "knotwise"
CLOSURE = "square"
CLOSURES = {"nose-closure", "tail-closure"}
CORNER_STEP = "0.005[mm]"
FLOOR_EDGE = "0.3[mm]"
CROWN = "0.1[mm]"                      # the crown knot's distance from the centre plane: the profile's minimum spacing
LEG_SINE = math.sin(math.radians(72))
KNOT_ANGLE = 37
KNOT_REACH = 1.08
END_HEIGHT = 0.45
QUALITY = (29, 29)
# The cabin's quality: 37 section divisions, so that its deviation bound (tools/parametric_deviation_bound.py) stays
# under 1.0 mm up to the largest configuration (readiness run 1: 1.178 mm at 29); its segment divisions, which
# tessellate the sections that it shares with the rear quarter and the hood, stay at 29.
PANEL_QUALITY = {"cabin": (29, 37)}
# The floor closure parts (C283, DEC-005): one division across their straight profile; the bumpers' section
# divisions, so that their edges are sampled where the halves' floor-centre iso-curves are.
PANEL_QUALITY.update({"floor-closure-front": (1, QUALITY[1]), "floor-closure-rear": (1, QUALITY[1])})
OUTSET = 0.002                         # the glazing's distance outside the panel (m)
OVERLAP = 0.006                        # the glazing's reach past the opening's knot edges (m)
PAINT_DEFAULT = "rgba(0.1, 0.22, 0.42, 1)"
PAINT = 'material("paint", self.paint, 0.0, 0.35)'
GLASS = 'material("glass", rgba(0.04, 0.06, 0.08, 1), 0.0, 0.05)'
LAMP_CLEAR = 'material("lamp-clear", rgba(0.92, 0.92, 0.86, 1), 0.0, 0.1)'
LAMP_RED = 'material("lamp-red", rgba(0.7, 0.05, 0.04, 1), 0.0, 0.15)'


def mm(value: float) -> str:
    text = f"{value * 1000:.4f}".rstrip("0").rstrip(".")
    return f"{text}[mm]"


def x_in(inset: float) -> str:
    return f"self.half_width - {mm(inset)}" if inset else "self.half_width"


def lower(top: float, top_inset: float, shoulder_y: float, arch_y: str = None) -> dict:
    return {"top-centre": ("0[m]", mm(top)), "top-edge": (x_in(top_inset), mm(top)),
            "shoulder": (x_in(0.035), mm(shoulder_y)), "side": (x_in(0), mm(0.72)),
            "arch": (x_in(0.004), arch_y or mm(0.34)), "rocker": (x_in(0.025), mm(0.22)),
            "floor-outer": (x_in(0.25), "self.ground_clearance"), "floor-centre": (FLOOR_EDGE, "self.ground_clearance")}


def greenhouse(fraction: float) -> str:
    return "self.roof_height" if fraction == 1.0 else f"{mm(0.92)} + {fraction} * self.greenhouse"


def cabin(fraction: float, top_inset: float) -> dict:
    section = lower(0.0, 0.0, 0.92)
    section["top-centre"] = ("0[m]", greenhouse(fraction))
    section["top-edge"] = (x_in(top_inset), greenhouse(fraction))
    section["shoulder"] = (x_in(0.04), mm(0.92))
    return section


def end(top: float, shoulder: float, side: float, arch: float, rocker: float, floor: float) -> dict:
    gap = "self.closure_gap / 2"
    return {"top-centre": ("0[m]", mm(top)), "top-edge": (gap, mm(top)), "shoulder": (f"{gap} + {CORNER_STEP}", mm(shoulder)),
            "side": (gap, mm(side)), "arch": (gap, mm(arch)), "rocker": (gap, mm(rocker)),
            "floor-outer": (gap, mm(floor + 0.002)), "floor-centre": (gap, mm(floor))}


ROUND_NARROWING = 0.85                 # the rounding section's x, as a fraction of the nose's (tail's)
ROUND_HEIGHT = 0.5                     # its height, this fraction of the way from the nose's (tail's) to the closure's


def rounded(section: dict, closure: dict) -> dict:
    """The rounding section between the nose (tail) and its closure: narrowed in x, its heights part of the way down.

    A height that is a literal at both ends is written as one literal, so that the source stays short (every term of
    it is counted in every request).
    """
    def literal(text):
        return float(text[:-4]) / 1000 if re.fullmatch(r"-?[0-9.]+\[mm\]", text) else None

    def height(a: str, b: str) -> str:
        if literal(a) is not None and literal(b) is not None:
            return mm((1 - ROUND_HEIGHT) * literal(a) + ROUND_HEIGHT * literal(b))
        if literal(b) is not None:
            return f"{1 - ROUND_HEIGHT!r} * {a} + {mm(ROUND_HEIGHT * literal(b))}"
        return f"{1 - ROUND_HEIGHT!r} * ({a}) + {ROUND_HEIGHT} * ({b})"
    def across(x: str) -> str:
        if x == "0[m]":
            return x
        return mm(ROUND_NARROWING * literal(x)) if literal(x) is not None else f"{ROUND_NARROWING} * ({x})"
    return {k: (across(x), height(y, closure[k][1])) for k, (x, y) in section.items()}


def arch_rows(axle: str):
    """C281's arch: legs, two knots on the outer circle, the crown at the axle (hub height = tire radius)."""
    leg = "self.arch_leg"
    s = KNOT_REACH * math.sin(math.radians(KNOT_ANGLE))
    c = KNOT_REACH * math.cos(math.radians(KNOT_ANGLE))
    return [(f"{axle} - {leg}", f"self.tire_radius + {END_HEIGHT} * self.arch_radius"),
            (f"{axle} - {s!r} * self.arch_radius", f"self.tire_radius + {c!r} * self.arch_radius"),
            (axle, "self.tire_radius + self.arch_radius"),
            (f"{axle} + {s!r} * self.arch_radius", f"self.tire_radius + {c!r} * self.arch_radius"),
            (f"{axle} + {leg}", f"self.tire_radius + {END_HEIGHT} * self.arch_radius")]


CABIN_START = "self.rear_axle_station + self.arch_radius + 120[mm]"
CABIN_STOP = "self.front_axle_station - self.arch_radius - 120[mm]"
REAR_GREENHOUSE = {"rear-arch-2": (0.46, 0.183), "rear-arch-3": (0.86, 0.226), "rear-arch-4": (1.0, 0.24)}
# name, fraction of the cabin's length, fraction of the greenhouse, top inset. C281's second form without roof-rear,
# whose profile equals its neighbours'; side-glass-rear and side-glass-front are new, inside the same prism.
# side-glass-front lies at 0.54: at 0.57 the span to roof-front was so short that both its station tangents were
# clamped to three times its chord, and the station speed fell to zero at mid-span (a degenerate normal there).
CABIN = [("side-glass-rear", 0.03, 1.0, 0.24), ("side-glass-front", 0.54, 1.0, 0.24), ("roof-front", 0.60, 1.0, 0.24),
         ("windshield-high", 0.76, 0.72, 0.22), ("windshield-low", 0.90, 0.28, 0.20)]


def stations() -> dict:
    """Every section of the shell by name: (station expression, section).

    The nose and the tail keep, at every knot, the x of their bumper panel's other section (bumper, rear-bumper). The
    panels begin and end at those sections with one-sided tangents, so a narrowed nose or tail clamps its own knotwise
    tangent to three times a short x step and the span towards it sags below half its end slope (row O2, readiness
    run 1: ratio 0.316). With equal x the step is zero, the x tangent there is zero, and the closing span alone turns
    the bumper's corner in plan, through a rounding section (``rounded``) 50 mm from the closure. With the whole turn in
    one closing span, the surface curved so sharply just past the nose that the pinned Blender's import of the custom
    normals moved a corner normal by 0.18 degrees (its import check allows 0.1, so every preview failed), and the
    bumpers' deviation bound rose to 1.37 mm. The rounding section starts the turn with zero curvature at the nose and
    halves each span's share of it.
    """
    out = {"tail-closure": ("0[m]", end(0.84, 0.81, 0.60, 0.38, 0.29, 0.24)),
           "tail": ("120[mm]", lower(0.90, 0.15, 0.86)),
           "rear-bumper": ("300[mm]", lower(0.94, 0.15, 0.90))}
    for i, (z, y) in enumerate(arch_rows("self.rear_axle_station")):
        name = f"rear-arch-{i}"
        section = lower(0.95, 0.14, 0.91, y)
        if name in REAR_GREENHOUSE:
            fraction, inset = REAR_GREENHOUSE[name]
            section["top-centre"] = ("0[m]", greenhouse(fraction))
            section["top-edge"] = (x_in(inset), greenhouse(fraction))
        out[name] = (z, section)
    out["rear-joint"] = (CABIN_START, cabin(1.0, 0.24))
    for name, f, g, inset in CABIN:
        out[name] = (f"self.cabin_start + {f} * self.cabin_length", cabin(g, inset))
    out["cowl"] = (CABIN_STOP, lower(0.90, 0.13, 0.875))
    a = "self.front_axle_station"
    for i, (z, y) in enumerate(arch_rows(a)):
        out[f"front-arch-{i}"] = (z, lower(0.86, 0.15, 0.835, y))
    out["bumper"] = (f"{a} + self.front_overhang - 300[mm]", lower(0.82, 0.16, 0.80))
    out["nose"] = (f"{a} + self.front_overhang - 120[mm]", lower(0.78, 0.16, 0.75))
    out["nose-closure"] = (f"{a} + self.front_overhang", end(0.74, 0.71, 0.56, 0.36, 0.27, 0.22))
    out["nose-round"] = (f"{a} + self.front_overhang - 50[mm]", rounded(out["nose"][1], out["nose-closure"][1]))
    out["tail-round"] = ("50[mm]", rounded(out["tail"][1], out["tail-closure"][1]))
    for _, section in out.values():
        section["crown"] = (CROWN, section["top-centre"][1])
    return out


REAR_ARCH = [f"rear-arch-{i}" for i in range(5)]
FRONT_ARCH = [f"front-arch-{i}" for i in range(5)]


def section_joint(names, i: int):
    if names[i] in CLOSURES:
        return CLOSURE
    return INTERIOR if 0 < i < len(names) - 1 else None


def loft_text(name: str, names: list, knots, material: str, openings=(), points=None, indent="        ") -> str:
    """A section loft over the named sections. ``points`` maps a knot to (x, y) expressions in place of the shell's."""
    table = stations()
    quality = PANEL_QUALITY.get(name, QUALITY)
    lines = [f'section_loft("{name}", "open_surface", "none", {quality[0]}, {quality[1]},', f"{indent}{material},"]
    for i, sname in enumerate(names):
        z, section = table[sname]
        place = points(section) if points else section
        text = ",\n".join(f'{indent}        knot("{k}", vec3({place[k][0]}, {place[k][1]}, 0[m]), "{JOINT}")' for k in knots)
        tail = "," if i < len(names) - 1 or openings else ""
        joint = f', "{section_joint(names, i)}"' if section_joint(names, i) else ""
        lines.append(f'{indent}section("{sname}", {z}, cubic_profile("open",\n{text}){joint}){tail}')
    for j, (oname, first, last, k0, k1) in enumerate(openings):
        tail = "," if j < len(openings) - 1 else ""
        lines.append(f'{indent}opening("{oname}", "{first}", "{last}", "{k0}", "{k1}"){tail}')
    return "\n".join(lines) + ")"


def mirrored(name: str, loft: str, boundary="top-centre") -> str:
    return f'mirror("{name}-whole", {loft},\n        "yz", "{boundary}", "smooth")'


# The five painted panels: section names, knots, openings.
PANELS = {
    "rear-bumper": (["tail-closure", "tail-round", "tail", "rear-bumper"], KNOTS, ()),
    "rear-quarter": (["rear-bumper"] + REAR_ARCH + ["rear-joint"], CROWNED,
                     (("rear-window", "rear-arch-2", "rear-arch-4", "crown", "top-edge"),
                      ("rear-arch", "rear-arch-0", "rear-arch-4", "arch", "floor-outer"))),
    "cabin": (["rear-joint", "side-glass-rear", "side-glass-front", "roof-front", "windshield-high", "windshield-low", "cowl"],
              CROWNED, (("side-window", "side-glass-rear", "side-glass-front", "top-edge", "shoulder"),
                        ("windshield", "roof-front", "windshield-low", "crown", "top-edge"))),
    "hood": (["cowl"] + FRONT_ARCH + ["bumper"], KNOTS, (("front-arch", "front-arch-0", "front-arch-4", "arch", "floor-outer"),)),
    "front-bumper": (["bumper", "nose", "nose-round", "nose-closure"], KNOTS, ()),
}


def panel_geometry(key: str) -> str:
    names, knots, openings = PANELS[key]
    return mirrored(key, loft_text(key, names, knots, PAINT, openings))


def raised(section: dict) -> dict:
    """The windshield's and the rear window's glazing: the level top, OUTSET above it and OVERLAP past the top edge."""
    x, y = section["top-edge"]
    return {"top-centre": ("0[m]", f"{section['top-centre'][1]} + {mm(OUTSET)}"),
            "top-edge": (f"{x} + {mm(OVERLAP)}", f"{y} + {mm(OUTSET)}")}


# The glazing over the windshield's opening carries the panel's sections from side-glass-front to the cowl, so that at
# roof-front and windshield-low it has the panel's neighbours and the panel's across-section tangents. The rear
# window's carries the rear quarter's sections from rear-arch-0 to the rear joint, past both ends of its opening: at
# rear-arch-0 the glazing's one-sided tangent and the panel's equal each other in x and y (the deck is level from
# rear-arch-0 to rear-arch-1), and from rear-arch-1 on the glazing has the panel's neighbours. Readiness run 1 showed
# that a glazing beginning at the opening's own lower edge (rear-arch-2) leaves that edge uncovered.
GLAZING = {
    "windshield": ["side-glass-front", "roof-front", "windshield-high", "windshield-low", "cowl"],
    "rear-window": ["rear-arch-0", "rear-arch-1", "rear-arch-2", "rear-arch-3", "rear-arch-4", "rear-joint"],
}


def glazing_geometry(key: str) -> str:
    return mirrored(key, loft_text(key, GLAZING[key], ("top-centre", "top-edge"), GLASS, points=raised))


# The side glazing: the cabin's profile between top-edge and shoulder is one cubic segment whose Bezier control points
# (sections 4.1 and 4.6) are, in the prism from the rear joint to roof-front, linear in the half width and the roof
# height (EXTERIOR-DESIGN.md derives them). The glazing passes through SIDE_COUNT + 1 points of that segment, graded
# towards both ends (where the glazing's own end tangents are one-sided), each OUTSET along the segment's outward
# normal at the starting dimensions, with OVERLAP past both ends along the segment. Readiness run 1 showed that five
# points let the glazing cut 10.6 mm into the panel near top-edge. Eleven points keep it 1.5 to 2.3 mm off the
# panel's curve from 1,420 to 1,520 mm of height; each point adds four knots to the source (two sections, two halves),
# about 580 counted operations to every request, so the count is the smallest that keeps that margin.
SIDE_COUNT = 10
SIDE_GRADING = 0.7
SIDE_T = tuple(round((1 - SIDE_GRADING) * i / SIDE_COUNT
                     + SIDE_GRADING * (0.5 - 0.5 * math.cos(math.pi * i / SIDE_COUNT)), 6) for i in range(SIDE_COUNT + 1))


def bezier_controls(hw: float, roof: float):
    te = (hw - 0.24, roof)
    t_te = ((hw - 0.04 - 0.0001) / 2, 0.0)
    sh = (hw - 0.04, 0.92)
    t_sh = (0.12, -(roof - 0.72) / 2)
    return [te, (te[0] + t_te[0] / 3, te[1]), (sh[0] - t_sh[0] / 3, sh[1] - t_sh[1] / 3), sh]


def bezier(controls, t):
    b = ((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3)
    return tuple(sum(bi * c[k] for bi, c in zip(b, controls)) for k in (0, 1))


def bezier_slope(controls, t):
    d = (3 * (1 - t) ** 2, 6 * (1 - t) * t, 3 * t ** 2)
    diffs = [tuple(controls[i + 1][k] - controls[i][k] for k in (0, 1)) for i in range(3)]
    return tuple(sum(di * c[k] for di, c in zip(d, diffs)) for k in (0, 1))


def side_points():
    """For each knot of the side glazing: x = a * half_width + b, y = c * roof_height + d, at the starting dimensions'
    outward offset."""
    out = []
    for i, t in enumerate(SIDE_T):
        # linear coefficients by finite differences (the control points are linear in hw and roof)
        p0 = bezier(bezier_controls(0.9, 1.45), t)
        px = bezier(bezier_controls(1.9, 1.45), t)
        py = bezier(bezier_controls(0.9, 2.45), t)
        a, c = px[0] - p0[0], py[1] - p0[1]
        b, d = p0[0] - a * 0.9, p0[1] - c * 1.45
        dx, dy = bezier_slope(bezier_controls(0.9, 1.45), t)
        n = math.hypot(dx, dy)
        nx, ny = -dy / n, dx / n                      # outward: +x and up for a segment running down and out
        ox, oy = OUTSET * nx, OUTSET * ny
        if i == 0:
            ox, oy = ox - OVERLAP * dx / n, oy - OVERLAP * dy / n
        if i == len(SIDE_T) - 1:
            ox, oy = ox + OVERLAP * dx / n, oy + OVERLAP * dy / n
        out.append((f"glass-{i}", a, b + ox, c, d + oy))
    return out


def lin(coef: float, var: str, const: float) -> str:
    head = var if abs(coef - 1) < 1e-12 else f"{coef!r} * {var}"
    if abs(coef) < 1e-12:
        return mm(const)
    return f"{head} {'+' if const >= 0 else '-'} {mm(abs(const))}"


def side_glass_geometry(side: int) -> str:
    key = "side-glass-left" if side == 1 else "side-glass-right"
    points = side_points()
    if side == -1:
        points = list(reversed(points))
    table = stations()
    indent = "        "
    lines = [f'section_loft("{key}", "open_surface", "none", {QUALITY[0]}, 2,', f"{indent}{GLASS},"]
    for i, sname in enumerate(("rear-joint", "roof-front")):
        z = table[sname][0]
        knots = []
        for name, a, b, c, d in points:
            x = lin(a, "self.half_width", b)
            knots.append(f'{indent}        knot("{name}", vec3({x if side == 1 else f"-({x})"}, {lin(c, "self.roof_height", d)}, 0[m]), "{JOINT}")')
        lines.append(f'{indent}section("{sname}", {z}, cubic_profile("open",\n' + ",\n".join(knots) + f")){',' if i == 0 else ''}")
    return "\n".join(lines) + ")"


# Lamps: a round lens of revolution about its local +Y axis, turned to face forward (head) or rearward (tail) and 10
# degrees outward, set into its bumper's face at a point given by the bumper's own expressions. The rotation is
# quat(A, A, B side, -B side) forward and quat(A, -A, -B side, -B side) rearward (computed in lamp_quats).
LAMP_RADIUS = 0.07
LAMP_TURN = 10.0
LAMPS = {
    "head": ("HeadLamp", "head-lamp", LAMP_CLEAR, "self.half_width - 350[mm]", "620[mm]",
             "self.front_axle_station + self.front_overhang - {setback}", 0.03, 1),
    "tail": ("TailLamp", "tail-lamp", LAMP_RED, "self.half_width - 330[mm]", "700[mm]", "{setback}", 0.03, -1),
}


def lamp_quat_text(facing: int) -> str:
    a = math.cos(math.radians(45)) * math.cos(math.radians(LAMP_TURN) / 2)
    b = math.cos(math.radians(45)) * math.sin(math.radians(LAMP_TURN) / 2)
    a, b = round(a, 12), round(b, 12)
    if facing == 1:
        return f"quat({a!r}, {a!r}, {b!r} * self.side, -{b!r} * self.side)"
    return f"quat({a!r}, -{a!r}, -{b!r} * self.side, -{b!r} * self.side)"


def lamp_class(kind: str) -> str:
    cls, key, material, x, y, z, setback, facing = LAMPS[kind]
    r = LAMP_RADIUS
    profile = ",\n".join(f'            knot("{n}", vec3({px}, {py}, 0[m]), "{j}")' for n, px, py, j in (
        ("back-centre", "1[mm]", mm(-0.04), "sharp"), ("back-rim", mm(r), mm(-0.04), "sharp"),
        ("front-rim", mm(r), mm(0.004), "sharp"), ("lens", mm(0.6 * r), mm(0.012), "smooth"),
        ("front-centre", "1[mm]", mm(0.015), "sharp")))
    params = [("side", "Real", "1"), ("half_width", "Length", "900[mm]")]
    if kind == "head":
        params += [("front_axle_station", "Length", "3450[mm]"), ("front_overhang", "Length", "850[mm]")]
    body = "\n".join(f'    public param {p} @ "{p.replace("_", "-")}": {t} = {v};' for p, t, v in params)
    return (f'class {cls} @ "{key}" {{\n'
            '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
            '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
            f"{body}\n"
            f'    geometry = revolve("{key}", "closed_solid", cubic_profile("closed",\n{profile}),\n'
            f"        64, 4, {material});\n"
            '    public follow mounting @ "mounting" {\n'
            "        parent = self.parent_frame;\n"
            "        child = self;\n"
            f"        offset = pose(self.parent_frame, self.offset + vec3(self.side * ({x}), {y}, {z.format(setback=mm(setback))}),\n"
            f"            {lamp_quat_text(facing)});\n"
            "    }\n"
            "}\n")


# The closure strip. C282's (CLOSING-CONSTRUCTION.md) was a thin closed box whose cap lies in the closing plane and
# spans the slot between the halves' closing edges, from the floor to the crown. C283's (CLOSING-REPAIR.md, form
# "solid") is one closed solid over the four sections of the bumper that it closes: its cap in the closing plane
# fills the slot as before, and its floor face has as its two edges the halves' floor-centre iso-curves, over the
# lower rounding to the bumper section, so that the floor's slit under the nose or the tail is closed as well. Its
# floor knots are sharp, which section 4.7 gives the across-section rule of an open profile's end knot, with the
# halves' positions, joints and section divisions. Its crown rises from the closing crown half as fast as the
# halves' top centre, so that it stays inside the body. It is written for the front end, sections from the bumper
# section (-300 mm) to the closing section (0); the rear end places it turned half a turn about the vertical axis.
STRIP_SECTIONS = (("far", "-300[mm]", "0.3[mm]", "self.ground_clearance", "self.crown + self.rise", None),
                  ("end", "-120[mm]", "0.3[mm]", "self.ground_clearance", "self.crown + self.rise", "knotwise"),
                  ("rounding", "-50[mm]", "0.255[mm]", "0.5 * self.ground_clearance + 0.5 * self.floor",
                   "self.crown + 0.5 * self.rise", "knotwise"),
                  ("closing", "0[m]", "self.closure_gap / 2", "self.floor", "self.crown", "square"))


def strip_section(name, station, x, floor, crown, joint) -> str:
    knots = ",\n".join(f'            knot("{k}", vec3({sx}{x}, {y}, 0[m]), "sharp")'
                        for k, sx, y in (("floor-left", "", floor), ("crown-left", "", crown),
                                         ("crown-right", "-", crown), ("floor-right", "-", floor)))
    knots = knots.replace("-self.closure_gap", "-self.closure_gap").replace("-0.", "-0.")
    return f'        section("{name}", {station}, cubic_profile("closed",\n{knots})' + (f', "{joint}")' if joint else ")")


STRIP_CLASS_SOLID = ("""class ClosureStrip @ "closure-strip" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param turn @ "turn": Rotation = quat(1, 0, 0, 0);
    public param floor @ "floor": Length = 220[mm];
    public param crown @ "crown": Length = 740[mm];
    public param rise @ "rise": Length = 20[mm];
    public param ground_clearance @ "ground-clearance": Length = 140[mm];
    public param closure_gap @ "closure-gap": Length = 0.25[mm];
    public param paint @ "paint": Color = PAINT_DEFAULT;
    geometry = section_loft("closure-strip", "closed_solid", "both", 1, 29, material("paint", self.paint, 0.0, 0.35),
""" + ",\n".join(strip_section(*s) for s in STRIP_SECTIONS) + """);
    appearance = self.paint;
MOUNTING}
""").replace("PAINT_DEFAULT", PAINT_DEFAULT)
STRIPS_SOLID = {"front-bumper": {"offset": "vec3(0[m], 0[m], self.front_axle_station + self.front_overhang)",
                                 "floor": "220[mm]", "crown": "740[mm]", "rise": "20[mm]"},
                "rear-bumper": {"turn": "quat(0, 0, 1, 0)", "floor": "240[mm]", "crown": "840[mm]", "rise": "30[mm]"}}
# The shared floor closure (form "floor-shared"): one open surface over four sections, written for the front end from
# the bumper section (-300 mm) to the closing section (0), a straight profile from the left half's floor-centre knot
# (the mirror's reflection of the right half's, written as its negative) to the right half's, with the halves'
# positions, joints and section divisions, so that its two edges are the halves' floor-centre iso-curves. Each
# bumper places it: the front at its closing station, the rear turned half a turn about the vertical axis.
FLOOR_SECTIONS = (("far", "-300[mm]", "0.3[mm]", "self.ground_clearance", None),
                  ("end", "-120[mm]", "0.3[mm]", "self.ground_clearance", "knotwise"),
                  ("rounding", "-50[mm]", "0.255[mm]", "0.5 * self.ground_clearance + 0.5 * self.floor", "knotwise"),
                  ("closing", "0[m]", "self.closure_gap / 2", "self.floor", "square"))


def floor_section(name, station, x, y, joint) -> str:
    knots = (f'            knot("floor-left", vec3(-({x}), {y}, 0[m]), "bounded"),\n'
             f'            knot("floor-right", vec3({x}, {y}, 0[m]), "bounded")')
    return f'        section("{name}", {station}, cubic_profile("open",\n{knots})' + (f', "{joint}")' if joint else ")")


FLOOR_CLASS_SHARED = ("""class FloorClosure @ "floor-closure" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param turn @ "turn": Rotation = quat(1, 0, 0, 0);
    public param floor @ "floor": Length = 220[mm];
    public param ground_clearance @ "ground-clearance": Length = 140[mm];
    public param closure_gap @ "closure-gap": Length = 0.25[mm];
    public param paint @ "paint": Color = PAINT_DEFAULT;
    geometry = section_loft("floor-closure", "open_surface", "none", 1, 29, material("paint", self.paint, 0.0, 0.35),
""" + ",\n".join(floor_section(*s) for s in FLOOR_SECTIONS) + """);
    appearance = self.paint;
MOUNTING}
""").replace("PAINT_DEFAULT", PAINT_DEFAULT)
FLOORS_SHARED = {"front-bumper": {"offset": "vec3(0[m], 0[m], self.front_axle_station + self.front_overhang)",
                                  "floor": "220[mm]"},
                 "rear-bumper": {"turn": "quat(0, 0, 1, 0)", "floor": "240[mm]"}}
# The closing form (CLOSING-REPAIR.md): "floor-shared", selected: C282's strip and one shared floor closure class
# placed by each bumper. The probe's other candidates (checks/closing_probes.py sets FORM): "c282" (C282's strip
# alone), "floor-parts" (candidate A: C282's strip and a floor closure class of each bumper's own), "solid" (one
# closed solid in place of the strip; refused by the validity check) and "long-strip" (candidate B, unreshaped).
FORM = "floor-shared"

# C282's closure strip, kept for the probe's candidates.
STRIP_CLASS_C282 = """class ClosureStrip @ "closure-strip" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param first_station @ "first-station": Length = 0[m];
    public param last_station @ "last-station": Length = 20[mm];
    public param floor @ "floor": Length = 240[mm];
    public param crown @ "crown": Length = 840[mm];
    public param closure_gap @ "closure-gap": Length = 0.25[mm];
    public param paint @ "paint": Color = PAINT_DEFAULT;
    geometry = section_loft("closure-strip", "closed_solid", "both", 1, 1, material("paint", self.paint, 0.0, 0.35),
        section("first", self.first_station, cubic_profile("closed",
            knot("floor-left", vec3(self.closure_gap / 2, self.floor, 0[m]), "sharp"),
            knot("crown-left", vec3(self.closure_gap / 2, self.crown, 0[m]), "sharp"),
            knot("crown-right", vec3(-self.closure_gap / 2, self.crown, 0[m]), "sharp"),
            knot("floor-right", vec3(-self.closure_gap / 2, self.floor, 0[m]), "sharp"))),
        section("last", self.last_station, cubic_profile("closed",
            knot("floor-left", vec3(self.closure_gap / 2, self.floor, 0[m]), "sharp"),
            knot("crown-left", vec3(self.closure_gap / 2, self.crown, 0[m]), "sharp"),
            knot("crown-right", vec3(-self.closure_gap / 2, self.crown, 0[m]), "sharp"),
            knot("floor-right", vec3(-self.closure_gap / 2, self.floor, 0[m]), "sharp"))));
    appearance = self.paint;
MOUNTING}
""".replace("PAINT_DEFAULT", PAINT_DEFAULT)
STRIPS = {"front-bumper": ("self.front_axle_station + self.front_overhang - 20[mm]", "self.front_axle_station + self.front_overhang",
                           "220[mm]", "740[mm]"),
          "rear-bumper": ("0[m]", "20[mm]", "240[mm]", "840[mm]")}

MOUNTING = ('    public follow mounting @ "mounting" {\n'
            "        parent = self.parent_frame;\n"
            "        child = self;\n"
            "        offset = pose(self.parent_frame, self.offset, quat(1, 0, 0, 0));\n"
            "    }\n")
STRIP_CLASS_C282 = STRIP_CLASS_C282.replace("MOUNTING", MOUNTING)
STRIP_CLASS_SOLID = STRIP_CLASS_SOLID.replace("MOUNTING", MOUNTING.replace("quat(1, 0, 0, 0)", "self.turn"))
FLOOR_CLASS_SHARED = FLOOR_CLASS_SHARED.replace("MOUNTING", MOUNTING.replace("quat(1, 0, 0, 0)", "self.turn"))

# The floor closure parts (C283, DEC-005, CLOSING-REPAIR.md): over each bumper's own sections, a straight profile from
# the left half's floor-centre knot (the mirror's reflection of the right half's, written as its negative) to the right
# half's, so that the part's two edges are the halves' floor-centre iso-curves.
FLOOR_CLOSURES = {"front-bumper": ("FloorClosureFront", "floor-closure-front"),
                  "rear-bumper": ("FloorClosureRear", "floor-closure-rear")}


def floor_points(section: dict) -> dict:
    x, y = section["floor-centre"]
    return {"floor-left": (f"-({x})", y), "floor-right": (x, y)}


def floor_geometry(panel: str) -> str:
    names = PANELS[panel][0]
    key = FLOOR_CLOSURES[panel][1]
    return loft_text(key, names, ("floor-left", "floor-right"), PAINT, points=floor_points)

PARAMS = {
    "front_axle_station": ("front-axle-station", "Length", "3450[mm]"),
    "rear_axle_station": ("rear-axle-station", "Length", "850[mm]"),
    "front_overhang": ("front-overhang", "Length", "850[mm]"),
    "half_width": ("half-width", "Length", "900[mm]"),
    "roof_height": ("roof-height", "Length", "1450[mm]"),
    "ground_clearance": ("ground-clearance", "Length", "140[mm]"),
    "arch_radius": ("arch-radius", "Length", "360.95[mm]"),
    "tire_radius": ("tire-radius", "Length", "315.95[mm]"),
    "arch_minimum_clearance": ("arch-minimum-clearance", "Length", "20[mm]"),
    "closure_gap": ("closure-gap", "Length", "0.25[mm]"),
    "paint": ("paint", "Color", PAINT_DEFAULT),
}
# Derived values that a class declares when its geometry names them (each is computed once for each occurrence, in
# place of the same expression at every section that names it).
DERIVES = {
    "arch_leg": ("arch-leg", "Length", f"max({LEG_SINE!r} * self.arch_radius, self.tire_radius + self.arch_minimum_clearance)"),
    "greenhouse": ("greenhouse", "Length", f"self.roof_height - {mm(0.92)}"),
    "cabin_start": ("cabin-start", "Length", CABIN_START),
    "cabin_length": ("cabin-length", "Length", f"{CABIN_STOP} - self.cabin_start"),
}


def derived(text: str) -> list:
    """The derives that a text names, with those that they name, in DERIVES's order."""
    need = {d for d in DERIVES if f"self.{d}" in text}
    changed = True
    while changed:
        changed = False
        for d in list(need):
            for e in DERIVES:
                if f"self.{e}" in DERIVES[d][2] and e not in need:
                    need.add(e)
                    changed = True
    return [d for d in DERIVES if d in need]


def derive_lines(text: str) -> str:
    return "".join(f'    public derive {d} @ "{DERIVES[d][0]}": {DERIVES[d][1]} = {DERIVES[d][2]};\n' for d in derived(text))


UNBOUND = {"closure_gap"}   # no counterpart among the design targets: each closing component keeps its declared value


def uses(text: str) -> list:
    text = text + " ".join(DERIVES[d][2] for d in derived(text))
    found = set(re.findall(r"self\.(\w+)", text))
    return [p for p in PARAMS if p in found]


def floor_class(panel: str) -> str:
    cls, key = FLOOR_CLOSURES[panel]
    geom = floor_geometry(panel)
    body = "\n".join(f'    public param {p} @ "{PARAMS[p][0]}": {PARAMS[p][1]} = {PARAMS[p][2]};' for p in uses(geom))
    return (f'class {cls} @ "{key}" {{\n'
            '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
            '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
            f"{body}\n" + derive_lines(geom) + f"    geometry = {geom};\n    appearance = self.paint;\n" + MOUNTING + "}\n")


def side_glass_class(side: int) -> str:
    cls, key = ("SideGlassLeft", "side-glass-left") if side == 1 else ("SideGlassRight", "side-glass-right")
    geom = side_glass_geometry(side)
    body = "\n".join(f'    public param {p} @ "{PARAMS[p][0]}": {PARAMS[p][1]} = {PARAMS[p][2]};' for p in uses(geom))
    return (f'class {cls} @ "{key}" {{\n'
            '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
            '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
            f"{body}\n" + derive_lines(geom) + f"    geometry = {geom};\n" + MOUNTING + "}\n")


# Placeable components: class, key, comment, own geometry text, [(part, key, class, {param: expression})].
def component_table():
    strip = {"front-bumper": STRIPS["front-bumper"], "rear-bumper": STRIPS["rear-bumper"]}

    def strip_part(which):
        if FORM == "solid":
            return ("closure_strip", "closure-strip", "ClosureStrip",
                    STRIPS_SOLID[which] | {"ground_clearance": "self.ground_clearance",
                                           "closure_gap": "self.closure_gap", "paint": "self.paint"})
        first, last, floor, crown = strip[which]
        if FORM == "long-strip":           # the probe's candidate B, unreshaped: from the nose or tail section to the
            first, last, floor = {          # closing section, down to the ground clearance
                "front-bumper": ("self.front_axle_station + self.front_overhang - 120[mm]",
                                 "self.front_axle_station + self.front_overhang", "self.ground_clearance"),
                "rear-bumper": ("0[m]", "120[mm]", "self.ground_clearance")}[which]
        return ("closure_strip", "closure-strip", "ClosureStrip",
                {"first_station": first, "last_station": last, "floor": floor, "crown": crown,
                 "closure_gap": "self.closure_gap", "paint": "self.paint"})
    side_glass = uses(side_glass_geometry(1))

    def floor_part(which):
        cls = FLOOR_CLOSURES[which][0]
        return ("floor_closure", "floor-closure", cls, {p: f"self.{p}" for p in uses(floor_geometry(which))})

    def floor_parts(which):
        if FORM == "floor-shared":
            return [("floor_closure", "floor-closure", "FloorClosure",
                     FLOORS_SHARED[which] | {"ground_clearance": "self.ground_clearance",
                                             "closure_gap": "self.closure_gap", "paint": "self.paint"})]
        return [floor_part(which)] if FORM == "floor-parts" else []

    def lamp_part(kind, side):
        params = {"side": "1" if side == 1 else "-1", "half_width": "self.half_width"}
        if kind == "head":
            params.update(front_axle_station="self.front_axle_station", front_overhang="self.front_overhang")
        return ("left" if side == 1 else "right", "left" if side == 1 else "right", LAMPS[kind][0], params)
    return [
        ("FrontBumper", "front-bumper", "Panel: the front bumper with the nose; its closure strip closes the nose's slot and the floor's slit under it.",
         panel_geometry("front-bumper"), [strip_part("front-bumper")] + floor_parts("front-bumper")),
        ("Hood", "hood", "Panel: the hood with the front fenders and the front wheel arch.", panel_geometry("hood"), []),
        ("Cabin", "cabin", "Panel: the roof, the pillars and the door sides, with the openings of the side windows and "
         "the windshield.", panel_geometry("cabin"), []),
        ("RearQuarter", "rear-quarter", "Panel: the deck, the rear quarters and the rear pillars, with the rear wheel "
         "arch and the opening of the rear window.", panel_geometry("rear-quarter"), []),
        ("RearBumper", "rear-bumper", "Panel: the rear bumper with the tail; its closure strip closes the tail's slot and the floor's slit under it.",
         panel_geometry("rear-bumper"), [strip_part("rear-bumper")] + floor_parts("rear-bumper")),
        ("Windshield", "windshield", "Glazing: the windshield, over the cabin's windshield opening.",
         glazing_geometry("windshield"), []),
        ("SideGlazing", "side-glazing", "Glazing: the side window pair, over the cabin's side window openings.", "empty()",
         [("left", "left", "SideGlassLeft", {p: f"self.{p}" for p in side_glass}),
          ("right", "right", "SideGlassRight", {p: f"self.{p}" for p in side_glass})]),
        ("RearWindow", "rear-window", "Glazing: the rear window, over the rear quarter's rear window opening.",
         glazing_geometry("rear-window"), []),
        ("HeadLamps", "head-lamps", "Lamps: the front lamp pair, set into the front bumper's face.", "empty()",
         [lamp_part("head", 1), lamp_part("head", -1)]),
        ("TailLamps", "tail-lamps", "Lamps: the rear lamp pair, set into the rear bumper's face.", "empty()",
         [lamp_part("tail", 1), lamp_part("tail", -1)]),
    ]


def component_text(cls, key, what, geom, parts) -> tuple[str, list]:
    found = uses(geom)
    for *_, binds in parts:
        found += uses(" ".join(binds.values()))
    params = [p for p in PARAMS if p in found]
    body = "\n".join(f'    public param {p} @ "{PARAMS[p][0]}": {PARAMS[p][1]} = {PARAMS[p][2]};' for p in params)
    part_text = ""
    for name, pkey, child, binds in parts:
        lines = "\n".join(f"        {p} = {v};" for p, v in binds.items())
        part_text += f'    public part {name} @ "{pkey}": {child} {{\n        parent_frame = self.frame;\n{lines}\n    }}\n'
    text = (f"// {what}\n"
            f'public class {cls} @ "{key}" {{\n'
            '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
            '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
            f"{body}\n"
            + derive_lines(geom)
            + f"    geometry = {geom};\n"
            + ("    appearance = self.paint;\n" if "paint" in params and geom != "empty()" else "")
            + MOUNTING + part_text + "}\n")
    return text, params


WHEELS = """
// Wheels: a wheel and tire about one axle, placed at its axle station and track by the car's dimensions, its axis
// turned to the car's X axis with the wheel's face outward on either side (side 1 left, -1 right).
public class WheelSet @ "wheel-set" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param axle_station @ "axle-station": Length = 850[mm];
    public param track_offset @ "track-offset": Length = 775[mm];
    public param side @ "side": Real = 1;
    public param hub_height @ "hub-height": Length = 315.95[mm];
    public param rim_diameter @ "rim-diameter": Length = 406.4[mm];
    public param outer_radius @ "outer-radius": Length = 315.95[mm];
    public param section_width @ "section-width": Length = 205[mm];
    geometry = empty();
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset + vec3(self.side * self.track_offset, self.hub_height, self.axle_station),
            quat(0.7071067811865476, 0, 0, -0.7071067811865476 * self.side));
    }
    public part wheel @ "wheel": comp.Wheel {
        axle_frame = self.frame;
        rim_radius = self.rim_diameter / 2;
    }
    public part tire @ "tire": comp.Tire {
        axle_frame = self.frame;
        inner_radius = self.rim_diameter / 2;
        outer_radius = self.outer_radius;
        section_width = self.section_width;
    }
}

// The prepared variant (exercise 2): the same placement and the same nominal tire on another rim, with a wider
// barrel, a higher flange, the disc set further in and a deeper dish (C277: 18 mm).
public class WheelSetDished @ "wheel-set-dished" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param axle_station @ "axle-station": Length = 850[mm];
    public param track_offset @ "track-offset": Length = 775[mm];
    public param side @ "side": Real = 1;
    public param hub_height @ "hub-height": Length = 315.95[mm];
    public param rim_diameter @ "rim-diameter": Length = 406.4[mm];
    public param outer_radius @ "outer-radius": Length = 315.95[mm];
    public param section_width @ "section-width": Length = 205[mm];
    geometry = empty();
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset + vec3(self.side * self.track_offset, self.hub_height, self.axle_station),
            quat(0.7071067811865476, 0, 0, -0.7071067811865476 * self.side));
    }
    public part wheel @ "wheel": comp.Wheel {
        axle_frame = self.frame;
        rim_radius = self.rim_diameter / 2;
        rim_width = 178[mm];
        flange_height = 16[mm];
        disc_offset = 12[mm];
        dish_depth = 30[mm];
    }
    public part tire @ "tire": comp.Tire {
        axle_frame = self.frame;
        inner_radius = self.rim_diameter / 2;
        outer_radius = self.outer_radius;
        section_width = self.section_width;
    }
}
"""
WHEEL_PLACES = (("wheel_front_left", "front_axle_station", "front_wheel_offset", "1"),
                ("wheel_front_right", "front_axle_station", "front_wheel_offset", "-1"),
                ("wheel_rear_left", "rear_axle_station", "rear_wheel_offset", "1"),
                ("wheel_rear_right", "rear_axle_station", "rear_wheel_offset", "-1"))


def wheel_bindings(station: str, offset: str, side: str, prefix: str = "self.") -> list:
    return [("axle_station", prefix + station), ("track_offset", prefix + offset), ("side", side),
            ("hub_height", prefix + "hub_height"), ("rim_diameter", prefix + "rim_diameter"),
            ("outer_radius", prefix + "tire_radius"), ("section_width", prefix + "tire_section_width")]


IMPORTS = """ontokin "0.2";
module {module} @ "{key}";
profile "parametric-0.1";
import dims @ "dimensions" from "ontokin.compact-car-dimensions" version "0.1.0"
    digest "sha256:PIN";
import comp @ "components" from "ontokin.wheel-tire-components" version "0.1.0"
    digest "sha256:PIN";

"""

HEADER_ENGINEERING = """// C283 (TASK-014, DEC-005): the host's assembled copy of the corrected static exterior of an original compact
// passenger car: C282's exterior with the closing repair. Five painted panels, three glazing parts over the panels'
// window openings, two lamp pairs, at the nose and the tail a closure strip and a floor closure part, and four wheels
// with tires, every component placed in the assembly and bound to the car's named dimensions and paint. The glazing
// is opaque: a dark, glossy material with no transparency. Host preparation, not a model's work. Written by
// docs/engineering/stage3-geometry-repair-c283/checks/exterior_source.py. Not a production vehicle.

"""

HEADER_STARTING = """// C283 (REQ-008, REQ-021): the corrected starting project of the static exterior of an original compact passenger
// car, C282's with the closing repair. The host supplies the placeable components (each with a public parent_frame
// and offset): five painted panels (FrontBumper, Hood, Cabin, RearQuarter, RearBumper), three glazing parts over the
// panels' window openings (Windshield, SideGlazing, RearWindow), two lamp pairs (HeadLamps, TailLamps), the wheel and
// tire set WheelSet and its variant WheelSetDished; and the named dimensions and the paint of the object `car`. The
// bumpers place their own closure strip and floor closure part. The assembly holds no component: the model adds them
// with instantiate, binding each component's parameters to the assembly's (for example `car.front_axle_station`,
// `car.paint`). The glazing is opaque. Written by docs/engineering/stage3-geometry-repair-c283/checks/exterior_source.py.
// Not a production vehicle.

"""

ASSEMBLY = """
// The assembly: the named dimensions and the paint.{note}
public class CarExterior @ "car-exterior" extends dims.CompactCarDimensions {{
    public param paint @ "paint": Color = {paint_default};
{parts}}}

scene {scene} @ "{key}" {{
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object car @ "car": CarExterior {{
        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));
        wheelbase = {wheelbase};
        front_overhang = 850[mm];
        rear_overhang = 850[mm];
        body_width = 1800[mm];
        overall_height = {height};
        front_track = 1550[mm];
        rear_track = 1550[mm];
        ground_clearance = {clearance};
        tire_section_width = {section};
        tire_aspect_ratio = {aspect};
        rim_diameter_inches = {rim};
        arch_crown_clearance = {crown};
        arch_minimum_clearance = 20[mm];
        paint = {paint};
    }}
}}
"""
TIRE = ("205[mm]", "0.55", "16")


def components() -> tuple[str, dict]:
    texts, placeable = [], {}
    for cls, key, what, geom, parts in component_table():
        text, params = component_text(cls, key, what, geom, parts)
        texts.append(text)
        placeable[cls] = [p for p in params if p not in UNBOUND]
    children = [side_glass_class(1), side_glass_class(-1), lamp_class("head"), lamp_class("tail"),
                STRIP_CLASS_SOLID if FORM == "solid" else STRIP_CLASS_C282]
    if FORM == "floor-parts":
        children += [floor_class("front-bumper"), floor_class("rear-bumper")]
    if FORM == "floor-shared":
        children.append(FLOOR_CLASS_SHARED)
    return ("\n".join(texts) + "\n// Parts of the components above, placed by them.\n" + "\n".join(children) + WHEELS), placeable


def snake(cls: str) -> str:
    return re.sub(r"(?<!^)([A-Z])", r"_\1", cls).lower()


def placed_parts(placeable: dict) -> str:
    out = []
    for cls, params in placeable.items():
        name = snake(cls)
        binds = "\n".join(f"        {p} = self.{p};" for p in params)
        out.append(f'    public part {name} @ "{name.replace("_", "-")}": {cls} {{\n        parent_frame = self.frame;\n{binds}\n    }}\n')
    for name, station, offset, side in WHEEL_PLACES:
        binds = "\n".join(f"        {p} = {v};" for p, v in wheel_bindings(station, offset, side))
        out.append(f'    public part {name} @ "{name.replace("_", "-")}": WheelSet {{\n        parent_frame = self.frame;\n{binds}\n    }}\n')
    return "".join(out)


def engineering(wheelbase="2600[mm]", height="1450[mm]", crown="45[mm]", tire=TIRE, clearance="140[mm]",
                paint=PAINT_DEFAULT) -> str:
    text, placeable = components()
    return (IMPORTS.format(module="ClosedExteriorEngineering", key="closed-exterior-engineering") + HEADER_ENGINEERING
            + text + ASSEMBLY.format(note=" The host places every component.", parts=placed_parts(placeable),
                                     scene="ClosedExteriorEngineering", key="closed-exterior-engineering",
                                     wheelbase=wheelbase, height=height, crown=crown, section=tire[0], aspect=tire[1],
                                     rim=tire[2], clearance=clearance, paint=paint, paint_default=PAINT_DEFAULT))


def starting() -> str:
    text, _ = components()
    return (IMPORTS.format(module="ClosedExterior", key="closed-exterior") + HEADER_STARTING + text
            + ASSEMBLY.format(note=" The model adds the components.", parts="", scene="ClosedExterior",
                              key="closed-exterior", wheelbase="2600[mm]", height="1450[mm]", crown="45[mm]",
                              section=TIRE[0], aspect=TIRE[1], rim=TIRE[2], clearance="140[mm]", paint=PAINT_DEFAULT,
                              paint_default=PAINT_DEFAULT))


def instantiate_plan() -> list:
    """The instantiate arguments that build the exterior from the starting project, as the prepared project intends."""
    _, placeable = components()
    out = [{"assembly": "car", "component": cls, "name": snake(cls), "offset": [0.0, 0.0, 0.0],
            "set": [{"param": p, "value": f"car.{p}"} for p in params]} for cls, params in placeable.items()]
    for name, station, offset, side in WHEEL_PLACES:
        out.append({"assembly": "car", "component": "WheelSet", "name": name, "offset": [0.0, 0.0, 0.0],
                    "set": [{"param": p, "value": v} for p, v in wheel_bindings(station, offset, side, "car.")]})
    return out


EXAMPLES = ROOT / "examples/authoring"
MODULES = (("ontokin.compact-car-targets", "0.1.0", EXAMPLES / "design-targets/targets.ok"),
           ("ontokin.wheel-tire-components", "0.1.0", EXAMPLES / "wheel-tire/components.ok"),
           ("ontokin.compact-car-dimensions", "0.1.0", EXAMPLES / "compact-car-shell/dimensions.ok"))
PIN = re.compile(r'(import \w+ @ "[^"]+" from "(?P<package>[^"]+)" version "[^"]+"\s+digest ")(sha256:[0-9a-f]{64}|sha256:PIN|PIN)(";)')


def bundle(text: str) -> tuple[str, dict]:
    digests = {package: "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest() for package, _, path in MODULES}
    entry = PIN.sub(lambda m: m.group(1) + digests[m.group("package")] + m.group(4), text)
    return entry, {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": entry},
                   "modules": [{"package_id": package, "version": version, "filename": path.name,
                                "source": path.read_text(encoding="utf-8")} for package, version, path in MODULES]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    parser.add_argument("--starting", action="store_true", help="also write the starting project closed-exterior")
    parser.add_argument("--print", action="store_true")
    args = parser.parse_args(argv)
    projects = {ENGINEERING_FILE: engineering()}
    if args.starting or (args.check and STARTING_FILE.exists()):
        projects[STARTING_FILE] = starting()
    stale = []
    for path, text in projects.items():
        entry, data = bundle(text)
        if args.print:
            print(entry)
            continue
        files = {path: entry, path.parent / "bundle.json": json.dumps(data, indent=1, ensure_ascii=False) + "\n"}
        for target, content in files.items():
            current = target.read_text(encoding="utf-8") if target.exists() else None
            if current != content:
                stale.append(str(target.relative_to(ROOT)))
                if not args.check:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(content, encoding="utf-8")
    for path in stale:
        print(("stale: " if args.check else "wrote: ") + path)
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
