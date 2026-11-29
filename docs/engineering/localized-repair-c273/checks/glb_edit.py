"""Deliberate GLB byte edits for the corruption controls (C273 TASK-016); C272's ``glb_edit`` as practice.

Every edit works on the actual bytes: the JSON chunk is parsed and written back, binary data are
changed in place or appended as new buffer views and accessors, and the container is re-packed
with its padding. ``rewrite`` with no change is the clean twin's path. Standard library only.
"""
from __future__ import annotations

import copy
import json
import struct

JSON_CHUNK, BIN_CHUNK = 0x4E4F534A, 0x004E4942
CODES = {5126: ("f", 4), 5123: ("H", 2), 5125: ("I", 4), 5121: ("B", 1)}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def split(raw: bytes) -> tuple[dict, bytearray]:
    magic, version, length = struct.unpack_from("<III", raw)
    assert magic == 0x46546C67 and version == 2 and length == len(raw), "not a complete GLB 2.0 container"
    size, kind = struct.unpack_from("<II", raw, 12)
    assert kind == JSON_CHUNK
    document = json.loads(raw[20:20 + size])
    offset = 20 + size
    binary = bytearray()
    if offset < len(raw):
        bsize, bkind = struct.unpack_from("<II", raw, offset)
        assert bkind == BIN_CHUNK
        binary = bytearray(raw[offset + 8: offset + 8 + bsize])
    return document, binary


def join(document: dict, binary: bytes) -> bytes:
    text = json.dumps(document, separators=(",", ":"), ensure_ascii=False, allow_nan=True).encode("utf-8")
    text += b" " * (-len(text) % 4)
    binary = bytes(binary) + b"\0" * (-len(binary) % 4)
    if document.get("buffers"):
        document_length = document["buffers"][0]["byteLength"]
        assert document_length <= len(binary)
    total = 12 + 8 + len(text) + (8 + len(binary) if binary else 0)
    out = struct.pack("<III", 0x46546C67, 2, total) + struct.pack("<II", len(text), JSON_CHUNK) + text
    if binary:
        out += struct.pack("<II", len(binary), BIN_CHUNK) + binary
    return out


def rewrite(raw: bytes, change=None) -> bytes:
    """Parse and re-pack the GLB, applying ``change(document, binary)`` when given."""
    document, binary = split(raw)
    if change is not None:
        result = change(document, binary)
        if isinstance(result, tuple) and len(result) == 2:
            document, binary = result
    return join(document, binary)


def layout(document: dict, accessor: int) -> tuple[int, int, int, str, int]:
    """(byte offset in the BIN data, count, stride, struct code, width) of one accessor."""
    a = document["accessors"][accessor]
    view = document["bufferViews"][a["bufferView"]]
    code, size = CODES[a["componentType"]]
    width = WIDTH[a["type"]]
    stride = view.get("byteStride", size * width)
    return view.get("byteOffset", 0) + a.get("byteOffset", 0), a["count"], stride, code, width


def read(document: dict, binary: bytes, accessor: int) -> list:
    start, count, stride, code, width = layout(document, accessor)
    return [list(struct.unpack_from("<" + code * width, binary, start + i * stride)) for i in range(count)]


def write(document: dict, binary: bytearray, accessor: int, element: int, values) -> None:
    start, count, stride, code, width = layout(document, accessor)
    assert 0 <= element < count and len(values) == width
    struct.pack_into("<" + code * width, binary, start + element * stride, *values)


def append(document: dict, binary: bytearray, values: list, component: int, kind: str, minmax: bool = False) -> int:
    """Append a tightly packed accessor at the end of the BIN data; returns its index."""
    code, _ = CODES[component]
    flat = [x for v in values for x in v]
    data = struct.pack("<" + code * len(flat), *flat)
    while len(binary) % 4:
        binary.append(0)
    document["bufferViews"].append({"buffer": 0, "byteLength": len(data), "byteOffset": len(binary)})
    binary += data
    document["buffers"][0]["byteLength"] = len(binary)
    accessor = {"bufferView": len(document["bufferViews"]) - 1, "componentType": component, "count": len(values), "type": kind}
    if minmax:
        accessor["min"] = [min(v[k] for v in values) for k in range(len(values[0]))]
        accessor["max"] = [max(v[k] for v in values) for k in range(len(values[0]))]
    document["accessors"].append(accessor)
    return len(document["accessors"]) - 1


def node_by_key(document: dict, key: list) -> int | None:
    for i, node in enumerate(document.get("nodes", [])):
        extras = node.get("extras")
        if isinstance(extras, dict) and isinstance(extras.get("assembly"), dict) and extras["assembly"].get("key") == key:
            return i
    return None


def channel(document: dict, node: int, path: str) -> tuple[int, dict] | None:
    for a, animation in enumerate(document.get("animations", [])):
        for c in animation.get("channels", []):
            if c.get("target") == {"node": node, "path": path}:
                return a, animation["samplers"][c["sampler"]]
    return None


def delete_node(document: dict, index: int | None) -> None:
    """Delete one node and re-map every node index (children, scene roots, animation targets).

    ``index`` None runs the same re-mapping with nothing deleted: the clean twin's path.
    """
    nodes = document["nodes"]
    gone = index if index is not None else len(nodes)
    if index is not None:
        del nodes[index]

    def remap(i):
        return i - 1 if i > gone else i
    for node in nodes:
        if "children" in node:
            children = [remap(c) for c in node["children"] if c != gone]
            if children:
                node["children"] = children
            else:
                del node["children"]
    for scene in document.get("scenes", []):
        scene["nodes"] = [remap(n) for n in scene.get("nodes", []) if n != gone]
    for animation in document.get("animations", []):
        kept = []
        for c in animation.get("channels", []):
            target = c.get("target", {})
            if target.get("node") == gone:
                continue
            if "node" in target:
                target["node"] = remap(target["node"])
            kept.append(c)
        animation["channels"] = kept


def duplicate_node(document: dict, index: int) -> int:
    """Append a copy of a node (and of its subtree's root only) as another child of the same parent."""
    copy_node = copy.deepcopy(document["nodes"][index])
    copy_node.pop("children", None)
    document["nodes"].append(copy_node)
    new = len(document["nodes"]) - 1
    for node in document["nodes"]:
        if index in node.get("children", []):
            node["children"].append(new)
            break
    else:
        document["scenes"][0]["nodes"].append(new)
    return new
