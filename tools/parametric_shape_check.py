#!/usr/bin/env python3
"""Independent evaluation of the source-defined shape of ``parametric-0.1`` geometry (C279, REQ-010, REQ-011).

    python3 tools/parametric_shape_check.py SIDECAR --declaration DECLARATION.json [--output FILE]

It reads a semantic sidecar (``ontokin.semantic-export/0.2``), whose recipes carry every knot,
section, opening and mirror, and evaluates the curves and surfaces that the source denotes by the
rules of the parametric specification, sections 4.1, 4.3 and 4.4, with its own code. It uses no
tessellation and imports nothing of ``ontokin``. It judges the scope's shape rows (C279's
requirements, "Tolerances"):

- **E1**, the body's overall extents and lowest point against named values;
- **E2**, a declared level or bounded run (the iso-curve of a knot over a range of sections, or a
  whole region) against its level or bound;
- **B1**, the agreement of two components along a shared section boundary, and of a mirror's
  halves along the mirror boundary;
- **B2**, a wheel arch made by a loft opening: its centre against the axle and its clearance against
  the tire's nominal radius, in the side plane;
- **S1**, the reflection of a mirror's halves;
- **O1** and **O2** (C280), the slope of every knot's iso-curve against the station: at each interior
  section through which the knot's coordinate changes strictly monotonically (O1), and along each span
  on which it changes (O2), reported by the declared physical regions;
- **G1** and **G2** (C280), a closure of a mirrored loft on its plane: the end section's knots at the
  declared half gap (G1) and the limiting normals of the two halves along the whole end section (G2),
  with the closing span's absence of self-intersection by the method C280 declared.

Since C280 it also computes the knotwise and square section joints of specification section 4.7, with
its own code, and reads ``ontokin.semantic-export/0.4``.

Extents are taken exactly enough to judge: each bicubic patch is subdivided (de Casteljau) until
the convex hull of its control net bounds its extreme within 1e-6 m of an evaluated point, so a
reported extent is the surface's own, not a sample's. Curves (iso-curves, boundaries) are sampled
densely and their control polygons give the bound in the same way.

The declaration is JSON; every length is in metres in the world frame. See ``DECLARATION`` below
for its fields. A departure is reported as the signed distance beyond the row's value.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

SIDECAR_CONTRACT = "ontokin.semantic-export/0.2"
SIDECAR_CONTRACTS = (SIDECAR_CONTRACT, "ontokin.semantic-export/0.3",   # 0.3 adds the bounded joint (section 4.6)
                     "ontokin.semantic-export/0.4")                       # 0.4 adds knotwise and square (section 4.7)
ROWS = {"E1": 0.0005, "E2": 0.0005, "B1": 0.00001, "B2": 0.0005, "S1": 0.00001,
        "O1": 0.5, "O2": 0.5, "G1": 0.00001, "G2": 0.01}
GAP_BELOW_M = 0.001   # G1: the declared gap is below 1 mm
NO_CHANGE_M = 1e-9    # a change of a coordinate between sections smaller than 1 nm is arithmetic noise, no change
SLOPE_SAMPLES = 256   # O2: equal parameter steps of each span
EXACT = 1e-6          # subdivision stops when the hull is within this of an evaluated point
CURVE_SAMPLES = 256   # samples of each cubic piece of an iso-curve or a boundary

DECLARATION = {
    "envelope": "{objects: [paths] (default: every parametric object), overall_length_m, body_width_m, "
                "overall_height_m, ground_clearance_m, axes: {length: 'z', width: 'x', height: 'y'}} (any subset)",
    "runs": "[{name, object, kind: 'level'|'at_most'|'at_least', axis, value_m, knot?, first_section?, last_section?,"
            " half?: 'source'|'mirror'}]; without a knot the whole region is judged",
    "shared_boundaries": "[{name, a: {object, section}, b: {object, section}}]",
    "arches": "[{name, object, opening, axle_m: [z, y], tire_radius_m, crown_clearance_m, minimum_clearance_m}]",
    "symmetry": "{objects: [paths], plane: 'yz'} (mirrors are judged by S1 on their halves)",
    "outline": "{regions: [{name, object, sections: [interior section names]}]}; every interior section of each "
               "named object must belong to exactly one region (O1, O2)",
    "closures": "[{name, object, section, half_gap_m (null when the source declares none)}] (G1, G2, self-intersection)",
}


# -- vectors ------------------------------------------------------------------------------------
def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, s):
    return tuple(x * s for x in a)


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


# -- section 4.1: the piecewise cubic profile, and section 4.6: the bounded joint -------------------

def limited(tangent, before, after):
    """Section 4.6 (C279), written independently: per coordinate, zero at a local extreme of the three
    points, otherwise the smooth tangent limited to three times the shorter neighbouring step."""
    out = []
    for t, d0, d1 in zip(tangent, before, after):
        out.append(0.0 if d0 * d1 <= 0 else math.copysign(min(abs(t), 3 * abs(d0), 3 * abs(d1)), d1))
    return tuple(out)

def section_factors(columns, joints):
    """Section 4.6's across rule, written independently: one factor for each coordinate and each interior
    bounded section, common to all its control points, the largest in [0, 1] that keeps every control
    point's tangent within the bounded limit (zero when one is at a local extreme in that coordinate)."""
    n = len(joints)
    out = [None] * n
    for j in range(1, n - 1):
        if joints[j] != "bounded":
            continue
        f = [1.0, 1.0, 1.0]
        for col in columns:
            for c in range(3):
                t = (col[j + 1][c] - col[j - 1][c]) / 2
                d0, d1 = col[j][c] - col[j - 1][c], col[j + 1][c] - col[j][c]
                if d0 * d1 <= 0:
                    if t != 0.0:
                        f[c] = 0.0
                elif t != 0.0:
                    f[c] = min(f[c], 3 * abs(d0) / abs(t), 3 * abs(d1) / abs(t))
        out[j] = f
    return out


def profile_segments(points, joints, closed):
    """Bézier control points of each segment of a profile: section 4.1's tangent rules."""
    n = len(points)

    def at(i):
        return points[i % n]

    def tangents(i):
        p = points[i]
        if not closed and i == 0:
            t = sub(points[1], p)
            return t, t
        if not closed and i == n - 1:
            t = sub(p, points[n - 2])
            return t, t
        if joints[i] == "sharp":
            return sub(p, at(i - 1)), sub(at(i + 1), p)
        t = scale(sub(at(i + 1), at(i - 1)), 0.5)
        if joints[i] == "bounded":
            t = limited(t, sub(p, at(i - 1)), sub(at(i + 1), p))
        return t, t

    count = n if closed else n - 1
    out = []
    for i in range(count):
        p0, p1 = points[i], at(i + 1)
        t_out, t_in = tangents(i)[1], tangents((i + 1) % n)[0]
        out.append((p0, add(p0, scale(t_out, 1 / 3)), sub(p1, scale(t_in, 1 / 3)), p1))
    return out


def bezier(c, t):
    s = 1 - t
    return add(add(scale(c[0], s * s * s), scale(c[1], 3 * s * s * t)),
               add(scale(c[2], 3 * s * t * t), scale(c[3], t * t * t)))


def split(c, t=0.5):
    """de Casteljau subdivision of one cubic at t."""
    a, b, cc, d = c
    ab, bc, cd = lerp(a, b, t), lerp(b, cc, t), lerp(cc, d, t)
    abc, bcd = lerp(ab, bc, t), lerp(bc, cd, t)
    m = lerp(abc, bcd, t)
    return (a, ab, abc, m), (m, bcd, cd, d)


# -- section 4.3: the loft as a net of bicubic patches -------------------------------------------
def _across(columns, factors=None):
    """Across-section tangents (section 4.3): one-sided at the ends, central inside; limited at a
    bounded section (section 4.6)."""
    n = len(columns)
    out = []
    for j in range(n):
        if j == 0:
            out.append(sub(columns[1], columns[0]))
        elif j == n - 1:
            out.append(sub(columns[n - 1], columns[n - 2]))
        else:
            t = scale(sub(columns[j + 1], columns[j - 1]), 0.5)
            if factors is not None and factors[j] is not None:
                t = tuple(x * f for x, f in zip(t, factors[j]))
            out.append(t)
    return out


def _interval(col, j, c):
    """Section 4.7's interval of a column's tangent at interior section j in coordinate c."""
    d0, d1 = col[j][c] - col[j - 1][c], col[j + 1][c] - col[j][c]
    if d0 * d1 <= 0:
        return 0.0, 0.0
    m = 3 * min(abs(d0), abs(d1))
    return (0.0, m) if d1 > 0 else (-m, 0.0)


def _clamp(v, lo, hi):
    return max(lo, min(hi, v))


def _knotwise(columns, tangents, j, groups):
    """Section 4.7 at interior section j: for each knot, its tangent settled first, then its offset's change.
    `groups` holds (knot keys, outgoing handle key or None, incoming handle key or None, symmetric)."""
    smooth = {key: scale(sub(col[j + 1], col[j - 1]), 0.5) for key, col in columns.items()}
    for knots, out, inc, symmetric in groups:
        kc = columns[knots[0]]
        if symmetric:
            tp, te = [], []
            for c in range(3):
                a_p, b_p = _interval(kc, j, c)
                a1, b1 = _interval(columns[out], j, c)
                a2, b2 = _interval(columns[inc], j, c)
                t = _clamp(smooth[knots[0]][c], max(a_p, (a1 + a2) / 2), min(b_p, (b1 + b2) / 2))
                e = _clamp(smooth[out][c] - smooth[knots[0]][c], max(a1 - t, t - b2), min(b1 - t, t - a2))
                tp.append(t)
                te.append(e)
            for key in knots:
                tangents[key][j] = tuple(tp)
            tangents[out][j] = tuple(t + e for t, e in zip(tp, te))
            tangents[inc][j] = tuple(t - e for t, e in zip(tp, te))
        else:
            for key in list(knots) + [h for h in (out, inc) if h is not None]:
                tangents[key][j] = tuple(_clamp(smooth[key][c], *_interval(columns[key], j, c)) for c in range(3))


class Loft:
    """The patches of one loft in its object's local frame, indexed by (section span, profile segment)."""

    def __init__(self, recipe):
        self.recipe = recipe
        self.sections = recipe["sections"]
        self.section_names = [s["name"] for s in self.sections]
        knots0 = self.sections[0]["profile"]["knots"]
        self.knot_names = [k["name"] for k in knots0]
        self.closed = self.sections[0]["profile"]["closure"] == "closed"
        joints = [k["joint"] for k in knots0]
        self.curves = []                      # [section][segment] -> 4 control points (x, y, z)
        for s in self.sections:
            pts = [(k["position_m"][0], k["position_m"][1], s["station_m"]) for k in s["profile"]["knots"]]
            self.curves.append(profile_segments(pts, joints, self.closed))
        self.removed = set()
        for o in recipe.get("openings", []):
            s0, s1 = self.section_names.index(o["first_section"]), self.section_names.index(o["last_section"])
            k0, k1 = self.knot_names.index(o["first_knot"]), self.knot_names.index(o["last_knot"])
            self.removed |= {(span, seg) for span in range(s0, s1) for seg in range(k0, k1)}
        self.patches = {}
        segments = len(self.curves[0])
        m = len(self.sections)
        self.section_joints = [s.get("joint", "smooth") for s in self.sections]
        factors = section_factors([[self.curves[s][seg][i] for s in range(m)]
                                   for seg in range(segments) for i in range(4)], self.section_joints)
        columns = {(seg, i): [self.curves[s][seg][i] for s in range(m)] for seg in range(segments) for i in range(4)}
        self.tangents = {key: _across(col, factors) for key, col in columns.items()}
        n = len(knots0)
        groups = []
        for k in range(n):
            knots = [key for key in ((k, 0) if k < segments else None,
                                     ((k - 1) % n, 3) if (k > 0 or self.closed) else None) if key is not None]
            out = (k, 1) if k < segments else None
            inc = ((k - 1) % n, 2) if (k > 0 or self.closed) else None
            groups.append((knots, out, inc, out is not None and inc is not None and joints[k] != "sharp"))
        for j in range(1, m - 1):
            if self.section_joints[j] == "knotwise":
                _knotwise(columns, self.tangents, j, groups)
        for j in (0, m - 1):
            if self.section_joints[j] == "square":
                for key in self.tangents:
                    t = self.tangents[key][j]
                    self.tangents[key][j] = (t[0], t[1], 0.0)
        for seg in range(segments):
            tangents = [self.tangents[(seg, i)] for i in range(4)]
            for span in range(m - 1):
                c0, c1 = self.curves[span][seg], self.curves[span + 1][seg]
                # net[i][j]: i along the profile (u), j across the sections (v)
                self.patches[(span, seg)] = [[c0[i], add(c0[i], scale(tangents[i][span], 1 / 3)),
                                              sub(c1[i], scale(tangents[i][span + 1], 1 / 3)), c1[i]]
                                             for i in range(4)]

    def present(self):
        return [(key, net) for key, net in sorted(self.patches.items()) if key not in self.removed]

    def knot_key(self, knot):
        k = self.knot_names.index(knot)
        return (k, 0) if k < len(self.curves[0]) else (k - 1, 3)

    def iso_knot(self, knot, first=None, last=None):
        """The iso-curve of a knot across the sections [first, last], as cubic pieces (local frame)."""
        k = self.knot_names.index(knot)
        seg, i = (k, 0) if k < len(self.curves[0]) else (k - 1, 3)
        s0 = 0 if first is None else self.section_names.index(first)
        s1 = len(self.sections) - 1 if last is None else self.section_names.index(last)
        return [tuple(self.patches[(span, seg)][i]) for span in range(s0, s1)]

    def section_curve(self, section, first_knot=None, last_knot=None):
        s = self.section_names.index(section)
        k0 = 0 if first_knot is None else self.knot_names.index(first_knot)
        k1 = len(self.curves[s]) if last_knot is None else self.knot_names.index(last_knot)
        return [self.curves[s][seg] for seg in range(k0, k1)]


def mirror_point(p, plane):
    q = list(p)
    q[{"yz": 0, "xz": 1, "xy": 2}[plane]] *= -1
    return tuple(q)


# -- placement ---------------------------------------------------------------------------------
def rotate(q, v):
    w, x, y, z = q
    # v' = v + 2w(r x v) + 2 r x (r x v)
    r = (x, y, z)
    c1 = (r[1] * v[2] - r[2] * v[1], r[2] * v[0] - r[0] * v[2], r[0] * v[1] - r[1] * v[0])
    c2 = (r[1] * c1[2] - r[2] * c1[1], r[2] * c1[0] - r[0] * c1[2], r[0] * c1[1] - r[1] * c1[0])
    return tuple(v[k] + 2 * w * c1[k] + 2 * c2[k] for k in range(3))


class Placed:
    """One parametric object of the sidecar: its loft, its mirror and its world placement."""

    def __init__(self, obj):
        self.path = obj["path"]
        g = obj["geometry"]
        self.mirror = g if g.get("operation") == "mirror" else None
        recipe = g["source"] if self.mirror else g
        if recipe.get("operation") != "loft":
            raise ValueError(f"{self.path}: only lofts and mirrored lofts are judged by this tool")
        self.loft = Loft(recipe)
        self.q = tuple(obj["placement"]["orientation_wxyz"])
        self.t = tuple(obj["placement"]["position_m"])

    def world(self, p):
        return add(rotate(self.q, p), self.t)

    def halves(self):
        yield "source", (lambda p: p)
        if self.mirror:
            plane = self.mirror["plane"]
            yield "mirror", (lambda p, plane=plane: mirror_point(p, plane))


# -- extremes by subdivision ---------------------------------------------------------------------
def _patch_split_u(net):
    left, right = [], []
    cols = [split(tuple(net[i][j] for i in range(4))) for j in range(4)]
    for i in range(4):
        left.append([cols[j][0][i] for j in range(4)])
        right.append([cols[j][1][i] for j in range(4)])
    return left, right


def _patch_split_v(net):
    halves = [split(tuple(net[i])) for i in range(4)]
    return [list(h[0]) for h in halves], [list(h[1]) for h in halves]


def patch_extreme(net, f, sign=1, best=None, depth=0):
    """max of sign*f(point) over a bicubic patch (f linear in the point), exact within EXACT."""
    corners = [net[0][0], net[0][3], net[3][0], net[3][3], bezier([bezier(net[i], 0.5) for i in range(4)], 0.5)]
    value = max(sign * f(p) for p in corners)
    best = value if best is None else max(best, value)
    hull = max(sign * f(p) for row in net for p in row)
    if hull - best <= EXACT or depth > 24:
        return max(best, value)
    a, b = _patch_split_u(net) if depth % 2 == 0 else _patch_split_v(net)
    best = patch_extreme(a, f, sign, best, depth + 1)
    return patch_extreme(b, f, sign, best, depth + 1)


def curve_points(pieces, samples=CURVE_SAMPLES):
    out = []
    for c in pieces:
        out += [bezier(c, k / samples) for k in range(samples + (1 if c is pieces[-1] else 0))]
    return out


def curve_extreme(pieces, f, sign=1):
    best = None
    stack = list(pieces)
    while stack:
        c = stack.pop()
        value = max(sign * f(c[0]), sign * f(c[3]), sign * f(bezier(c, 0.5)))
        best = value if best is None else max(best, value)
        if max(sign * f(p) for p in c) - best > EXACT:
            stack.extend(split(c))
    return best


# -- the rows ------------------------------------------------------------------------------------
AXIS = {"x": 0, "y": 1, "z": 2}


def judge_envelope(objects, decl):
    axes = {"length": "z", "width": "x", "height": "y", **decl.get("axes", {})}
    chosen = [o for o in objects if not decl.get("objects") or o.path in decl["objects"]]
    ext = {}
    for name in ("length", "width", "height"):
        a = AXIS[axes[name]]
        hi = max(patch_extreme([[o.world(h(p)) for p in row] for row in net], lambda p, a=a: p[a])
                 for o in chosen for _, h in o.halves() for _, net in o.loft.present())
        lo = -max(patch_extreme([[o.world(h(p)) for p in row] for row in net], lambda p, a=a: p[a], sign=-1)
                  for o in chosen for _, h in o.halves() for _, net in o.loft.present())
        ext[name] = (lo, hi)
    rows = []
    for key, name in (("overall_length_m", "length"), ("body_width_m", "width"), ("overall_height_m", "height")):
        if key in decl:
            lo, hi = ext[name]
            measured = hi - lo if name != "height" else hi
            rows.append(_row("E1", key, measured, decl[key]))
    if "ground_clearance_m" in decl:
        rows.append(_row("E1", "lowest_point_m", ext["height"][0], decl["ground_clearance_m"]))
    return {"extents_m": {k: {"min": v[0], "max": v[1]} for k, v in ext.items()}, "rows": rows}


def _row(row, name, measured, expected):
    departure = measured - expected
    return {"row": row, "name": name, "measured": measured, "expected": expected, "departure": departure,
            "tolerance": ROWS[row], "passed": abs(departure) <= ROWS[row]}


def judge_run(objects, run):
    obj = next(o for o in objects if o.path == run["object"])
    a = AXIS[run["axis"]]
    hs = [h for name, h in obj.halves() if name == run.get("half", "source")]
    if run.get("knot"):
        pieces = [tuple(obj.world(hs[0](p)) for p in c) for c in obj.loft.iso_knot(run["knot"], run.get("first_section"),
                                                                                       run.get("last_section"))]
        hi = curve_extreme(pieces, lambda p: p[a])
        lo = -curve_extreme(pieces, lambda p: p[a], sign=-1)
    else:
        nets = [[[obj.world(hs[0](p)) for p in row] for row in net] for _, net in obj.loft.present()]
        hi = max(patch_extreme(n, lambda p: p[a]) for n in nets)
        lo = -max(patch_extreme(n, lambda p: p[a], sign=-1) for n in nets)
    v, kind = run["value_m"], run["kind"]
    if kind == "level":
        departure = max(hi - v, v - lo)
    elif kind == "at_most":
        departure = hi - v
    else:
        departure = v - lo
    return {"row": "E2", "name": run["name"], "kind": kind, "value": v, "measured_min": lo, "measured_max": hi,
            "departure": departure, "tolerance": ROWS["E2"], "passed": departure <= ROWS["E2"]}


def judge_shared(objects, decl):
    a = next(o for o in objects if o.path == decl["a"]["object"])
    b = next(o for o in objects if o.path == decl["b"]["object"])
    worst = 0.0
    for (_, ha), (_, hb) in zip(a.halves(), b.halves()):
        pa = curve_points([tuple(a.world(ha(p)) for p in c) for c in a.loft.section_curve(decl["a"]["section"])])
        pb = curve_points([tuple(b.world(hb(p)) for p in c) for c in b.loft.section_curve(decl["b"]["section"])])
        if len(pa) != len(pb):
            return {"row": "B1", "name": decl["name"], "passed": False, "reason": "the boundaries have different segment counts"}
        worst = max(worst, max(norm(sub(p, q)) for p, q in zip(pa, pb)))
    return {"row": "B1", "name": decl["name"], "max_distance_m": worst, "tolerance": ROWS["B1"],
            "passed": worst <= ROWS["B1"]}


def judge_mirror(obj):
    plane, boundary = obj.mirror["plane"], obj.mirror["boundary"]
    a = AXIS[{"yz": "x", "xz": "y", "xy": "z"}[plane]]
    loft = obj.loft
    pieces = loft.iso_knot(boundary) if boundary in loft.knot_names else loft.section_curve(boundary)
    off_plane = max(abs(p[a]) for p in curve_points(pieces))
    reflected = max(norm(sub(mirror_point(mirror_point(p, plane), plane), p)) for p in curve_points(pieces))
    return [{"row": "B1", "name": f"{obj.path}: mirror boundary {boundary!r} lies in the plane", "max_distance_m": off_plane,
             "tolerance": ROWS["B1"], "passed": off_plane <= ROWS["B1"]},
            {"row": "S1", "name": f"{obj.path}: the reflected half is the reflection of the source half",
             "max_distance_m": reflected, "tolerance": ROWS["S1"], "passed": reflected <= ROWS["S1"],
             "note": "exact by representation: the reflected half is the source half with one coordinate negated"}]


def judge_arch(objects, arch):
    obj = next(o for o in objects if o.path == arch["object"])
    loft = obj.loft
    opening = next(o for o in loft.recipe["openings"] if o["name"] == arch["opening"])
    world = lambda p: obj.world(p)  # noqa: E731 - the source half carries the arch's own numbers
    top = [tuple(world(p) for p in c) for c in loft.iso_knot(opening["first_knot"], opening["first_section"],
                                                             opening["last_section"])]
    legs = [[tuple(world(p) for p in c) for c in loft.section_curve(opening[s], opening["first_knot"], opening["last_knot"])]
            for s in ("first_section", "last_section")]
    az, ay = arch["axle_m"]
    radius = arch["tire_radius_m"]
    side = lambda p: math.hypot(p[2] - az, p[1] - ay)  # noqa: E731 - the side plane (z, y)
    clearance = min(side(p) for pieces in [top] + legs for p in curve_points(pieces)) - radius
    crown_y = curve_extreme(top, lambda p: p[1])
    crown = max(curve_points(top), key=lambda p: p[1])
    centre_z = (legs[0][0][0][2] + legs[1][0][0][2]) / 2
    crown_clearance = crown_y - ay - radius
    rows = [
        {"row": "B2", "name": f"{arch['name']}: centre (leg midpoint) at the axle station", "measured": centre_z,
         "expected": az, "departure": centre_z - az, "tolerance": ROWS["B2"], "passed": abs(centre_z - az) <= ROWS["B2"]},
        {"row": "B2", "name": f"{arch['name']}: crown above the axle station", "measured": crown[2], "expected": az,
         "departure": crown[2] - az, "tolerance": ROWS["B2"], "passed": abs(crown[2] - az) <= ROWS["B2"]},
        {"row": "B2", "name": f"{arch['name']}: clearance at the crown", "measured": crown_clearance,
         "expected": arch["crown_clearance_m"], "departure": crown_clearance - arch["crown_clearance_m"],
         "tolerance": ROWS["B2"], "passed": abs(crown_clearance - arch["crown_clearance_m"]) <= ROWS["B2"]},
        {"row": "B2", "name": f"{arch['name']}: clearance everywhere at least its minimum", "measured": clearance,
         "expected": arch["minimum_clearance_m"], "departure": arch["minimum_clearance_m"] - clearance,
         "tolerance": 0.0, "passed": clearance >= arch["minimum_clearance_m"]},
    ]
    return rows


def judge_symmetry(objects, decl):
    a = AXIS[{"yz": "x", "xz": "y", "xy": "z"}[decl.get("plane", "yz")]]
    chosen = [o for o in objects if o.path in decl["objects"]]
    hi = max(patch_extreme([[o.world(h(p)) for p in row] for row in net], lambda p: p[a])
             for o in chosen for _, h in o.halves() for _, net in o.loft.present())
    lo = -max(patch_extreme([[o.world(h(p)) for p in row] for row in net], lambda p: p[a], sign=-1)
              for o in chosen for _, h in o.halves() for _, net in o.loft.present())
    return {"row": "S1", "name": "the body's extents about the centre plane", "max": hi, "min": lo,
            "departure": hi + lo, "tolerance": ROWS["S1"], "passed": abs(hi + lo) <= ROWS["S1"]}


# -- C280: the outline rows O1 and O2 ------------------------------------------------------------
def dbezier(c, t):
    s = 1 - t
    return add(add(scale(sub(c[1], c[0]), 3 * s * s), scale(sub(c[2], c[1]), 6 * s * t)), scale(sub(c[3], c[2]), 3 * t * t))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def patch_derivatives(net, u, v):
    """Su (along the profile) and Sv (across the sections) of a bicubic patch net[i][j]."""
    su = dbezier([bezier(net[i], v) for i in range(4)], u)
    sv = bezier([dbezier(net[i], v) for i in range(4)], u)
    return su, sv


def angle_deg(a, b):
    na, nb = norm(a), norm(b)
    c = max(-1.0, min(1.0, sum(x * y for x, y in zip(a, b)) / (na * nb)))
    return math.degrees(math.acos(c))


def judge_outline(objects, decl):
    """O1 and O2 in each loft's local frame (the profile coordinates x and y against the station z), on
    the source half: a reflected half has the same slopes with x negated."""
    rows, exclusions = [], []
    by_object = {}
    for region in decl["regions"]:
        by_object.setdefault(region["object"], []).append(region)
    for path, regions in by_object.items():
        obj = next(o for o in objects if o.path == path)
        loft = obj.loft
        names = loft.section_names
        z = [sec["station_m"] for sec in loft.sections]
        interior = names[1:-1]
        owner = {}
        for region in regions:
            for name in region["sections"]:
                owner.setdefault(name, []).append(region["name"])
        uncovered = [n for n in interior if len(owner.get(n, [])) != 1]
        rows.append({"row": "O1", "name": f"{path}: every interior section belongs to exactly one region",
                     "sections_not_covered_once": uncovered, "passed": not uncovered})
        square = {j for j in (0, len(names) - 1) if loft.section_joints[j] == "square"}
        listed = regions + [{"name": "(no region)", "sections": [n for n in interior if n not in owner]}]
        o1 = {r["name"]: [] for r in listed}
        o2 = {r["name"]: [] for r in listed}
        smallest1 = {r["name"]: None for r in listed}
        smallest2 = {r["name"]: None for r in listed}
        for knot in loft.knot_names:
            key = loft.knot_key(knot)
            col = [loft.curves[s][key[0]][key[1]] for s in range(len(names))]
            tangents = loft.tangents[key]
            for c, axis in ((0, "x"), (1, "y")):
                for j in range(1, len(names) - 1):
                    region = owner.get(names[j], ["(no region)"])[0]
                    d0, d1 = col[j][c] - col[j - 1][c], col[j + 1][c] - col[j][c]
                    if abs(d0) <= NO_CHANGE_M or abs(d1) <= NO_CHANGE_M or d0 * d1 < 0:
                        continue
                    ref = min(abs(d0) / (z[j] - z[j - 1]), abs(d1) / (z[j + 1] - z[j]))
                    t = tangents[j]
                    if t[2] == 0:
                        o1[region].append({"knot": knot, "axis": axis, "section": names[j], "ratio": None,
                                           "reason": "the station component of the tangent is zero"})
                        continue
                    ratio = (t[c] / t[2]) * math.copysign(1.0, d1) / ref
                    smallest1[region] = ratio if smallest1[region] is None else min(smallest1[region], ratio)
                    if ratio < ROWS["O1"]:
                        o1[region].append({"knot": knot, "axis": axis, "section": names[j], "ratio": ratio})
                for span in range(len(names) - 1):
                    d = col[span + 1][c] - col[span][c]
                    if abs(d) <= NO_CHANGE_M:
                        continue
                    inner = span + 1 if span + 1 < len(names) - 1 else span
                    region = owner.get(names[inner], ["(no region)"])[0]
                    piece = loft.patches[(span, key[0])][key[1]]
                    slopes = []
                    for k in range(SLOPE_SAMPLES + 1):
                        tt = k / SLOPE_SAMPLES
                        dv = dbezier(piece, tt)
                        if dv[2] == 0:
                            if (k == 0 and span in square) or (k == SLOPE_SAMPLES and span + 1 in square):
                                exclusions.append({"row": "O2", "object": path, "knot": knot, "axis": axis,
                                                   "span": f"{names[span]}-{names[span + 1]}", "parameter": tt,
                                                   "reason": "the square end's station derivative is zero by "
                                                             "construction; the closure is judged by G1 and G2"})
                                slopes.append(None)
                                continue
                            o2[region].append({"knot": knot, "axis": axis, "span": f"{names[span]}-{names[span + 1]}",
                                               "parameter": tt, "reason": "the station derivative is zero"})
                            slopes.append(None)
                            continue
                        slopes.append(dv[c] / dv[2])
                    defined = [v for v in slopes if v is not None]
                    ends = [abs(v) for v in (slopes[0], slopes[-1]) if v is not None]
                    bound = ROWS["O2"] * min(ends) if ends else 0.0
                    wrong_sign = [v for v in defined if v * d < 0]
                    low = min(abs(v) for v in defined) if defined else None
                    ratio = (low / min(ends)) if ends and min(ends) > 0 and low is not None else None
                    if ratio is not None:
                        smallest2[region] = ratio if smallest2[region] is None else min(smallest2[region], ratio)
                    if wrong_sign or (low is not None and low < bound):
                        o2[region].append({"knot": knot, "axis": axis, "span": f"{names[span]}-{names[span + 1]}",
                                           "smallest_slope": low, "end_slopes": [slopes[0], slopes[-1]],
                                           "ratio": ratio, "samples_against_the_chord": len(wrong_sign)})
        for region in listed:
            if region["name"] == "(no region)" and not region["sections"]:
                continue
            rows.append({"row": "O1", "name": f"{path}: {region['name']} ({', '.join(region['sections'])})",
                         "region": region["name"], "smallest_ratio": smallest1[region["name"]],
                         "failures": o1[region["name"]], "tolerance": ROWS["O1"], "passed": not o1[region["name"]]})
            rows.append({"row": "O2", "name": f"{path}: {region['name']}", "region": region["name"],
                         "smallest_ratio": smallest2[region["name"]], "failures": o2[region["name"]],
                         "tolerance": ROWS["O2"], "passed": not o2[region["name"]]})
    return rows, exclusions


# -- C280: the closure rows G1 and G2, and the closing span's absence of self-intersection ----------
def judge_closure(objects, closure):
    obj = next(o for o in objects if o.path == closure["object"])
    loft = obj.loft
    if not obj.mirror:
        return [{"row": "G1", "name": f"{closure['name']}: the loft is not mirrored", "passed": False}]
    plane = obj.mirror["plane"]
    a = AXIS[{"yz": "x", "xz": "y", "xy": "z"}[plane]]
    boundary = obj.mirror["boundary"]
    j = loft.section_names.index(closure["section"])
    last = len(loft.section_names) - 1
    if j not in (0, last):
        return [{"row": "G1", "name": f"{closure['name']}: {closure['section']!r} is not an end section", "passed": False}]
    rows = []
    knots = loft.sections[j]["profile"]["knots"]
    half = closure.get("half_gap_m")
    offsets = {k["name"]: k["position_m"][a] for k in knots}
    if half is None:
        rows.append({"row": "G1", "name": f"{closure['name']}: end knots at the declared half gap", "passed": False,
                     "reason": "the source declares no gap", "offsets_m": offsets})
    else:
        worst = max(abs(abs(v) - half) for name, v in offsets.items() if name != boundary)
        on_plane = abs(offsets[boundary]) if boundary in offsets else None
        rows.append({"row": "G1", "name": f"{closure['name']}: end knots at the declared half gap",
                     "half_gap_m": half, "gap_m": 2 * half, "largest_departure_m": worst,
                     "boundary_knot": boundary, "boundary_knot_off_plane_m": on_plane, "offsets_m": offsets,
                     "tolerance": ROWS["G1"],
                     "passed": worst <= ROWS["G1"] and 2 * half < GAP_BELOW_M
                     and (on_plane is None or on_plane <= ROWS["G1"])})
    span, v = (0, 0.0) if j == 0 else (last - 1, 1.0)
    worst, where, undefined, count = 0.0, None, [], 0
    by_segment = []
    for seg in range(len(loft.curves[0])):
        net = loft.patches[(span, seg)]
        seg_angles = []
        for k in range(CURVE_SAMPLES + 1):
            u = k / CURVE_SAMPLES
            su, sv = patch_derivatives(net, u, v)
            n = cross(su, sv)
            count += 1
            if norm(n) == 0.0:
                undefined.append({"segment": seg, "u": u})
                continue
            other = list(n)
            other[a] = -other[a]          # the reflected half, winding reversed
            ang = angle_deg(n, other)
            seg_angles.append(ang)
            if ang > worst:
                worst, where = ang, {"segment": loft.knot_names[seg], "u": u}
        if seg_angles:
            by_segment.append({"from": loft.knot_names[seg], "to": loft.knot_names[(seg + 1) % len(loft.knot_names)],
                               "smallest_deg": min(seg_angles), "largest_deg": max(seg_angles)})
    rows.append({"row": "G2", "name": f"{closure['name']}: limiting normals of the two halves along {closure['section']!r}",
                 "largest_angle_deg": worst, "at": where, "by_segment": by_segment, "points": count,
                 "undefined_normals": undefined,
                 "tolerance": ROWS["G2"], "passed": worst <= ROWS["G2"] and not undefined})
    outward = -1.0 if j == 0 else 1.0
    folded, signs, zeros = [], set(), 0
    q = loft.recipe["quality"]
    for seg in range(len(loft.curves[0])):
        net = loft.patches[(span, seg)]
        for i, row in enumerate(net):
            for c in range(3):
                steps = [row[k + 1][c] - row[k][c] for k in range(3)]
                if any(x * y < 0 for x in steps for y in steps):
                    folded.append({"segment": loft.knot_names[seg], "row": i, "axis": "xyz"[c]})
        for b in range(q["section_divisions"] + 1):
            for k in range(q["segment_divisions"] + 1):
                su, sv = patch_derivatives(net, k / q["segment_divisions"], b / q["section_divisions"])
                value = cross(su, sv)[2] * outward
                if value == 0.0:
                    zeros += 1
                else:
                    signs.add(value > 0)
    rows.append({"row": "SI", "name": f"{closure['name']}: no self-intersection in the closing span "
                                      f"{loft.section_names[span]}-{loft.section_names[span + 1]}",
                 "method": "every control-point column of the span monotone in each coordinate, and the normal's "
                           "outward component of one sign at every delivered vertex (declared by C280)",
                 "columns_not_monotone": folded, "outward_signs": sorted(signs), "zero_outward_components": zeros,
                 "note": "a zero outward component (the surface parallel to the station axis there) is listed and is "
                         "no reversal; a fold needs both signs",
                 "passed": not folded and len(signs) == 1})
    return rows


def check(sidecar: dict, declaration: dict) -> dict:
    if sidecar.get("contract") not in SIDECAR_CONTRACTS:
        raise ValueError(f"expected sidecar contract {' or '.join(SIDECAR_CONTRACTS)}")
    parametric = [o for o in sidecar["objects"] if (o.get("geometry") or {}).get("kind") == "parametric"]
    judged = [o for o in parametric if o["geometry"].get("operation") in ("loft", "mirror")]
    objects = [Placed(o) for o in judged]
    rows = []
    out = {"checker": "tools/parametric_shape_check.py", "program_revision": sidecar.get("program_revision"),
           "objects": [o.path for o in objects],
           "not_judged": [o["path"] for o in parametric if o not in judged]}
    if "envelope" in declaration:
        env = judge_envelope(objects, declaration["envelope"])
        out["extents_m"] = env["extents_m"]
        rows += env["rows"]
    rows += [judge_run(objects, r) for r in declaration.get("runs", [])]
    rows += [judge_shared(objects, s) for s in declaration.get("shared_boundaries", [])]
    for o in objects:
        if o.mirror:
            rows += judge_mirror(o)
    for arch in declaration.get("arches", []):
        rows += judge_arch(objects, arch)
    if "symmetry" in declaration:
        rows.append(judge_symmetry(objects, declaration["symmetry"]))
    if "outline" in declaration:
        outline, exclusions = judge_outline(objects, declaration["outline"])
        rows += outline
        out["exclusions"] = exclusions
    for closure in declaration.get("closures", []):
        rows += judge_closure(objects, closure)
    out["rows"] = rows
    out["passed"] = all(r["passed"] for r in rows)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("sidecar", type=Path)
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = check(json.loads(args.sidecar.read_text(encoding="utf-8")),
                   json.loads(args.declaration.read_text(encoding="utf-8")))
    text = json.dumps(result, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    for row in result["rows"]:
        print(row["row"], "pass" if row["passed"] else "FAIL", row["name"],
              {k: (round(v * 1000, 3) if isinstance(v, float) else v) for k, v in row.items()
               if k in ("departure", "max_distance_m", "largest_departure_m")},
              {k: v for k, v in row.items() if k in ("smallest_ratio", "largest_angle_deg")},
              [(f.get("knot"), f.get("axis"), f.get("section") or f.get("span")) for f in row.get("failures", [])][:12])
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
