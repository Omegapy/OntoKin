"""Read each part's vertices, normals and node pose from a delivered GLB (TASK-015).

Runs in OntoKin's environment and reads only the delivered file:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/glb_parts.py GLB --out PARTS.json

The output maps each part's element ID (from the node's extras.ontokin.element_id, joined by '/')
to {"node", "translation", "rotation_xyzw", "vertices", "normals"}, with vertices and normals in the
node's local frame, in source meters. compare/compare.py import reads it with --glb-parts. The file
starts with the GLB's own SHA-256 so that the check names the bytes it used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
from pathlib import Path

COMPONENTS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
FORMATS = {5126: "f", 5123: "H", 5125: "I"}


def read_glb(data: bytes):
    magic, version, _length = struct.unpack("<4sII", data[:12])
    if magic != b"glTF" or version != 2:
        raise ValueError("not a glTF 2.0 binary")
    json_length, json_type = struct.unpack("<I4s", data[12:20])
    if json_type != b"JSON":
        raise ValueError("first chunk is not JSON")
    gltf = json.loads(data[20:20 + json_length])
    offset = 20 + json_length
    bin_length, bin_type = struct.unpack("<I4s", data[offset:offset + 8])
    if bin_type != b"BIN\x00":
        raise ValueError("second chunk is not BIN")
    return gltf, data[offset + 8:offset + 8 + bin_length]


def accessor(gltf: dict, binary: bytes, index: int) -> list:
    acc = gltf["accessors"][index]
    view = gltf["bufferViews"][acc["bufferView"]]
    width = COMPONENTS[acc["type"]]
    fmt = FORMATS[acc["componentType"]]
    size = struct.calcsize(fmt)
    stride = view.get("byteStride", width * size)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    out = []
    for i in range(acc["count"]):
        base = start + i * stride
        values = struct.unpack_from("<" + fmt * width, binary, base)
        out.append(list(values) if width > 1 else values[0])
    return out


def parts(data: bytes) -> dict:
    gltf, binary = read_glb(data)
    out = {}
    for index, node in enumerate(gltf["nodes"]):
        meta = node.get("extras", {}).get("ontokin")
        if meta is None or "mesh" not in node:
            continue
        key = "/".join(meta["element_id"])
        vertices, normals = [], []
        for primitive in gltf["meshes"][node["mesh"]]["primitives"]:
            vertices += accessor(gltf, binary, primitive["attributes"]["POSITION"])
            if "NORMAL" in primitive["attributes"]:
                normals += accessor(gltf, binary, primitive["attributes"]["NORMAL"])
        out[key] = {"node": index, "name": node.get("name"), "translation": node.get("translation", [0.0, 0.0, 0.0]),
                    "rotation_xyzw": node.get("rotation", [0.0, 0.0, 0.0, 1.0]), "vertices": vertices, "normals": normals}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("glb", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    data = args.glb.read_bytes()
    result = {"glb_sha256": "sha256:" + hashlib.sha256(data).hexdigest(), **parts(data)}
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"glb_sha256": result["glb_sha256"], "parts": sorted(k for k in result if k != "glb_sha256")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
