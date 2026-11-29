"""Labelled **test fixtures** of the checking worker (contract version 3; Director's round-2 answer 9).

Never route evidence, never the design. Two kinds:

* ``synthetic_glb(case_id, phase)``: an 18-node GLB in contract 3.4's profile, synthesized from
  C255's expected state for that case and phase in the conventions that the exporter probe
  observed (glTF +Y-up frame, float32 buffers, object and scene records in the Blender authoring
  frame, one animation sampled at every frame from 0 to 48, a 32 x 16 UV sphere, shared meshes
  and index accessors). It is the positive control for the reader, the scoring step and the
  corruption controls; it is circular by construction and shows only that the checks accept a
  correct delivery of this shape.
* ``synthetic_case(case_id)``: stand-in closures (comment lines and constants, no design), a
  route manifest in appendix A.1's format and an accepted-state record in appendix A.3's
  format, written here independently of the harness's code, for the extension and the case
  judgment.

Standard library only, with C255 loaded from its pinned bytes.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import struct

import c255

ORACLE = c255.oracle()
FIXTURE_LABEL = "C273 checking-worker test fixture; not the design, not route evidence"
SELECTED_FINGER = ["keyed-rack", "demo", "first", "fingers", "middle"]
SELECTED_BLADE = SELECTED_FINGER + ["blade"]
DEFINITION_NAMES = {("entry", "keyed-rack", "definitions", "rack"): "rack",
                    ("package", "example.hinges", "hinges", "definitions", "finger"): "finger",
                    ("package", "example.hinges", "hinges", "definitions", "blade"): "blade"}
EXPORTER_SETTINGS = {
    "export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
    "export_animations": True, "export_animation_mode": "ACTIVE_ACTIONS", "export_force_sampling": True,
    "export_frame_step": 1, "export_frame_range": True, "export_anim_slide_to_zero": False,
    "export_optimize_animation_size": False, "export_texcoords": False, "export_normals": True,
    "export_materials": "EXPORT", "export_cameras": False, "export_lights": False}
SCENE_SETTINGS = {"fps": 24, "fps_base": 1.0, "frame_start": 0, "frame_end": 48, "unit_scale_length": 1.0}
NOT_APPLICABLE = {"model": "not applicable to a scripted client", "modelSettings": "not applicable to a scripted client",
                  "modelUsage": "not applicable to a scripted client"}
RULE = "byte identity of assembly.glb with the delivered artifact (contract section 3.6, DEC-009)"


def f32(x: float) -> float:
    return struct.unpack("<f", struct.pack("<f", x))[0]


def to_blender(v):
    """The inverse of contract 4.2's position rule: shared (x, y, z) was Blender (x, -z, y)."""
    return [v[0], -v[2], v[1]]


def to_blender_size(v):
    return [v[0], v[2], v[1]]


def to_blender_rot(q):
    return [q[0], q[1], -q[3], q[2]]


# -- meshes ------------------------------------------------------------------------------------
def box_mesh(size):
    """24 vertices with face normals and 12 outward triangles, centred on the origin (glTF frame)."""
    half = [s / 2 for s in size]
    positions, normals, indices = [], [], []
    tangents = {(0, 1): (1, 2), (0, -1): (2, 1), (1, 1): (2, 0), (1, -1): (0, 2), (2, 1): (0, 1), (2, -1): (1, 0)}
    for axis in range(3):
        for sign in (1, -1):
            u, v = tangents[(axis, sign)]
            base = len(positions)
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = [0.0, 0.0, 0.0]
                p[axis], p[u], p[v] = sign * half[axis], a * half[u], b * half[v]
                n = [0.0, 0.0, 0.0]
                n[axis] = float(sign)
                positions.append(p)
                normals.append(n)
            indices += [base, base + 1, base + 2, base, base + 2, base + 3]
    return positions, normals, indices


def sphere_mesh(radius, segments=32, rings=16):
    """The probe's fixed-order UV sphere (Blender frame), converted to glTF (x, z, -y), outward."""
    verts = [(0.0, 0.0, radius)]
    for ring in range(1, rings):
        polar = math.pi * ring / rings
        for seg in range(segments):
            azimuth = 2.0 * math.pi * seg / segments
            verts.append((radius * math.sin(polar) * math.cos(azimuth), radius * math.sin(polar) * math.sin(azimuth),
                          radius * math.cos(polar)))
    verts.append((0.0, 0.0, -radius))
    bottom = len(verts) - 1
    faces = [(0, 1 + seg, 1 + (seg + 1) % segments) for seg in range(segments)]
    for ring in range(rings - 2):
        a, b = 1 + ring * segments, 1 + (ring + 1) * segments
        faces += [(a + seg, b + seg, b + (seg + 1) % segments, a + (seg + 1) % segments) for seg in range(segments)]
    last = 1 + (rings - 2) * segments
    faces += [(last + seg, bottom, last + (seg + 1) % segments) for seg in range(segments)]
    positions = [[x, z, -y] for x, y, z in verts]
    triangles = []
    for face in faces:
        for tri in ([face[0], face[1], face[2]],) if len(face) == 3 else ([face[0], face[1], face[2]], [face[0], face[2], face[3]]):
            a, b, c = (positions[i] for i in tri)
            normal = [(b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1]),
                      (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]),
                      (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])]
            if sum(normal[k] * (a[k] + b[k] + c[k]) for k in range(3)) < 0:
                tri = [tri[0], tri[2], tri[1]]
            triangles += tri
    normals = [[x / radius for x in p] for p in positions]
    return positions, normals, triangles


class _Buffer:
    def __init__(self):
        self.data = bytearray()
        self.views, self.accessors = [], []

    def add(self, values, component, kind, target=None, minmax=False):
        width = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[kind]
        code = {5126: "f", 5123: "H", 5125: "I"}[component]
        flat = [x for v in values for x in (v if isinstance(v, (list, tuple)) else [v])]
        raw = struct.pack("<" + code * len(flat), *flat)
        while len(self.data) % 4:
            self.data.append(0)
        view = {"buffer": 0, "byteLength": len(raw), "byteOffset": len(self.data)}
        if target:
            view["target"] = target
        self.views.append(view)
        self.data += raw
        accessor = {"bufferView": len(self.views) - 1, "componentType": component, "count": len(values), "type": kind}
        if minmax:
            rows = [v if isinstance(v, (list, tuple)) else [v] for v in values]
            accessor["max"] = [max(f32(r[k]) for r in rows) for k in range(width)]
            accessor["min"] = [min(f32(r[k]) for r in rows) for k in range(width)]
        self.accessors.append(accessor)
        return len(self.accessors) - 1


def _record(obj, semantic):
    oid = obj["id"]
    record = {"key": list(oid), "definition": DEFINITION_NAMES[tuple(obj["definitionId"])]}
    params = {}
    for name, value in obj["parameters"].items():
        if name == "parent_frame":
            continue
        if name == "mounts":
            params[name] = {k: {"value": to_blender(v["value"]), "unit": v["unit"]} for k, v in value.items()}
        elif name == "mount_offset":
            params[name] = {"value": to_blender(value["value"]), "unit": value["unit"]}
        else:
            params[name] = copy.deepcopy(value)
    record["parameters"] = params
    primitive = copy.deepcopy(obj["primitive"])
    if "size_m" in primitive:
        primitive["size_m"] = to_blender_size(primitive["size_m"])
    record["primitive"] = primitive
    if obj["placement"]["kind"] == "declared":
        record["placement"] = {"frame": obj["placement"]["frame"], "position_m": to_blender(obj["placement"]["position_m"]),
                               "rotation_wxyz": to_blender_rot(obj["placement"]["rotation_wxyz"])}
    record["appearance_rgba"] = list(obj["appearance"])
    record["sites"] = [{"key": list(s["id"]), "position_m": to_blender(s["position_m"]), "rotation_wxyz": to_blender_rot(s["rotation_wxyz"])}
                       for s in semantic["sites"] if s["owner"] == oid and s["kind"] == "authored"]
    for f in semantic["follows"]:
        if f["child"] == oid:
            record["follow"] = {"key": list(f["id"]), "parent": list(f["parentFrame"]), "offset_m": to_blender(f["offsetPosition_m"]),
                                "offset_rotation_wxyz": to_blender_rot(f["offsetRotation_wxyz"])}
    for h in semantic["hinges"]:
        if h["id"][:-1] == oid:
            record["hinge"] = {"key": list(h["id"]), "parent_site": list(h["parentSite"]), "child_site": list(h["childSite"]),
                               "axis": to_blender(h["axis"]), "limits": {"value": [-45, 45], "unit": "deg"},
                               "initial": {"value": 0, "unit": "deg"}}
    return record


def synthetic_glb(case_id: str, phase: str) -> bytes:
    """A correct delivery for the case and phase, as a labelled test fixture (see the module text)."""
    expected = c255.expected(case_id, phase)
    semantic, length = expected["semantic"], expected["length_m"]
    objects = {tuple(o["id"]): o for o in semantic["objects"]}
    buf = _Buffer()
    frames = list(range(49))
    times = [f / 24 for f in frames]
    time_accessor = None
    box_indices = None
    meshes, mesh_for = [], {}

    def mesh(kind, dims, material):
        nonlocal box_indices
        key = (kind, tuple(dims), material)
        if key in mesh_for:
            return mesh_for[key]
        positions, normals, indices = box_mesh(dims) if kind == "box" else sphere_mesh(dims[0])
        p = buf.add(positions, 5126, "VEC3", 34962, minmax=True)
        n = buf.add(normals, 5126, "VEC3", 34962)
        if kind == "box":
            if box_indices is None:
                box_indices = buf.add(indices, 5123, "SCALAR", 34963)
            i = box_indices
        else:
            i = buf.add(indices, 5123, "SCALAR", 34963)
        meshes.append({"name": f"{kind}-{len(meshes)}", "primitives": [{"attributes": {"POSITION": p, "NORMAL": n}, "indices": i, "material": material}]})
        mesh_for[key] = len(meshes) - 1
        return mesh_for[key]

    materials = [{"doubleSided": True, "name": "grey", "pbrMetallicRoughness": {"baseColorFactor": [f32(x) for x in (0.45, 0.45, 0.5, 1.0)],
                                                                             "metallicFactor": 0, "roughnessFactor": 0.5}},
                 {"doubleSided": True, "name": "blue", "pbrMetallicRoughness": {"baseColorFactor": [f32(x) for x in (0.2, 0.6, 0.9, 1.0)],
                                                                             "metallicFactor": 0, "roughnessFactor": 0.5}}]
    nodes, roots, channels, samplers = [], [], [], []

    def node_for(oid):
        obj = objects[oid]
        primitive = obj["primitive"]
        material = 0 if obj["appearance"] == [0.45, 0.45, 0.5, 1.0] else 1
        m = mesh("box", primitive["size_m"], material) if primitive["kind"] == "box" else mesh("sphere", [primitive["radius_m"]], material)
        node = {"extras": {"assembly": _record(obj, semantic)}, "mesh": m, "name": obj["path"]}
        nodes.append(node)
        return len(nodes) - 1, node

    def animate(index, path, values):
        nonlocal time_accessor
        if time_accessor is None:
            time_accessor = buf.add(times, 5126, "SCALAR", minmax=True)
        out = buf.add(values, 5126, "VEC3" if path == "translation" else "VEC4")
        samplers.append({"input": time_accessor, "interpolation": "LINEAR", "output": out})
        channels.append({"sampler": len(samplers) - 1, "target": {"node": index, "path": path}})

    for rack, mounts in ORACLE.MOUNTS.items():
        rack_id = ("keyed-rack", "demo", rack)
        children = []
        for key, y in mounts:
            finger_id = rack_id + ("fingers", key)
            blade_id = finger_id + ("blade",)
            blade_index, blade = node_for(blade_id)
            if list(blade_id) == SELECTED_BLADE:
                blade["translation"] = [f32(length / 2), 0.0, 0.0]
                theta = [(math.pi / 4) * min(t, 1.0) for t in times]
                animate(blade_index, "translation", [[length * math.cos(a) / 2, length * math.sin(a) / 2, 0.0] for a in theta])
                animate(blade_index, "rotation", [[0.0, 0.0, math.sin(a / 2), math.cos(a / 2)] for a in theta])
            else:
                blade["translation"] = [f32(0.3), 0.0, 0.0]
            finger_index, finger = node_for(finger_id)
            finger["children"] = [blade_index]
            if y != 0:
                finger["translation"] = [0.0, f32(y), 0.0]
            children.append(finger_index)
        rack_index, rack_node = node_for(rack_id)
        rack_node["children"] = children
        x = -1.0 if rack == "first" else 1.0
        rack_node["translation"] = [x, 0.0, 0.0]
        if rack == "first":
            animate(rack_index, "translation", [[-1.0, 0.2 * t, 0.0] for t in times])
        roots.append(rack_index)
    scene_record = {"key": list(semantic["scene"]["id"]), "units": dict(semantic["units"]), "duration_s": 2,
                    "gravity_mps2": [0, 0, 0], "gravity_frame": "world",
                    "actions": [], "events": []}
    for action in semantic["actions"]:
        if action["kind"] == "tween":
            scene_record["actions"].append({"key": list(action["id"]), "kind": "tween", "joint": list(action["joint"]),
                                            "target": dict(action["targetAngle"]), "duration_s": action["duration_s"]})
        else:
            scene_record["actions"].append({"key": list(action["id"]), "kind": "move", "object": list(action["object"]),
                                            "velocity_mps": to_blender(action["velocity_mps"]), "frame": action["frame"],
                                            "duration_s": action["duration_s"]})
    for event in semantic["events"]:
        scene_record["events"].append({"time_s": event["time_s"], "mode": event["mode"],
                                       "start": [list(op["action"]) for op in event["operations"]]})
    document = {"asset": {"generator": "Khronos glTF Blender I/O v4.3.47", "version": "2.0"}, "scene": 0,
                "scenes": [{"extras": {"assembly": scene_record}, "name": "Scene", "nodes": roots}],
                "nodes": nodes, "animations": [{"channels": channels, "name": "Animation", "samplers": samplers}],
                "materials": materials, "meshes": meshes, "accessors": buf.accessors, "bufferViews": buf.views,
                "buffers": [{"byteLength": len(buf.data)}]}
    return pack_glb(document, bytes(buf.data))


def pack_glb(document: dict, binary: bytes) -> bytes:
    text = json.dumps(document, separators=(",", ":"), allow_nan=False).encode("utf-8")
    text += b" " * (-len(text) % 4)
    binary += b"\0" * (-len(binary) % 4)
    total = 12 + 8 + len(text) + 8 + len(binary)
    return (struct.pack("<III", 0x46546C67, 2, total) + struct.pack("<II", len(text), 0x4E4F534A) + text
            + struct.pack("<II", len(binary), 0x004E4942) + binary)


# -- closures, manifest and records ----------------------------------------------------------------
ROUTE = {
    "route/build.py": b"# " + FIXTURE_LABEL.encode() + b": a stand-in for the build command\nBUILD = 'stand-in'\n",
    "route/definitions.py": b"# " + FIXTURE_LABEL.encode() + b": stand-in definitions\nDEFINITIONS = ('rack', 'finger', 'blade')\n",
    "route/unit_check.py": b"# " + FIXTURE_LABEL.encode() + b": a stand-in unit check\nLENGTH_UNITS = ('m',)\n",
}
ENTRY_TEMPLATE = (b"# " + FIXTURE_LABEL.encode() + b": a stand-in entry\n"
                  b"SCENE = ('keyed-rack', 'demo')\n"
                  b"FINGER_LENGTH = (0.6, \"m\")\n"
                  b"FIRST_MIDDLE_LENGTH = (VALUE, \"UNIT\")\n"
                  b"SECOND_TOP_LENGTH = (0.6, \"m\")\n")
PARAMETER = 'first.fingers["middle"].length'


def entry(value: bytes, unit: bytes) -> bytes:
    return ENTRY_TEMPLATE.replace(b"VALUE", value).replace(b"UNIT", unit)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def source_revision(files: dict) -> str:
    return "sha256:" + sha("".join(f"{p}\t{sha(files[p])}\n" for p in sorted(files)).encode("utf-8"))


def _patch(start: bytes, old: bytes, new: bytes) -> dict:
    anchor = start.index(b"FIRST_MIDDLE_LENGTH = (") + len(b"FIRST_MIDDLE_LENGTH = (")
    assert start[anchor:anchor + len(old)] == old
    return {"startByte": anchor, "endByteExclusive": anchor + len(old), "expectedText": old.decode(), "replacement": new.decode()}


def manifest_and_bytes(route=None, entries=None) -> tuple[dict, bytes]:
    route = dict(ROUTE if route is None else route)
    e065, e075, e075kg = (entries or {}).get("065", entry(b"0.65", b"m")), (entries or {}).get("075", entry(b"0.75", b"m")), \
        (entries or {}).get("075kg", entry(b"0.75", b"kg"))
    roles = {"route/build.py": "build", "route/definitions.py": "definitions", "route/unit_check.py": "unit-check"}
    files = {p: {"bytes": len(b), "sha256": sha(b), "role": roles.get(p, "support")} for p, b in route.items()}
    states = {"start-065": ("start/start-065/assembly.py", e065), "start-075": ("start/start-075/assembly.py", e075),
              "endpoint-075": ("answers/endpoint-075/assembly.py", e075), "endpoint-065": ("answers/endpoint-065/assembly.py", e065),
              "candidate-075kg": ("answers/candidate-075kg/assembly.py", e075kg)}
    for _, (path, raw) in states.items():
        files[path] = {"bytes": len(raw), "sha256": sha(raw), "role": "entry"}
    manifest = {"schema": "ontokin.c273.blender-route-manifest/1", "route": "blender-python", "files": files,
                "shared": sorted(route), "definitions": ["route/definitions.py"],
                "states": {name: path for name, (path, _) in states.items()},
                "cases": {"V1": {"kind": "valid_edit", "start": "start-065", "candidate": "endpoint-075", "parameter": PARAMETER,
                                 "patch": _patch(e065, b"0.65", b"0.75")},
                          "V2": {"kind": "valid_edit", "start": "start-075", "candidate": "endpoint-065", "parameter": PARAMETER,
                                 "patch": _patch(e075, b"0.75", b"0.65")},
                          "N1": {"kind": "invalid_edit", "start": "start-065", "candidate": "candidate-075kg", "parameter": PARAMETER,
                                 "patch": _patch(e065, b'0.65, "m', b'0.75, "kg')}}}
    raw = json.dumps(manifest, indent=1).encode("utf-8")
    return manifest, raw


def state_bytes(manifest_entries: dict, state: str) -> bytes:
    return manifest_entries[state]


def closure(entry_raw: bytes, route=None) -> dict:
    return {"assembly.py": entry_raw, **dict(ROUTE if route is None else route)}


def tools(dependency: dict) -> dict:
    identity = dependency["identity"]
    return {"blender": {"version": identity["version_string"], "buildHash": identity["build_hash"],
                        "executableSha256": dependency["executable"]["sha256"],
                        "bundleManifestSha256": dependency["bundle"]["manifest_sha256"],
                        "exporterVersion": list(identity["gltf_exporter"]["version"]),
                        "python": list(identity["python_version_info"])},
            "exporterSettings": dict(EXPORTER_SETTINGS), "sceneSettings": dict(SCENE_SETTINGS)}


def synthetic_case(case_id: str, route: dict | None = None) -> dict:
    """An accepted-state record of appendix A.3 for one case, with its manifest; all labelled fixtures.

    ``route`` replaces the stand-in ``route/`` files (for the extension's controls), with a manifest
    that binds them.
    """
    dependency, _ = c255.committed_dependency()
    manifest, manifest_raw = manifest_and_bytes(route=route)
    entries = {"start-065": entry(b"0.65", b"m"), "start-075": entry(b"0.75", b"m"), "endpoint-075": entry(b"0.75", b"m"),
               "endpoint-065": entry(b"0.65", b"m"), "candidate-075kg": entry(b"0.75", b"kg")}
    case = manifest["cases"][case_id]
    start_closure = closure(entries[case["start"]], route)
    candidate_closure = closure(entries[case["candidate"]], route)
    start_glb = synthetic_glb(case_id, "start")
    start_rev = f"{case_id}-accepted-0001"
    start = {"acceptedRevision": start_rev, "sourceRevision": source_revision(start_closure),
             "sourceFiles": dict(start_closure), "artifacts": {"assembly.glb": start_glb}}
    candidate_id = f"{case_id}-candidate-0001"
    if case_id == "N1":
        candidate = {"candidateId": candidate_id, "parentAcceptedRevision": start_rev, "sourceFiles": dict(candidate_closure), "artifacts": {}}
        retained = copy.deepcopy(start)
        refusal = {"code": "incompatible-dimension", "parameter": PARAMETER, "expected_dimension": "length",
                   "received_dimension": "mass", "received_unit": "kg", "check": "script-level unit check",
                   "message": "first.fingers[\"middle\"].length is a length; 0.75 kg is a mass (fixture text)"}
        decision = {"status": "rejected", "candidateId": candidate_id, "parentAcceptedRevision": start_rev, "acceptedRevision": start_rev,
                    "boundary": "staged-before-accepted-replacement", "invalidEverAccepted": False,
                    "diagnostic": {"code": "incompatible-dimension", "expectedDimension": "length", "receivedDimension": "mass",
                                   "mechanism": "script_unit_validator", "message": refusal["message"]},
                    "routeDiagnostic": "C273-REFUSAL " + json.dumps(refusal),
                    "routeBuild": {"status": "refused", "exitStatus": 3, "refusalLines": 1, "outputFiles": []},
                    "decidedBy": {"route": {"status": "refused", "detail": "fixture: the route refused"},
                                  "harness": {"rule": "kept-accepted", "detail": "fixture: the accepted state is unchanged"}}}
    else:
        final_glb = synthetic_glb(case_id, "final")
        candidate = {"candidateId": candidate_id, "parentAcceptedRevision": start_rev, "sourceFiles": dict(candidate_closure),
                     "artifacts": {"assembly.glb": final_glb}}
        retained = {"acceptedRevision": f"{case_id}-accepted-0002", "sourceRevision": source_revision(candidate_closure),
                    "sourceFiles": dict(candidate_closure), "artifacts": {"assembly.glb": final_glb}}
        decision = {"status": "accepted", "candidateId": candidate_id, "parentAcceptedRevision": start_rev,
                    "acceptedRevision": retained["acceptedRevision"], "boundary": "staged-before-accepted-replacement",
                    "invalidEverAccepted": False, "diagnostic": None, "routeDiagnostic": None,
                    "routeBuild": {"status": "built", "exitStatus": 0, "refusalLines": 0, "outputFiles": ["assembly.glb"]},
                    "decidedBy": {"route": {"status": "built", "detail": "fixture: the build exited 0"},
                                  "harness": {"rule": "promoted", "detail": "fixture: promoted"}}}
    rebuilt_closure = dict(retained["sourceFiles"])
    rebuild = {"sourceFiles": rebuilt_closure, "artifacts": dict(retained["artifacts"]), "cleanWorkspace": True,
               "outsideEveryCheckout": True, "declaredInputs": sorted(rebuilt_closure),
               "placed": [{"path": p, "bytes": len(b), "sha256": sha(b)} for p, b in sorted(rebuilt_closure.items())],
               "undeclaredInputs": [], "writtenByBuild": [], "determinism": "byte-exact", "rule": RULE, "result": "passed",
               "contractVersion": c255.CONTRACT_VERSION}
    authority = {"schema": "ontokin.c273.python-route-authority/1", "attemptId": f"fixture-{case_id}", "caseId": case_id,
                 "routeManifestSha256": sha(manifest_raw), "start": start, "candidate": candidate, "retained": retained,
                 "rebuild": rebuild, "decision": decision, "tools": tools(dependency), "notApplicable": dict(NOT_APPLICABLE)}
    return {"authority": authority, "manifest": manifest, "manifest_raw": manifest_raw, "dependency": dependency}


def to_transport(value):
    """C255's hex transport, recursively, for writing a record as a file."""
    if isinstance(value, bytes):
        return {"encoding": "hex", "data": value.hex()}
    if isinstance(value, dict):
        return {k: to_transport(v) for k, v in value.items()}
    if isinstance(value, list):
        return [to_transport(v) for v in value]
    return value
