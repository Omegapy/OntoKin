"""C273 reader of the Blender route's GLB (TASK-015, REQ-014; contract version 3, section 3.4).

From the GLB's bytes alone it reports the identities (``extras.assembly.key``), names, hierarchy,
local geometry, materials, extras, the animation and the composed local-to-world transform of
every node at the seven observation times, each with the artifact's SHA-256 and a concrete node,
accessor, buffer view or JSON-pointer reference, in glTF 2.0's frame (right-handed, +Y up, metres,
seconds). It applies no axis or unit conversion and normalizes no quaternion: a composed rotation
is the product of the stored quaternions along the chain, and the raw matrix is composed from the
stored values as they are.

It refuses, with a typed ``ReaderFault`` and no observation, a file it cannot read as contract
3.4's profile (the list of section 3.4: container, chunks, JSON, bounds, external URI,
``extensionsRequired``, sparse or out-of-range accessors, component types and shapes, nonfinite
stored numbers, ``matrix``, primitive modes, the scene index, two parents or a cycle, channels
that target weights or no node, interpolations other than LINEAR). Everything else is reported as
observed, for the shared checks to judge: node count and keys, roots and hierarchy, every scale,
the tessellation, colors, stored times (a missing time leaves its pose missing), shared meshes and
accessors, ``asset.generator`` and every extras object.

The reader computes no expected value. Standard library only, plus C255's constants (the seven
times and the 1e-6 s time limit) from C255 loaded from its pinned bytes; it imports no OntoKin
product module and nothing of the Blender design.
"""
from __future__ import annotations

import hashlib
import json
import math
import struct

import c255

ORACLE = c255.oracle()
SCHEMA = "ontokin.c273.glb-reading/1"
TIMES = tuple(ORACLE.TIMES)
TIME_LIMIT = ORACLE.DELIVERY_TIME
GLB_MAGIC, JSON_CHUNK, BIN_CHUNK = 0x46546C67, 0x4E4F534A, 0x004E4942
LIMITS = {"bytes": 4 * 1024 * 1024, "json_bytes": 2 * 1024 * 1024, "json_depth": 64, "nodes": 64,
          "meshes": 64, "materials": 64, "accessors": 1024, "bufferViews": 1024, "buffers": 1,
          "scenes": 8, "animations": 8, "channels": 512, "samplers": 512, "primitives": 8,
          "children": 64, "elements": 65536, "decoded_components": 2_000_000, "location_chars": 4096}
COMPONENTS = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 2), 5123: ("H", 2), 5125: ("I", 4), 5126: ("f", 4)}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT2": 4, "MAT3": 9, "MAT4": 16}
ROLES = {  # the profile's accessor roles: allowed component types and shape
    "POSITION": ((5126,), "VEC3"), "NORMAL": ((5126,), "VEC3"), "indices": ((5121, 5123, 5125), "SCALAR"),
    "time": ((5126,), "SCALAR"), "translation": ((5126,), "VEC3"), "scale": ((5126,), "VEC3"),
    "rotation": ((5126,), "VEC4")}
PATHS = ("translation", "rotation", "scale")
DEFAULTS = {"translation": [0.0, 0.0, 0.0], "rotation": [0.0, 0.0, 0.0, 1.0], "scale": [1.0, 1.0, 1.0]}


class ReaderFault(ValueError):
    """The file cannot be read as contract 3.4's profile; no observation is reported."""

    def __init__(self, code: str, detail: str):
        self.code, self.detail = code, detail
        super().__init__(f"{code}: {detail}")


def require(condition, code: str, detail: str) -> None:
    if not condition:
        raise ReaderFault(code, detail)


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _strict_json(raw: bytes):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "JSON_DUPLICATE", f"duplicate key {key!r}")
            result[key] = value
        return result

    def constant(text):
        raise ReaderFault("NONFINITE", f"JSON constant {text}")

    def finite(text):
        value = float(text)
        require(math.isfinite(value), "NONFINITE", f"JSON number {text}")
        return value
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant, parse_float=finite)
    except UnicodeDecodeError as error:
        raise ReaderFault("JSON_MALFORMED", "the JSON chunk is not UTF-8") from error
    except json.JSONDecodeError as error:
        raise ReaderFault("JSON_MALFORMED", f"invalid JSON at character {error.pos}") from error
    except RecursionError as error:
        raise ReaderFault("LIMIT", "JSON nesting") from error
    pending = [(value, 1)]
    while pending:
        item, depth = pending.pop()
        require(depth <= LIMITS["json_depth"], "LIMIT", "JSON nesting depth")
        if isinstance(item, dict):
            pending.extend((v, depth + 1) for v in item.values())
        elif isinstance(item, list):
            pending.extend((v, depth + 1) for v in item)
    return value


def _is_int(value) -> bool:
    return type(value) is int


def _number(value) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def _index(value, size: int, where: str) -> int:
    require(_is_int(value) and 0 <= value < size, "INDEX", f"{where}: index out of range")
    return value


def _table(document: dict, name: str) -> list:
    value = document.get(name, [])
    require(type(value) is list, "SHAPE", f"/{name} is not a list")
    require(len(value) <= LIMITS.get(name, 1024), "LIMIT", f"/{name}: more than {LIMITS.get(name, 1024)}")
    require(all(type(item) is dict for item in value), "SHAPE", f"/{name} holds a non-object")
    return value


def _numbers(value, count: int, where: str) -> list:
    require(type(value) is list and len(value) == count and all(_number(x) for x in value),
            "SHAPE", f"{where}: {count} finite numbers")
    return list(value)


def _find_key(value, key: str, pointer: str, found: list) -> None:
    """Every JSON pointer at which a glTF object holds ``key``; the content of extras is not searched."""
    if isinstance(value, dict):
        if key in value:
            found.append(pointer + "/" + key)
        for k, v in value.items():
            if k != "extras":
                _find_key(v, key, pointer + "/" + str(k).replace("~", "~0").replace("/", "~1"), found)
    elif isinstance(value, list):
        for i, v in enumerate(value):
            _find_key(v, key, f"{pointer}/{i}", found)


class _Reader:
    def __init__(self, raw: bytes, artifact_name: str):
        require(type(raw) is bytes, "GLB_INPUT", "the artifact must be bytes")
        require(type(artifact_name) is str and artifact_name and "/" not in artifact_name and "\\" not in artifact_name,
                "ARTIFACT_NAME", "one file basename")
        require(len(raw) <= LIMITS["bytes"], "LIMIT", f"more than {LIMITS['bytes']} bytes")
        require(len(raw) >= 20, "GLB_TRUNCATED", "shorter than a GLB header and one chunk header")
        magic, version, length = struct.unpack_from("<III", raw)
        require(magic == GLB_MAGIC, "GLB_HEADER", "magic")
        require(version == 2, "GLB_HEADER", "container version 2")
        require(length == len(raw), "GLB_TRUNCATED" if length > len(raw) else "GLB_HEADER", "declared length differs from the bytes")
        chunks, offset = [], 12
        while offset < len(raw):
            require(offset + 8 <= len(raw), "GLB_CHUNK", "truncated chunk header")
            size, kind = struct.unpack_from("<II", raw, offset)
            require(size % 4 == 0, "GLB_CHUNK", "chunk length not a multiple of four")
            require(offset + 8 + size <= len(raw), "GLB_CHUNK", "chunk beyond the file")
            chunks.append((kind, offset + 8, size))
            offset += 8 + size
        require(chunks and chunks[0][0] == JSON_CHUNK, "GLB_CHUNK", "the first chunk must be JSON")
        require(len(chunks) <= 2 and all(kind == BIN_CHUNK for kind, _, _ in chunks[1:]), "GLB_CHUNK",
                "only one JSON chunk and one BIN chunk")
        _, json_start, json_size = chunks[0]
        require(json_size <= LIMITS["json_bytes"], "LIMIT", "JSON chunk size")
        self.document = _strict_json(raw[json_start:json_start + json_size])
        require(type(self.document) is dict, "JSON_ROOT", "the JSON root must be an object")
        self.raw, self.name, self.sha = raw, artifact_name, sha256(raw)
        self.bin_offset, self.bin_size = (chunks[1][1], chunks[1][2]) if len(chunks) == 2 else (None, 0)
        self.decoded = 0
        self.cache = {}

    # -- buffers, views and accessors ---------------------------------------------------------
    def profile(self):
        d = self.document
        require(not d.get("extensionsRequired"), "EXTENSION_REQUIRED", "extensionsRequired")
        buffers = _table(d, "buffers") if "buffers" in d else []
        require(len(buffers) <= 1, "EXTERNAL_URI", "a second buffer can only be an external or data URI")
        for i, buffer in enumerate(buffers):
            require("uri" not in buffer, "EXTERNAL_URI", f"/buffers/{i}/uri")
        for i, image in enumerate(_table(d, "images") if "images" in d else []):
            require("uri" not in image, "EXTERNAL_URI", f"/images/{i}/uri")
        self.buffer_size = 0
        if buffers:
            size = buffers[0].get("byteLength")
            require(_is_int(size) and size >= 0, "BUFFER", "/buffers/0/byteLength")
            require(self.bin_offset is not None, "BUFFER", "buffer 0 without a BIN chunk")
            require(0 <= self.bin_size - size <= 3, "BUFFER", "BIN chunk length and buffer byteLength")
            self.buffer_size = size
        self.views = _table(d, "bufferViews") if "bufferViews" in d else []
        for i, view in enumerate(self.views):
            require(_is_int(view.get("buffer")) and view["buffer"] == 0 and buffers, "BUFFER_VIEW", f"/bufferViews/{i}/buffer")
            start, length = view.get("byteOffset", 0), view.get("byteLength")
            require(_is_int(start) and start >= 0 and _is_int(length) and length >= 1, "BUFFER_VIEW", f"/bufferViews/{i}")
            require(start + length <= self.buffer_size, "BUFFER_VIEW_RANGE", f"/bufferViews/{i}")
            if "byteStride" in view:
                stride = view["byteStride"]
                require(_is_int(stride) and 4 <= stride <= 252 and stride % 4 == 0, "ACCESSOR_STRIDE", f"/bufferViews/{i}/byteStride")
        self.accessors = _table(d, "accessors") if "accessors" in d else []
        for i, accessor in enumerate(self.accessors):
            self._accessor_layout(i)

    def _accessor_layout(self, index: int) -> dict:
        a = self.accessors[index]
        where = f"/accessors/{index}"
        require("sparse" not in a, "SPARSE_ACCESSOR", where)
        require(a.get("normalized", False) is False, "ACCESSOR_TYPE", where + " normalized")
        require("bufferView" in a, "ACCESSOR_VIEW", where + " without a buffer view")
        view_index = _index(a["bufferView"], len(self.views), where + "/bufferView")
        view = self.views[view_index]
        component, shape = a.get("componentType"), a.get("type")
        require(component in COMPONENTS and shape in WIDTH, "ACCESSOR_TYPE", where)
        count, local = a.get("count"), a.get("byteOffset", 0)
        require(_is_int(count) and 1 <= count <= LIMITS["elements"], "LIMIT" if _is_int(count) and count > 0 else "ACCESSOR_COUNT", where + "/count")
        require(_is_int(local) and local >= 0, "ACCESSOR_RANGE", where + "/byteOffset")
        code, size = COMPONENTS[component]
        element = size * WIDTH[shape]
        stride = view.get("byteStride", element)
        require(stride >= element, "ACCESSOR_STRIDE", where)
        start = view.get("byteOffset", 0) + local
        require(local % size == 0 and start % size == 0, "ACCESSOR_ALIGNMENT", where)
        require(local + (count - 1) * stride + element <= view["byteLength"], "ACCESSOR_RANGE", where + " beyond its buffer view")
        return {"accessor": index, "bufferView": view_index, "componentType": component, "type": shape,
                "count": count, "stride": stride, "element": element, "code": code, "bufferByteOffset": start,
                "glbByteOffset": self.bin_offset + start, "viewHasStride": "byteStride" in view}

    def accessor(self, index, role: str, where: str) -> tuple[list, dict]:
        index = _index(index, len(self.accessors), where)
        key = (index, role)
        if key in self.cache:
            return self.cache[key]
        layout = self._accessor_layout(index)
        components, shape = ROLES[role]
        require(layout["componentType"] in components and layout["type"] == shape, "ACCESSOR_TYPE",
                f"/accessors/{index} as {role}: {layout['componentType']} {layout['type']}")
        if role not in ("POSITION", "NORMAL"):
            require(not layout["viewHasStride"], "ACCESSOR_STRIDE", f"/accessors/{index}: only vertex attributes may have a stride")
        width = WIDTH[shape]
        require(self.decoded + layout["count"] * width <= LIMITS["decoded_components"], "LIMIT", "decoded components")
        self.decoded += layout["count"] * width
        fmt = "<" + layout["code"] * width
        values = []
        for row in range(layout["count"]):
            item = list(struct.unpack_from(fmt, self.raw, layout["glbByteOffset"] + row * layout["stride"]))
            if layout["code"] == "f":
                require(all(math.isfinite(x) for x in item), "NONFINITE", f"/accessors/{index} element {row}")
            values.append(item)
        origin = {k: layout[k] for k in ("accessor", "bufferView", "componentType", "type", "count", "bufferByteOffset", "glbByteOffset")}
        self.cache[key] = (values, origin)
        return values, origin

    # -- the whole reading --------------------------------------------------------------------
    def read(self) -> dict:
        d = self.document
        self.profile()
        asset = d.get("asset")
        require(type(asset) is dict, "SHAPE", "/asset")
        scene_index = d.get("scene")
        require(scene_index is None or scene_index == 0 and _is_int(scene_index), "SCENE_INDEX", "a scene index other than 0")
        scenes = _table(d, "scenes") if "scenes" in d else []
        if scene_index == 0:
            require(scenes, "SCENE_INDEX", "scene 0 does not exist")
        nodes = _table(d, "nodes") if "nodes" in d else []
        meshes = _table(d, "meshes") if "meshes" in d else []
        materials = _table(d, "materials") if "materials" in d else []
        parent = {}
        for i, node in enumerate(nodes):
            require("matrix" not in node, "NODE_MATRIX", f"/nodes/{i}/matrix")
            children = node.get("children", [])
            require(type(children) is list and len(children) <= LIMITS["children"], "SHAPE", f"/nodes/{i}/children")
            for c in children:
                _index(c, len(nodes), f"/nodes/{i}/children")
                require(c not in parent, "NODE_PARENTS", f"node {c} has two parents")
                require(c != i, "NODE_CYCLE", f"node {i} is its own child")
                parent[c] = i
            for path, count in (("translation", 3), ("rotation", 4), ("scale", 3)):
                if path in node:
                    _numbers(node[path], count, f"/nodes/{i}/{path}")
            if "mesh" in node:
                _index(node["mesh"], len(meshes), f"/nodes/{i}/mesh")
        for i in range(len(nodes)):  # a cycle has no root
            seen, j = set(), i
            while j in parent:
                require(j not in seen, "NODE_CYCLE", f"cycle through node {j}")
                seen.add(j)
                j = parent[j]
        roots = []
        if scenes:
            roots = scenes[0].get("nodes", [])
            require(type(roots) is list, "SHAPE", "/scenes/0/nodes")
            for r in roots:
                _index(r, len(nodes), "/scenes/0/nodes")
        mesh_rows = [self._mesh(i, m, len(materials)) for i, m in enumerate(meshes)]
        material_rows = [self._material(i, m) for i, m in enumerate(materials)]
        tracks, channel_rows, animation_notes = self._animation(d, len(nodes))
        node_rows = []
        for i, node in enumerate(nodes):
            extras = node.get("extras")
            record = extras.get("assembly") if isinstance(extras, dict) else None
            key = record.get("key") if isinstance(record, dict) else None
            node_rows.append({
                "index": i, "pointer": f"/nodes/{i}", "name": node.get("name"),
                "key": key if type(key) is list and all(type(s) is str for s in key) else None,
                "keyObserved": key, "parent": parent.get(i), "children": list(node.get("children", [])),
                "mesh": node.get("mesh"), "translation": node.get("translation"), "rotation_xyzw": node.get("rotation"),
                "scale": node.get("scale"), "extras": extras, "hasExtras": "extras" in node,
                "camera": node.get("camera"), "skin": node.get("skin"), "weights": node.get("weights"),
                "extensions": node.get("extensions"), "inScene0": None,
                "animated": sorted(p for (n, p) in tracks if n == i)})
        reachable = set()
        pending = list(roots)
        while pending:
            n = pending.pop()
            if n not in reachable:
                reachable.add(n)
                pending.extend(nodes[n].get("children", []))
        for row in node_rows:
            row["inScene0"] = row["index"] in reachable
        geometry = [self._geometry(row, meshes, mesh_rows) for row in node_rows]
        poses, missing = self._poses(node_rows, tracks)
        extras_found = []
        _find_key(d, "extras", "", extras_found)
        extension_pointers = []
        _find_key(d, "extensions", "", extension_pointers)
        return {
            "schema": SCHEMA, "contractVersion": c255.CONTRACT_VERSION,
            "artifact": {"name": self.name, "bytes": len(self.raw), "sha256": self.sha},
            "asset": {"version": asset.get("version"), "generator": asset.get("generator"),
                      "minVersion": asset.get("minVersion"), "pointer": "/asset"},
            "sceneIndex": scene_index, "sceneCount": len(scenes), "roots": list(roots),
            "sceneExtras": scenes[0].get("extras") if scenes else None, "sceneHasExtras": bool(scenes) and "extras" in scenes[0],
            "extensionsUsed": d.get("extensionsUsed"), "extensionPointers": extension_pointers,
            "extensionObjects": [{"pointer": p, "names": sorted(_at(d, p)) if isinstance(_at(d, p), dict) else None}
                                 for p in extension_pointers],
            "counts": {name: len(d.get(name, [])) if isinstance(d.get(name, []), list) else None
                       for name in ("nodes", "meshes", "materials", "animations", "cameras", "skins", "images",
                                    "textures", "samplers", "accessors", "bufferViews", "buffers", "scenes")},
            "nodes": node_rows, "meshes": mesh_rows, "materials": material_rows, "geometry": geometry,
            "animation": {"count": len(d.get("animations", [])), "channels": channel_rows, "notes": animation_notes},
            "poses": poses, "missingPoses": missing,
            "extras": [{"pointer": p, "value": _at(d, p)} for p in extras_found],
            "limits": dict(LIMITS),
        }

    def _mesh(self, index: int, mesh: dict, material_count: int) -> dict:
        where = f"/meshes/{index}"
        primitives = mesh.get("primitives")
        require(type(primitives) is list and 1 <= len(primitives) <= LIMITS["primitives"], "SHAPE", where + "/primitives")
        rows = []
        for p, primitive in enumerate(primitives):
            require(type(primitive) is dict, "SHAPE", f"{where}/primitives/{p}")
            mode = primitive.get("mode", 4)
            require(mode == 4 and _is_int(mode), "PRIMITIVE_MODE", f"{where}/primitives/{p}/mode")
            attributes = primitive.get("attributes")
            require(type(attributes) is dict and attributes, "SHAPE", f"{where}/primitives/{p}/attributes")
            for name, accessor in attributes.items():
                _index(accessor, len(self.accessors), f"{where}/primitives/{p}/attributes/{name}")
            if "material" in primitive:
                _index(primitive["material"], material_count, f"{where}/primitives/{p}/material")
            rows.append({"pointer": f"{where}/primitives/{p}", "attributes": sorted(attributes),
                         "material": primitive.get("material"), "indices": primitive.get("indices"),
                         "targets": "targets" in primitive, "extras": primitive.get("extras")})
        return {"index": index, "pointer": where, "name": mesh.get("name"), "primitives": rows,
                "weights": "weights" in mesh, "extras": mesh.get("extras"), "hasExtras": "extras" in mesh}

    def _material(self, index: int, material: dict) -> dict:
        where = f"/materials/{index}"
        pbr = material.get("pbrMetallicRoughness", {})
        require(type(pbr) is dict, "SHAPE", where + "/pbrMetallicRoughness")
        factor = pbr.get("baseColorFactor")
        if factor is not None:
            _numbers(factor, 4, where + "/pbrMetallicRoughness/baseColorFactor")
        return {"index": index, "pointer": where, "name": material.get("name"),
                "baseColorFactor": factor if factor is not None else [1.0, 1.0, 1.0, 1.0],
                "baseColorDefaulted": factor is None,
                "baseColorPointer": where + "/pbrMetallicRoughness/baseColorFactor",
                "textures": sorted(k for k in pbr if k.endswith("Texture")) + sorted(k for k in material if k.endswith("Texture")),
                "extras": material.get("extras"), "hasExtras": "extras" in material}

    def _geometry(self, node: dict, meshes: list, mesh_rows: list) -> dict:
        i = node["index"]
        if node["mesh"] is None:
            return {"node": i, "observed": False, "reason": "the node has no mesh"}
        mesh_index = node["mesh"]
        primitives = meshes[mesh_index]["primitives"]
        if len(primitives) != 1:
            return {"node": i, "observed": False, "reason": f"mesh {mesh_index} has {len(primitives)} primitives"}
        primitive = primitives[0]
        attributes = primitive["attributes"]
        if "POSITION" not in attributes:
            return {"node": i, "observed": False, "reason": "the primitive has no POSITION"}
        if "indices" not in primitive:
            return {"node": i, "observed": False, "reason": "the primitive has no indices"}
        where = f"/meshes/{mesh_index}/primitives/0"
        vertices, position = self.accessor(attributes["POSITION"], "POSITION", where + "/attributes/POSITION")
        normals = None
        if "NORMAL" in attributes:
            normals, _ = self.accessor(attributes["NORMAL"], "NORMAL", where + "/attributes/NORMAL")
        flat, index_origin = self.accessor(primitive["indices"], "indices", where + "/indices")
        indices = [x[0] for x in flat]
        triangles = [indices[k:k + 3] for k in range(0, len(indices), 3)]
        location = (f"/nodes/{i}/mesh -> {where}; POSITION accessor {position['accessor']} (bufferView "
                    f"{position['bufferView']}, GLB byte {position['glbByteOffset']}, {position['count']} elements); "
                    f"indices accessor {index_origin['accessor']} (bufferView {index_origin['bufferView']}, GLB byte "
                    f"{index_origin['glbByteOffset']}, {index_origin['count']} elements)")
        return {"node": i, "observed": True, "mesh": mesh_index, "vertices_m": vertices, "triangles": triangles,
                "normals": normals, "normalCount": None if normals is None else len(normals),
                "material": primitive.get("material"), "location": location,
                "positionAccessor": position, "indexAccessor": index_origin}

    def _animation(self, d: dict, node_count: int):
        animations = _table(d, "animations") if "animations" in d else []
        tracks, rows, notes = {}, [], []
        for a, animation in enumerate(animations):
            channels = animation.get("channels", [])
            samplers = animation.get("samplers", [])
            require(type(channels) is list and len(channels) <= LIMITS["channels"], "SHAPE", f"/animations/{a}/channels")
            require(type(samplers) is list and len(samplers) <= LIMITS["samplers"], "SHAPE", f"/animations/{a}/samplers")
            for s, sampler in enumerate(samplers):
                require(type(sampler) is dict, "SHAPE", f"/animations/{a}/samplers/{s}")
                require(sampler.get("interpolation", "LINEAR") == "LINEAR", "INTERPOLATION",
                        f"/animations/{a}/samplers/{s}/interpolation")
            for c, channel in enumerate(channels):
                where = f"/animations/{a}/channels/{c}"
                require(type(channel) is dict and type(channel.get("target")) is dict, "SHAPE", where)
                target = channel["target"]
                require("node" in target, "CHANNEL_TARGET", where + " targets no node")
                node = _index(target["node"], node_count, where + "/target/node")
                path = target.get("path")
                require(path != "weights", "CHANNEL_TARGET", where + " targets weights")
                require(path in PATHS, "CHANNEL_TARGET", f"{where}: path {path!r}")
                sampler_index = _index(channel.get("sampler"), len(samplers), where + "/sampler")
                sampler = samplers[sampler_index]
                times, input_origin = self.accessor(sampler.get("input"), "time", f"/animations/{a}/samplers/{sampler_index}/input")
                values, output_origin = self.accessor(sampler.get("output"), path, f"/animations/{a}/samplers/{sampler_index}/output")
                require(len(times) == len(values), "ANIMATION_COUNT", f"{where}: input and output counts differ")
                row = {"animation": a, "channel": c, "pointer": where, "node": node, "path": path,
                       "sampler": sampler_index, "times": [t[0] for t in times], "values": values,
                       "input": input_origin, "output": output_origin}
                rows.append(row)
                tracks.setdefault((node, path), []).append(row)
        for (node, path), found in sorted(tracks.items()):
            if len(found) > 1:
                notes.append(f"node {node} {path} is targeted by {len(found)} channels; its pose is not defined by this profile")
        return tracks, rows, notes

    def _poses(self, node_rows: list, tracks: dict):
        poses, missing = [], []
        for row in node_rows:
            chain, j = [], row["index"]
            while j is not None:
                chain.append(j)
                j = node_rows[j]["parent"]
            chain.reverse()
            for requested in TIMES:
                pose, reason = self._compose(chain, node_rows, tracks, requested)
                if pose is None:
                    missing.append({"node": row["index"], "time_s": requested, "reason": reason})
                else:
                    poses.append(pose)
        return poses, missing

    def _compose(self, chain: list, node_rows: list, tracks: dict, requested: float):
        matrix = [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
        q = [1.0, 0.0, 0.0, 0.0]
        unit_scales = True
        parts, own_time, ancestor_time = [], None, None
        for n in chain:
            local = {}
            node_time = None
            for path in PATHS:
                found = tracks.get((n, path), [])
                if len(found) > 1:
                    return None, f"node {n} {path} is targeted by {len(found)} channels"
                if found:
                    track = found[0]
                    hits = [k for k, t in enumerate(track["times"]) if abs(t - requested) <= TIME_LIMIT]
                    if len(hits) != 1:
                        return None, (f"node {n} {path}: {len(hits)} stored keyframes within {TIME_LIMIT} s of {requested} s "
                                      f"({track['pointer']})")
                    k = hits[0]
                    local[path] = track["values"][k]
                    stored = track["times"][k]
                    node_time = stored if node_time is None or abs(stored - requested) > abs(node_time - requested) else node_time
                    parts.append(f"{track['pointer']} {path} keyframe {k} t={stored!r} (input accessor "
                                 f"{track['input']['accessor']}, output accessor {track['output']['accessor']})")
                else:
                    stored_static = node_rows[n][path if path != "rotation" else "rotation_xyzw"]
                    local[path] = stored_static if stored_static is not None else DEFAULTS[path]
                    if stored_static is not None:
                        parts.append(f"/nodes/{n}/{path}")
            if node_time is not None:
                if n == chain[-1]:
                    own_time = node_time
                else:
                    ancestor_time = node_time
            if any(x != 1 for x in local["scale"]):
                unit_scales = False
            t, (x, y, z, w), s = local["translation"], local["rotation"], local["scale"]
            r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                 [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                 [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
            lm = [[r[i][0] * s[0], r[i][1] * s[1], r[i][2] * s[2], t[i]] for i in range(3)]
            matrix = [[sum(matrix[i][k] * lm[k][jj] for k in range(3)) + (matrix[i][3] if jj == 3 else 0.0)
                       for jj in range(4)] for i in range(3)]
            qw, qx, qy, qz = q
            q = [qw * w - qx * x - qy * y - qz * z, qw * x + qx * w + qy * z - qz * y,
                 qw * y - qx * z + qy * w + qz * x, qw * z + qx * y - qy * x + qz * w]
        flat = matrix[0] + matrix[1] + matrix[2] + [0.0, 0.0, 0.0, 1.0]
        time_s = own_time if own_time is not None else ancestor_time if ancestor_time is not None else requested
        scale = [1, 1, 1] if unit_scales else [math.hypot(matrix[0][c], matrix[1][c], matrix[2][c]) for c in range(3)]
        node = chain[-1]
        location = f"/nodes/{node}; chain {chain}; " + ("; ".join(parts) if parts else "no stored transform (glTF defaults)")
        location += f"; requested t={requested}"
        if len(location) > LIMITS["location_chars"]:
            location = location[:LIMITS["location_chars"] - 3] + "..."
        return {"node": node, "chain": chain, "requested_time_s": requested, "time_s": time_s, "matrix": flat,
                "position_m": [flat[3], flat[7], flat[11]], "rotation_wxyz": q, "scale": scale,
                "unitScales": unit_scales, "location": location}, None


def _at(document, pointer: str):
    value = document
    for part in pointer.split("/")[1:]:
        part = part.replace("~1", "/").replace("~0", "~")
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def read_glb(raw: bytes, artifact_name: str = "assembly.glb") -> dict:
    """Read one GLB as contract 3.4's profile; raises ``ReaderFault`` for a file it refuses."""
    try:
        return _Reader(raw, artifact_name).read()
    except ReaderFault:
        raise
    except (struct.error, KeyError, IndexError, TypeError, ValueError, OverflowError, RecursionError) as error:
        raise ReaderFault("MALFORMED", type(error).__name__) from error
