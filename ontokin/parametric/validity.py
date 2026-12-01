"""Validity checks of SPECIFICATION.md, section 6, run before a mesh is published.

Positions are welded by exact equality (the specification delivers seams, sharp edges and
shared boundaries as duplicated vertices of identical positions). A failure raises
``ParametricError`` with ``OKL-E-PARAMETRIC-VALIDITY`` and the property that failed.
"""
from __future__ import annotations

import math

from . import MIN_TRIANGLE_AREA_M2, NORMAL_SMOOTH_DEG, ParametricError
from .curves import cross, dot, norm, point, sub


def _fail(message, **details):
    raise ParametricError("OKL-E-PARAMETRIC-VALIDITY", message, **details)


def _angle_deg(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, dot(a, b)))))


def check_validity(mesh) -> dict:
    """Check one ParametricMesh; return a small report of what was checked."""
    weld = {}
    corners = {}                       # welded id -> list of (region, normal)
    region_ids = []
    for region in mesh.regions:
        ids = []
        for position, normal in zip(region.positions, region.normals):
            if not all(math.isfinite(c) for c in position + normal):
                _fail(f"A coordinate or normal of '{region.name}' is not finite.", region=region.name)
            if abs(norm(normal) - 1.0) > 1e-6:
                _fail(f"A normal of '{region.name}' is not of unit length.", region=region.name)
            key = weld.setdefault(position, len(weld))
            ids.append(key)
            corners.setdefault(key, []).append((region.name, normal))
        region_ids.append(ids)
    positions = {v: k for k, v in weld.items()}
    directed = {}
    faces = 0
    volume = 0.0
    for region, ids in zip(mesh.regions, region_ids):
        for a, b, c in region.triangles:
            pa, pb, pc = region.positions[a], region.positions[b], region.positions[c]
            area = norm(cross(sub(pb, pa), sub(pc, pa))) / 2
            if not area >= MIN_TRIANGLE_AREA_M2:
                _fail(f"A triangle of '{region.name}' has an area of {area} m², below {MIN_TRIANGLE_AREA_M2} m².",
                      region=region.name, area_m2=area)
            volume += dot(pa, cross(pb, pc)) / 6
            faces += 1
            for u, w in ((ids[a], ids[b]), (ids[b], ids[c]), (ids[c], ids[a])):
                directed[(u, w)] = directed.get((u, w), 0) + 1
    for (u, w), count in directed.items():
        if count > 1:
            _fail("Winding is inconsistent: an edge is used twice in the same direction.",
                  edge=[list(positions[u]), list(positions[w])])
    undirected = {tuple(sorted(edge)) for edge in directed}
    free = [(u, w) for (u, w) in directed if (w, u) not in directed]
    report = {"vertices_welded": len(weld), "edges": len(undirected), "faces": faces,
              "signed_volume_m3": volume, "free_edges": len(free)}
    if mesh.declared_kind == "closed_solid":
        if free:
            _fail(f"The declared closed solid '{mesh.name}' is not closed: {len(free)} edges have one face.",
                  edge=[list(positions[free[0][0]]), list(positions[free[0][1]])])
        if not volume > 0:
            _fail(f"The declared closed solid '{mesh.name}' encloses a non-positive volume ({volume} m³).",
                  volume_m3=volume)
        euler = len(weld) - len(undirected) + faces
        report["euler_characteristic"] = euler
        if mesh.euler_expected is not None and euler != mesh.euler_expected:
            _fail(f"The closed solid '{mesh.name}' has Euler characteristic {euler}, expected {mesh.euler_expected}.",
                  euler=euler, expected=mesh.euler_expected)
    else:
        region_index = {r.name: i for i, r in enumerate(mesh.regions)}
        declared = set()
        for curve in mesh.curves:
            if curve.kind in ("boundary", "opening"):
                for region, indices in curve.vertices.items():
                    declared |= {region_ids[region_index[region]][i] for i in indices}
        stray = [edge for edge in free if not (edge[0] in declared and edge[1] in declared)]
        if stray:
            _fail(f"'{mesh.name}' has a free edge that is no declared boundary or opening.",
                  edge=[list(positions[stray[0][0]]), list(positions[stray[0][1]])])
        on_free = {v for edge in free for v in edge}
        missing = declared - on_free
        if missing:
            _fail(f"A declared boundary or opening of '{mesh.name}' is not free in the mesh.",
                  position=list(positions[next(iter(missing))]))
    sharp = set()
    region_index = {r.name: i for i, r in enumerate(mesh.regions)}
    for curve in mesh.curves:
        if curve.kind == "sharp_edge" or (curve.kind == "shared_boundary" and curve.join != "smooth"):
            for region, indices in curve.vertices.items():
                sharp |= {region_ids[region_index[region]][i] for i in indices}
    worst_smooth, least_sharp = 0.0, math.inf
    for key, group in corners.items():
        normals = [n for _, n in group]
        spread = max((_angle_deg(a, b) for i, a in enumerate(normals) for b in normals[i + 1:]), default=0.0)
        if key in sharp:
            least_sharp = min(least_sharp, spread)
        else:
            worst_smooth = max(worst_smooth, spread)
    if worst_smooth > NORMAL_SMOOTH_DEG:
        _fail(f"Inside a smooth region of '{mesh.name}' corner normals differ by {worst_smooth}°, more than "
              f"{NORMAL_SMOOTH_DEG}°.", spread_deg=worst_smooth)
    if sharp and not least_sharp > NORMAL_SMOOTH_DEG:
        _fail(f"Across a declared sharp edge of '{mesh.name}' corner normals differ by only {least_sharp}°.",
              spread_deg=least_sharp)
    report["max_smooth_normal_spread_deg"] = worst_smooth
    report["min_sharp_normal_spread_deg"] = None if not sharp else least_sharp
    if mesh.profile_check is not None:
        report["profile_min_separation_m"] = _profile_is_simple(mesh)
    return report


def _profile_is_simple(mesh) -> float:
    """The sampled closed profile is simple and its non-adjacent edges stay apart by more than
    twice its chord bound (SPECIFICATION.md, section 4.2)."""
    check = mesh.profile_check
    samples = []
    for c in check["controls"]:
        samples += [point(c, a / check["divisions"]) for a in range(check["divisions"])]
    n = len(samples)
    edges = [(samples[i], samples[(i + 1) % n]) for i in range(n)]
    threshold = 2 * check["chord_bound_m"]
    cell = max(threshold, max(norm(sub(b, a)) for a, b in edges), 1e-9)
    grid = {}
    for i, (a, b) in enumerate(edges):
        for gx in range(math.floor(min(a[0], b[0]) / cell), math.floor(max(a[0], b[0]) / cell) + 1):
            for gy in range(math.floor(min(a[1], b[1]) / cell), math.floor(max(a[1], b[1]) / cell) + 1):
                grid.setdefault((gx, gy), []).append(i)
    least = math.inf
    for (gx, gy), members in grid.items():
        near = set()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                near.update(grid.get((gx + dx, gy + dy), ()))
        for i in members:
            for j in near:
                if j <= i or (j - i) % n in (1, n - 1):
                    continue
                d = _segment_distance(*edges[i], *edges[j])
                least = min(least, d)
    if not least > threshold:
        _fail(f"The profile of '{mesh.name}' comes within {least} m of itself, not more than twice its chord bound "
              f"({threshold} m): its thickness is not established.", separation_m=least, threshold_m=threshold)
    return least


def _segment_distance(p1, q1, p2, q2):
    """Distance between two segments in the plane (0 when they cross)."""
    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    o1, o2, o3, o4 = orient(p1, q1, p2), orient(p1, q1, q2), orient(p2, q2, p1), orient(p2, q2, q1)
    if o1 * o2 < 0 and o3 * o4 < 0:
        return 0.0

    def point_segment(p, a, b):
        ab = sub(b, a)
        length2 = dot(ab, ab)
        t = 0.0 if length2 == 0 else max(0.0, min(1.0, dot(sub(p, a), ab) / length2))
        return norm(sub(p, (a[0] + t * ab[0], a[1] + t * ab[1])))
    return min(point_segment(p1, p2, q2), point_segment(q1, p2, q2), point_segment(p2, p1, q1), point_segment(q2, p1, q1))
