#!/usr/bin/env python3
"""Independent checker of ``ontokin.parametric-glb/0.1`` files (C277, REQ-015, TASK-018).

Decodes the GLB with its own reader and checks, for each object that the document's
``extras.ontokin.objects`` declares:

- the container: glTF 2.0 header, JSON and binary chunks, accessors inside their views, indices
  inside their vertex arrays, POSITION min and max equal to the data;
- finite coordinates and normals, unit normals (within 1e-3, binary32), no triangle with an area
  below 1e-12 m²;
- consistent winding: after positions with identical binary32 bits are welded, no edge is used
  twice in one direction;
- a declared ``closed_solid``: every welded edge is used once in each direction (closure by
  position) and the signed volume is positive, so the winding agrees with the outward side;
- a declared ``open_surface``: every free edge lies on a declared ``boundary`` or ``opening``
  curve, and every vertex of such a curve lies on a free edge.

It imports only the Python standard library and shares no code with the exporter.

    python3 tools/verify_parametric_glb.py FILE.glb [--output REPORT.json]

Exit status 0 when every check passes, 1 when one fails, 2 for an unreadable file.
"""
from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from pathlib import Path

CONTRACT = "ontokin.parametric-glb/0.1"
MIN_AREA_M2 = 1e-12
UNIT_TOLERANCE = 1e-3


class Unreadable(Exception):
    pass


def read_glb(data: bytes):
    if len(data) < 20:
        raise Unreadable("too short for a GLB")
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2 or length != len(data):
        raise Unreadable("not a glTF 2.0 GLB of the stated length")
    offset, document, binary = 12, None, b""
    while offset < len(data):
        if offset + 8 > len(data):
            raise Unreadable("truncated chunk header")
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


def read_accessor(document, binary, index, problems):
    acc = document["accessors"][index]
    view = document["bufferViews"][acc["bufferView"]]
    width = {"SCALAR": 1, "VEC3": 3}[acc["type"]]
    fmt = {5126: "f", 5125: "I"}[acc["componentType"]]
    size = 4 * width
    stride = view.get("byteStride", size)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    end = start + stride * (acc["count"] - 1) + size
    if end > view.get("byteOffset", 0) + view["byteLength"] or end > len(binary):
        problems.append(f"accessor {index} reads outside its buffer view")
        return []
    return [struct.unpack_from("<" + fmt * width, binary, start + k * stride) for k in range(acc["count"])]


def bits(v):
    """Weld key: the binary32 bits of a position, with -0.0 read as +0.0."""
    return struct.pack("<3f", *(c + 0.0 for c in v))


def check(document, binary) -> dict:
    problems = []
    meta = document.get("extras", {}).get("ontokin", {})
    if meta.get("contract") != CONTRACT:
        problems.append(f"document contract is {meta.get('contract')!r}, expected {CONTRACT!r}")
    nodes = {n.get("name"): n for n in document.get("nodes", [])}
    objects = []
    for entry in meta.get("objects", []):
        report = {"object": entry["path"], "declared_kind": entry["declared_kind"], "problems": []}
        local = report["problems"]
        node = nodes.get(entry["path"])
        if node is None or "mesh" not in node:
            local.append("no node with a mesh for the object")
            objects.append(report)
            continue
        mesh = document["meshes"][node["mesh"]]
        weld = {}
        directed = {}
        volume = 0.0
        triangles = 0
        region_ids = {}
        for region in entry["regions"]:
            primitive = mesh["primitives"][region["primitive"]]
            positions = read_accessor(document, binary, primitive["attributes"]["POSITION"], local)
            normals = read_accessor(document, binary, primitive["attributes"]["NORMAL"], local)
            indices = [i[0] for i in read_accessor(document, binary, primitive["indices"], local)]
            acc = document["accessors"][primitive["attributes"]["POSITION"]]
            if positions and ("min" not in acc or "max" not in acc or
                              acc["min"] != [min(p[k] for p in positions) for k in range(3)] or
                              acc["max"] != [max(p[k] for p in positions) for k in range(3)]):
                local.append(f"POSITION min or max of '{region['name']}' differs from its data")
            if len(normals) != len(positions):
                local.append(f"'{region['name']}' has {len(normals)} normals for {len(positions)} positions")
            if len(indices) % 3 or any(i >= len(positions) for i in indices):
                local.append(f"indices of '{region['name']}' are not triangles inside the vertex array")
                continue
            for p in positions:
                if not all(math.isfinite(c) for c in p):
                    local.append(f"a coordinate of '{region['name']}' is not finite")
                    break
            for n in normals:
                if not all(math.isfinite(c) for c in n) or abs(math.sqrt(sum(c * c for c in n)) - 1) > UNIT_TOLERANCE:
                    local.append(f"a normal of '{region['name']}' is not a finite unit vector")
                    break
            ids = [weld.setdefault(bits(p), len(weld)) for p in positions]
            region_ids[region["name"]] = ids
            for k in range(0, len(indices), 3):
                a, b, c = (positions[indices[k + m]] for m in range(3))
                ab = [b[m] - a[m] for m in range(3)]
                ac = [c[m] - a[m] for m in range(3)]
                cr = (ab[1] * ac[2] - ab[2] * ac[1], ab[2] * ac[0] - ab[0] * ac[2], ab[0] * ac[1] - ab[1] * ac[0])
                area = math.sqrt(sum(x * x for x in cr)) / 2
                if not area >= MIN_AREA_M2:
                    local.append(f"a triangle of '{region['name']}' has area {area} m²")
                volume += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                           + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
                triangles += 1
                wa, wb, wc = ids[indices[k]], ids[indices[k + 1]], ids[indices[k + 2]]
                for u, w in ((wa, wb), (wb, wc), (wc, wa)):
                    directed[(u, w)] = directed.get((u, w), 0) + 1
        twice = [e for e, n in directed.items() if n > 1]
        if twice:
            local.append(f"winding is inconsistent: {len(twice)} edges are used twice in one direction")
        free = [(u, w) for (u, w) in directed if (w, u) not in directed]
        report.update(triangles=triangles, welded_vertices=len(weld), free_edges=len(free), signed_volume_m3=volume)
        if entry["declared_kind"] == "closed_solid":
            if free:
                local.append(f"the declared closed solid is open: {len(free)} edges have one face")
            if not volume > 0:
                local.append(f"the signed volume is {volume} m³, not positive: the winding faces inward")
        else:
            declared = set()
            for curve in entry.get("curves", []):
                if curve["kind"] in ("boundary", "opening"):
                    for on in curve["on"]:
                        ids = region_ids.get(on["region"], [])
                        declared |= {ids[i] for i in on["vertices"] if i < len(ids)}
            stray = [e for e in free if not (e[0] in declared and e[1] in declared)]
            if stray:
                local.append(f"{len(stray)} free edges lie on no declared boundary or opening")
            missing = declared - {v for e in free for v in e}
            if missing:
                local.append(f"{len(missing)} vertices of declared boundaries lie on no free edge")
        objects.append(report)
    if not meta.get("objects"):
        problems.append("the document declares no parametric object")
    passed = not problems and all(not o["problems"] for o in objects)
    return {"checker": "tools/verify_parametric_glb.py", "contract": CONTRACT, "problems": problems,
            "objects": objects, "passed": passed}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("glb", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        document, binary = read_glb(args.glb.read_bytes())
        result = check(document, binary)
    except (OSError, ValueError, KeyError, IndexError, Unreadable) as error:
        print(f"unreadable: {error}", file=sys.stderr)
        return 2
    text = json.dumps(result, indent=1, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
