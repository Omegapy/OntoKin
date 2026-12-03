"""The arch-corrected shell's source, written from one table (C281, TASK-004 and TASK-005).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/shell_source.py [--check] [--starting]

This scope's own copy of C280's generator ``docs/engineering/stage3-shell-correction-c280/checks/shell_source.py``,
which keeps its bytes. It writes, from the tables below:

- ``examples/authoring/arch-corrected-shell-engineering/main.ok``: the host's engineering copy of the whole
  shell, the three body components placed in the assembly and bound to the car's named dimensions, with
  the four wheel and tire references, at RH4's starting dimensions;
- ``examples/authoring/arch-corrected-shell/main.ok`` (with ``--starting``): the new starting project of the
  model's sessions, whose entry unit declares the corrected components as placeable classes, the named
  dimensions, the four wheel and tire references, and one assembly object with no body component.

C281's change against C280's shell is the wheel arch's construction alone (``arch_stations``; the design
note ARCH-CONSTRUCTION.md derives it): the arch's first and last sections stand at
``max(sin 72° · arch_radius, tire_radius + arch_minimum_clearance)`` from the axle, their arch knot at
``hub_height + 0.45 · arch_radius``, and the arch knots of the second and fourth sections at 37 degrees from
the vertical on a circle of ``1.08 · arch_radius``; the crown is unchanged. FrontBody and RearBody gain the
parameters ``tire_radius`` and ``arch_minimum_clearance``, bound to the car's. Everything else is C280's.

C280's changes against C279's accepted shell (C280's SHELL-CORRECTION.md lists them with their reasons):

- every interior section names the section joint ``"knotwise"`` (specification section 4.7) in place of
  ``"bounded"``; the knots keep the knot joint ``"bounded"``;
- the closing ends, the nose's ``nose-closure`` and the tail's ``tail-closure``, name ``"square"`` and are
  thin profiles at half the declared ``closure_gap`` (0.25 mm) from the centre plane, except the top-centre
  knot on the plane; the shoulder stands ``CORNER_STEP`` further out. The component boundaries at the
  cowl and the rear joint keep the one-sided tangent;
- the cabin: DEC-010's first form (``--form first``) redistributes the cabin's inner sections within the
  present component boundaries (``CABIN_FIRST``); its second form, the one written by default, carries the
  greenhouse over the rear body (``CABIN_SECOND``, ``REAR_GREENHOUSE``): the rear joint stands at the
  roof in both components, the rear body gains ``roof_height`` bound to the car's, and the rear window
  descends within the rear body over the rear arch's stations, which do not move.

Each component is a ``section_loft`` of an open half cross-section, mirrored about the car's centre
plane. Its profile runs from the top centre line down the side and back along the floor to the centre
line (eight knots; the floor stops FLOOR_EDGE, 0.3 mm, short of the plane, so that the two halves' floor edges stay
free boundaries and are not welded into an undeclared seam), so a wheel arch is a loft opening between the knots ``arch`` and ``floor-outer``,
neither of which is an end knot. Every station and knot is an expression of the component's
parameters (bound to the assembly's named dimensions) and of fixed styling heights, which have no
counterpart among the design targets.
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
ENGINEERING_FILE = ROOT / "examples/authoring/arch-corrected-shell-engineering/main.ok"
STARTING_FILE = ROOT / "examples/authoring/arch-corrected-shell/main.ok"

KNOTS = ("top-centre", "top-edge", "shoulder", "side", "arch", "rocker", "floor-outer", "floor-centre")
JOINTS = {k: "bounded" for k in KNOTS}       # the knot joint of section 4.6, as in C279's shell
INTERIOR = "knotwise"                          # the across-section joint of an interior section (4.7)
CLOSURE = "square"                             # the across-section joint of a closing end (4.7)
CLOSURES = {"nose-closure", "tail-closure"}
CORNER_STEP = "0.005[mm]"                      # the closing end's shoulder stands this far further out
# The floor's centre edge stands this far from the centre plane (C279: 0.2 mm). At the nose and the tail it
# is narrowed to 0.279 mm, outboard of the closing end's half gap (0.125 mm), so that the floor-centre knot,
# like every other knot, moves toward the plane into the closing end and the closing span's normal keeps
# one outward sign. The declared closure_gap must therefore stay below 0.558 mm; the knots' minimum spacing of
# 0.1 mm (the top-centre to the top-edge is the half gap) keeps it at least 0.2 mm. It is 0.25 mm: at 0.5 mm the slot
# showed as a faint line at the nose in the fixed views (SHELL-CORRECTION.md, change 11).
FLOOR_EDGE = "0.3[mm]"
# C281: the wheel arch (ARCH-CONSTRUCTION.md). LEG_SINE places C280's legs (sin 72 degrees); the legs now
# stand at max(LEG_SINE * arch_radius, tire_radius + arch_minimum_clearance) from the axle, at least the
# declared minimum outside the nominal tire for every crown clearance at or above it. KNOT_ANGLE and
# KNOT_REACH place the second and fourth sections' arch knots, END_HEIGHT the end sections' arch knots,
# so that the knotwise iso-curve over the arch's sections stays at least as far from the tire as the legs.
LEG_SINE = math.sin(math.radians(72))
KNOT_ANGLE = 37
KNOT_REACH = 1.08
END_HEIGHT = 0.45
LEGS = "corrected"   # "c280" writes C280's legs at LEG_SINE * arch_radius: REQ-006's control only, never committed
CLAY = 'material("clay", rgba(0.62, 0.6, 0.57, 1), 0.0, 0.55)'
QUALITY = (29, 29)


def mm(value: float) -> str:
    text = f"{value * 1000:.4f}".rstrip("0").rstrip(".")
    return f"{text}[mm]"


def x_in(inset: float) -> str:
    """A knot's x: the half width less an inset."""
    return f"self.half_width - {mm(inset)}" if inset else "self.half_width"


def lower(top: float, top_inset: float, shoulder_y: float, arch_y: str = None) -> dict:
    """A cross-section of the lower body (hood, deck, or the cabin's base) with fixed styling heights."""
    return {"top-centre": ("0[m]", mm(top)), "top-edge": (x_in(top_inset), mm(top)),
            "shoulder": (x_in(0.035), mm(shoulder_y)), "side": (x_in(0), mm(0.72)),
            "arch": (x_in(0.004), arch_y or mm(0.34)), "rocker": (x_in(0.025), mm(0.22)),
            "floor-outer": (x_in(0.25), "self.ground_clearance"), "floor-centre": (FLOOR_EDGE, "self.ground_clearance")}


def cabin(fraction_of_greenhouse: float, top_inset: float, arch_y: str = None) -> dict:
    """A cross-section of the greenhouse: the top at a fraction of it between the belt and the roof.

    The second form of DEC-010 uses it in the rear body too, over the rear arch (``arch_y``)."""
    top = f"{mm(0.92)} + {fraction_of_greenhouse} * (self.roof_height - {mm(0.92)})"
    section = lower(0.0, 0.0, 0.92, arch_y)
    section["top-centre"] = ("0[m]", top)
    section["top-edge"] = (x_in(top_inset), top)
    section["shoulder"] = (x_in(0.04), mm(0.92))
    return section


def end(top: float, shoulder: float, side: float, arch: float, rocker: float, floor: float) -> dict:
    """The closing end of the body: a thin profile at half the declared slot from the centre plane (C280).

    Every knot but the top-centre, the mirror's boundary on the plane, stands at ``closure_gap / 2``, so
    the slot between the halves is the declared gap (row G1). The shoulder stands ``CORNER_STEP`` further
    out, so that the top-edge knot at the corner of the level crown is not at an extreme in both
    coordinates: under the bounded knot joint such a knot would have a zero profile tangent and an
    undefined surface normal (specification section 4.6). The heights are C279's.
    """
    gap = "self.closure_gap / 2"
    return {"top-centre": ("0[m]", mm(top)), "top-edge": (gap, mm(top)), "shoulder": (f"{gap} + {CORNER_STEP}", mm(shoulder)),
            "side": (gap, mm(side)), "arch": (gap, mm(arch)), "rocker": (gap, mm(rocker)),
            "floor-outer": (gap, mm(floor + 0.002)), "floor-centre": (gap, mm(floor))}


def narrowed(section: dict, factor: float) -> dict:
    out = dict(section)
    for name, (x, y) in section.items():
        if x != "0[m]":
            out[name] = (f"{factor} * ({x})", y)
    return out


def arch_stations(axle: str, prefix: str):
    """The arch's five sections (C281): legs, two knots on the outer circle, and the crown at the axle."""
    leg = f"max({LEG_SINE!r} * self.arch_radius, self.tire_radius + self.arch_minimum_clearance)"
    if LEGS == "c280":
        leg = f"{LEG_SINE!r} * self.arch_radius"
    s = KNOT_REACH * math.sin(math.radians(KNOT_ANGLE))
    c = KNOT_REACH * math.cos(math.radians(KNOT_ANGLE))
    rows = [(f"{axle} - {leg}", f"self.hub_height + {END_HEIGHT} * self.arch_radius"),
            (f"{axle} - {s!r} * self.arch_radius", f"self.hub_height + {c!r} * self.arch_radius"),
            (axle, "self.hub_height + self.arch_radius"),
            (f"{axle} + {s!r} * self.arch_radius", f"self.hub_height + {c!r} * self.arch_radius"),
            (f"{axle} + {leg}", f"self.hub_height + {END_HEIGHT} * self.arch_radius")]
    return [(f"{prefix}{i}", z, None, y) for i, (z, y) in enumerate(rows)]


def front_stations():
    a = "self.front_axle_station"
    rows = [("cowl", f"{a} - self.arch_radius - 120[mm]", lower(0.90, 0.13, 0.875), None)]
    for name, z, _, y in arch_stations(a, "front-arch-"):
        rows.append((name, z, None, y))
    rows += [("bumper", f"{a} + self.front_overhang - 300[mm]", lower(0.82, 0.16, 0.80), None),
             ("nose", f"{a} + self.front_overhang - 120[mm]", narrowed(lower(0.78, 0.18, 0.75), 0.93), None),
             ("nose-closure", f"{a} + self.front_overhang", end(0.74, 0.71, 0.56, 0.36, 0.27, 0.22), None)]
    out = []
    for name, z, section, arch_y in rows:
        if section is None:   # an arch station: the hood above, the arch knot on the arch's circle
            section = lower(0.86, 0.15, 0.835, arch_y)
        out.append((name, z, section))
    return out, ("front-arch", "front-arch-0", "front-arch-4")


def rear_stations():
    a = "self.rear_axle_station"
    rows = [("tail-closure", "0[m]", end(0.84, 0.81, 0.60, 0.38, 0.29, 0.24), None),
            ("tail", "120[mm]", narrowed(lower(0.90, 0.20, 0.86), 0.93), None),
            ("rear-bumper", "300[mm]", lower(0.94, 0.15, 0.90), None)]
    for name, z, _, y in arch_stations(a, "rear-arch-"):
        rows.append((name, z, None, y))
    joint = cabin(1.0, 0.24) if FORM == "second" else lower(0.96, 0.14, 0.92)
    rows.append(("rear-joint", f"{a} + self.arch_radius + 120[mm]", joint, None))
    out = []
    for name, z, section, arch_y in rows:
        if section is None and FORM == "second" and name in REAR_GREENHOUSE:
            fraction, inset = REAR_GREENHOUSE[name]
            section = lower(0.95, 0.14, 0.91, arch_y)
            top = f"{mm(0.92)} + {fraction} * (self.roof_height - {mm(0.92)})"
            section["top-centre"] = ("0[m]", top)
            section["top-edge"] = (x_in(inset), top)
        elif section is None:
            section = lower(0.95, 0.14, 0.91, arch_y)
        out.append((name, z, section))
    return out, ("rear-arch", "rear-arch-0", "rear-arch-4")


# name, fraction of the cabin's length from the rear joint, fraction of the greenhouse, top inset.
# C279's fractions were 0.10, 0.25, 0.40, 0.62, 0.78 and 0.90 (a level roof of 22 % of the cabin); the
# first form of DEC-010 moves them to 0.05, 0.13, 0.21, 0.60, 0.76 and 0.90 (39 %).
CABIN_FIRST = [
    ("rear-joint", 0.0, None, None),
    ("rear-window-low", 0.05, 0.30, 0.20),
    ("rear-window-high", 0.13, 0.86, 0.22),
    ("roof-rear", 0.21, 1.0, 0.24),
    ("roof-front", 0.60, 1.0, 0.24),
    ("windshield-high", 0.76, 0.72, 0.22),
    ("windshield-low", 0.90, 0.28, 0.20),
    ("cowl", 1.0, None, None),
]
# The second form of DEC-010 carries the greenhouse over the rear body: the rear joint stands at the roof
# in both components, the cabin's roof is level from the rear joint to roof-front, and the rear window
# descends within the rear body over the rear arch's stations (REAR_GREENHOUSE), down to the deck at
# rear-arch-0, which keeps C279's deck section. No station moves: the cabin's sections stand at fractions
# of the same span, and the rear arch's and the rear joint's stations are C279's.
CABIN_SECOND = [
    ("rear-joint", 0.0, 1.0, 0.24),
    ("roof-rear", 0.30, 1.0, 0.24),
    ("roof-front", 0.60, 1.0, 0.24),
    ("windshield-high", 0.76, 0.72, 0.22),
    ("windshield-low", 0.90, 0.28, 0.20),
    ("cowl", 1.0, None, None),
]
# rear-arch-N: fraction of the greenhouse, top inset. From the deck, level at C279's 950 mm over rear-arch-0
# and rear-arch-1, the tops rise evenly with the station to the roof at rear-arch-4 (about 40 degrees from
# the horizontal at the starting dimensions), and the top's inset grows evenly from the deck's 140 mm to the
# roof's 240 mm. Each such section keeps the rear body's shoulder (910 mm), so the belt stays level over the
# arch as in C279 and rises to the cabin's 920 mm at the rear joint. A first set of fractions (0.20, 0.52,
# 0.88 from rear-arch-1, with uneven insets) failed O2 over the deck and the rear window; SHELL-CORRECTION.md
# records it.
REAR_GREENHOUSE = {"rear-arch-2": (0.46, 0.183), "rear-arch-3": (0.86, 0.226), "rear-arch-4": (1.0, 0.24)}
FORMS = {"first": CABIN_FIRST, "second": CABIN_SECOND}
FORM = "second"                                # the form the engineering copy is written in (DEC-010)


def cabin_stations(names=None):
    start = "self.rear_axle_station + self.arch_radius + 120[mm]"
    stop = "self.front_axle_station - self.arch_radius - 120[mm]"
    out = []
    for name, f, g, inset in FORMS[FORM]:
        if names is not None and name not in names:
            continue
        z = start if f == 0 else stop if f == 1 else f"{start} + {f} * (({stop}) - ({start}))"
        if name == "rear-joint" and FORM == "first":
            section = lower(0.96, 0.14, 0.92)
        elif name == "cowl":
            section = lower(0.90, 0.13, 0.875)
        else:
            section = cabin(g, inset)
        out.append((name, z, section))
    return out


def set_form(form: str) -> None:
    global FORM
    if form not in FORMS:
        raise ValueError(f"unknown form {form!r}")
    FORM = form


def section_joint(stations, i: int):
    """An interior section names the knotwise joint; a closing end names square; a component boundary
    at the cowl or the rear joint, an end that is not a closure, names none (the one-sided tangent)."""
    name = stations[i][0]
    if name in CLOSURES:
        return CLOSURE
    return INTERIOR if 0 < i < len(stations) - 1 else None


def loft_text(name: str, stations, opening, joints: dict, indent="        ") -> str:
    lines = [f'section_loft("{name}", "open_surface", "none", {QUALITY[0]}, {QUALITY[1]},', f"{indent}{CLAY},"]
    for i, (sname, z, section) in enumerate(stations):
        knots = ",\n".join(f'{indent}        knot("{k}", vec3({section[k][0]}, {section[k][1]}, 0[m]), "{joints.get(k, "smooth")}")'
                           for k in KNOTS)
        tail = "," if i < len(stations) - 1 or opening else ""
        joint = f', "{section_joint(stations, i)}"' if section_joint(stations, i) else ""
        lines.append(f'{indent}section("{sname}", {z}, cubic_profile("open",\n{knots}){joint}){tail}')
    if opening:
        oname, first, last = opening
        lines.append(f'{indent}opening("{oname}", "{first}", "{last}", "arch", "floor-outer")')
    return "\n".join(lines) + ")"


PARAMS = {
    "front_axle_station": ("front-axle-station", "Length", "3450[mm]"),
    "rear_axle_station": ("rear-axle-station", "Length", "850[mm]"),
    "front_overhang": ("front-overhang", "Length", "850[mm]"),
    "half_width": ("half-width", "Length", "900[mm]"),
    "roof_height": ("roof-height", "Length", "1450[mm]"),
    "ground_clearance": ("ground-clearance", "Length", "140[mm]"),
    "hub_height": ("hub-height", "Length", "315.95[mm]"),
    "arch_radius": ("arch-radius", "Length", "360.95[mm]"),
    "tire_radius": ("tire-radius", "Length", "315.95[mm]"),
    "arch_minimum_clearance": ("arch-minimum-clearance", "Length", "20[mm]"),
    "closure_gap": ("closure-gap", "Length", "0.25[mm]"),
}
USES = {
    "FrontBody": ["front_axle_station", "front_overhang", "half_width", "ground_clearance", "hub_height", "arch_radius",
                  "tire_radius", "arch_minimum_clearance", "closure_gap"],
    "Cabin": ["rear_axle_station", "front_axle_station", "half_width", "roof_height", "ground_clearance", "arch_radius"],
    "RearBody": ["rear_axle_station", "half_width", "ground_clearance", "hub_height", "arch_radius", "tire_radius",
                 "arch_minimum_clearance", "closure_gap"],
}
# The second form gives the rear body the car's roof height (DEC-010).
REAR_SECOND = ["rear_axle_station", "half_width", "roof_height", "ground_clearance", "hub_height", "arch_radius",
               "tire_radius", "arch_minimum_clearance", "closure_gap"]


def uses(cls: str) -> list:
    return REAR_SECOND if cls == "RearBody" and FORM == "second" else USES[cls]


def bound(cls: str) -> list:
    """The parameters of a component that the assembly binds to the car's named dimensions. closure_gap
    has no counterpart among the design targets: each closing component keeps its declared 0.25 mm."""
    return [p for p in uses(cls) if p != "closure_gap"]


def component(cls: str, key: str, what: str) -> str:
    if cls == "FrontBody":
        stations, opening = front_stations()
    elif cls == "RearBody":
        stations, opening = rear_stations()
    else:
        stations, opening = cabin_stations(), None
    params = "\n".join(f'    public param {p} @ "{PARAMS[p][0]}": {PARAMS[p][1]} = {PARAMS[p][2]};' for p in uses(cls))
    loft = loft_text(key, stations, opening, JOINTS)
    return (f"// {what}\n"
            f'public class {cls} @ "{key}" {{\n'
            '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
            '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
            f"{params}\n"
            f'    geometry = mirror("{key}-whole", {loft},\n'
            '        "yz", "top-centre", "smooth");\n'
            "    appearance = rgba(0.62, 0.6, 0.57, 1);\n"
            '    public follow mounting @ "mounting" {\n'
            "        parent = self.parent_frame;\n"
            "        child = self;\n"
            "        offset = pose(self.parent_frame, self.offset, quat(1, 0, 0, 0));\n"
            "    }\n"
            "}\n")


IMPORTS = """ontokin "0.2";
module {module} @ "{key}";
profile "parametric-0.1";
import dims @ "dimensions" from "ontokin.compact-car-dimensions" version "0.1.0"
    digest "sha256:PIN";
import comp @ "components" from "ontokin.wheel-tire-components" version "0.1.0"
    digest "sha256:PIN";

"""

HEADER_ENGINEERING = """// C281 (TASK-004, TASK-005): the host's engineering copy of the whole first body shell of an original
// compact passenger car, exterior only, corrected after C279 and with C281's wheel arch, whose legs stand
// at least arch_minimum_clearance outside the nominal tire (ARCH-CONSTRUCTION.md). The three body components are placed in
// the assembly and bound to the car's named dimensions, with the four wheel and tire references. Each
// component is a section loft of a half cross-section, mirrored about the centre plane; its interior
// sections name the knotwise joint and the nose's and the tail's closing ends name the square joint
// (SPECIFICATION section 4.7), with a declared slot of closure_gap between the halves. Host
// preparation, not a model's work. Written by
// docs/engineering/stage3-arch-correction-c281/checks/shell_source.py. Not a production vehicle.

"""

HEADER_STARTING = """// C281 (TASK-005, REQ-009): the prepared starting project of the arch-corrected first body shell of an
// original compact passenger car, exterior only. The host supplies: three reusable body components
// (placeable classes: a public parent_frame and offset), the named dimensions of the object `car` (the
// design targets, with the body's derived dimensions of ontokin.compact-car-dimensions), and four wheel
// and tire references at the axles, made of the existing Wheel and Tire. The assembly holds no body
// component: the model adds them with instantiate, binding each component's dimension parameters to the
// assembly's named dimensions (for example `car.front_axle_station`). Each component is a section loft of
// a half cross-section, mirrored about the centre plane; its interior sections name the knotwise joint
// and the nose's and the tail's closing ends the square joint (SPECIFICATION section 4.7), with a
// declared slot of closure_gap (0.25 mm) between the halves. Each wheel arch's legs stand at
// max(0.951 arch_radius, tire_radius + arch_minimum_clearance) from the axle, so that they keep at least
// arch_minimum_clearance from the nominal tire for every arch_crown_clearance at or above it. Written by
// docs/engineering/stage3-arch-correction-c281/checks/shell_source.py. Not a production vehicle.

"""

WHEELS = """
// A wheel and tire reference: the existing components about one axle frame at `offset`, turned so that
// their axis is the car's X axis. No wheel detail is added.
public class WheelSet @ "wheel-set" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param rim_radius @ "rim-radius": Length = 203.2[mm];
    public param outer_radius @ "outer-radius": Length = 315.95[mm];
    public param section_width @ "section-width": Length = 205[mm];
    geometry = empty();
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset, quat(0.7071067811865476, 0, 0, -0.7071067811865476));
    }
    public part wheel @ "wheel": comp.Wheel {
        axle_frame = self.frame;
        rim_radius = self.rim_radius;
    }
    public part tire @ "tire": comp.Tire {
        axle_frame = self.frame;
        inner_radius = self.rim_radius;
        outer_radius = self.outer_radius;
        section_width = self.section_width;
    }
}
"""

ASSEMBLY = """
// The assembly: the named dimensions and the four wheel references.{note}
public class CarShell @ "car-shell" extends dims.CompactCarDimensions {{
{parts}
}}

scene {scene} @ "{key}" {{
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object car @ "car": CarShell {{
        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));
        wheelbase = {wheelbase};
        front_overhang = 850[mm];
        rear_overhang = 850[mm];
        body_width = 1800[mm];
        overall_height = {height};
        front_track = 1550[mm];
        rear_track = 1550[mm];
        ground_clearance = 140[mm];
        tire_section_width = {section};
        tire_aspect_ratio = {aspect};
        rim_diameter_inches = {rim};
        arch_crown_clearance = {crown};
        arch_minimum_clearance = 20[mm];
    }}
}}
"""


def wheel_parts() -> str:
    out = []
    for key, side, station, offset in (("front-left", "", "front_axle_station", "front_wheel_offset"),
                                       ("front-right", "-", "front_axle_station", "front_wheel_offset"),
                                       ("rear-left", "", "rear_axle_station", "rear_wheel_offset"),
                                       ("rear-right", "-", "rear_axle_station", "rear_wheel_offset")):
        name = "wheel_" + key.replace("-", "_")
        out.append(f'    public part {name} @ "wheel-{key}": WheelSet {{\n'
                   "        parent_frame = self.frame;\n"
                   f"        offset = vec3({side}self.{offset}, self.hub_height, self.{station});\n"
                   "        rim_radius = self.rim_diameter / 2;\n"
                   "        outer_radius = self.tire_radius;\n"
                   "        section_width = self.tire_section_width;\n"
                   "    }")
    return "\n".join(out)


BODY_PARTS = (("front_body", "front-body", "FrontBody"), ("cabin", "cabin", "Cabin"), ("rear_body", "rear-body", "RearBody"))


def body_parts() -> str:
    out = []
    for name, key, cls in BODY_PARTS:
        binds = "\n".join(f"        {p} = self.{p};" for p in bound(cls))
        out.append(f'    public part {name} @ "{key}": {cls} {{\n        parent_frame = self.frame;\n{binds}\n    }}')
    return "\n".join(out)


def components() -> str:
    return (component("RearBody", "rear-body", "The rear body: tail, deck, the rear wheel arch and the rear bumper.")
            + "\n" + component("Cabin", "cabin", "The cabin: rear window, roof, windshield, from the rear joint to the cowl.")
            + "\n" + component("FrontBody", "front-body", "The front body: cowl, hood, fenders, the front wheel arch and the nose."))


TIRE = ("205[mm]", "0.55", "16")   # RH4's tire, 205/55 R16: the starting project's and the default configuration's


def engineering(wheelbase: str = "2600[mm]", height: str = "1450[mm]", crown: str = "45[mm]", tire: tuple = TIRE) -> str:
    """The engineering copy of the whole shell at one configuration (its named dimensions and tire)."""
    note = " The host places the three body components and binds them to the\n// car's named dimensions."
    return (IMPORTS.format(module="ArchCorrectedShellEngineering", key="arch-corrected-shell-engineering") + HEADER_ENGINEERING
            + components() + WHEELS
            + ASSEMBLY.format(note=note, parts=wheel_parts() + "\n" + body_parts(), scene="ArchCorrectedShellEngineering",
                              key="arch-corrected-shell-engineering", wheelbase=wheelbase, height=height, crown=crown,
                              section=tire[0], aspect=tire[1], rim=tire[2]))


def starting() -> str:
    """The new starting project: the components, the dimensions and the wheels; no body component."""
    return (IMPORTS.format(module="ArchCorrectedShell", key="arch-corrected-shell") + HEADER_STARTING + components() + WHEELS
            + ASSEMBLY.format(note=" The model adds the body.", parts=wheel_parts(), scene="ArchCorrectedShell",
                              key="arch-corrected-shell", wheelbase="2600[mm]", height="1450[mm]", crown="45[mm]",
                              section=TIRE[0], aspect=TIRE[1], rim=TIRE[2]))


# The imported modules, read unchanged from their committed files (C277's and C279's), in dependency order.
EXAMPLES = ROOT / "examples/authoring"
MODULES = (("ontokin.compact-car-targets", "0.1.0", EXAMPLES / "design-targets/targets.ok"),
           ("ontokin.wheel-tire-components", "0.1.0", EXAMPLES / "wheel-tire/components.ok"),
           ("ontokin.compact-car-dimensions", "0.1.0", EXAMPLES / "compact-car-shell/dimensions.ok"))
PIN = re.compile(r'(import \w+ @ "[^"]+" from "(?P<package>[^"]+)" version "[^"]+"\s+digest ")(sha256:[0-9a-f]{64}|sha256:PIN|PIN)(";)')


def bundle(text: str) -> tuple[str, dict]:
    """The entry with its pins (the SHA-256 of each imported module's committed bytes) and its bundle."""
    digests = {package: "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest() for package, _, path in MODULES}
    entry = PIN.sub(lambda m: m.group(1) + digests[m.group("package")] + m.group(4), text)
    return entry, {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": entry},
                   "modules": [{"package_id": package, "version": version, "filename": path.name,
                                "source": path.read_text(encoding="utf-8")} for package, version, path in MODULES]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    parser.add_argument("--starting", action="store_true", help="also write the starting project arch-corrected-shell")
    parser.add_argument("--print", action="store_true")
    parser.add_argument("--form", choices=sorted(FORMS), default=FORM,
                        help="DEC-010's form of the cabin (the committed copy is the default form)")
    args = parser.parse_args(argv)
    set_form(args.form)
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
