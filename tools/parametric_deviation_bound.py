#!/usr/bin/env python3
"""Independent deviation bound for ``parametric-0.1`` meshes (C277, REQ-014, DEC-010).

Reads the semantic sidecar of an accepted revision (``ontokin.semantic-export/0.2``, ``/0.3`` with the
bounded joint of section 4.6, or ``/0.4`` with the knotwise and square section joints of section 4.7, C280;
any other contract is refused), derives each
region's Bézier control points with its own implementation of the specification's tangent rule
(docs/engineering/parametric-geometry/SPECIFICATION.md, section 4) and computes the analytic
bound of docs/engineering/parametric-geometry/DEVIATION-BOUND.md. Given the GLB, it also
measures, as an observation, the largest distance from points of the declared surface, evaluated
here, to the delivered triangles. A sampled maximum is never reported as the bound.

This file imports only the Python standard library: it shares no code with ``ontokin/``, and in
particular none with the product's tessellation.

    python3 tools/parametric_deviation_bound.py SIDECAR.json [--glb FILE.glb] [--output OUT.json]

Exit status 0 when every bound is at most the tolerance (1.0 mm) and every observation is at
most its bound; 1 otherwise; 2 for unreadable input.
"""
from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from pathlib import Path

TOLERANCE_M = 0.001          # tolerance T2 of C277's requirements
QUANTIZATION_M = 1e-6        # DEVIATION-BOUND.md, section 4
SIDECAR_CONTRACT = "ontokin.semantic-export/0.2"
SIDECAR_CONTRACTS = (SIDECAR_CONTRACT, "ontokin.semantic-export/0.3",   # 0.3 adds the bounded joint (C279)
                     "ontokin.semantic-export/0.4")                       # 0.4 adds knotwise and square (C280)
GLB_CONTRACT = "ontokin.parametric-glb/0.1"


# -- vector helpers -----------------------------------------------------------------------------
def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, s):
    return tuple(x * s for x in a)


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


# -- the specification's piecewise cubic rule (section 4.1), written independently -------------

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


def bezier_segments(points, joints, closed):
    """Return one list of four control points for each segment of a profile."""
    n = len(points)
    count = n if closed else n - 1

    def at(i):
        return points[i % n]

    def tangents(i):
        p = points[i]
        if not closed and i == 0:
            t = sub(at(1), p)
            return t, t
        if not closed and i == n - 1:
            t = sub(p, at(n - 2))
            return t, t
        if joints[i] == "sharp":
            return sub(p, at(i - 1)), sub(at(i + 1), p)
        t = scale(sub(at(i + 1), at(i - 1)), 0.5)
        if joints[i] == "bounded":
            t = limited(t, sub(p, at(i - 1)), sub(at(i + 1), p))
        return t, t

    segments = []
    for i in range(count):
        p0, p1 = points[i], at(i + 1)
        out0 = tangents(i)[1]
        in1 = tangents((i + 1) % n if closed else i + 1)[0]
        segments.append([p0, add(p0, scale(out0, 1 / 3)), sub(p1, scale(in1, 1 / 3)), p1])
    return segments


def second_bound(controls):
    """6 max |Δ²B| over a cubic control polygon."""
    return 6 * max(norm(add(sub(controls[k], scale(controls[k + 1], 2)), controls[k + 2])) for k in range(2))


def first_bound_x(controls):
    """3 max |Δx| over a cubic control polygon (bounds |x'|)."""
    return 3 * max(abs(controls[k + 1][0] - controls[k][0]) for k in range(3))


def bezier_point(c, t):
    s = 1 - t
    return add(add(scale(c[0], s * s * s), scale(c[1], 3 * s * s * t)),
               add(scale(c[2], 3 * s * t * t), scale(c[3], t * t * t)))


def profile_points(profile, z=None):
    pts = [tuple(k["position_m"][:2]) + ((z,) if z is not None else ()) for k in profile["knots"]]
    return pts, [k["joint"] for k in profile["knots"]], profile["closure"] == "closed"


# -- bounds -------------------------------------------------------------------------------------
def revolve_bound(recipe):
    pts, joints, closed = profile_points(recipe["profile"])
    q = recipe["quality"]
    ht, hth = 1 / q["segment_divisions"], 2 * math.pi / q["angular_steps"]
    worst = 0.0
    for c in bezier_segments(pts, joints, closed):
        mtt = second_bound(c)
        mthth = max(abs(p[0]) for p in c)
        mtth = first_bound_x(c)
        worst = max(worst, (mtt * ht * ht + 2 * mtth * ht * hth + mthth * hth * hth) / 8)
    return {recipe["name"]: worst}


def _section_controls(section):
    pts, joints, closed = profile_points(section["profile"], z=section["station_m"])
    return bezier_segments(pts, joints, closed)


def _across_tangents(columns, factors=None):
    """One-sided at the ends, central inside: the across-section rule of section 4.3; limited at a
    bounded section (section 4.6)."""
    s = len(columns)
    out = []
    for j in range(s):
        if j == 0:
            out.append(sub(columns[1], columns[0]))
        elif j == s - 1:
            out.append(sub(columns[s - 1], columns[s - 2]))
        else:
            t = scale(sub(columns[j + 1], columns[j - 1]), 0.5)
            if factors is not None and factors[j] is not None:
                t = tuple(x * f for x, f in zip(t, factors[j]))
            out.append(t)
    return out


def _station_interval(values, j):
    """Section 4.7, written independently: where a column's tangent may lie at interior section j in one
    coordinate. A local extreme or a level side allows only zero; otherwise up to three times the shorter
    neighbouring step, in the direction of the steps."""
    before, after = values[j] - values[j - 1], values[j + 1] - values[j]
    if before * after <= 0:
        return (0.0, 0.0)
    reach = 3 * min(abs(before), abs(after))
    return (0.0, reach) if after > 0 else (-reach, 0.0)


def _nearest(v, interval):
    return min(max(v, interval[0]), interval[1])


def loft_nets(recipe):
    """{(span, segment): net[i][j]}, i along the profile, j across the sections, for every cell that is
    present: section 4.3 with the bounded factors of 4.6 and the knotwise and square joints of 4.7."""
    sections = recipe["sections"]
    count = len(sections)
    controls = [_section_controls(s) for s in sections]          # [section][segment][4]
    knots = sections[0]["profile"]["knots"]
    closed = sections[0]["profile"]["closure"] == "closed"
    knot_names = [k["name"] for k in knots]
    section_names = [s["name"] for s in sections]
    joints = [s.get("joint", "smooth") for s in sections]
    removed = set()
    for o in recipe.get("openings", []):
        s0, s1 = section_names.index(o["first_section"]), section_names.index(o["last_section"])
        k0, k1 = knot_names.index(o["first_knot"]), knot_names.index(o["last_knot"])
        removed |= {(span, seg) for span in range(s0, s1) for seg in range(k0, k1)}
    segments = len(controls[0])
    column = {(seg, i): [controls[s][seg][i] for s in range(count)] for seg in range(segments) for i in range(4)}
    factors = section_factors(list(column.values()), joints)
    tangent = {key: _across_tangents(col, factors) for key, col in column.items()}
    for j in range(1, count - 1):
        if joints[j] != "knotwise":
            continue
        central = {key: tuple((col[j + 1][c] - col[j - 1][c]) / 2 for c in range(3)) for key, col in column.items()}
        for k, knot in enumerate(knots):
            own = [key for key in ((k, 0) if k < segments else None,
                                   ((k - 1) % len(knots), 3) if k > 0 or closed else None) if key]
            after = (k, 1) if k < segments else None
            before = ((k - 1) % len(knots), 2) if k > 0 or closed else None
            if after and before and knot["joint"] != "sharp":
                values_p, values_a, values_b = [], [], []
                for c in range(3):
                    ip = _station_interval([p[c] for p in column[own[0]]], j)
                    ia = _station_interval([p[c] for p in column[after]], j)
                    ib = _station_interval([p[c] for p in column[before]], j)
                    tp = _nearest(central[own[0]][c], (max(ip[0], (ia[0] + ib[0]) / 2), min(ip[1], (ia[1] + ib[1]) / 2)))
                    te = _nearest(central[after][c] - central[own[0]][c],
                                  (max(ia[0] - tp, tp - ib[1]), min(ia[1] - tp, tp - ib[0])))
                    values_p.append(tp)
                    values_a.append(tp + te)
                    values_b.append(tp - te)
                for key in own:
                    tangent[key][j] = tuple(values_p)
                tangent[after][j] = tuple(values_a)
                tangent[before][j] = tuple(values_b)
            else:
                for key in own + [h for h in (after, before) if h]:
                    tangent[key][j] = tuple(_nearest(central[key][c], _station_interval([p[c] for p in column[key]], j))
                                            for c in range(3))
    for j in (0, count - 1):
        if joints[j] == "square":
            for key in tangent:
                tangent[key][j] = (tangent[key][j][0], tangent[key][j][1], 0.0)
    nets = {}
    for seg in range(segments):
        for span in range(count - 1):
            if (span, seg) in removed:
                continue
            nets[(span, seg)] = [[controls[span][seg][i], add(controls[span][seg][i], scale(tangent[(seg, i)][span], 1 / 3)),
                                  sub(controls[span + 1][seg][i], scale(tangent[(seg, i)][span + 1], 1 / 3)),
                                  controls[span + 1][seg][i]] for i in range(4)]
    return controls, nets


def loft_bounds(recipe, name=None):
    name = name or recipe["name"]
    q = recipe["quality"]
    hu, hv = 1 / q["segment_divisions"], 1 / q["section_divisions"]
    sections = recipe["sections"]
    controls, nets = loft_nets(recipe)
    worst = 0.0
    for net in nets.values():
        muu = 6 * max(norm(add(sub(net[i + 2][j], scale(net[i + 1][j], 2)), net[i][j]))
                      for i in range(2) for j in range(4))
        mvv = 6 * max(norm(add(sub(net[i][j + 2], scale(net[i][j + 1], 2)), net[i][j]))
                      for i in range(4) for j in range(2))
        muv = 9 * max(norm(add(sub(sub(net[i + 1][j + 1], net[i + 1][j]), net[i][j + 1]), net[i][j]))
                      for i in range(3) for j in range(3))
        worst = max(worst, (muu * hu * hu + 2 * muv * hu * hv + mvv * hv * hv) / 8)
    bounds = {name: worst}
    caps = recipe.get("caps", "none")
    for which, index in (("first", 0), ("last", len(sections) - 1)):
        if caps in (which, "both"):
            chord = max(second_bound(c) for c in controls[index]) * hu * hu / 8
            bounds[f"{name}:cap-{which}"] = chord
    return bounds


def region_bounds(geometry):
    """Bounds without the quantization term, keyed by region name."""
    op = geometry["operation"]
    if op == "revolve":
        return revolve_bound(geometry)
    if op == "loft":
        return loft_bounds(geometry)
    if op == "mirror":
        inner = loft_bounds(geometry["source"])
        out = {}
        for region, value in inner.items():
            out[region] = value
            out[region + ":mirror"] = value
        return out
    raise ValueError(f"unknown operation {op!r}")


def stated_bounds(sidecar):
    if sidecar.get("contract") not in SIDECAR_CONTRACTS:
        raise ValueError(f"expected sidecar contract {' or '.join(SIDECAR_CONTRACTS)}")
    result = {}
    for obj in sidecar["objects"]:
        geometry = obj.get("geometry") or {}
        if geometry.get("kind") != "parametric":
            continue
        for region, value in region_bounds(geometry).items():
            result[(obj["path"], region)] = value + QUANTIZATION_M
    return result


# -- surface evaluation for the observation (own code) -------------------------------------------
def revolve_samples(recipe, per_cell=2):
    pts, joints, closed = profile_points(recipe["profile"])
    q = recipe["quality"]
    n_t, n_th = q["segment_divisions"] * per_cell, q["angular_steps"] * per_cell
    out = []
    for c in bezier_segments(pts, joints, closed):
        for a in range(n_t):
            x, y = bezier_point(c, (a + 0.5) / n_t)
            for b in range(n_th):
                th = 2 * math.pi * (b + 0.5) / n_th
                out.append((x * math.cos(th), y, -x * math.sin(th)))
    return out


def loft_samples(recipe, per_cell=2):
    q = recipe["quality"]
    _, nets = loft_nets(recipe)
    n_u, n_v = q["segment_divisions"] * per_cell, q["section_divisions"] * per_cell
    out = []
    for seg_span, net in sorted(nets.items(), key=lambda item: (item[0][1], item[0][0])):
        for a in range(n_u):
            u = (a + 0.5) / n_u
            column = [bezier_point([net[i][j] for i in range(4)], u) for j in range(4)]
            for b in range(n_v):
                out.append(bezier_point(column, (b + 0.5) / n_v))
    return out


def mirror_point(p, plane):
    axis = {"yz": 0, "xz": 1, "xy": 2}[plane]
    q = list(p)
    q[axis] = -q[axis]
    return tuple(q)


# -- GLB reading (own code) ---------------------------------------------------------------------
def read_glb(data: bytes):
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2 or length != len(data):
        raise ValueError("not a glTF 2.0 GLB")
    offset, document, binary = 12, None, b""
    while offset < len(data):
        chunk_length, chunk_type = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8: offset + 8 + chunk_length]
        if chunk_type == 0x4E4F534A:
            document = json.loads(chunk.decode("utf-8"))
        elif chunk_type == 0x004E4942:
            binary = chunk
        offset += 8 + chunk_length
    return document, binary


def accessor(document, binary, index):
    acc = document["accessors"][index]
    view = document["bufferViews"][acc["bufferView"]]
    base = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    width = {"SCALAR": 1, "VEC3": 3}[acc["type"]]
    fmt = {5126: "f", 5125: "I"}[acc["componentType"]]
    size = 4 * width
    stride = view.get("byteStride", size)
    return [struct.unpack_from("<" + fmt * width, binary, base + k * stride) for k in range(acc["count"])]


def region_triangles(document, binary):
    """Map (object path, region) to its triangles in object-local coordinates."""
    out = {}
    regions = document["extras"]["ontokin"]["objects"]
    for entry in regions:
        node = next(n for n in document["nodes"] if n.get("name") == entry["path"])
        mesh = document["meshes"][node["mesh"]]
        for region in entry["regions"]:
            primitive = mesh["primitives"][region["primitive"]]
            positions = accessor(document, binary, primitive["attributes"]["POSITION"])
            indices = [i[0] for i in accessor(document, binary, primitive["indices"])]
            out[(entry["path"], region["name"])] = [
                (positions[indices[k]], positions[indices[k + 1]], positions[indices[k + 2]])
                for k in range(0, len(indices), 3)]
    return out


def closest_on_triangle(p, a, b, c):
    """Ericson, Real-Time Collision Detection, section 5.1.5."""
    ab, ac, ap = sub(b, a), sub(c, a), sub(p, a)
    d1, d2 = dot(ab, ap), dot(ac, ap)
    if d1 <= 0 and d2 <= 0:
        return a
    bp = sub(p, b)
    d3, d4 = dot(ab, bp), dot(ac, bp)
    if d3 >= 0 and d4 <= d3:
        return b
    vc = d1 * d4 - d3 * d2
    if vc <= 0 and d1 >= 0 and d3 <= 0:
        return add(a, scale(ab, d1 / (d1 - d3)))
    cp = sub(p, c)
    d5, d6 = dot(ab, cp), dot(ac, cp)
    if d6 >= 0 and d5 <= d6:
        return c
    vb = d5 * d2 - d1 * d6
    if vb <= 0 and d2 >= 0 and d6 <= 0:
        return add(a, scale(ac, d2 / (d2 - d6)))
    va = d3 * d6 - d5 * d4
    if va <= 0 and (d4 - d3) >= 0 and (d5 - d6) >= 0:
        return add(b, scale(sub(c, b), (d4 - d3) / ((d4 - d3) + (d5 - d6))))
    denom = 1 / (va + vb + vc)
    return add(a, add(scale(ab, vb * denom), scale(ac, vc * denom)))


def nearest_distance(samples, triangles, cell=0.005):
    """Largest distance from a sample to the nearest triangle, by a uniform grid of cell metres."""
    grid = {}
    for tri in triangles:
        lo = [min(v[k] for v in tri) for k in range(3)]
        hi = [max(v[k] for v in tri) for k in range(3)]
        for i in range(math.floor(lo[0] / cell), math.floor(hi[0] / cell) + 1):
            for j in range(math.floor(lo[1] / cell), math.floor(hi[1] / cell) + 1):
                for k in range(math.floor(lo[2] / cell), math.floor(hi[2] / cell) + 1):
                    grid.setdefault((i, j, k), []).append(tri)
    worst = 0.0
    for p in samples:
        key = tuple(math.floor(p[k] / cell) for k in range(3))
        best = math.inf
        for radius in range(0, 4):
            for di in range(-radius, radius + 1):
                for dj in range(-radius, radius + 1):
                    for dk in range(-radius, radius + 1):
                        if max(abs(di), abs(dj), abs(dk)) != radius:
                            continue
                        for tri in grid.get((key[0] + di, key[1] + dj, key[2] + dk), ()):
                            best = min(best, norm(sub(p, closest_on_triangle(p, *tri))))
            if best <= radius * cell:
                break
        worst = max(worst, best)
    return worst


def observations(sidecar, document, binary):
    triangles = region_triangles(document, binary)
    out = {}
    for obj in sidecar["objects"]:
        g = obj.get("geometry") or {}
        if g.get("kind") != "parametric":
            continue
        if g["operation"] == "revolve":
            out[(obj["path"], g["name"])] = nearest_distance(revolve_samples(g), triangles[(obj["path"], g["name"])])
        else:
            loft = g if g["operation"] == "loft" else g["source"]
            samples = loft_samples(loft)
            out[(obj["path"], loft["name"])] = nearest_distance(samples, triangles[(obj["path"], loft["name"])])
            if g["operation"] == "mirror":
                mirrored = [mirror_point(p, g["plane"]) for p in samples]
                out[(obj["path"], loft["name"] + ":mirror")] = nearest_distance(
                    mirrored, triangles[(obj["path"], loft["name"] + ":mirror")])
    return out


def judge(sidecar, glb=None):
    bounds = stated_bounds(sidecar)
    observed = {}
    if glb is not None:
        document, binary = read_glb(glb)
        if document.get("extras", {}).get("ontokin", {}).get("contract") != GLB_CONTRACT:
            raise ValueError(f"expected GLB contract {GLB_CONTRACT}")
        observed = observations(sidecar, document, binary)
    rows = []
    passed = True
    for (path, region), bound in sorted(bounds.items()):
        row = {"object": path, "region": region, "bound_m": bound, "tolerance_m": TOLERANCE_M,
               "bound_within_tolerance": bound <= TOLERANCE_M}
        passed &= row["bound_within_tolerance"]
        if (path, region) in observed:
            row["observed_max_m"] = observed[(path, region)]
            row["observation_within_bound"] = observed[(path, region)] <= bound
            passed &= row["observation_within_bound"]
        rows.append(row)
    return {"checker": "tools/parametric_deviation_bound.py", "sidecar_contract": sidecar.get("contract"),
            "quantization_term_m": QUANTIZATION_M, "regions": rows, "passed": passed}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("sidecar", type=Path)
    parser.add_argument("--glb", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        sidecar = json.loads(args.sidecar.read_text(encoding="utf-8"))
        glb = args.glb.read_bytes() if args.glb else None
        result = judge(sidecar, glb)
    except (OSError, ValueError, KeyError) as error:
        print(f"unreadable input: {error}", file=sys.stderr)
        return 2
    text = json.dumps(result, indent=1, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
