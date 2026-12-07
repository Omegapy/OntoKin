"""The bounds of each part, read from a revision's delivered GLB (C286; the specification's section D8).

From the GLB's bytes alone: every node that carries a mesh, with its name (which the exporters write as the
part's path), its element identity from ``extras.ontokin`` and the axis-aligned bounds of its vertices after
the node's transform and its parents' (TRS or ``matrix``), in millimetres in glTF's frame (Y up), as C284's
scorer reads them (``docs/engineering/route-comparison-c284/scorer/glb_reader.py``). Where a node's world
transform keeps the axes (no rotation and no shear), the corners of the POSITION accessor's declared ``min``
and ``max`` give the exact bounds; otherwise, or where the accessor declares no limits, every vertex is
transformed. Standard library only.
"""
from __future__ import annotations

import json
import struct

UNIT = "mm"
FRAME = "scene"
PRECISION_MM = 0.1


class BoundsError(ValueError):
    pass


def _split(raw: bytes) -> tuple[dict, bytes]:
    if len(raw) < 20 or raw[:4] != b"glTF":
        raise BoundsError("not a GLB")
    version, length = struct.unpack_from("<II", raw, 4)
    if version != 2 or length != len(raw):
        raise BoundsError("unsupported GLB header")
    chunk_len, chunk_type = struct.unpack_from("<II", raw, 12)
    if chunk_type != 0x4E4F534A:
        raise BoundsError("the first chunk is not JSON")
    document = json.loads(raw[20:20 + chunk_len])
    binary, offset = b"", 20 + chunk_len
    if offset < len(raw):
        bin_len, bin_type = struct.unpack_from("<II", raw, offset)
        if bin_type != 0x004E4942:
            raise BoundsError("the second chunk is not BIN")
        binary = raw[offset + 8:offset + 8 + bin_len]
    return document, binary


def _matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def _local(node: dict):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    tx, ty, tz = node.get("translation", [0.0, 0.0, 0.0])
    x, y, z, w = node.get("rotation", [0.0, 0.0, 0.0, 1.0])
    sx, sy, sz = node.get("scale", [1.0, 1.0, 1.0])
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[0][0] * sx, r[0][1] * sy, r[0][2] * sz, tx], [r[1][0] * sx, r[1][1] * sy, r[1][2] * sz, ty],
            [r[2][0] * sx, r[2][1] * sy, r[2][2] * sz, tz], [0.0, 0.0, 0.0, 1.0]]


def _keeps_axes(m) -> bool:
    return all(abs(m[i][j]) <= 1e-12 for i in range(3) for j in range(3) if i != j)


def _positions(document: dict, binary: bytes, accessor: dict) -> list:
    if accessor.get("type") != "VEC3" or accessor.get("componentType") != 5126 or "sparse" in accessor:
        raise BoundsError("POSITION is not a dense float VEC3 accessor")
    view = document["bufferViews"][accessor["bufferView"]]
    if view.get("buffer", 0) != 0:
        raise BoundsError("an external buffer")
    stride = view.get("byteStride", 12)
    start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
    return [struct.unpack_from("<fff", binary, start + i * stride) for i in range(accessor["count"])]


def _apply(m, point) -> tuple:
    x, y, z = point
    return tuple(1000.0 * (m[r][0] * x + m[r][1] * y + m[r][2] * z + m[r][3]) for r in range(3))


def read_nodes(raw: bytes) -> list[dict]:
    """Every mesh node of the GLB: its name, its element identity and its bounds in millimetres (unrounded)."""
    document, binary = _split(raw)
    nodes = document.get("nodes", [])
    parent = {}
    for i, node in enumerate(nodes):
        for child in node.get("children", []):
            if child in parent:
                raise BoundsError("a node with two parents")
            parent[child] = i

    def world(i, depth=0):
        if depth > len(nodes):
            raise BoundsError("a cycle in the node hierarchy")
        m = _local(nodes[i])
        return _matmul(world(parent[i], depth + 1), m) if i in parent else m

    out = []
    for i, node in enumerate(nodes):
        if "mesh" not in node:
            continue
        m = world(i)
        points = []
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            accessor = document["accessors"][primitive["attributes"]["POSITION"]]
            low, high = accessor.get("min"), accessor.get("max")
            if _keeps_axes(m) and isinstance(low, list) and isinstance(high, list) and len(low) == len(high) == 3:
                points += [_apply(m, low), _apply(m, high)]
            else:
                points += [_apply(m, p) for p in _positions(document, binary, accessor)]
        if not points:
            continue
        lo = [min(p[a] for p in points) for a in range(3)]
        hi = [max(p[a] for p in points) for a in range(3)]
        identity = (node.get("extras") or {}).get("ontokin") or {}
        out.append({"node": i, "name": node.get("name"), "element_id": identity.get("element_id"),
                    "bounds": lo + hi})
    return out


def _round(value: float) -> float:
    rounded = round(value / PRECISION_MM) * PRECISION_MM
    return round(rounded, 1) + 0.0  # +0.0 turns -0.0 into 0.0


def under(name, path: str) -> bool:
    """Whether a node's name is the path or a path under it."""
    return isinstance(name, str) and (name == path or name.startswith(path + ".") or name.startswith(path + "["))


def part_bounds(nodes: list[dict], path: str) -> list[float] | None:
    """The six numbers [min x, min y, min z, max x, max y, max z] of a part, rounded to 0.1 mm; None without a mesh."""
    found = [n["bounds"] for n in nodes if under(n["name"], path)]
    if not found:
        return None
    lo = [min(b[a] for b in found) for a in range(3)]
    hi = [max(b[3 + a] for b in found) for a in range(3)]
    return [_round(v) for v in lo + hi]
