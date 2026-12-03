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
- a declared ``open_surface``: every free edge joins two vertices of one declared ``boundary`` or
  ``opening`` curve, and every vertex of such a curve lies on a free edge;
- the normals (``check_normals``, review 1 M1): corners at one position inside a smooth region
  agree within T8 (0.01 degrees), corners at a declared sharp edge differ by more than T9, every
  corner normal lies on its triangle's front side, and, given the sidecar, the declared sharp-edge
  curves are exactly the sidecar recipe's sharp knots.

A sidecar is read under ``ontokin.semantic-export/0.2``, ``/0.3`` (the bounded joint) or ``/0.4`` (the
knotwise and square section joints, C280); another contract, or a section joint other than "smooth",
"bounded", "knotwise" or "square", is a problem. A section joint changes which smooth surface a loft
denotes and declares no sharp edge (specification sections 4.6 and 4.7), so the delivered normals are
judged by the same rows T8 and T9.

It imports only the Python standard library and shares no code with the exporter.

    python3 tools/verify_parametric_glb.py FILE.glb [--sidecar FILE.semantic.json] [--output REPORT.json]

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
SIDECAR_CONTRACTS = ("ontokin.semantic-export/0.2", "ontokin.semantic-export/0.3", "ontokin.semantic-export/0.4")
SECTION_JOINTS = ("smooth", "bounded", "knotwise", "square")
MIN_AREA_M2 = 1e-12
UNIT_TOLERANCE = 1e-3
NORMAL_TOLERANCE_DEG = 0.01  # T8 and T9 of C277's tolerance table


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
            declared, curves_of = set(), {}
            for number, curve in enumerate(entry.get("curves", [])):
                if curve["kind"] in ("boundary", "opening"):
                    for on in curve["on"]:
                        ids = region_ids.get(on["region"], [])
                        for i in on["vertices"]:
                            if i < len(ids):
                                declared.add(ids[i])
                                curves_of.setdefault(ids[i], set()).add(number)
            # Both ends of a free edge must lie on one and the same declared curve (review 1, O8).
            stray = [e for e in free if not (curves_of.get(e[0], set()) & curves_of.get(e[1], set()))]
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


def _angle_deg(a, b) -> float:
    dot = sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
    return math.degrees(math.acos(max(-1.0, min(1.0, dot))))


def declared_sharp_names(geometry: dict) -> set:
    """Names of the sharp-edge curves that a sidecar recipe declares (SPECIFICATION 4.1 to 4.5)."""
    if geometry.get("operation") == "mirror":
        inner = declared_sharp_names(geometry.get("source", {}))
        return inner | {name + ":mirror" for name in inner}
    profile = geometry.get("profile") or (geometry.get("sections") or [{}])[0].get("profile") or {}
    knots = profile.get("knots", [])
    if profile.get("closure") == "open":
        knots = knots[1:-1]  # the end knots of an open profile are boundaries, not edges
    return {k["name"] for k in knots if k.get("joint") == "sharp"}


def check_normals(document, binary, sidecar=None, tolerance_deg=NORMAL_TOLERANCE_DEG) -> dict:
    """Delivered normals against the declaration of smooth regions and sharp edges (REQ-011, T8, T9).

    Decodes NORMAL and POSITION itself. Corners are grouped by the binary32 bits of their position
    across all regions of an object. A group is sharp when one of its vertices lies on a declared
    ``sharp_edge`` curve or on a shared boundary that is a crease (``join`` "sharp", or a cap's
    boundary); every other group lies inside a smooth region. Inside a smooth region the normals
    of a group must agree within T8; at a sharp group they must differ by more than T9. Every
    corner normal must lie on its triangle's front side. With a sidecar, the declared sharp-edge
    curves must be exactly the sharp knots that the sidecar's recipe declares.
    """
    problems = []
    meta = document.get("extras", {}).get("ontokin", {})
    nodes = {n.get("name"): n for n in document.get("nodes", [])}
    recipes = {}
    if sidecar is not None and sidecar.get("contract") not in SIDECAR_CONTRACTS:
        problems.append(f"sidecar contract {sidecar.get('contract')!r} is not one this checker reads: {', '.join(SIDECAR_CONTRACTS)}")
        sidecar = None
    for obj in (sidecar or {}).get("objects", []):
        if obj.get("geometry", {}).get("kind") == "parametric":
            recipes[obj["path"]] = obj["geometry"]
            loft = obj["geometry"].get("source", obj["geometry"])
            for section in loft.get("sections", []):
                if section.get("joint", "smooth") not in SECTION_JOINTS:
                    problems.append(f"{obj['path']}: section {section.get('name')!r} names the unknown joint "
                                    f"{section.get('joint')!r}")
    objects = []
    for entry in meta.get("objects", []):
        local = []
        node = nodes.get(entry["path"])
        if node is None or "mesh" not in node:
            objects.append({"object": entry["path"], "problems": ["no node with a mesh for the object"]})
            continue
        mesh = document["meshes"][node["mesh"]]
        groups, region_data, back_facing = {}, {}, 0
        for region in entry["regions"]:
            primitive = mesh["primitives"][region["primitive"]]
            positions = read_accessor(document, binary, primitive["attributes"]["POSITION"], local)
            normals = read_accessor(document, binary, primitive["attributes"]["NORMAL"], local)
            indices = [i[0] for i in read_accessor(document, binary, primitive["indices"], local)]
            region_data[region["name"]] = positions
            for i, p in enumerate(positions):
                groups.setdefault(bits(p), []).append(normals[i])
            for k in range(0, len(indices) - 2, 3):
                a, b, c = (positions[indices[k + m]] for m in range(3))
                ab = [b[m] - a[m] for m in range(3)]
                ac = [c[m] - a[m] for m in range(3)]
                face = (ab[1] * ac[2] - ab[2] * ac[1], ab[2] * ac[0] - ab[0] * ac[2], ab[0] * ac[1] - ab[1] * ac[0])
                if any(sum(f * n for f, n in zip(face, normals[indices[k + m]])) <= 0 for m in range(3)):
                    back_facing += 1
        sharp_keys, sharp_curves = set(), set()
        for curve in entry.get("curves", []):
            crease = curve["kind"] == "sharp_edge" or (curve["kind"] == "shared_boundary" and (
                curve.get("join") == "sharp" or any(":cap-" in on["region"] for on in curve["on"])))
            if curve["kind"] == "sharp_edge":
                sharp_curves.add(curve["name"])
            if crease:
                for on in curve["on"]:
                    positions = region_data.get(on["region"], [])
                    sharp_keys |= {bits(positions[i]) for i in on["vertices"] if i < len(positions)}
        smooth_worst, sharp_least, shared = 0.0, None, 0
        for key, normals in groups.items():
            if len(normals) < 2:
                continue
            shared += 1
            spread = max(_angle_deg(u, v) for i, u in enumerate(normals) for v in normals[i + 1:])
            if key in sharp_keys:
                sharp_least = spread if sharp_least is None else min(sharp_least, spread)
            else:
                smooth_worst = max(smooth_worst, spread)
        if smooth_worst > tolerance_deg:
            local.append(f"normals inside a smooth region differ by {smooth_worst:.6f} degrees (T8: at most {tolerance_deg})")
        if sharp_least is not None and not sharp_least > tolerance_deg:
            local.append(f"normals across a declared sharp edge differ by only {sharp_least:.6f} degrees (T9)")
        if back_facing:
            local.append(f"{back_facing} triangles have a corner normal on their back side")
        if entry["path"] in recipes:
            expected = declared_sharp_names(recipes[entry["path"]])
            if expected != sharp_curves:
                local.append(f"sharp-edge curves {sorted(sharp_curves)} differ from the sidecar's sharp knots {sorted(expected)}")
        objects.append({"object": entry["path"], "shared_positions": len([g for g in groups.values() if len(g) > 1]),
                        "sharp_positions": len(sharp_keys), "smooth_max_deg": smooth_worst,
                        "sharp_min_deg": sharp_least, "back_facing_triangles": back_facing,
                        "sidecar_compared": entry["path"] in recipes, "problems": local})
    if not meta.get("objects"):
        problems.append("the document declares no parametric object")
    return {"checker": "tools/verify_parametric_glb.py (normals)", "tolerance_deg": tolerance_deg,
            "problems": problems, "objects": objects,
            "passed": not problems and all(not o["problems"] for o in objects)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("glb", type=Path)
    parser.add_argument("--sidecar", type=Path, help="the semantic sidecar, to compare the declared sharp edges")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        document, binary = read_glb(args.glb.read_bytes())
        result = check(document, binary)
        sidecar = json.loads(args.sidecar.read_text(encoding="utf-8")) if args.sidecar else None
        result["normals"] = check_normals(document, binary, sidecar)
        result["passed"] = result["passed"] and result["normals"]["passed"]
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
