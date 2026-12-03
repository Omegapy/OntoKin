"""Static delivery ``ontokin.parametric-glb/0.1`` and the sidecar ``ontokin.semantic-export/0.2``.

SPECIFICATION.md, sections 5, 8 and 9: one node per object in canonical path order with its world
placement at the evaluated initial state, one mesh per object with one primitive per region,
binary32 positions and normals, unsigned 32-bit indices, sorted JSON, deterministic bytes. The
contract is static: a scene with authored actions or events is refused.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import struct
from pathlib import Path

from ..diagnostics import OntoKinError
from . import (DESTINATION, MAX_GLB_BYTES, PROFILE, SIDECAR_CONTRACT, SIDECAR_CONTRACT_BOUNDED,
               SIDECAR_CONTRACT_SECTION_JOINTS)

DEFAULT_METALLIC, DEFAULT_ROUGHNESS = 0.0, 0.7
FLOAT, UINT = 5126, 5125
ARRAY_BUFFER, ELEMENT_ARRAY_BUFFER = 34962, 34963


def _refuse(message, **details):
    raise OntoKinError("OKL-E-CAPABILITY-UNSUPPORTED", message, category="unsupported", phase="support",
                       blocks=["delivered"], details=dict(details, destination=DESTINATION))


def initial_poses(model) -> dict:
    """World position and orientation of every object at the evaluated initial state."""
    from ..evaluator import evaluate
    sample = evaluate(model, ["0"])["samples"][0]["objects"]
    return {path: (tuple(record["position_m"]), tuple(record["orientation_wxyz"])) for path, record in sample.items()}


def _primitive_mesh(geometry):
    from ..geometry import box_mesh, sphere_mesh
    if geometry["kind"] == "box":
        mesh = box_mesh(tuple(float(v) for v in geometry["size"]))
    elif geometry["kind"] == "sphere":
        mesh = sphere_mesh(float(geometry["radius"]))
    else:
        return None
    indices = list(mesh.indices)
    return list(mesh.positions), list(mesh.normals), [tuple(indices[k:k + 3]) for k in range(0, len(indices), 3)]


class _Builder:
    def __init__(self):
        self.binary = bytearray()
        self.views, self.accessors = [], []

    def add(self, data: bytes, target: int) -> int:
        self.binary += b"\0" * (-len(self.binary) % 4)
        self.views.append({"buffer": 0, "byteOffset": len(self.binary), "byteLength": len(data), "target": target})
        self.binary += data
        return len(self.views) - 1

    def vec3(self, values, with_bounds=False) -> int:
        packed = b"".join(struct.pack("<3f", *v) for v in values)
        accessor = {"bufferView": self.add(packed, ARRAY_BUFFER), "componentType": FLOAT, "count": len(values),
                    "type": "VEC3"}
        if with_bounds:
            rounded = [struct.unpack("<3f", struct.pack("<3f", *v)) for v in values]
            accessor["min"] = [min(v[k] for v in rounded) for k in range(3)]
            accessor["max"] = [max(v[k] for v in rounded) for k in range(3)]
        self.accessors.append(accessor)
        return len(self.accessors) - 1

    def indices(self, triangles) -> int:
        flat = [i for tri in triangles for i in tri]
        packed = struct.pack(f"<{len(flat)}I", *flat)
        self.accessors.append({"bufferView": self.add(packed, ELEMENT_ARRAY_BUFFER), "componentType": UINT,
                               "count": len(flat), "type": "SCALAR"})
        return len(self.accessors) - 1


def _material(document, material, double_sided):
    entry = {"name": material["name"], "doubleSided": double_sided,
             "pbrMetallicRoughness": {"baseColorFactor": list(material["base_color"]),
                                       "metallicFactor": material["metallic"], "roughnessFactor": material["roughness"]}}
    document["materials"].append(entry)
    return len(document["materials"]) - 1


def _quantization_error(region) -> float:
    worst = 0.0
    for p in region.positions:
        q = struct.unpack("<3f", struct.pack("<3f", *p))
        worst = max(worst, math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q))))
    return worst


def encode_glb(document: dict, binary: bytes) -> bytes:
    text = json.dumps(document, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    text += b" " * (-len(text) % 4)
    binary = bytes(binary) + b"\0" * (-len(binary) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body


def build_glb(compiler, *, program_revision: str, entry_sha256: str) -> tuple[bytes, dict]:
    model = compiler.model
    if model.profile != PROFILE:
        _refuse(f"{DESTINATION} delivers sources of profile {PROFILE} only.", profile=model.profile)
    if model.actions or model.events:
        _refuse(f"{DESTINATION} is static: this source authors {len(model.actions)} actions and {len(model.events)} "
                "event blocks.", actions=len(model.actions), events=len(model.events))
    poses = initial_poses(model)
    meshes = getattr(compiler, "parametric_meshes", {})
    builder = _Builder()
    document = {"asset": {"version": "2.0", "generator": "ontokin.parametric delivery 0.1"},
                "scene": 0, "scenes": [{"nodes": []}], "nodes": [], "meshes": [], "materials": [],
                "accessors": [], "bufferViews": [], "buffers": []}
    objects = []
    quantization = 0.0
    for path in sorted(model.objects):
        obj = model.objects[path]
        position, rotation = poses[path]
        node = {"name": path, "translation": list(position), "rotation": [rotation[1], rotation[2], rotation[3], rotation[0]],
                "extras": {"ontokin": {"element_id": list(obj.element_id), "class": obj.class_name}}}
        geometry = obj.geometry if isinstance(obj.geometry, dict) else {}
        if geometry.get("kind") == "parametric":
            mesh = meshes[path]
            primitives, regions = [], []
            for index, region in enumerate(mesh.regions):
                primitives.append({"attributes": {"POSITION": builder.vec3(region.positions, with_bounds=True),
                                                  "NORMAL": builder.vec3(region.normals)},
                                   "indices": builder.indices(region.triangles),
                                   "material": _material(document, region.material, region.double_sided)})
                error = _quantization_error(region)
                quantization = max(quantization, error)
                regions.append({"name": region.name, "primitive": index, "material": region.material["name"],
                                "stated_bound_m": region.bound_m, "max_quantization_error_m": error,
                                "vertices": len(region.positions), "triangles": len(region.triangles)})
            curves = []
            region_index = {r.name: i for i, r in enumerate(mesh.regions)}
            for curve in mesh.curves:
                curves.append({"name": curve.name, "kind": curve.kind, "join": curve.join,
                               "on": [{"primitive": region_index[r], "region": r, "vertices": indices}
                                      for r, indices in sorted(curve.vertices.items())]})
            document["meshes"].append({"name": path, "primitives": primitives})
            node["mesh"] = len(document["meshes"]) - 1
            objects.append({"path": path, "operation": mesh.operation, "geometry_name": mesh.name,
                            "declared_kind": mesh.declared_kind, "quality": mesh.quality, "regions": regions,
                            "curves": curves, "validity": compiler.parametric_checks[path]})
        else:
            primitive = _primitive_mesh(geometry) if geometry else None
            if primitive is not None:
                positions, normals, triangles = primitive
                color = [float(c) for c in obj.appearance] if obj.appearance is not None else [0.8, 0.8, 0.8, 1.0]
                material = {"name": path + ":appearance", "base_color": color,
                            "metallic": DEFAULT_METALLIC, "roughness": DEFAULT_ROUGHNESS}
                document["meshes"].append({"name": path, "primitives": [{
                    "attributes": {"POSITION": builder.vec3(positions, with_bounds=True), "NORMAL": builder.vec3(normals)},
                    "indices": builder.indices(triangles), "material": _material(document, material, False)}]})
                node["mesh"] = len(document["meshes"]) - 1
        document["nodes"].append(node)
        document["scenes"][0]["nodes"].append(len(document["nodes"]) - 1)
    document["accessors"] = builder.accessors
    document["bufferViews"] = builder.views
    document["buffers"] = [{"byteLength": len(builder.binary) + (-len(builder.binary) % 4)}]
    document["extras"] = {"ontokin": {
        "contract": DESTINATION, "profile": PROFILE, "program_revision": program_revision,
        "entry_sha256": entry_sha256, "units": {"length": "m", "angle": "rad"},
        "number_format": {"positions": "binary32", "normals": "binary32", "indices": "uint32"},
        "max_quantization_error_m": quantization, "objects": objects}}
    data = encode_glb(document, builder.binary)
    if len(data) > MAX_GLB_BYTES:
        # The output-size limit of the tessellation budget (SPECIFICATION section 5): checked before
        # any artifact exists, so nothing is registered.
        raise OntoKinError("OKL-E-RESOURCE", f"The GLB would be {len(data)} bytes, more than its limit.",
                           category="resource_limit", phase="delivery",
                           details={"budget": "glb_bytes", "limit": MAX_GLB_BYTES, "consumed": len(data)})
    report = {"exporter": "ontokin.parametric.delivery", "destination": DESTINATION, "outcome": "valid",
              "program_revision": program_revision, "byte_length": len(data),
              "sha256": "sha256:" + hashlib.sha256(data).hexdigest(),
              "source_code_sha256": _code_digest(), "parametric_objects": len(objects),
              "max_quantization_error_m": quantization,
              "environment": {"python": platform.python_version(), "operating_system": platform.system()}}
    return data, report


def _code_digest() -> str:
    digest = hashlib.sha256()
    for path in sorted(Path(__file__).resolve().parent.glob("*.py")):
        digest.update(path.name.encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def _plain_recipe(geometry):
    clean = {k: v for k, v in geometry.items() if k != "location"}
    if "source" in clean:
        clean["source"] = _plain_recipe(clean["source"])
    return clean


def _names_joint(value, joints) -> bool:
    if isinstance(value, dict):
        return value.get("joint") in joints or any(_names_joint(v, joints) for v in value.values())
    if isinstance(value, list):
        return any(_names_joint(v, joints) for v in value)
    return False


def _contract(geometries) -> str:
    """0.4 for recipes that name the knotwise or square section joint (section 4.7), else 0.3 for recipes
    that name the bounded joint (section 4.6), else 0.2; each keeps its bytes."""
    if _names_joint(geometries, ("knotwise", "square")):
        return SIDECAR_CONTRACT_SECTION_JOINTS
    if _names_joint(geometries, ("bounded",)):
        return SIDECAR_CONTRACT_BOUNDED
    return SIDECAR_CONTRACT


def build_sidecar(compiler, *, program_revision: str, glb_sha256: str) -> bytes:
    """The semantic sidecar 0.2: data bound to one revision and one GLB, no meshes."""
    model = compiler.model
    poses = initial_poses(model)
    objects = []
    for path in sorted(model.objects):
        obj = model.objects[path]
        position, rotation = poses[path]
        geometry = obj.geometry if isinstance(obj.geometry, dict) else {"kind": "empty"}
        record = {"path": path, "element_id": list(obj.element_id), "class": obj.class_name,
                  "placement": {"frame": "world", "position_m": list(position), "orientation_wxyz": list(rotation)}}
        if geometry.get("kind") == "parametric":
            mesh = compiler.parametric_meshes[path]
            record["geometry"] = _plain_recipe(geometry)
            record["regions"] = [r.name for r in mesh.regions]
            record["named_curves"] = [{"name": c.name, "kind": c.kind, "join": c.join} for c in mesh.curves]
        else:
            record["geometry"] = {k: (list(v) if isinstance(v, tuple) else v) for k, v in geometry.items()}
        objects.append(record)
    contract = _contract([o.get("geometry") for o in objects])
    sidecar = {"contract": contract, "profile": PROFILE, "program_revision": program_revision,
               "glb": {"contract": DESTINATION, "sha256": glb_sha256}, "units": {"length": "m", "angle": "rad"},
               "objects": objects}
    return (json.dumps(sidecar, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
