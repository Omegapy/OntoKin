"""The backend boundary of the parametric representation and its native implementation.

A backend turns one evaluated, validated recipe (``recipe.py``) and its declared quality into a
``ParametricMesh``: indexed triangles in named regions, the named curves that the specification
requires (boundaries, openings, sharp edges, seams, shared boundaries) and the stated deviation
bound of each region (DEVIATION-BOUND.md). ``tessellate`` is the one entry point; a later
backend replaces ``BACKEND`` without changing what a source means (ENTRY-BOUNDARY.md).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from . import QUANTIZATION_TERM_M, ParametricError
from .curves import apply_section_joints, section_factors, across, add, cross, derivative, first_bound_x, norm, point, scale, second_bound, segments, signed_area, sub


@dataclass
class Region:
    name: str
    material: dict
    double_sided: bool
    positions: list = field(default_factory=list)
    normals: list = field(default_factory=list)
    triangles: list = field(default_factory=list)
    bound_m: float = 0.0

    def vertex(self, position, normal) -> int:
        self.positions.append(position)
        self.normals.append(normal)
        return len(self.positions) - 1


@dataclass
class Curve:
    """A named curve of the mesh: the vertices of each region that lie on it."""
    name: str
    kind: str              # boundary | opening | sharp_edge | seam | shared_boundary
    vertices: dict = field(default_factory=dict)   # region name -> list of vertex indices
    join: str | None = None

    def add(self, region: str, indices) -> None:
        self.vertices.setdefault(region, []).extend(indices)


@dataclass
class ParametricMesh:
    name: str
    operation: str
    declared_kind: str
    quality: dict
    regions: list
    curves: list
    euler_expected: int | None = None
    profile_check: dict | None = None

    @property
    def triangle_count(self) -> int:
        return sum(len(r.triangles) for r in self.regions)

    @property
    def vertex_count(self) -> int:
        return sum(len(r.positions) for r in self.regions)


def _unit(v, what):
    length = norm(v)
    if not length > 1e-300:
        raise ParametricError("OKL-E-PARAMETRIC-VALIDITY", f"The surface normal of {what} is undefined "
                              "(the surface is degenerate there).", where=what)
    return scale(v, 1 / length)


def _profile(recipe_profile):
    points = [tuple(k["position_m"]) for k in recipe_profile["knots"]]
    joints = [k["joint"] for k in recipe_profile["knots"]]
    return points, joints, recipe_profile["closure"] == "closed"


class NativeBackend:
    name = "native-0.1"

    def tessellate(self, recipe: dict, charge=None) -> ParametricMesh:
        charge = charge or (lambda amount: None)
        operation = recipe["operation"]
        if operation == "revolve":
            return self._revolve(recipe, charge)
        if operation == "loft":
            return self._loft(recipe, charge)
        if operation == "mirror":
            return self._mirror(recipe, charge)
        raise ParametricError("OKL-E-PARAMETRIC-VALIDITY", f"Unknown operation {operation!r}.")

    # -- revolution ----------------------------------------------------------------------------
    def _revolve(self, recipe, charge):
        points, joints, closed = _profile(recipe["profile"])
        controls = segments(points, joints, closed)
        steps = recipe["quality"]["angular_steps"]
        n = recipe["quality"]["segment_divisions"]
        name = recipe["name"]
        sign = (-1.0 if signed_area(points) > 0 else 1.0) if closed else 1.0
        # Every region of a declared open surface is double-sided (SPECIFICATION section 8).
        region = Region(name, recipe["material"], double_sided=recipe["declared_kind"] == "open_surface")
        trig = [(math.cos(2 * math.pi * b / steps), math.sin(2 * math.pi * b / steps)) for b in range(steps)]
        trig.append(trig[0])                    # the seam reuses the first column's values
        ht, hth = 1 / n, 2 * math.pi / steps
        curves = {}
        seam = Curve(f"{name}:seam", "seam")
        rows_of = []                            # per segment: list of row start indices
        bound = 0.0
        for k, c in enumerate(controls):
            mtt, mthth, mtth = second_bound(c), max(abs(p[0]) for p in c), first_bound_x(c)
            bound = max(bound, (mtt * ht * ht + 2 * mtth * ht * hth + mthth * hth * hth) / 8)
            rows = []
            for a in range(n + 1):
                t = a / n
                x, y = point(c, t)
                dx, dy = derivative(c, t)
                start = len(region.positions)
                for b in range(steps + 1):
                    cos, sin = trig[b]
                    position = (x * cos, y, -x * sin)
                    s_t = (dx * cos, dy, -dx * sin)
                    s_th = (-x * sin, 0.0, -x * cos)
                    region.vertex(position, scale(_unit(cross(s_t, s_th), f"{name} segment {k}"), sign))
                charge(steps + 1)
                rows.append(start)
                seam.add(name, [start, start + steps])
            for a in range(n):
                for b in range(steps):
                    v00, v01 = rows[a] + b, rows[a] + b + 1
                    v10, v11 = rows[a + 1] + b, rows[a + 1] + b + 1
                    if sign > 0:
                        region.triangles += [(v00, v10, v11), (v00, v11, v01)]
                    else:
                        region.triangles += [(v00, v11, v10), (v00, v01, v11)]
                charge(2 * steps)
            rows_of.append(rows)
        region.bound_m = bound + QUANTIZATION_TERM_M
        width = steps + 1
        knots = recipe["profile"]["knots"]
        for i, knot in enumerate(knots):
            ends = []
            if i > 0 or closed:
                previous = rows_of[(i - 1) % len(rows_of)]
                ends.append(previous[-1])
            if i < len(rows_of):
                ends.append(rows_of[i][0])
            indices = [r + b for r in ends for b in range(width)]
            if not closed and i in (0, len(knots) - 1):
                curves[knot["name"]] = Curve(knot["name"], "boundary")
                curves[knot["name"]].add(name, indices)
            elif knot["joint"] == "sharp":
                curves[knot["name"]] = Curve(knot["name"], "sharp_edge")
                curves[knot["name"]].add(name, indices)
        mesh = ParametricMesh(name, "revolve", recipe["declared_kind"], dict(recipe["quality"]), [region],
                              list(curves.values()) + [seam], euler_expected=0 if closed else None)
        if closed:
            mesh.profile_check = {"controls": controls, "divisions": n,
                                  "chord_bound_m": max(second_bound(c) for c in controls) * ht * ht / 8}
        return mesh

    # -- loft ----------------------------------------------------------------------------------
    def _loft(self, recipe, charge, region_name=None):
        name = region_name or recipe["name"]
        sections = recipe["sections"]
        nu = recipe["quality"]["segment_divisions"]
        nv = recipe["quality"]["section_divisions"]
        hu, hv = 1 / nu, 1 / nv
        profiles = [_profile(s["profile"]) for s in sections]
        closed = profiles[0][2]
        sign = (1.0 if signed_area(profiles[0][0]) > 0 else -1.0) if closed else 1.0
        controls = [segments([(p[0], p[1], s["station_m"]) for p in pts], joints, closed)
                    for (pts, joints, _), s in zip(profiles, sections)]       # [section][segment][4]
        seg_count = len(controls[0])
        span_count = len(sections) - 1
        knot_names = [k["name"] for k in sections[0]["profile"]["knots"]]
        joints = profiles[0][1]
        section_names = [s["name"] for s in sections]
        removed = set()
        for o in recipe.get("openings", []):
            s0, s1 = section_names.index(o["first_section"]), section_names.index(o["last_section"])
            k0, k1 = knot_names.index(o["first_knot"]), knot_names.index(o["last_knot"])
            removed |= {(span, seg) for span in range(s0, s1) for seg in range(k0, k1)}
        columns = [[controls[s][seg][i] for s in range(len(sections))] for seg in range(seg_count) for i in range(4)]
        factors = section_factors(columns, lambda j: sections[j].get("joint", "smooth"))
        tangents = [[across([controls[s][seg][i] for s in range(len(sections))], factors) for i in range(4)]
                    for seg in range(seg_count)]                              # [segment][i][section]
        apply_section_joints(controls, tangents, [s.get("joint", "smooth") for s in sections], joints, closed)
        # Every region of a declared open surface is double-sided, a capped loft with an opening
        # included (review 2, M3; SPECIFICATION section 8).
        region = Region(name, recipe["material"], double_sided=recipe["declared_kind"] == "open_surface")
        blocks = {}                                                           # (span, seg) -> row starts
        bound = 0.0
        for seg in range(seg_count):
            for span in range(span_count):
                if (span, seg) in removed:
                    continue
                net = [[controls[span][seg][i], add(controls[span][seg][i], scale(tangents[seg][i][span], 1 / 3)),
                        sub(controls[span + 1][seg][i], scale(tangents[seg][i][span + 1], 1 / 3)),
                        controls[span + 1][seg][i]] for i in range(4)]
                muu = 6 * max(norm(add(sub(net[i + 2][j], scale(net[i + 1][j], 2)), net[i][j]))
                              for i in range(2) for j in range(4))
                mvv = 6 * max(norm(add(sub(net[i][j + 2], scale(net[i][j + 1], 2)), net[i][j]))
                              for i in range(4) for j in range(2))
                muv = 9 * max(norm(add(sub(sub(net[i + 1][j + 1], net[i + 1][j]), net[i][j + 1]), net[i][j]))
                              for i in range(3) for j in range(3))
                bound = max(bound, (muu * hu * hu + 2 * muv * hu * hv + mvv * hv * hv) / 8)
                rows = []
                for a in range(nu + 1):
                    u = a / nu
                    columns = [point([net[i][j] for i in range(4)], u) for j in range(4)]
                    du_columns = [derivative([net[i][j] for i in range(4)], u) for j in range(4)]
                    start = len(region.positions)
                    for b in range(nv + 1):
                        v = b / nv
                        position = point(columns, v)
                        s_u = point(du_columns, v)
                        s_v = derivative(columns, v)
                        region.vertex(position, scale(_unit(cross(s_u, s_v), f"{name} patch {span},{seg}"), sign))
                    charge(nv + 1)
                    rows.append(start)
                for a in range(nu):
                    for b in range(nv):
                        v00, v01 = rows[a] + b, rows[a] + b + 1
                        v10, v11 = rows[a + 1] + b, rows[a + 1] + b + 1
                        if sign > 0:
                            region.triangles += [(v00, v10, v11), (v00, v11, v01)]
                        else:
                            region.triangles += [(v00, v11, v10), (v00, v01, v11)]
                    charge(2 * nv)
                blocks[(span, seg)] = rows
        region.bound_m = bound + QUANTIZATION_TERM_M

        def u_line(span, seg, a):       # vertices of one u-row of a patch: fixed u, all v
            return [blocks[(span, seg)][a] + b for b in range(nv + 1)]

        def v_line(span, seg, b):       # fixed v, all u
            return [blocks[(span, seg)][a] + b for a in range(nu + 1)]

        curves = []
        caps = recipe["caps"]
        for which, index, span, b in (("first", 0, 0, 0), ("last", span_count, span_count - 1, nv)):
            if caps in (which, "both"):
                continue
            curve = Curve(section_names[index], "boundary")
            for seg in range(seg_count):
                curve.add(name, v_line(span, seg, b))
            curves.append(curve)
        if closed:
            # The seam pairs the first segment's row at u = 0 with the last segment's row at u = 1, over the
            # section spans where both patches exist. Where an opening that begins at the first knot removed
            # the first segment's patch, the iso-curve is a free boundary: the opening's curve NAME:first_knot
            # (SPECIFICATION section 4.3, C283).
            seam = Curve(f"{name}:seam", "seam")
            for span in range(span_count):
                if (span, 0) in blocks and (span, seg_count - 1) in blocks:
                    seam.add(name, u_line(span, 0, 0) + u_line(span, seg_count - 1, nu))
            curves.append(seam)
        else:
            for knot_index, seg, a in ((0, 0, 0), (len(knot_names) - 1, seg_count - 1, nu)):
                curve = Curve(knot_names[knot_index], "boundary")
                for span in range(span_count):
                    curve.add(name, u_line(span, seg, a))
                curves.append(curve)
        for i, joint in enumerate(joints):
            inner = 0 < i < len(knot_names) - 1 or closed
            if joint != "sharp" or not inner:
                continue
            curve = Curve(knot_names[i], "sharp_edge")
            for span in range(span_count):
                if (span, (i - 1) % seg_count) in blocks:
                    curve.add(name, u_line(span, (i - 1) % seg_count, nu))
                if (span, i % seg_count) in blocks:
                    curve.add(name, u_line(span, i % seg_count, 0))
            curves.append(curve)
        for o in recipe.get("openings", []):
            s0, s1 = section_names.index(o["first_section"]), section_names.index(o["last_section"])
            k0, k1 = knot_names.index(o["first_knot"]), knot_names.index(o["last_knot"])
            for label, cells, line in (
                    (o["first_section"], [(s0 - 1, seg) for seg in range(k0, k1)], lambda sp, sg: v_line(sp, sg, nv)),
                    (o["last_section"], [(s1, seg) for seg in range(k0, k1)], lambda sp, sg: v_line(sp, sg, 0)),
                    (o["first_knot"], [(span, (k0 - 1) % seg_count) for span in range(s0, s1)], lambda sp, sg: u_line(sp, sg, nu)),
                    (o["last_knot"], [(span, k1) for span in range(s0, s1)], lambda sp, sg: u_line(sp, sg, 0))):
                curve = Curve(f"{o['name']}:{label}", "opening")
                for sp, sg in cells:
                    curve.add(name, line(sp, sg))
                curves.append(curve)
        regions = [region]
        for which, index, span, b, direction in (("first", 0, 0, 0, -1.0), ("last", span_count, span_count - 1, nv, 1.0)):
            if caps not in (which, "both"):
                continue
            boundary = []
            for seg in range(seg_count):
                line = v_line(span, seg, b)
                boundary += line if seg == 0 else line[1:]
            boundary = boundary[:-1]            # the closing vertex repeats the first position
            positions = [region.positions[i] for i in boundary]
            cap = Region(f"{name}:cap-{which}", recipe["material"],
                         double_sided=recipe["declared_kind"] == "open_surface")
            center = scale(tuple(sum(p[k] for p in positions) for k in range(3)), 1 / len(positions))
            normal = (0.0, 0.0, direction)
            c = cap.vertex(center, normal)
            ring = [cap.vertex(p, normal) for p in positions]
            charge(len(ring) + 1)
            turns = [cross(sub(positions[k], center), sub(positions[(k + 1) % len(positions)], center))[2]
                     for k in range(len(positions))]
            if not (all(t > 0 for t in turns) or all(t < 0 for t in turns)):
                raise ParametricError("OKL-E-PARAMETRIC-VALIDITY", f"The {which} cap of '{name}' needs a section that is "
                                      "star-shaped with respect to its centroid.", region=cap.name)
            ccw = turns[0] > 0
            for k in range(len(ring)):
                a, b2 = ring[k], ring[(k + 1) % len(ring)]
                cap.triangles.append((c, a, b2) if ccw == (direction > 0) else (c, b2, a))
            charge(len(ring))
            cap_controls = controls[index]
            cap.bound_m = max(second_bound(cc) for cc in cap_controls) * hu * hu / 8 + QUANTIZATION_TERM_M
            shared = Curve(section_names[index], "shared_boundary")
            shared.add(name, boundary)
            shared.add(cap.name, ring)
            curves.append(shared)
            regions.append(cap)
        euler = 2 if recipe["declared_kind"] == "closed_solid" else None
        return ParametricMesh(recipe["name"], "loft", recipe["declared_kind"], dict(recipe["quality"]), regions,
                              curves, euler_expected=euler)

    # -- mirror --------------------------------------------------------------------------------
    def _mirror(self, recipe, charge):
        inner = self._loft(recipe["source"], charge)
        axis = {"yz": 0, "xz": 1, "xy": 2}[recipe["plane"]]

        def reflect(v):
            w = list(v)
            w[axis] = -w[axis] + 0.0        # + 0.0 keeps an in-plane coordinate at +0.0
            return tuple(c + 0.0 for c in w)

        regions = list(inner.regions)
        for r in inner.regions:
            m = Region(r.name + ":mirror", r.material, r.double_sided, bound_m=r.bound_m)
            m.positions = [reflect(p) for p in r.positions]
            m.normals = [reflect(n) for n in r.normals]
            m.triangles = [(a, c, b) for a, b, c in r.triangles]
            charge(len(m.positions) + len(m.triangles))
            regions.append(m)
        curves = []
        for curve in inner.curves:
            if curve.name == recipe["boundary"] and curve.kind == "boundary":
                shared = Curve(curve.name, "shared_boundary", join=recipe["join"])
                for region, indices in curve.vertices.items():
                    shared.add(region, indices)
                    shared.add(region + ":mirror", indices)
                curves.append(shared)
                continue
            twin = Curve(curve.name + ":mirror", curve.kind, join=curve.join)
            for region, indices in curve.vertices.items():
                twin.add(region + ":mirror", indices)
            curves += [curve, twin]
        return ParametricMesh(recipe["name"], "mirror", "open_surface", dict(recipe["source"]["quality"]), regions, curves)


BACKEND = NativeBackend()


def tessellate(recipe: dict, charge=None) -> ParametricMesh:
    """The one boundary through which geometry code reaches a backend."""
    return BACKEND.tessellate(recipe, charge)
