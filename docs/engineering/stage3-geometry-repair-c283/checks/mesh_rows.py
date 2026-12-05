"""The rows of the complete exterior that read the delivered GLB's geometry (C283's copy of C282's, which keeps its bytes; C282, TASK-017; REQ-005, REQ-008, REQ-029).

Each function takes the delivered GLB (bytes) and the configuration's evaluated named dimensions (metres, read back
through ``inspect``), and returns a row with its measures, its tolerance and its verdict. Expected values are
computed from those dimensions and from the expressions of the generator (``exterior_source``), never copied from a
measurement. Components are found by their class keys, whatever names the parts carry.

- **GZ** (``glazing_rows``): each glazing part over its panel's opening. The outset is the distance from each glazing
  vertex to the panel's delivered surface along the glazing's own normal (the glazing is parallel to the panel, so
  this is the panel's normal), over the vertices under which the panel is present; every such distance must lie
  within ``GZ_OUTSET_TOLERANCE_M`` of the declared ``OUTSET``, outside the panel. Coverage: every vertex of the
  opening's delivered edge on the panel, seen along the panel's delivered normal at that vertex, must meet the
  glazing within ``OUTSET + GZ_OUTSET_TOLERANCE_M`` outside it. The edge's vertices are the panel's free-edge
  vertices that lie on the opening's boundary curves; the boundary curves are read from the sidecar's recipe only
  to say which free edges belong to which opening (the measurement is of the GLB). The reach past the edge (the
  distance from the point met to the glazing's own free boundary) is reported beside it.
- **LP** (``lamp_rows``): each lamp lens against its bumper's face: the face's station at the lamp's centre is the
  frontmost (head) or rearmost (tail) delivered panel vertex within ``LP_FACE_RADIUS_M`` of the centre across the
  car; the lens's front stands proud of it and its back reaches behind it, each by more than 0. The centre is the
  delivered node's position (the lens's local origin, on its axis; the mesh's own centroid across the axis is
  checked to lie on that axis within the tolerance) against the place the expressions of ``exterior_source.LAMPS``
  give at the configuration's dimensions, within ``LP_CENTRE_TOLERANCE_M``.
- **SB** (``shared_boundary_rows``): at each shared boundary of EXTERIOR-DESIGN.md, the largest distance from each
  delivered boundary vertex of one neighbour to the other's delivered boundary polyline (its mesh edges in the
  section's plane), both ways; at most ``SB_TOLERANCE_M``. ``shared_boundary_sidecar_rows`` does the same on the
  sidecar's source-defined section curves, sampled as ``tools/parametric_shape_check.py`` samples them.
- **T3** (``wheel_rows``): each wheel set's node, and its wheel and tire nodes, at the axle station, track and hub
  height of the source, within ``T3_M``.
- **B2 probe** (``arch_mesh_probe``): C281's probe of the delivered mesh beside each tire, for the hood's and the rear
  quarter's arches, with the delivered tire's outer radius beside it.
- **E1 on delivered positions** (``envelope_rows``): the extents of every delivered position of the five panels and
  their closure strips against the named dimensions, within ``E1_M``. The glazing's top is reported beside it: the
  glazing lies ``OUTSET`` above the roof by design and is not part of the body's envelope.
- **ID** (``identity_rows``): every node carries its source identity, equal to the sidecar's object of the same path.
"""
from __future__ import annotations

import importlib.util
import math
import re
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

GZ_OUTSET_TOLERANCE_M = 0.001          # CRITERIA.md GZ: the outset within 1.0 mm of the declared 2 mm
LP_CENTRE_TOLERANCE_M = 0.001          # CRITERIA.md LP: the centre within 1.0 mm
LP_FACE_RADIUS_M = 0.02                # the panel's vertices across the car within this of the lens's centre
SB_TOLERANCE_M = 0.00001               # CRITERIA.md SB: at most 0.01 mm
T3_M = 0.001                           # CRITERIA.md T3
E1_M = 0.0005                          # CRITERIA.md E1
B2_TOLERANCE_M = 0.0005                # CRITERIA.md B2 (C281's arch_mesh_probe)
EDGE_ON_CURVE_M = 0.00005              # a free-edge vertex on an opening's boundary curve (float32 positions)
RAY_REACH_M = 0.01                     # the line along a normal is searched this far each way (coverage)
OUTSET_REACH_M = 0.03                  # and this far for the outset, so that a glazing deep inside its panel is found
WELD = 1e-7                            # positions closer than this are one vertex when the halves are welded

PANELS = ("front-bumper", "hood", "cabin", "rear-quarter", "rear-bumper")
STRIP = "closure-strip"
GLAZING = {  # glazing class: (panel class, opening)
    "windshield": ("cabin", "windshield"),
    "side-glass-left": ("cabin", "side-window"),
    "side-glass-right": ("cabin", "side-window"),
    "rear-window": ("rear-quarter", "rear-window"),
}
LAMPS = {"head-lamp": ("head", "front-bumper"), "tail-lamp": ("tail", "rear-bumper")}
WHEEL_SETS = ("wheel-set", "wheel-set-dished")
BOUNDARIES = (  # EXTERIOR-DESIGN.md "Shared boundaries": name, a (class, which end), b (class, which end), section
    ("front end", ("front-bumper", "first"), ("hood", "last"), "bumper"),
    ("cowl", ("hood", "first"), ("cabin", "last"), "cowl"),
    ("rear joint", ("cabin", "first"), ("rear-quarter", "last"), "rear-joint"),
    ("rear end", ("rear-quarter", "first"), ("rear-bumper", "last"), "rear-bumper"),
)


def tool(name: str):
    spec = importlib.util.spec_from_file_location(f"c283_{name}", ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def class_key(cls: str | None) -> str:
    return (cls or "").rsplit("/", 1)[-1]


# -- vectors ----------------------------------------------------------------------------------------
def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norm(a):
    return math.sqrt(dot(a, a))


def unit(a):
    n = norm(a)
    return scale(a, 1.0 / n) if n else a


def rotate_xyzw(q, v):
    """glTF's rotation [x, y, z, w] applied to v."""
    x, y, z, w = q
    r = (x, y, z)
    c1 = cross(r, v)
    c2 = cross(r, c1)
    return (v[0] + 2 * w * c1[0] + 2 * c2[0], v[1] + 2 * w * c1[1] + 2 * c2[1], v[2] + 2 * w * c1[2] + 2 * c2[2])


def point_segment(p, a, b):
    ab = sub(b, a)
    d = dot(ab, ab)
    t = 0.0 if d == 0 else max(0.0, min(1.0, dot(sub(p, a), ab) / d))
    return norm(sub(p, add(a, scale(ab, t))))


# -- the delivered GLB ----------------------------------------------------------------------------
def read_glb(glb: bytes):
    length = struct.unpack_from("<I", glb, 12)[0]
    import json
    document = json.loads(glb[20:20 + length])
    binary = glb[20 + length + 8:]
    return document, binary


def _accessor(document, binary, index):
    acc = document["accessors"][index]
    view = document["bufferViews"][acc["bufferView"]]
    width = {"SCALAR": 1, "VEC3": 3}[acc["type"]]
    fmt = {5126: "f", 5125: "I", 5123: "H"}[acc["componentType"]]
    size = struct.calcsize("<" + fmt * width)
    stride = view.get("byteStride", size)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    count = acc["count"]
    if stride == size:
        flat = struct.unpack_from("<" + fmt * width * count, binary, start)
        return [flat[k * width:(k + 1) * width] for k in range(count)] if width > 1 else list(flat)
    return [struct.unpack_from("<" + fmt * width, binary, start + k * stride) for k in range(count)]


class Node:
    """One delivered node: its name, identity, world placement and, with a mesh, its primitives in the world frame."""

    def __init__(self, document, binary, index, chain):
        node = document["nodes"][index]
        self.index = index
        self.name = node.get("name", str(index))
        self.identity = (node.get("extras") or {}).get("ontokin")
        self.cls = class_key((self.identity or {}).get("class"))
        self.chain = chain                               # this node first, then its parents
        self.translation = tuple(node.get("translation", (0.0, 0.0, 0.0)))
        self.rotation = tuple(node.get("rotation", (0.0, 0.0, 0.0, 1.0)))
        self.primitives = []
        if "mesh" in node:
            for prim in document["meshes"][node["mesh"]]["primitives"]:
                positions = [self.world(p) for p in _accessor(document, binary, prim["attributes"]["POSITION"])]
                normals = ([unit(self.turn(n)) for n in _accessor(document, binary, prim["attributes"]["NORMAL"])]
                           if "NORMAL" in prim["attributes"] else None)
                flat = _accessor(document, binary, prim["indices"])
                triangles = [tuple(flat[k:k + 3]) for k in range(0, len(flat), 3)]
                material = document["materials"][prim["material"]] if "material" in prim else None
                self.primitives.append({"positions": positions, "normals": normals, "triangles": triangles,
                                        "local": _accessor(document, binary, prim["attributes"]["POSITION"]),
                                        "material": material})

    def world(self, p):
        for node in self.chain:
            s = node.get("scale", (1.0, 1.0, 1.0))
            p = rotate_xyzw(node.get("rotation", (0.0, 0.0, 0.0, 1.0)), (p[0] * s[0], p[1] * s[1], p[2] * s[2]))
            p = add(p, tuple(node.get("translation", (0.0, 0.0, 0.0))))
        return p

    def turn(self, v):
        for node in self.chain:
            v = rotate_xyzw(node.get("rotation", (0.0, 0.0, 0.0, 1.0)), v)
        return v

    def points(self):
        return [p for prim in self.primitives for p in prim["positions"]]


def nodes(glb: bytes) -> list[Node]:
    document, binary = read_glb(glb)
    parents = {c: i for i, n in enumerate(document["nodes"]) for c in n.get("children", [])}
    out = []
    for i in range(len(document["nodes"])):
        chain, j = [], i
        while j is not None:
            chain.append(document["nodes"][j])
            j = parents.get(j)
        out.append(Node(document, binary, i, chain))
    return out


def by_class(all_nodes, key) -> list[Node]:
    return [n for n in all_nodes if n.cls == key]


def one(all_nodes, key) -> Node:
    found = [n for n in by_class(all_nodes, key) if n.primitives]
    if len(found) != 1:
        raise ValueError(f"expected one delivered {key!r} with a mesh, found {[n.name for n in found]}")
    return found[0]


class Mesh:
    """Triangles of one or more nodes, welded across their primitives, with a grid for lines and nearest edges."""

    def __init__(self, parts, cell=0.01):
        self.cell = cell
        self.points, self.normals, self.triangles = [], [], []
        index = {}
        for node in parts:
            for prim in node.primitives:
                local = []
                for k, p in enumerate(prim["positions"]):
                    key = tuple(round(c / WELD) for c in p)
                    if key not in index:
                        index[key] = len(self.points)
                        self.points.append(p)
                        self.normals.append(prim["normals"][k] if prim["normals"] else None)
                    local.append(index[key])
                self.triangles += [(local[a], local[b], local[c]) for a, b, c in prim["triangles"]]
        self.grid = {}
        for t, tri in enumerate(self.triangles):
            ps = [self.points[i] for i in tri]
            lo = [math.floor(min(p[k] for p in ps) / cell) for k in range(3)]
            hi = [math.floor(max(p[k] for p in ps) / cell) for k in range(3)]
            for i in range(lo[0], hi[0] + 1):
                for j in range(lo[1], hi[1] + 1):
                    for k in range(lo[2], hi[2] + 1):
                        self.grid.setdefault((i, j, k), []).append(t)

    def free_edges(self):
        count = {}
        for a, b, c in self.triangles:
            for e in ((a, b), (b, c), (c, a)):
                key = (min(e), max(e))
                count[key] = count.get(key, 0) + 1
        return [e for e, n in count.items() if n == 1]

    def near(self, lo, hi):
        found = set()
        a = [math.floor(lo[k] / self.cell) for k in range(3)]
        b = [math.floor(hi[k] / self.cell) for k in range(3)]
        for i in range(a[0], b[0] + 1):
            for j in range(a[1], b[1] + 1):
                for k in range(a[2], b[2] + 1):
                    found.update(self.grid.get((i, j, k), ()))
        return found

    def line_hits(self, p, direction, reach=RAY_REACH_M):
        """Parameters t (metres along the unit direction) at which the line p + t d meets a triangle, |t| <= reach."""
        q0, q1 = add(p, scale(direction, -reach)), add(p, scale(direction, reach))
        lo = tuple(min(q0[k], q1[k]) for k in range(3))
        hi = tuple(max(q0[k], q1[k]) for k in range(3))
        out = []
        for t in self.near(lo, hi):
            a, b, c = (self.points[i] for i in self.triangles[t])
            e1, e2 = sub(b, a), sub(c, a)
            h = cross(direction, e2)
            det = dot(e1, h)
            if abs(det) < 1e-18:
                continue
            f = 1.0 / det
            s = sub(p, a)
            u = f * dot(s, h)
            if u < -1e-9 or u > 1 + 1e-9:
                continue
            qv = cross(s, e1)
            v = f * dot(direction, qv)
            if v < -1e-9 or u + v > 1 + 1e-9:
                continue
            tt = f * dot(e2, qv)
            if abs(tt) <= reach:
                out.append((tt, t))
        return out


def outward(p, n):
    """The normal turned away from the car's interior: away from the line x = 0, y = 0.6 m along the car."""
    return n if dot(n, (p[0], p[1] - 0.6, 0.0)) >= 0 else scale(n, -1.0)


# -- GZ ---------------------------------------------------------------------------------------------
def _shape():
    return tool("parametric_shape_check")


def opening_edge(sidecar: dict, panel_cls: str, opening: str) -> list:
    """The opening's boundary on the source-defined surface, both halves, as world polylines (for classifying
    the delivered free edges only)."""
    shape = _shape()
    obj = next(o for o in sidecar["objects"] if class_key(o.get("class")) == panel_cls
               and (o.get("geometry") or {}).get("kind") == "parametric")
    placed = shape.Placed(obj)
    loft = placed.loft
    o = next(x for x in loft.recipe["openings"] if x["name"] == opening)
    pieces = (loft.iso_knot(o["first_knot"], o["first_section"], o["last_section"])
              + loft.iso_knot(o["last_knot"], o["first_section"], o["last_section"])
              + loft.section_curve(o["first_section"], o["first_knot"], o["last_knot"])
              + loft.section_curve(o["last_section"], o["first_knot"], o["last_knot"]))
    lines = []
    for _, half in placed.halves():
        for piece in pieces:
            pts = shape.curve_points([tuple(placed.world(half(p)) for p in piece)], samples=64)
            lines.append(pts)
    return lines


def _near_polylines(p, lines, limit):
    for pts in lines:
        lo = [min(q[k] for q in pts) - limit for k in range(3)]
        hi = [max(q[k] for q in pts) + limit for k in range(3)]
        if not all(lo[k] <= p[k] <= hi[k] for k in range(3)):
            continue
        if min(point_segment(p, pts[i], pts[i + 1]) for i in range(len(pts) - 1)) <= limit:
            return True
    return False


def glazing_rows(glb: bytes, sidecar: dict, outset_m: float, all_nodes=None) -> list:
    """GZ for each glazing part over its opening (see the module's docstring)."""
    all_nodes = all_nodes or nodes(glb)
    rows = []
    panels = {}
    for glass_cls, (panel_cls, opening) in GLAZING.items():
        glass_nodes = [n for n in by_class(all_nodes, glass_cls) if n.primitives]
        if len(glass_nodes) != 1:
            rows.append({"row": "GZ", "name": f"{glass_cls} over {panel_cls}.{opening}", "passed": False,
                         "reason": f"expected one delivered {glass_cls}, found {[n.name for n in glass_nodes]}"})
            continue
        glass = Mesh(glass_nodes)
        if panel_cls not in panels:
            panels[panel_cls] = Mesh([one(all_nodes, panel_cls)])
        panel = panels[panel_cls]
        # the outset: every glazing vertex under which the panel is present
        outsets, missed = [], 0
        for p, n in zip(glass.points, glass.normals):
            if n is None:
                continue
            d = outward(p, n)
            hits = panel.line_hits(p, d, OUTSET_REACH_M)
            if hits:
                t = min(hits, key=lambda h: abs(h[0]))[0]
                outsets.append(-t)          # the panel at t < 0 (inward) means the glazing is outside by -t
            else:
                missed += 1                 # over the opening, or past the panel's edge
        # coverage of the opening's edge
        edge_lines = opening_edge(sidecar, panel_cls, opening)
        side = None
        if glass_cls.endswith("-left"):
            side = 1
        elif glass_cls.endswith("-right"):
            side = -1
        free = panel.free_edges()
        candidates = sorted({i for e in free for i in e})
        edge = [i for i in candidates if (side is None or panel.points[i][0] * side > 0)
                and _near_polylines(panel.points[i], edge_lines, EDGE_ON_CURVE_M)]
        glass_free = glass.free_edges()
        uncovered, reach = [], []
        limit = outset_m + GZ_OUTSET_TOLERANCE_M
        for i in edge:
            p, n = panel.points[i], panel.normals[i]
            if n is None:
                uncovered.append({"vertex": [round(c, 6) for c in p], "reason": "no delivered normal"})
                continue
            d = outward(p, n)
            hits = [h for h in glass.line_hits(p, d) if 0.0 < h[0] <= limit]
            if not hits:
                uncovered.append([round(c, 6) for c in p])
                continue
            t, tri = min(hits)
            q = add(p, scale(d, t))
            near = glass.near(tuple(c - 0.05 for c in q), tuple(c + 0.05 for c in q))
            ends = {i for k in near for i in glass.triangles[k]}
            segs = [e for e in glass_free if e[0] in ends or e[1] in ends]
            reach.append(min((point_segment(q, glass.points[a], glass.points[b]) for a, b in segs), default=0.05))
        deviation = max((abs(o - outset_m) for o in outsets), default=None)
        rows.append({
            "row": "GZ", "name": f"{glass_cls} over {panel_cls}.{opening}",
            "glazing_nodes": [n.name for n in glass_nodes],
            "outset": {"declared_m": outset_m, "vertices_over_the_panel": len(outsets),
                       "vertices_not_over_the_panel": missed,
                       "smallest_m": round(min(outsets), 7) if outsets else None,
                       "largest_m": round(max(outsets), 7) if outsets else None,
                       "largest_departure_m": None if deviation is None else round(deviation, 7),
                       "tolerance_m": GZ_OUTSET_TOLERANCE_M,
                       "passed": bool(outsets) and deviation <= GZ_OUTSET_TOLERANCE_M and min(outsets) > 0},
            "coverage": {"edge_vertices": len(edge), "uncovered": len(uncovered), "uncovered_first": uncovered[:10],
                         "met_within_m": limit,
                         "smallest_reach_past_edge_m": round(min(reach), 6) if reach else None,
                         "passed": bool(edge) and not uncovered},
        })
        rows[-1]["passed"] = rows[-1]["outset"]["passed"] and rows[-1]["coverage"]["passed"]
    return rows


# -- LP ---------------------------------------------------------------------------------------------
def evaluate(expression: str, dims: dict, **extra) -> float:
    """A generator expression of the form used in exterior_source.LAMPS: self.NAME, N[mm], N[m], + - *, ()."""
    text = re.sub(r"self\.(\w+)", lambda m: repr(extra[m.group(1)] if m.group(1) in extra else dims[m.group(1)]), expression)
    text = re.sub(r"(-?\d+(?:\.\d+)?)\[mm\]", lambda m: repr(float(m.group(1)) / 1000), text)
    text = re.sub(r"(-?\d+(?:\.\d+)?)\[m\]", lambda m: m.group(1), text)
    if not re.fullmatch(r"[\d.eE+\-*/() ]+", text):
        raise ValueError(f"not a plain expression: {text!r}")
    return float(eval(text, {"__builtins__": {}}))  # noqa: S307 - digits and operators only, checked above


def lamp_place(kind: str, side: int, dims: dict) -> tuple:
    import exterior_source  # noqa: E402 (this scope's generator, the expressions of the panels)
    _, _, _, x, y, z, setback, _ = exterior_source.LAMPS[kind]
    values = dict(dims, half_width=dims["body_width"] / 2)
    return (side * evaluate(x, values), evaluate(y, values), evaluate(z.format(setback=exterior_source.mm(setback)), values))


def lamp_rows(glb: bytes, dims: dict, all_nodes=None) -> list:
    all_nodes = all_nodes or nodes(glb)
    rows = []
    for cls, (kind, bumper_cls) in LAMPS.items():
        sign = 1 if kind == "head" else -1
        face = [p for p in one(all_nodes, bumper_cls).points()]
        for lamp in [n for n in by_class(all_nodes, cls) if n.primitives]:
            side = 1 if lamp.translation[0] > 0 else -1
            centre = lamp.translation if len(lamp.chain) == 1 else lamp.world((0.0, 0.0, 0.0))
            local = [p for prim in lamp.primitives for p in prim["local"]]
            axis_off = math.hypot(sum(p[0] for p in local) / len(local), sum(p[2] for p in local) / len(local))
            lens = lamp.points()
            near = [p for p in face if abs(p[0] - centre[0]) < LP_FACE_RADIUS_M and abs(p[1] - centre[1]) < LP_FACE_RADIUS_M]
            face_z = max(p[2] * sign for p in near) * sign if near else None
            front = max(p[2] * sign for p in lens) * sign
            back = min(p[2] * sign for p in lens) * sign
            expected = lamp_place(kind, side, dims)
            off = norm(sub(centre, expected))
            proud = None if face_z is None else (front - face_z) * sign
            behind = None if face_z is None else (face_z - back) * sign
            row = {"row": "LP", "name": f"{lamp.name} on {bumper_cls}", "lamp": lamp.name,
                   "centre_m": [round(c, 6) for c in centre], "expected_centre_m": [round(c, 6) for c in expected],
                   "centre_departure_m": round(off, 7), "mesh_centroid_off_axis_m": round(axis_off, 7),
                   "face_station_m": None if face_z is None else round(face_z, 6), "face_vertices": len(near),
                   "proud_of_face_m": None if proud is None else round(proud, 6),
                   "behind_face_m": None if behind is None else round(behind, 6),
                   "centre_tolerance_m": LP_CENTRE_TOLERANCE_M}
            row["passed"] = (proud is not None and proud > 0 and behind > 0 and off <= LP_CENTRE_TOLERANCE_M
                             and axis_off <= LP_CENTRE_TOLERANCE_M)
            rows.append(row)
    if len(rows) != 4:
        rows.append({"row": "LP", "name": "four lamps delivered", "found": len(rows), "passed": False})
    return rows


# -- SB ---------------------------------------------------------------------------------------------
def _end_boundary(mesh: Mesh, which: str):
    zs = [p[2] for p in mesh.points]
    z = min(zs) if which == "first" else max(zs)
    on = {i for i, p in enumerate(mesh.points) if abs(p[2] - z) <= 1e-6}
    edges = set()
    for a, b, c in mesh.triangles:
        for e in ((a, b), (b, c), (c, a)):
            if e[0] in on and e[1] in on:
                edges.add((min(e), max(e)))
    return z, sorted(on), sorted(edges)


def _to_polyline(points, mesh, edges):
    grid = {}
    for e in edges:
        a, b = mesh.points[e[0]], mesh.points[e[1]]
        for key in {(math.floor(a[0] / 0.02), math.floor(a[1] / 0.02)), (math.floor(b[0] / 0.02), math.floor(b[1] / 0.02))}:
            grid.setdefault(key, []).append(e)
    worst, at = 0.0, None
    for p in points:
        cx, cy = math.floor(p[0] / 0.02), math.floor(p[1] / 0.02)
        cand = {e for i in (-1, 0, 1) for j in (-1, 0, 1) for e in grid.get((cx + i, cy + j), ())}
        if not cand:
            cand = edges
        d = min(point_segment(p, mesh.points[a], mesh.points[b]) for a, b in cand)
        if d > worst:
            worst, at = d, p
    return worst, at


def shared_boundary_rows(glb: bytes, all_nodes=None) -> list:
    all_nodes = all_nodes or nodes(glb)
    rows = []
    meshes = {}
    for name, (a_cls, a_end), (b_cls, b_end), section in BOUNDARIES:
        for cls in (a_cls, b_cls):
            if cls not in meshes:
                meshes[cls] = Mesh([one(all_nodes, cls)])
        a, b = meshes[a_cls], meshes[b_cls]
        za, va, ea = _end_boundary(a, a_end)
        zb, vb, eb = _end_boundary(b, b_end)
        ab, at_ab = _to_polyline([a.points[i] for i in va], b, eb)
        ba, at_ba = _to_polyline([b.points[i] for i in vb], a, ea)
        worst = max(ab, ba)
        rows.append({"row": "SB", "name": f"{name}: {a_cls} and {b_cls} at {section!r} (delivered mesh)",
                     "stations_m": [round(za, 7), round(zb, 7)], "vertices": [len(va), len(vb)],
                     "largest_distance_m": worst, "a_to_b_m": ab, "b_to_a_m": ba,
                     "at": [round(c, 6) for c in (at_ab if ab >= ba else at_ba)] if (at_ab or at_ba) else None,
                     "tolerance_m": SB_TOLERANCE_M, "passed": bool(va) and bool(vb) and worst <= SB_TOLERANCE_M})
    return rows


def polyline_distance(points, polyline, cell=0.01) -> float:
    """The largest distance from the points to the polyline (consecutive points), with a grid of its segments."""
    grid = {}
    for i in range(len(polyline) - 1):
        a, b = polyline[i], polyline[i + 1]
        lo = [math.floor(min(a[k], b[k]) / cell) for k in range(3)]
        hi = [math.floor(max(a[k], b[k]) / cell) for k in range(3)]
        for x in range(lo[0], hi[0] + 1):
            for y in range(lo[1], hi[1] + 1):
                for z in range(lo[2], hi[2] + 1):
                    grid.setdefault((x, y, z), []).append(i)
    worst = 0.0
    for p in points:
        c = [math.floor(p[k] / cell) for k in range(3)]
        found = {i for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1)
                 for i in grid.get((c[0] + dx, c[1] + dy, c[2] + dz), ())}
        segs = found or range(len(polyline) - 1)
        worst = max(worst, min(point_segment(p, polyline[i], polyline[i + 1]) for i in segs))
    return worst


def shared_boundary_sidecar_rows(sidecar: dict) -> list:
    """SB on the source-defined section curves of the sidecar (the shape check's evaluation, 256 points a piece)."""
    shape = _shape()
    placed = {}
    for o in sidecar["objects"]:
        if (o.get("geometry") or {}).get("kind") == "parametric" and class_key(o.get("class")) in PANELS:
            placed[class_key(o.get("class"))] = shape.Placed(o)
    rows = []
    for name, (a_cls, _), (b_cls, _), section in BOUNDARIES:
        a, b = placed[a_cls], placed[b_cls]
        worst = 0.0
        for (_, ha), (_, hb) in zip(a.halves(), b.halves()):
            pa = shape.curve_points([tuple(a.world(ha(p)) for p in c) for c in a.loft.section_curve(section)])
            pb = shape.curve_points([tuple(b.world(hb(p)) for p in c) for c in b.loft.section_curve(section)])
            worst = max(worst, polyline_distance(pa, pb), polyline_distance(pb, pa))
        rows.append({"row": "SB", "name": f"{name}: {a_cls} and {b_cls} at {section!r} (sidecar curves)",
                     "largest_distance_m": worst, "tolerance_m": SB_TOLERANCE_M, "passed": worst <= SB_TOLERANCE_M})
    return rows


# -- T3, B2 probe, E1, ID ---------------------------------------------------------------------------
def wheel_rows(glb: bytes, dims: dict, all_nodes=None) -> list:
    all_nodes = all_nodes or nodes(glb)
    sets = [n for n in all_nodes if n.cls in WHEEL_SETS]
    rows = []
    mid = (dims["front_axle_station"] + dims["rear_axle_station"]) / 2
    for s in sets:
        t = s.world((0.0, 0.0, 0.0))
        front = t[2] > mid
        side = 1 if t[0] > 0 else -1
        expected = (side * (dims["front_track"] if front else dims["rear_track"]) / 2, dims["hub_height"],
                    dims["front_axle_station"] if front else dims["rear_axle_station"])
        children = [n for n in all_nodes if n.name.startswith(s.name + ".") and n.primitives]
        worst = max([norm(sub(t, expected))] + [norm(sub(c.world((0.0, 0.0, 0.0)), expected)) for c in children])
        rows.append({"row": "T3", "name": f"{s.name} ({s.cls}) at its axle", "class": s.cls,
                     "position_m": [round(c, 7) for c in t], "expected_m": [round(c, 7) for c in expected],
                     "children": [c.name for c in children], "largest_departure_m": round(worst, 9),
                     "tolerance_m": T3_M, "passed": worst <= T3_M and len(children) == 2})
    if len(sets) != 4:
        rows.append({"row": "T3", "name": "four wheel sets delivered", "found": [s.name for s in sets], "passed": False})
    return rows


def arch_mesh_probe(glb: bytes, dims: dict, all_nodes=None) -> dict:
    """C281's ``arch_mesh_probe`` for the hood's and the rear quarter's arches: every delivered vertex of the panel
    outboard of the tire's inner face and within the arch radius plus 300 mm of the axle, measured from the axle in
    the side plane less the tire radius; and the delivered tires' largest radius in that plane beside it."""
    all_nodes = all_nodes or nodes(glb)
    r = dims["tire_radius"]
    reach = r + dims["arch_crown_clearance"] + 0.3
    out = {}
    for axle, track, panel in (("front_axle_station", "front_track", "hood"), ("rear_axle_station", "rear_track", "rear-quarter")):
        az, ay = dims[axle], dims["hub_height"]
        inner = dims[track] / 2 - dims["tire_section_width"] / 2
        best, count = None, 0
        for p in one(all_nodes, panel).points():
            x, y, z = p
            if abs(x) >= inner and abs(z - az) <= reach:
                count += 1
                d = math.hypot(z - az, y - ay) - r
                if best is None or d < best[0]:
                    best = (d, [round(x, 6), round(y, 6), round(z, 6)])
        tires = [n for n in all_nodes if n.cls == "tire" and n.primitives and abs(n.world((0, 0, 0))[2] - az) < 0.01]
        tire_r = max((math.hypot(p[2] - az, p[1] - ay) for n in tires for p in n.points()), default=None)
        out[panel] = {"vertices": count, "smallest_clearance_m": round(best[0], 7) if best else None,
                      "at_m": best[1] if best else None, "tires": len(tires),
                      "delivered_tire_outer_radius_m": None if tire_r is None else round(tire_r, 7),
                      "passed": best is not None and best[0] >= dims["arch_minimum_clearance"] - B2_TOLERANCE_M}
    out["passed"] = all(v["passed"] for k, v in out.items() if k != "passed")
    return out


def envelope_rows(glb: bytes, dims: dict, all_nodes=None) -> dict:
    all_nodes = all_nodes or nodes(glb)
    body = [p for n in all_nodes if n.cls in PANELS + (STRIP,) for p in n.points()]
    xs, ys, zs = ([p[k] for p in body] for k in range(3))
    length = dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"]
    measured = {"overall_length": max(zs) - min(zs), "body_width": max(xs) - min(xs),
                "overall_height": max(ys), "ground_clearance": min(ys)}
    source = {"overall_length": length, "body_width": dims["body_width"], "overall_height": dims["overall_height"],
              "ground_clearance": dims["ground_clearance"]}
    rows = [{"row": "E1", "name": f"{k} (delivered positions of the panels and strips)", "measured_m": round(measured[k], 7),
             "expected_m": round(source[k], 7), "departure_m": round(measured[k] - source[k], 7), "tolerance_m": E1_M,
             "passed": abs(measured[k] - source[k]) <= E1_M} for k in measured]
    glazing = [p for n in all_nodes if n.cls in GLAZING for p in n.points()]
    everything = [p for n in all_nodes for p in n.points()]
    return {"rows": rows, "glazing_top_m": round(max(p[1] for p in glazing), 7) if glazing else None,
            "whole_exterior_extents_m": {a: [round(min(p[k] for p in everything), 7), round(max(p[k] for p in everything), 7)]
                                         for k, a in enumerate("xyz")},
            "passed": all(r["passed"] for r in rows)}


def identity_rows(glb: bytes, sidecar: dict, all_nodes=None) -> dict:
    all_nodes = all_nodes or nodes(glb)
    side = {o["path"]: (o.get("class"), o.get("element_id")) for o in sidecar["objects"]}
    missing = [n.name for n in all_nodes if not n.identity or not n.identity.get("element_id")]
    differ = [n.name for n in all_nodes if n.identity and side.get(n.name) != (n.identity.get("class"), n.identity.get("element_id"))]
    return {"row": "ID", "nodes": len(all_nodes), "without_identity": missing, "differing_from_sidecar": differ,
            "passed": not missing and not differ and len(side) == len(all_nodes)}
