"""Byte-level edits of a GLB for the Director's end-to-end controls (TASK-025).

The controls alter the actual bytes of a delivered GLB before any check reads them. This module
is the Director's own small editor; it is separate from the checking worker's reader and from its
corruption controls, so that a fault presented to the checks does not come from the checks' own
code. It finds nodes by ``extras.assembly.key`` and animation channels by node and path, and it
rewrites stored float32 values in place; the JSON chunk is left byte-identical unless an edit
needs to change it. Standard library only; it computes no expected value.
"""
from __future__ import annotations

import json
import struct

JSON_CHUNK, BIN_CHUNK = 0x4E4F534A, 0x004E4942


class EditError(ValueError):
    pass


def split(raw: bytes) -> tuple[dict, bytes, bytes]:
    """The parsed JSON, the raw JSON chunk bytes and the BIN chunk payload."""
    magic, version, length = struct.unpack_from("<4sII", raw, 0)
    if magic != b"glTF" or version != 2 or length != len(raw):
        raise EditError("not a GLB 2.0 container")
    json_len, json_type = struct.unpack_from("<II", raw, 12)
    if json_type != JSON_CHUNK:
        raise EditError("first chunk is not JSON")
    json_bytes = raw[20:20 + json_len]
    offset = 20 + json_len
    bin_len, bin_type = struct.unpack_from("<II", raw, offset)
    if bin_type != BIN_CHUNK:
        raise EditError("second chunk is not BIN")
    return json.loads(json_bytes), json_bytes, raw[offset + 8: offset + 8 + bin_len]


def join(json_bytes: bytes, binary: bytes) -> bytes:
    """A GLB from a JSON chunk (padded with spaces) and a BIN payload (padded with zeros)."""
    json_bytes = json_bytes + b" " * (-len(json_bytes) % 4)
    binary = binary + b"\x00" * (-len(binary) % 4)
    total = 12 + 8 + len(json_bytes) + 8 + len(binary)
    return (struct.pack("<4sII", b"glTF", 2, total) + struct.pack("<II", len(json_bytes), JSON_CHUNK) + json_bytes
            + struct.pack("<II", len(binary), BIN_CHUNK) + binary)


def node_index(doc: dict, key: list[str]) -> int:
    hits = [i for i, n in enumerate(doc.get("nodes", [])) if (n.get("extras") or {}).get("assembly", {}).get("key") == key]
    if len(hits) != 1:
        raise EditError(f"node with key {key} found {len(hits)} times")
    return hits[0]


def _accessor_slots(doc: dict, index: int) -> tuple[int, int, int, int]:
    acc = doc["accessors"][index]
    if acc.get("componentType") != 5126:
        raise EditError("accessor is not float32")
    width = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[acc["type"]]
    view = doc["bufferViews"][acc["bufferView"]]
    stride = view.get("byteStride", 4 * width)
    return view.get("byteOffset", 0) + acc.get("byteOffset", 0), stride, width, acc["count"]


def read_floats(doc: dict, binary: bytes, index: int) -> list[list[float]]:
    start, stride, width, count = _accessor_slots(doc, index)
    return [list(struct.unpack_from("<" + "f" * width, binary, start + i * stride)) for i in range(count)]


def channel(doc: dict, node: int, path: str) -> tuple[int, int]:
    """The (input, output) accessors of the only animation's channel for node and path."""
    animations = doc.get("animations", [])
    hits = [(a, c) for a in animations for c in a["channels"]
            if c["target"].get("node") == node and c["target"]["path"] == path]
    if len(hits) != 1:
        raise EditError(f"channel {path} of node {node} found {len(hits)} times")
    anim, ch = hits[0]
    sampler = anim["samplers"][ch["sampler"]]
    return sampler["input"], sampler["output"]


def set_output(raw: bytes, key: list[str], path: str, time_s: float, change) -> bytes:
    """Apply ``change(values) -> values`` to the stored keyframe of key's channel at time_s."""
    doc, json_bytes, binary = split(raw)
    node = node_index(doc, key)
    inp, out = channel(doc, node, path)
    times = [t[0] for t in read_floats(doc, binary, inp)]
    hits = [i for i, t in enumerate(times) if abs(t - time_s) <= 1e-6]
    if len(hits) != 1:
        raise EditError(f"keyframe at {time_s} s found {len(hits)} times")
    start, stride, width, _ = _accessor_slots(doc, out)
    offset = start + hits[0] * stride
    values = list(struct.unpack_from("<" + "f" * width, binary, offset))
    new = bytearray(binary)
    struct.pack_into("<" + "f" * width, new, offset, *change(values))
    return join(json_bytes, bytes(new))


def edit_json(raw: bytes, change) -> bytes:
    """Apply ``change(document)`` to the parsed JSON chunk; the BIN chunk keeps its bytes."""
    doc, _, binary = split(raw)
    doc = change(doc)
    return join(json.dumps(doc, separators=(",", ":"), allow_nan=False).encode("utf-8"), binary)


def map_outputs(raw: bytes, key: list[str], path: str, change) -> bytes:
    """Apply ``change(values) -> values`` to every stored keyframe of key's channel."""
    doc, json_bytes, binary = split(raw)
    node = node_index(doc, key)
    _, out = channel(doc, node, path)
    start, stride, width, count = _accessor_slots(doc, out)
    new = bytearray(binary)
    for i in range(count):
        offset = start + i * stride
        values = list(struct.unpack_from("<" + "f" * width, new, offset))
        struct.pack_into("<" + "f" * width, new, offset, *change(values))
    return join(json_bytes, bytes(new))
