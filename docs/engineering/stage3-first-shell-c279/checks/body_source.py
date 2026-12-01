"""The source of the compact car's body components, written from one table (C279, TASK-021, TASK-027).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/body_source.py [--check]

Writes, from the tables below:

- ``examples/authoring/body-section/main.ok``: step 2's body section, the front body with its wheel arch
  and a strip of the cabin above and behind it, as parts of one assembly object;
- ``examples/authoring/compact-car-shell/main.ok``: the prepared starting project of the shell's sessions,
  whose entry unit declares the three reusable body components ``FrontBody``, ``Cabin`` and ``RearBody``
  as placeable classes (``instantiate`` adds placeable classes of the entry unit only), the named
  dimensions, the four wheel and tire references, and one assembly object with no body component.

Each component is a ``section_loft`` of an open half cross-section, mirrored about the car's centre
plane. Its profile runs from the top centre line down the side and back along the floor to the centre
line (eight knots; the floor stops 0.2 mm short of the plane, so that the two halves' floor edges stay
free boundaries and are not welded into an undeclared seam), so a wheel arch is a loft opening between the knots ``arch`` and ``floor-outer``,
neither of which is an end knot. Every station and knot is an expression of the component's
parameters (bound to the assembly's named dimensions) and of fixed styling heights, which have no
counterpart among the design targets. ``JOINTS`` selects the shape-control means under test.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SECTION_FILE = ROOT / "examples/authoring/body-section/main.ok"
SHELL_FILE = ROOT / "examples/authoring/compact-car-shell/main.ok"

KNOTS = ("top-centre", "top-edge", "shoulder", "side", "arch", "rocker", "floor-outer", "floor-centre")
# The shape-control means: knot placement alone uses the existing joints (section 4.1).
JOINTS = {"placement": {}, "bounded": {k: "bounded" for k in KNOTS}}
SECTION_JOINT = {"placement": None, "bounded": "bounded"}   # the across-section joint (section 4.6)
ARCH_ANGLES = (-72, -45, 0, 45, 72)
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
            "floor-outer": (x_in(0.25), "self.ground_clearance"), "floor-centre": ("0.2[mm]", "self.ground_clearance")}


def cabin(fraction_of_greenhouse: float, top_inset: float) -> dict:
    """A cross-section of the cabin: the top at a fraction of the greenhouse between the belt and the roof."""
    top = f"{mm(0.92)} + {fraction_of_greenhouse} * (self.roof_height - {mm(0.92)})"
    section = lower(0.0, 0.0, 0.92)
    section["top-centre"] = ("0[m]", top)
    section["top-edge"] = (x_in(top_inset), top)
    section["shoulder"] = (x_in(0.04), mm(0.92))
    return section


def end(top: float, shoulder: float, side: float, arch: float, rocker: float, floor: float) -> dict:
    """The closing end of the body: a thin profile a fraction of a millimetre from the centre plane.

    The offsets differ from knot to knot (0.2 to 0.5 mm), so that no knot of the end is at an extreme in
    both coordinates at once: under the bounded joint such a knot would have a zero tangent there and an
    undefined surface normal.
    """
    def at(offset_mm):
        return f"{offset_mm}[mm]"
    return {"top-centre": ("0[m]", mm(top)), "top-edge": (at(0.2), mm(top)), "shoulder": (at(0.4), mm(shoulder)),
            "side": (at(0.5), mm(side)), "arch": (at(0.4), mm(arch)), "rocker": (at(0.3), mm(rocker)),
            "floor-outer": (at(0.25), mm(floor + 0.002)), "floor-centre": (at(0.2), mm(floor))}


def narrowed(section: dict, factor: float) -> dict:
    out = dict(section)
    for name, (x, y) in section.items():
        if x != "0[m]":
            out[name] = (f"{factor} * ({x})", y)
    return out


def arch_stations(axle: str, prefix: str):
    out = []
    for i, angle in enumerate(ARCH_ANGLES):
        s, c = math.sin(math.radians(angle)), math.cos(math.radians(angle))
        z = f"{axle} + {s!r} * self.arch_radius" if angle else axle
        y = f"self.hub_height + {c!r} * self.arch_radius"
        out.append((f"{prefix}{i}", z, None, y))
    return out


def front_stations():
    a = "self.front_axle_station"
    rows = [("cowl", f"{a} - self.arch_radius - 120[mm]", lower(0.90, 0.13, 0.875), None)]
    for name, z, _, y in arch_stations(a, "front-arch-"):
        rows.append((name, z, None, y))
    rows += [("bumper", f"{a} + self.front_overhang - 300[mm]", lower(0.82, 0.16, 0.80), None),
             ("nose", f"{a} + self.front_overhang - 120[mm]", narrowed(lower(0.78, 0.18, 0.75), 0.93), None),
             ("front", f"{a} + self.front_overhang", end(0.74, 0.71, 0.56, 0.36, 0.27, 0.22), None)]
    out = []
    for name, z, section, arch_y in rows:
        if section is None:   # an arch station: the hood above, the arch knot on the arch's circle
            section = lower(0.86, 0.15, 0.835, arch_y)
        out.append((name, z, section))
    return out, ("front-arch", "front-arch-0", "front-arch-4")


def rear_stations():
    a = "self.rear_axle_station"
    rows = [("rear", "0[m]", end(0.84, 0.81, 0.60, 0.38, 0.29, 0.24), None),
            ("tail", "120[mm]", narrowed(lower(0.90, 0.16, 0.86), 0.93), None),
            ("rear-bumper", "300[mm]", lower(0.94, 0.15, 0.90), None)]
    for name, z, _, y in arch_stations(a, "rear-arch-"):
        rows.append((name, z, None, y))
    rows.append(("rear-joint", f"{a} + self.arch_radius + 120[mm]", lower(0.96, 0.14, 0.92), None))
    out = []
    for name, z, section, arch_y in rows:
        if section is None:
            section = lower(0.95, 0.14, 0.91, arch_y)
        out.append((name, z, section))
    return out, ("rear-arch", "rear-arch-0", "rear-arch-4")


CABIN = [  # name, fraction of the cabin's length from the rear joint, fraction of the greenhouse, top inset
    ("rear-joint", 0.0, None, None),
    ("rear-window-low", 0.10, 0.30, 0.20),
    ("rear-window-high", 0.25, 0.86, 0.22),
    ("roof-rear", 0.40, 1.0, 0.24),
    ("roof-front", 0.62, 1.0, 0.24),
    ("windshield-high", 0.78, 0.72, 0.22),
    ("windshield-low", 0.90, 0.28, 0.20),
    ("cowl", 1.0, None, None),
]


def cabin_stations(names=None):
    start = "self.rear_axle_station + self.arch_radius + 120[mm]"
    stop = "self.front_axle_station - self.arch_radius - 120[mm]"
    out = []
    for name, f, g, inset in CABIN:
        if names is not None and name not in names:
            continue
        z = start if f == 0 else stop if f == 1 else f"{start} + {f} * (({stop}) - ({start}))"
        if name == "rear-joint":
            section = lower(0.96, 0.14, 0.92)
        elif name == "cowl":
            section = lower(0.90, 0.13, 0.875)
        else:
            section = cabin(g, inset)
        out.append((name, z, section))
    return out


def loft_text(name: str, stations, opening, joints: dict, indent="        ", section_joint=None) -> str:
    lines = [f'section_loft("{name}", "open_surface", "none", {QUALITY[0]}, {QUALITY[1]},', f"{indent}{CLAY},"]
    for i, (sname, z, section) in enumerate(stations):
        knots = ",\n".join(f'{indent}        knot("{k}", vec3({section[k][0]}, {section[k][1]}, 0[m]), "{joints.get(k, "smooth")}")'
                           for k in KNOTS)
        tail = "," if i < len(stations) - 1 or opening else ""
        joint = f', "{section_joint}"' if section_joint else ""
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
}
USES = {
    "FrontBody": ["front_axle_station", "front_overhang", "half_width", "ground_clearance", "hub_height", "arch_radius"],
    "Cabin": ["rear_axle_station", "front_axle_station", "half_width", "roof_height", "ground_clearance", "arch_radius"],
    "CabinStrip": ["rear_axle_station", "front_axle_station", "half_width", "roof_height", "ground_clearance", "arch_radius"],
    "RearBody": ["rear_axle_station", "half_width", "ground_clearance", "hub_height", "arch_radius"],
}


def component(cls: str, key: str, what: str, joints: dict, section_joint=None) -> str:
    if cls == "FrontBody":
        stations, opening = front_stations()
    elif cls == "RearBody":
        stations, opening = rear_stations()
    elif cls == "Cabin":
        stations, opening = cabin_stations(), None
    else:
        stations, opening = cabin_stations({"roof-rear", "roof-front", "windshield-high", "windshield-low", "cowl"}), None
    params = "\n".join(f'    public param {p} @ "{PARAMS[p][0]}": {PARAMS[p][1]} = {PARAMS[p][2]};' for p in USES[cls])
    loft = loft_text(key, stations, opening, joints, section_joint=section_joint)
    return f'''// {what}
public class {cls} @ "{key}" {{
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
{params}
    geometry = mirror("{key}-whole", {loft},
        "yz", "top-centre", "smooth");
    appearance = rgba(0.62, 0.6, 0.57, 1);
    public follow mounting @ "mounting" {{
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset, quat(1, 0, 0, 0));
    }}
}}
'''


HEADER_SECTION = '''ontokin "0.2";
module BodySection @ "body-section";
profile "parametric-0.1";
import dims @ "dimensions" from "ontokin.compact-car-dimensions" version "0.1.0"
    digest "sha256:PIN";

// C279 step 2 (TASK-021): a small representative body section of the original compact car, at the
// car's scale: the front body with its front wheel arch, and a strip of the cabin (roof, windshield
// and cowl) above and behind it, joined at the cowl. Written by
// docs/engineering/stage3-first-shell-c279/checks/body_source.py with the shape-control means
// "{means}". Every dimension that has a counterpart among the design targets comes from the named
// dimensions of the object `car`; the styling heights are fixed. Not a production vehicle.

'''

SCENE_SECTION = '''
public class BodySectionAssembly @ "body-section-assembly" extends dims.CompactCarDimensions {{
    public part front @ "front": FrontBody {{
        parent_frame = self.frame;
        front_axle_station = self.front_axle_station;
        front_overhang = self.front_overhang;
        half_width = self.half_width;
        ground_clearance = self.ground_clearance;
        hub_height = self.hub_height;
        arch_radius = self.arch_radius;
    }}
    public part cabin @ "cabin": CabinStrip {{
        parent_frame = self.frame;
        rear_axle_station = self.rear_axle_station;
        front_axle_station = self.front_axle_station;
        half_width = self.half_width;
        roof_height = self.roof_height;
        ground_clearance = self.ground_clearance;
        arch_radius = self.arch_radius;
    }}
}}

scene BodySection @ "body-section" {{
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object car @ "car": BodySectionAssembly {{
        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));
        wheelbase = {wheelbase};
        front_overhang = 850[mm];
        rear_overhang = 850[mm];
        body_width = 1800[mm];
        overall_height = {height};
        front_track = 1550[mm];
        rear_track = 1550[mm];
        ground_clearance = 140[mm];
        tire_section_width = 205[mm];
        tire_aspect_ratio = 0.55;
        rim_diameter_inches = 16;
    }}
}}
'''


def body_section(means: str, wheelbase="2600[mm]", height="1450[mm]") -> str:
    joints, section_joint = JOINTS[means], SECTION_JOINT[means]
    return (HEADER_SECTION.replace("{means}", means)
            + component("FrontBody", "front-body", "The front body: hood, fenders, the front wheel arch and the nose.",
                        joints, section_joint)
            + "\n" + component("CabinStrip", "cabin-strip", "A strip of the cabin: roof, windshield and cowl.",
                                joints, section_joint)
            + SCENE_SECTION.format(wheelbase=wheelbase, height=height))


HEADER_SHELL = '''ontokin "0.2";
module CompactCarShell @ "compact-car-shell";
profile "parametric-0.1";
import dims @ "dimensions" from "ontokin.compact-car-dimensions" version "0.1.0"
    digest "sha256:PIN";
import comp @ "components" from "ontokin.wheel-tire-components" version "0.1.0"
    digest "sha256:PIN";

// C279 (TASK-029, REQ-017): the prepared starting project of the first body shell of an original
// compact passenger car, exterior only. The host supplies: three reusable body components (placeable
// classes: a public parent_frame and offset), the named dimensions of the object `car` (the design
// targets, with the body's derived dimensions of ontokin.compact-car-dimensions), and four wheel and
// tire references at the axles, made of the existing Wheel and Tire. The assembly holds no body
// component: the model adds them with instantiate, binding each component's dimension parameters to
// the assembly's named dimensions (for example `car.front_axle_station`). Each component is a bounded
// section loft (SPECIFICATION section 4.6) of a half cross-section, mirrored about the centre plane.
// Written by docs/engineering/stage3-first-shell-c279/checks/body_source.py. Not a production vehicle.

'''

WHEELS = '''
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
'''

ASSEMBLY = '''
// The assembly: the named dimensions and the four wheel references. The model adds the body.
public class CarShell @ "car-shell" extends dims.CompactCarDimensions {
{wheels}
}

scene CompactCarShell @ "compact-car-shell" {
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object car @ "car": CarShell {
        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));
        wheelbase = 2600[mm];
        front_overhang = 850[mm];
        rear_overhang = 850[mm];
        body_width = 1800[mm];
        overall_height = 1450[mm];
        front_track = 1550[mm];
        rear_track = 1550[mm];
        ground_clearance = 140[mm];
        tire_section_width = 205[mm];
        tire_aspect_ratio = 0.55;
        rim_diameter_inches = 16;
        arch_crown_clearance = 45[mm];
        arch_minimum_clearance = 20[mm];
    }
}
'''


def wheel_parts() -> str:
    out = []
    for key, side, station, offset in (("front-left", "", "front_axle_station", "front_wheel_offset"),
                                       ("front-right", "-", "front_axle_station", "front_wheel_offset"),
                                       ("rear-left", "", "rear_axle_station", "rear_wheel_offset"),
                                       ("rear-right", "-", "rear_axle_station", "rear_wheel_offset")):
        name = "wheel_" + key.replace("-", "_")
        out.append(f'''    public part {name} @ "wheel-{key}": WheelSet {{
        parent_frame = self.frame;
        offset = vec3({side}self.{offset}, self.hub_height, self.{station});
        rim_radius = self.rim_diameter / 2;
        outer_radius = self.tire_radius;
        section_width = self.tire_section_width;
    }}''')
    return "\n".join(out)


def shell(means: str = "bounded") -> str:
    joints, section_joint = JOINTS[means], SECTION_JOINT[means]
    return (HEADER_SHELL
            + component("RearBody", "rear-body", "The rear body: tail, deck, the rear wheel arch and the rear bumper.",
                        joints, section_joint)
            + "\n" + component("Cabin", "cabin", "The cabin: rear window, roof, windshield, from the rear joint to the cowl.",
                                joints, section_joint)
            + "\n" + component("FrontBody", "front-body", "The front body: cowl, hood, fenders, the front wheel arch and the nose.",
                                joints, section_joint)
            + WHEELS + ASSEMBLY.replace("{wheels}", wheel_parts()))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--means", default="placement", choices=sorted(JOINTS))
    parser.add_argument("--print", action="store_true")
    parser.add_argument("--shell", action="store_true", help="also write the shell's starting project (bounded)")
    args = parser.parse_args(argv)
    outputs = {SECTION_FILE: body_section(args.means)}
    if args.shell:
        outputs[SHELL_FILE] = shell("bounded")
    for path, text in outputs.items():
        if args.print:
            print(text)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print("wrote", path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
