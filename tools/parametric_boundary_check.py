#!/usr/bin/env python3
"""Independent check of declared boundaries on a delivered ``ontokin.parametric-glb/0.1`` file (C283, REQ-009, DEC-007).

A scene's parts may leave an opening where two of them should meet. This check reads the delivered GLB and a
declaration of boundaries, and reports for each declared boundary the widest opening that the delivered parts leave
there. It names no object of any project: the declaration says which curves to read.

The declaration (JSON)::

    {"schema": "ontokin.boundary-declaration/1",
     "threshold_m": 0.00001,
     "boundaries": [
        {"name": "...", "intent": "closed" | "open",
         "object": "<node path, as the GLB's extras.ontokin.objects[].path>",
         "curve": "<curve name, as the object's extras curves[].name>",
         "within": {"axis": "x" | "y" | "z", "min": <m>, "max": <m>}      (optional, world coordinates)
        }, ...]}

For each boundary:

1. The curve's edges are the triangle edges of the curve's region whose two ends are both vertices of the curve.
   An edge is kept when its midpoint lies ``within`` the stated range (world coordinates, after the nodes'
   translations, rotations and scales).
2. Each kept edge is sampled at a quarter, a half and three quarters of its length.
3. A sample's opening is its distance to the nearest delivered triangle of any **other** region of the scene (the
   region that carries the curve is left out, since the sample lies on it). A sample with no other triangle within
   ``search_radius_m`` (default 5 mm) has an opening of at least that radius and is reported so.
4. The boundary's opening is the largest of its samples' openings. A boundary declared ``closed`` passes when its
   opening is at most the declaration's threshold. A boundary declared ``open`` is measured and reported, never
   judged.

A boundary whose object or curve is absent, or that keeps no edge, is a problem: the check does not pass over it.
The overall result passes only when every boundary declared ``closed`` passes and no boundary has a problem.

It imports only the Python standard library and shares no code with the exporter.

    python3 tools/parametric_boundary_check.py FILE.glb --declaration DECL.json [--output REPORT.json]

Exit status 0 when the check passes, 1 when it does not, 2 for an unreadable file or declaration.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import struct
import sys

CONTRACT = "ontokin.parametric-glb/0.1"
SCHEMA = "ontokin.boundary-declaration/1"
SEARCH_RADIUS_M = 0.005
FRACTIONS = (0.25, 0.5, 0.75)


class Unreadable(Exception):
    pass


# -- reading ---------------------------------------------------------------------------------------
def read_glb(data: bytes):
    if len(data) < 20:
        raise Unreadable("too short for a GLB")
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2 or length != len(data):
        raise Unreadable("not a glTF 2.0 GLB of the stated length")
    offset, document, binary = 12, None, b""
    while offset < len(data):
        size, kind = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8: offset + 8 + size]
        if len(chunk) != size:
            raise Unreadable("truncated chunk")
        if kind == 0x4E4F534A:
            document = json.loads(chunk.decode("utf-8"))
        elif kind == 0x004E4942:
            binary = chunk
        offset += 8 + size
    if document is None:
        raise Unreadable("no JSON chunk")
    return document, binary


def accessor(document, binary, index):
    acc = document["accessors"][index]
    view = document["bufferViews"][acc["bufferView"]]
    width = {"SCALAR": 1, "VEC3": 3}[acc["type"]]
    fmt = {5126: "f", 5125: "I", 5123: "H"}[acc["componentType"]]
    size = struct.calcsize("<" + fmt) * width
    stride = view.get("byteStride", size)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    if start + stride * (acc["count"] - 1) + size > len(binary):
        raise Unreadable(f"accessor {index} reads outside the binary chunk")
    return [struct.unpack_from("<" + fmt * width, binary, start + k * stride) for k in range(acc["count"])]


# -- transforms ------------------------------------------------------------------------------------
def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def local_matrix(node):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    tx, ty, tz = node.get("translation", (0.0, 0.0, 0.0))
    x, y, z, w = node.get("rotation", (0.0, 0.0, 0.0, 1.0))
    sx, sy, sz = node.get("scale", (1.0, 1.0, 1.0))
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    s = (sx, sy, sz)
    return [[r[i][0] * s[0], r[i][1] * s[1], r[i][2] * s[2], (tx, ty, tz)[i]] for i in range(3)] + [[0, 0, 0, 1]]


def world_matrices(document):
    nodes = document.get("nodes", [])
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get("children", []):
            parent[c] = i
    cache = {}

    def world(i):
        if i not in cache:
            m = local_matrix(nodes[i])
            cache[i] = matmul(world(parent[i]), m) if i in parent else m
        return cache[i]
    return {i: world(i) for i in range(len(nodes))}


def apply(m, p):
    return tuple(m[i][0] * p[0] + m[i][1] * p[1] + m[i][2] * p[2] + m[i][3] for i in range(3))


# -- geometry --------------------------------------------------------------------------------------
def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def point_triangle_distance(p, a, b, c) -> float:
    """Distance from p to triangle abc (closest point by region; Ericson, Real-Time Collision Detection, 5.1.5)."""
    ab, ac, ap = sub(b, a), sub(c, a), sub(p, a)
    d1, d2 = dot(ab, ap), dot(ac, ap)
    if d1 <= 0 and d2 <= 0:
        q = a
    else:
        bp = sub(p, b)
        d3, d4 = dot(ab, bp), dot(ac, bp)
        if d3 >= 0 and d4 <= d3:
            q = b
        else:
            vc = d1 * d4 - d3 * d2
            if vc <= 0 and d1 >= 0 and d3 <= 0:
                v = d1 / (d1 - d3)
                q = (a[0] + v * ab[0], a[1] + v * ab[1], a[2] + v * ab[2])
            else:
                cp = sub(p, c)
                d5, d6 = dot(ab, cp), dot(ac, cp)
                if d6 >= 0 and d5 <= d6:
                    q = c
                else:
                    vb = d5 * d2 - d1 * d6
                    if vb <= 0 and d2 >= 0 and d6 <= 0:
                        w = d2 / (d2 - d6)
                        q = (a[0] + w * ac[0], a[1] + w * ac[1], a[2] + w * ac[2])
                    else:
                        va = d3 * d6 - d5 * d4
                        if va <= 0 and (d4 - d3) >= 0 and (d5 - d6) >= 0:
                            w = (d4 - d3) / ((d4 - d3) + (d5 - d6))
                            q = (b[0] + w * (c[0] - b[0]), b[1] + w * (c[1] - b[1]), b[2] + w * (c[2] - b[2]))
                        else:
                            denom = 1.0 / (va + vb + vc)
                            v, w = vb * denom, vc * denom
                            q = (a[0] + ab[0] * v + ac[0] * w, a[1] + ab[1] * v + ac[1] * w, a[2] + ab[2] * v + ac[2] * w)
    return math.dist(p, q)


# -- the scene -------------------------------------------------------------------------------------
def scene_regions(document, binary):
    """{(object path, region name): (world positions, triangles)} and {object path: curves}."""
    meta = document.get("extras", {}).get("ontokin", {})
    if meta.get("contract") != CONTRACT:
        raise Unreadable(f"document contract is {meta.get('contract')!r}, expected {CONTRACT!r}")
    worlds = world_matrices(document)
    by_name = {n.get("name"): i for i, n in enumerate(document.get("nodes", []))}
    regions, curves = {}, {}
    for entry in meta.get("objects", []):
        index = by_name.get(entry["path"])
        if index is None or "mesh" not in document["nodes"][index]:
            continue
        mesh = document["meshes"][document["nodes"][index]["mesh"]]
        m = worlds[index]
        for region in entry["regions"]:
            primitive = mesh["primitives"][region["primitive"]]
            positions = [apply(m, p) for p in accessor(document, binary, primitive["attributes"]["POSITION"])]
            flat = [i[0] for i in accessor(document, binary, primitive["indices"])]
            regions[(entry["path"], region["name"])] = (positions, [tuple(flat[k:k + 3]) for k in range(0, len(flat), 3)])
        curves[entry["path"]] = entry.get("curves", [])
    return regions, curves


class Grid:
    """Triangles of the scene near the samples, bucketed by their bounding boxes."""

    def __init__(self, regions, box, cell):
        self.cell, self.cells = cell, {}
        lo, hi = box
        for key, (positions, triangles) in regions.items():
            for t in triangles:
                a, b, c = (positions[i] for i in t)
                tlo = [min(a[k], b[k], c[k]) for k in range(3)]
                thi = [max(a[k], b[k], c[k]) for k in range(3)]
                if any(thi[k] < lo[k] or tlo[k] > hi[k] for k in range(3)):
                    continue
                r0 = [math.floor(tlo[k] / cell) for k in range(3)]
                r1 = [math.floor(thi[k] / cell) for k in range(3)]
                for i in range(r0[0], r1[0] + 1):
                    for j in range(r0[1], r1[1] + 1):
                        for k in range(r0[2], r1[2] + 1):
                            self.cells.setdefault((i, j, k), []).append((key, a, b, c))

    def nearest(self, p, exclude, radius):
        best = radius
        reach = math.ceil(radius / self.cell)
        base = [math.floor(p[k] / self.cell) for k in range(3)]
        seen = set()
        for i in range(base[0] - reach, base[0] + reach + 1):
            for j in range(base[1] - reach, base[1] + reach + 1):
                for k in range(base[2] - reach, base[2] + reach + 1):
                    for item in self.cells.get((i, j, k), ()):
                        if item[0] == exclude or id(item) in seen:
                            continue
                        seen.add(id(item))
                        best = min(best, point_triangle_distance(p, item[1], item[2], item[3]))
        return best


def boundary_samples(regions, curves, declared):
    """The samples of one declared boundary, with the region that carries the curve, or a problem."""
    curve = next((c for c in curves.get(declared["object"], []) if c["name"] == declared["curve"]), None)
    if declared["object"] not in curves:
        return None, None, f"object {declared['object']!r} is not in the delivery"
    if curve is None:
        return None, None, f"curve {declared['curve']!r} is not on object {declared['object']!r}"
    within = declared.get("within")
    axis = {"x": 0, "y": 1, "z": 2}.get(within["axis"]) if within else None
    samples, carrier = [], None
    for on in curve["on"]:
        key = (declared["object"], on["region"])
        if key not in regions:
            return None, None, f"region {on['region']!r} of {declared['object']!r} is not in the delivery"
        positions, triangles = regions[key]
        members = set(on["vertices"])
        edges = set()
        for t in triangles:
            for u, w in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                if u in members and w in members and positions[u] != positions[w]:
                    edges.add((min(u, w), max(u, w)))
        for u, w in sorted(edges):
            a, b = positions[u], positions[w]
            mid = tuple((a[k] + b[k]) / 2 for k in range(3))
            if within and not (within["min"] <= mid[axis] <= within["max"]):
                continue
            carrier = key
            samples += [(key, tuple(a[k] + f * (b[k] - a[k]) for k in range(3))) for f in FRACTIONS]
    if not samples:
        return None, None, "no edge of the curve lies within the stated range"
    return samples, carrier, None


def check(document, binary, declaration, search_radius=SEARCH_RADIUS_M) -> dict:
    if declaration.get("schema") != SCHEMA:
        raise Unreadable(f"declaration schema is {declaration.get('schema')!r}, expected {SCHEMA!r}")
    threshold = float(declaration["threshold_m"])
    regions, curves = scene_regions(document, binary)
    gathered = []
    for declared in declaration["boundaries"]:
        samples, carrier, problem = boundary_samples(regions, curves, declared)
        gathered.append((declared, samples, problem))
    points = [p for _, samples, _ in gathered if samples for _, p in samples]
    results = []
    if points:
        lo = [min(p[k] for p in points) - search_radius for k in range(3)]
        hi = [max(p[k] for p in points) + search_radius for k in range(3)]
        grid = Grid(regions, (lo, hi), max(search_radius / 2, 1e-4))
    for declared, samples, problem in gathered:
        report = {"name": declared["name"], "intent": declared["intent"], "object": declared["object"],
                  "curve": declared["curve"], "within": declared.get("within")}
        if problem:
            report.update(problem=problem, passed=False if declared["intent"] == "closed" else None)
            results.append(report)
            continue
        widest, where, capped = -1.0, None, 0
        for region_key, p in samples:
            d = grid.nearest(p, region_key, search_radius)
            if d >= search_radius:
                capped += 1
            if d > widest:
                widest, where = d, p
        report.update(samples=len(samples), widest_opening_m=widest, at=[round(c, 7) for c in where],
                      samples_beyond_search_radius=capped, search_radius_m=search_radius,
                      passed=(widest <= threshold) if declared["intent"] == "closed" else None)
        results.append(report)
    problems = [r["problem"] for r in results if r.get("problem")]
    passed = not problems and all(r["passed"] for r in results if r["intent"] == "closed")
    return {"checker": "tools/parametric_boundary_check.py", "contract": CONTRACT, "declaration_schema": SCHEMA,
            "threshold_m": threshold, "boundaries": results, "problems": problems, "passed": passed}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("glb", type=Path)
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--search-radius", type=float, default=SEARCH_RADIUS_M)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        document, binary = read_glb(args.glb.read_bytes())
        declaration = json.loads(args.declaration.read_text(encoding="utf-8"))
        result = check(document, binary, declaration, args.search_radius)
    except (OSError, ValueError, KeyError, IndexError, TypeError, Unreadable) as error:
        print(f"unreadable: {error}", file=sys.stderr)
        return 2
    text = json.dumps(result, indent=1, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
