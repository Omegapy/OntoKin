"""One reader of both routes' delivered GLBs (C284, TASK-012 and TASK-016; REQ-012, DEC-012).

From a GLB's bytes alone: every node that carries a mesh, with its name, its ``extras``, and its geometry in world
space, in millimetres: the axis-aligned bounds of its vertices after the node's transform and its parents' (TRS or
``matrix``), and its **base bounds**, the bounds of the vertices within ``BASE_BAND_MM`` of its lowest Y. It applies no
axis conversion: glTF's frame is the specifications' frame (Y up, metres; reported in millimetres). It reads the
identity carriers of both routes as they are and judges nothing. Standard library only; it imports no OntoKin module
and no Blender module.
"""
from __future__ import annotations

import hashlib
import json
import math
import struct

BASE_BAND_MM = 0.5
COMPONENT = {5126: ("f", 4), 5123: ("H", 2), 5125: ("I", 4), 5121: ("B", 1)}


class ReaderError(ValueError):
    pass


def split(raw: bytes) -> tuple[dict, bytes]:
    if len(raw) < 20 or raw[:4] != b"glTF":
        raise ReaderError("not a GLB")
    version, length = struct.unpack_from("<II", raw, 4)
    if version != 2 or length != len(raw):
        raise ReaderError("unsupported GLB header")
    chunk_len, chunk_type = struct.unpack_from("<II", raw, 12)
    if chunk_type != 0x4E4F534A:
        raise ReaderError("the first chunk is not JSON")
    document = json.loads(raw[20:20 + chunk_len])
    binary = b""
    offset = 20 + chunk_len
    if offset < len(raw):
        bin_len, bin_type = struct.unpack_from("<II", raw, offset)
        if bin_type != 0x004E4942:
            raise ReaderError("the second chunk is not BIN")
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


def _positions(document: dict, binary: bytes, accessor_index: int) -> list:
    accessor = document["accessors"][accessor_index]
    if accessor.get("type") != "VEC3" or accessor.get("componentType") != 5126 or "sparse" in accessor:
        raise ReaderError("POSITION is not a dense float VEC3 accessor")
    view = document["bufferViews"][accessor["bufferView"]]
    if view.get("buffer", 0) != 0:
        raise ReaderError("an external buffer")
    stride = view.get("byteStride", 12)
    start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
    out = []
    for i in range(accessor["count"]):
        out.append(struct.unpack_from("<fff", binary, start + i * stride))
    return out


def read(raw: bytes) -> dict:
    """Every mesh node of the GLB with its world-space geometry in millimetres."""
    document, binary = split(raw)
    nodes = document.get("nodes", [])
    parent = {}
    for i, node in enumerate(nodes):
        for child in node.get("children", []):
            if child in parent:
                raise ReaderError("a node with two parents")
            parent[child] = i

    def world(i, depth=0):
        if depth > len(nodes):
            raise ReaderError("a cycle in the node hierarchy")
        m = _local(nodes[i])
        return _matmul(world(parent[i], depth + 1), m) if i in parent else m

    parts = []
    for i, node in enumerate(nodes):
        if "mesh" not in node:
            continue
        m = world(i)
        points = []
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            for x, y, z in _positions(document, binary, primitive["attributes"]["POSITION"]):
                points.append(tuple(1000.0 * (m[r][0] * x + m[r][1] * y + m[r][2] * z + m[r][3]) for r in range(3)))
        if not points:
            continue
        lo = [min(p[a] for p in points) for a in range(3)]
        hi = [max(p[a] for p in points) for a in range(3)]
        band = [p for p in points if p[1] <= lo[1] + BASE_BAND_MM]
        base = [[min(p[a] for p in band) for a in range(3)], [max(p[a] for p in band) for a in range(3)]]
        parts.append({"node": i, "name": node.get("name"), "extras": node.get("extras", {}),
                      "bounds": [lo, hi], "base_bounds": base,
                      "place": [(a + b) / 2 for a, b in zip(lo, hi)], "vertices": len(points)})
    return {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
            "generator": document.get("asset", {}).get("generator"), "parts": parts}


def identity(part: dict) -> dict:
    """The route's identity carrier of one part, as it stands: key, class and (Blender route) values."""
    extras = part.get("extras") or {}
    if isinstance(extras.get("ontokin"), dict):
        o = extras["ontokin"]
        element = o.get("element_id")
        cls = o.get("class")
        return {"route": "ontokin", "key": json.dumps(element) if element is not None else None,
                "class": cls.rsplit("/", 1)[-1] if isinstance(cls, str) else None, "values": None}
    if "part_key" in extras or "part_class" in extras:
        values = extras.get("part_values")
        return {"route": "blender", "key": extras.get("part_key"), "class": extras.get("part_class"),
                "values": values if isinstance(values, dict) else None}
    return {"route": None, "key": None, "class": None, "values": None}


def close(a: float, b: float, tolerance: float) -> bool:
    return math.isfinite(a) and math.isfinite(b) and abs(a - b) <= tolerance
