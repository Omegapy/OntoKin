"""C273 scoring step for the Blender route (TASK-018, REQ-016; contract version 3, 4.2 to 4.4).

From the reader's output it assembles C255's observation shapes by the fixed rules of contract
4.2 (names and frames translated, nothing computed from an expectation, a field it cannot observe
left missing), runs C255's unchanged ``semantic_check``, ``geometry_check`` and ``pose_check``
(layer ``delivery``) against C255's own expectations for the case and phase, runs the
cross-checks of 4.3 with C255's delivery limits only, judges the profile statements of 3.4 that
the reader reports as observed, and lists every property in the per-property table of 4.4.

``score_delivery`` is an aid for tests and controls, never a case result (contract 4.1): the case
judgment is ``judge.judge_case``, which adds the extension's checks, the recomputed source
revisions, the provenance join, the closure's source scan and the locality gate.

Standard library only, with C255 loaded from its pinned bytes; it imports no OntoKin product
module and nothing of the Blender design. No function takes a tolerance from its caller.
"""
from __future__ import annotations

import copy
import math
import struct

import c255
import glb_reader

ORACLE = c255.oracle()
P, A, T = ORACLE.DELIVERY_POSITION, ORACLE.DELIVERY_ANGLE, ORACLE.DELIVERY_TIME
SCHEMA = "ontokin.c273.delivery-score/1"
ARTIFACT = "assembly.glb"
# Contract 4.2's fixed mapping. These literals are the mapping's own words, not C255's expectations.
GLTF_FRAME = {"handedness": "right", "up": "+Y", "basis": "world", "quaternionOrder": "WXYZ"}
DEFINITIONS = {"rack": ["entry", "keyed-rack", "definitions", "rack"],
               "finger": ["package", "example.hinges", "hinges", "definitions", "finger"],
               "blade": ["package", "example.hinges", "hinges", "definitions", "blade"]}
NO_BODY = {"kind": "no_body", "own_mass_kg": 0, "aggregate_mass_kg": 0}
ZERO = [0, 0, 0]
ORIGIN_SITE = {"position_m": [0, 0, 0], "rotation_wxyz": [1.0, 0.0, 0.0, 0.0], "interface": "rigid.origin",
               "size_m": 0, "kind": "system"}
OBJECT_FIELDS = ("key", "definition", "parameters", "primitive", "placement", "appearance_rgba", "sites", "follow", "hinge")
# Contract 3.4's node statements: 18 nodes, and scene 0's roots are the two racks of section 1.
NODE_COUNT = 18
RACK_KEYS = [("keyed-rack", "demo", "first"), ("keyed-rack", "demo", "second")]
# C255 pose_check's structural bound on a raw quaternion's norm at the delivery layer (oracle.py,
# ``structural_tolerance`` 1e-6), applied here to every stored rotation, not only the seven sampled
# poses; C256's ROTATION_RESIDUAL has the same value. It is no limit of this component's own.
ROTATION_RESIDUAL = 1e-6
MATTER_KEY_PARTS = ("mass", "body", "velocit", "inertia", "density", "physic", "rigid", "matter")
PHYSICS_EXTENSIONS = ("physic", "rigid", "implicit_shapes", "collider")
DERIVATIONS = {
    "units": "C255 oracle.UNITS: m, s, rad and kg (C255 semantic_state)",
    "frame": "C255 oracle.FRAME: right-handed, +Y up, world basis, WXYZ",
    "scene": "C255 semantic_state: scene key, duration 2 s, zero gravity in the world",
    "events": "C255 semantic_state: one sequence block at 0 s starting flex, then travel",
    "objects": "C255 object_record: keys, definitions, owners, typed parameters, primitives, appearance, placement, zero matter and velocities",
    "sites": "C255 semantic_state: pivot (0, 0, 0) on each finger, base (-L/2, 0, 0) on each blade, one system origin per object",
    "follows": "C255 semantic_state: each finger follows its rack with offset (0, y, 0) and no rotation",
    "hinges": "C255 semantic_state: flex from pivot to base, axis (0, 0, 1) in the pivot frame, limits -pi/4 to pi/4, initial 0",
    "actions": "C255 semantic_state: flex tweens first.fingers[middle].flex to 45 deg in 1 s; travel moves first at (0, 0.2, 0) m/s for 2 s",
    "geometry": "C255 geometry_check: eight box corners from the expected half-extents, or the 482-point sphere envelope at the expected radius",
    "poses": "C255 pose_for: SCORING's equations at 0, 0.25, 0.5, 0.75, 1, 1.5 and 2 s; limits 0.001 m, 0.001 rad, 1e-6 s",
}


# -- small helpers ------------------------------------------------------------------------------
def _num(x) -> bool:
    return type(x) in (int, float) and math.isfinite(x)


def _vec(v, n: int) -> bool:
    return type(v) is list and len(v) == n and all(_num(x) for x in v)


def pos(v):
    """Contract 4.2: a position, offset, axis or vector (x, y, z) of the Blender frame becomes (x, z, -y)."""
    return [v[0], v[2], -v[1]] if _vec(v, 3) else v


def size(v):
    """Contract 4.2: a size or extent (x, y, z) becomes (x, z, y)."""
    return [v[0], v[2], v[1]] if _vec(v, 3) else v


def rot(v):
    """Contract 4.2: a rotation (w, x, y, z) becomes (w, x, z, -y)."""
    return [v[0], v[1], v[3], -v[2]] if _vec(v, 4) else v


def _key(value):
    return tuple(value) if type(value) is list and all(type(s) is str for s in value) else None


def _quantity_vectors(value):
    """Parameters with every vector quantity {"value": [x, y, z], "unit": ...} converted."""
    if type(value) is dict and set(value) == {"value", "unit"} and _vec(value["value"], 3):
        return {"value": pos(value["value"]), "unit": value["unit"]}
    if type(value) is dict and not (set(value) == {"value", "unit"}):
        return {k: _quantity_vectors(v) for k, v in value.items()}
    return copy.deepcopy(value)


def _angle(q):
    if type(q) is dict and set(q) == {"value", "unit"} and _num(q["value"]):
        if q["unit"] == "deg":
            return math.radians(q["value"])
        if q["unit"] == "rad":
            return q["value"]
    return {"unconverted": copy.deepcopy(q)}


def _angles(q):
    if type(q) is dict and set(q) == {"value", "unit"} and _vec(q["value"], 2) and q["unit"] in ("deg", "rad"):
        return [math.radians(x) if q["unit"] == "deg" else x for x in q["value"]]
    return {"unconverted": copy.deepcopy(q)}


def _put(target: dict, name: str, source: dict, field: str, convert=None) -> None:
    """Set ``target[name]`` from ``source[field]`` only when the field is observed."""
    if type(source) is dict and field in source:
        target[name] = convert(source[field]) if convert else copy.deepcopy(source[field])


def qmul(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return [aw * bw - ax * bx - ay * by - az * bz, aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw]


def qconj(q):
    return [q[0], -q[1], -q[2], -q[3]]


def qunit(q):
    n = math.hypot(*q)
    return [x / n for x in q] if n > 0 else None


def rotate(q, v):
    """Rotate v by the unit quaternion of q (measurement only; nothing delivered is changed)."""
    u = qunit(q)
    return qmul(qmul(u, [0.0, *v]), qconj(u))[1:]


def dist(a, b) -> float:
    return max(abs(x - y) for x, y in zip(a, b))


def f32(values) -> bytes:
    return struct.pack("<" + "f" * len(values), *values)


# -- the observation of contract 4.2 ------------------------------------------------------------
class Observation:
    """C255's observation shapes from one reading, with the origin of every field."""

    def __init__(self, reading: dict, origin_revision: str, artifact_name: str, source_scan: list | None):
        self.reading = reading
        self.sha = reading["artifact"]["sha256"]
        self.artifact_name = artifact_name
        self.origin_revision = origin_revision
        self.source_scan = source_scan
        self.notes, self.origins = [], {}
        self.nodes = reading["nodes"]
        self.records = {}
        for node in self.nodes:
            extras = node["extras"]
            record = extras.get("assembly") if type(extras) is dict else None
            if type(record) is dict:
                self.records[node["index"]] = record
        self.by_key = {}
        for node in self.nodes:
            if node["key"] is not None:
                self.by_key.setdefault(tuple(node["key"]), []).append(node["index"])
        self.poses = {(p["node"], p["requested_time_s"]): p for p in reading["poses"]}
        self.meshes = {g["node"]: g for g in reading["geometry"] if g.get("observed")}
        self.scene_record = (reading["sceneExtras"] or {}).get("assembly") if type(reading["sceneExtras"]) is dict else None
        self.declarations = self._delivery_declarations()
        self.semantic = self._semantic()
        self.geometry = self._geometry()
        self.pose_rows = self._pose_rows()

    def origin(self, field: str, pointer: str) -> None:
        self.origins.setdefault(field, []).append({"artifact": self.artifact_name, "sha256": self.sha, "pointer": pointer})

    def key_of(self, index):
        node = self.nodes[index]
        return list(node["key"]) if node["key"] is not None else {"unidentifiedNode": index}

    def node_of(self, key):
        found = self.by_key.get(_key(key)) if _key(key) else None
        return found[0] if found and len(found) == 1 else None

    def _delivery_declarations(self) -> list:
        found = []
        used = self.reading["extensionsUsed"]
        for name in used if type(used) is list else []:
            if type(name) is str and any(part in name.lower() for part in PHYSICS_EXTENSIONS):
                found.append({"where": "/extensionsUsed", "declaration": name})
        for item in self.reading["extensionObjects"]:
            for name in item["names"] or []:
                if any(part in str(name).lower() for part in PHYSICS_EXTENSIONS):
                    found.append({"where": item["pointer"], "declaration": name})
        for index, record in self.records.items():
            stack = [(record, f"/nodes/{index}/extras/assembly")]
            while stack:
                value, pointer = stack.pop()
                if type(value) is dict:
                    for k, v in value.items():
                        if any(part in str(k).lower() for part in MATTER_KEY_PARTS):
                            found.append({"where": f"{pointer}/{k}", "declaration": f"key {k!r}"})
                        stack.append((v, f"{pointer}/{k}"))
                elif type(value) is list:
                    stack.extend((v, f"{pointer}/{i}") for i, v in enumerate(value))
        return found

    def _semantic(self) -> dict:
        semantic = {}
        rec = self.scene_record
        if self.reading["asset"]["version"] == "2.0":
            semantic["frame"] = dict(GLTF_FRAME)
            self.origin("frame", "/asset/version")
        if type(rec) is dict:
            _put(semantic, "units", rec, "units")
            scene = {}
            _put(scene, "id", rec, "key")
            _put(scene, "duration_s", rec, "duration_s")
            _put(scene, "gravity_mps2", rec, "gravity_mps2", pos)
            _put(scene, "gravityFrame", rec, "gravity_frame")
            for k in rec:
                if k not in ("key", "units", "duration_s", "gravity_mps2", "gravity_frame", "actions", "events"):
                    scene[k] = copy.deepcopy(rec[k])
            semantic["scene"] = scene
            for field in ("units", "scene"):
                self.origin(field, "/scenes/0/extras/assembly")
            if "actions" in rec:
                semantic["actions"] = self._actions(rec["actions"])
            if "events" in rec:
                semantic["events"] = self._events(rec["events"])
        objects, sites, follows, hinges = [], [], [], []
        named_sites = set()
        for record in self.records.values():
            hinge = record.get("hinge")
            if type(hinge) is dict:
                for field in ("parent_site", "child_site"):
                    if _key(hinge.get(field)):
                        named_sites.add(_key(hinge[field]))
        declared = bool(self.declarations) or bool(self.source_scan)
        for index, record in sorted(self.records.items()):
            node = self.nodes[index]
            oid = record.get("key")
            pointer = f"/nodes/{index}/extras/assembly"
            obj = {}
            _put(obj, "id", record, "key")
            if node["name"] is not None:
                obj["path"] = node["name"]
            if "definition" in record:
                obj["definitionId"] = copy.deepcopy(DEFINITIONS.get(record["definition"], record["definition"])) \
                    if type(record["definition"]) is str else copy.deepcopy(record["definition"])
            obj["owner"] = None if node["parent"] is None else self.key_of(node["parent"])
            if "parameters" in record:
                params = _quantity_vectors(record["parameters"])
                if record.get("definition") == "finger" and type(params) is dict:
                    params["parent_frame"] = {"object": None if node["parent"] is None else self.key_of(node["parent"])}
                obj["parameters"] = params
            if "primitive" in record:
                primitive = copy.deepcopy(record["primitive"])
                if type(primitive) is dict and "size_m" in primitive:
                    primitive["size_m"] = size(primitive["size_m"])
                obj["primitive"] = primitive
            _put(obj, "appearance", record, "appearance_rgba")
            if "placement" in record:
                claim = record["placement"]
                placement = {"kind": "declared"}
                if type(claim) is dict:
                    _put(placement, "frame", claim, "frame")
                    _put(placement, "position_m", claim, "position_m", pos)
                    _put(placement, "rotation_wxyz", claim, "rotation_wxyz", rot)
                    for k in claim:
                        if k not in ("frame", "position_m", "rotation_wxyz"):
                            placement[k] = copy.deepcopy(claim[k])
                else:
                    placement["claim"] = copy.deepcopy(claim)
                obj["placement"] = placement
            else:
                obj["placement"] = {"kind": "undeclared"}
            if declared:
                obj["matter"] = {"kind": "declared", "delivery": self.declarations, "source": self.source_scan or []}
                obj["initialLinearVelocity_mps"] = {"declared": True}
                obj["initialAngularVelocity_radps"] = {"declared": True}
            else:
                obj["matter"] = dict(NO_BODY)
                obj["initialLinearVelocity_mps"] = list(ZERO)
                obj["initialAngularVelocity_radps"] = list(ZERO)
            for k in record:
                if k not in OBJECT_FIELDS:
                    obj[k] = copy.deepcopy(record[k])
            objects.append(obj)
            label = "/".join(oid) if _key(oid) else f"node {index}"
            for field in ("id,definitionId,parameters,primitive,appearance,placement", "path"):
                self.origin(f"objects[{label}]", pointer if field != "path" else f"/nodes/{index}/name")
            self.origin(f"objects[{label}]", f"/nodes/{index} (parent link for owner)")
            authored = record.get("sites", [])
            if type(authored) is list:
                for s, site in enumerate(authored):
                    row = {}
                    _put(row, "id", site, "key")
                    row["owner"] = copy.deepcopy(oid)
                    row["frame"] = copy.deepcopy(oid)
                    _put(row, "position_m", site, "position_m", pos)
                    _put(row, "rotation_wxyz", site, "rotation_wxyz", rot)
                    if type(site) is dict and _key(site.get("key")) in named_sites:
                        row["interface"] = "hinged.part"
                    row["size_m"] = 0
                    row["kind"] = "authored"
                    if type(site) is dict:
                        for k in site:
                            if k not in ("key", "position_m", "rotation_wxyz"):
                                row[k] = copy.deepcopy(site[k])
                    sites.append(row)
                    if type(site) is dict and _key(site.get("key")):
                        self.origin(f"sites[{'/'.join(site['key'])}]", f"{pointer}/sites/{s}")
            else:
                self.notes.append(f"{pointer}/sites is not a list")
            if _key(oid):
                sites.append({"id": list(oid) + ["@system", "origin"], "owner": list(oid), "frame": list(oid),
                              **copy.deepcopy(ORIGIN_SITE)})
                self.origin(f"sites[{'/'.join(oid)}/@system/origin]", f"/nodes/{index} (the node itself)")
            if "follow" in record:
                f = record["follow"]
                row = {}
                _put(row, "id", f, "key")
                _put(row, "parentFrame", f, "parent")
                row["child"] = copy.deepcopy(oid)
                _put(row, "offsetPosition_m", f, "offset_m", pos)
                _put(row, "offsetRotation_wxyz", f, "offset_rotation_wxyz", rot)
                if type(f) is dict:
                    for k in f:
                        if k not in ("key", "parent", "offset_m", "offset_rotation_wxyz"):
                            row[k] = copy.deepcopy(f[k])
                follows.append(row)
                if type(f) is dict and _key(f.get("key")):
                    self.origin(f"follows[{'/'.join(f['key'])}]", f"{pointer}/follow")
            if "hinge" in record:
                h = record["hinge"]
                row = {}
                _put(row, "id", h, "key")
                row["kind"] = "hinge"
                _put(row, "parentSite", h, "parent_site")
                _put(row, "childSite", h, "child_site")
                _put(row, "axis", h, "axis", pos)
                _put(row, "axisFrame", h, "parent_site")
                _put(row, "limits_rad", h, "limits", _angles)
                _put(row, "initial_rad", h, "initial", _angle)
                if type(h) is dict:
                    for k in h:
                        if k not in ("key", "parent_site", "child_site", "axis", "limits", "initial"):
                            row[k] = copy.deepcopy(h[k])
                hinges.append(row)
                if type(h) is dict and _key(h.get("key")):
                    self.origin(f"hinges[{'/'.join(h['key'])}]", f"{pointer}/hinge")
        semantic.update(objects=objects, sites=sites, follows=follows, hinges=hinges)
        return semantic

    def _actions(self, actions):
        if type(actions) is not list:
            return copy.deepcopy(actions)
        rows = []
        for i, a in enumerate(actions):
            row = {}
            _put(row, "id", a, "key")
            _put(row, "kind", a, "kind")
            _put(row, "joint", a, "joint")
            _put(row, "object", a, "object")
            _put(row, "targetAngle", a, "target")
            _put(row, "velocity_mps", a, "velocity_mps", pos)
            _put(row, "frame", a, "frame")
            _put(row, "duration_s", a, "duration_s")
            if type(a) is dict:
                for k in a:
                    if k not in ("key", "kind", "joint", "object", "target", "velocity_mps", "frame", "duration_s"):
                        row[k] = copy.deepcopy(a[k])
                if _key(a.get("key")):
                    self.origin(f"actions[{'/'.join(a['key'])}]", f"/scenes/0/extras/assembly/actions/{i}")
            rows.append(row)
        return rows

    def _events(self, events):
        if type(events) is not list:
            return copy.deepcopy(events)
        rows = []
        for i, e in enumerate(events):
            row = {}
            _put(row, "time_s", e, "time_s")
            _put(row, "mode", e, "mode")
            if type(e) is dict and "start" in e:
                start = e["start"]
                row["operations"] = ([{"operation": "start", "action": copy.deepcopy(k)} for k in start]
                                     if type(start) is list else copy.deepcopy(start))
            if type(e) is dict:
                for k in e:
                    if k not in ("time_s", "mode", "start"):
                        row[k] = copy.deepcopy(e[k])
            rows.append(row)
            self.origin("events", f"/scenes/0/extras/assembly/events/{i}")
        return rows

    def _geometry(self) -> list:
        rows = []
        for node in self.nodes:
            mesh = self.meshes.get(node["index"])
            if node["key"] is None or mesh is None:
                continue
            rows.append({"id": list(node["key"]), "vertices_m": [list(v) for v in mesh["vertices_m"]],
                         "triangles": [list(t) for t in mesh["triangles"]],
                         "origin": {"artifact": self.artifact_name, "sha256": self.sha, "location": mesh["location"],
                                    "programRevision": self.origin_revision}})
        return rows

    def _pose_rows(self) -> list:
        rows = []
        for pose in self.reading["poses"]:
            node = self.nodes[pose["node"]]
            if node["key"] is None:
                continue
            rows.append({"id": list(node["key"]), "time_s": pose["time_s"], "side": "after",
                         "position_m": list(pose["position_m"]), "rotation_wxyz": list(pose["rotation_wxyz"]),
                         "scale": list(pose["scale"]), "matrix": list(pose["matrix"]),
                         "origin": {"artifact": self.artifact_name, "sha256": self.sha, "location": pose["location"],
                                    "programRevision": self.origin_revision}})
        return rows

    # -- decoded quantities used by the cross-checks --------------------------------------------
    def world(self, index, t):
        pose = self.poses.get((index, t))
        return None if pose is None else (pose["position_m"], pose["rotation_wxyz"])

    def bounds(self, index):
        mesh = self.meshes.get(index)
        if mesh is None or not mesh["vertices_m"]:
            return None
        vs = mesh["vertices_m"]
        return [min(v[k] for v in vs) for k in range(3)], [max(v[k] for v in vs) for k in range(3)]


# -- cross-checks of contract 4.3 ---------------------------------------------------------------
def _row(check, prop, passed, detail=None, max_error=None, tolerance=None, origin=None):
    row = {"check": check, "property": prop, "outcome": "passed" if passed else "failed"}
    if max_error is not None:
        row["maxError"] = max_error
    if tolerance is not None:
        row["tolerance"] = tolerance
    if detail:
        row["detail"] = detail
    if origin:
        row["origin"] = origin
    return row


def _site_lookup(obs: Observation) -> dict:
    sites = {}
    for index, record in obs.records.items():
        for s, site in enumerate(record.get("sites", []) if type(record.get("sites")) is list else []):
            if type(site) is dict and _key(site.get("key")):
                sites.setdefault(_key(site["key"]), []).append((index, site, s))
    return sites


def cross_checks(obs: Observation, dependency: dict) -> tuple[list, dict]:
    """Contract 4.3, each check with C255's delivery limits only, inclusive."""
    rows, angles = [], {}
    times = glb_reader.TIMES
    sites = _site_lookup(obs)

    def guarded(check, prop, function):
        try:
            function()
        except (TypeError, ValueError, ZeroDivisionError, KeyError, IndexError, AttributeError, OverflowError) as error:
            rows.append(_row(check, prop, False, f"not evaluable on the observed values ({type(error).__name__})"))

    def site_world(index, site, t):
        w = obs.world(index, t)
        if w is None or not _vec(site.get("position_m"), 3):
            return None
        return [a + b for a, b in zip(w[0], rotate(w[1], pos(site["position_m"])))]

    def follow(index, record, label, origin):
        f = record["follow"] if type(record["follow"]) is dict else {}
        parent = obs.node_of(f.get("parent"))
        offset, offset_q = pos(f.get("offset_m")), rot(f.get("offset_rotation_wxyz"))
        params = record.get("parameters") if type(record.get("parameters")) is dict else {}
        mount = params.get("mount_offset")
        mount_v = pos(mount.get("value")) if type(mount) is dict else None
        worst_p = worst_m = worst_a = 0.0
        ok, reason = True, None
        if parent is None or not _vec(offset, 3) or not _vec(offset_q, 4) or not _vec(mount_v, 3):
            ok, reason = False, "the follow's parent, offset, offset rotation or mount_offset is not observed"
        else:
            for t in times:
                wp, wc = obs.world(parent, t), obs.world(index, t)
                if wp is None or wc is None:
                    ok, reason = False, f"no decoded pose at {t} s"
                    break
                rel = rotate(qconj(wp[1]), [c - p for c, p in zip(wc[0], wp[0])])
                worst_p = max(worst_p, dist(rel, offset))
                worst_m = max(worst_m, dist(rel, mount_v))
                worst_a = max(worst_a, ORACLE.quaternion_angle(qmul(qconj(qunit(wp[1])), qunit(wc[1])), offset_q))
        rows.append(_row("follow offset, mount_offset and offset rotation hold in the decoded motion", f"follows/{label}",
                         ok and worst_p <= P and worst_m <= P and worst_a <= A, reason,
                         [worst_p, worst_m, worst_a], [P, P, A], origin + "/follow"))

    def site_checks(index, record, origin):
        for s, site in enumerate(record.get("sites", []) if type(record.get("sites")) is list else []):
            if type(site) is not dict or not _key(site.get("key")) or site["key"][-1] not in ("pivot", "base"):
                continue
            last = site["key"][-1]
            check = ("pivot site at the finger's decoded centre" if last == "pivot"
                     else "base site at the centre of the blade's decoded -X face")
            box = obs.bounds(index)
            position = pos(site.get("position_m"))
            if box is None or not _vec(position, 3):
                rows.append(_row(check, f"sites/{'/'.join(site['key'])}", False, "no decoded mesh or no site position"))
                continue
            low, high = box
            centre = [(a + b) / 2 for a, b in zip(low, high)]
            wanted = centre if last == "pivot" else [low[0], centre[1], centre[2]]
            error = dist(position, wanted)
            rows.append(_row(check, f"sites/{'/'.join(site['key'])}", error <= P, None, error, P, f"{origin}/sites/{s}"))

    def hinge(index, record, label, origin):
        h = record["hinge"] if type(record["hinge"]) is dict else {}
        parent_site = sites.get(_key(h.get("parent_site")), [])
        child_site = sites.get(_key(h.get("child_site")), [])
        axis = pos(h.get("axis"))
        limits, initial = _angles(h.get("limits")), _angle(h.get("initial"))
        hinge_label = "/".join(h["key"]) if _key(h.get("key")) else label
        checks = ("hinge sites coincide in the decoded motion", "decoded relative rotation is about the declared axis",
                  "decoded angles stay within the declared limits", "decoded angle at 0 s equals the declared initial angle")
        if (len(parent_site) != 1 or len(child_site) != 1 or not _vec(axis, 3) or math.hypot(*axis) == 0
                or type(limits) is not list or not _num(initial)):
            for check in checks:
                rows.append(_row(check, f"hinges/{hinge_label}", False, "the hinge's sites, axis, limits or initial angle are not observed"))
            return
        (pi, ps, _), (ci, cs, _) = parent_site[0], child_site[0]
        unit_axis = [x / math.hypot(*axis) for x in axis]
        coincide = aligned = 0.0
        per_time, ok, reason = {}, True, None
        for t in times:
            a_world, b_world = site_world(pi, ps, t), site_world(ci, cs, t)
            wp, wc = obs.world(pi, t), obs.world(ci, t)
            if a_world is None or b_world is None or not _vec(rot(ps.get("rotation_wxyz")), 4) or not _vec(rot(cs.get("rotation_wxyz")), 4):
                ok, reason = False, f"no decoded pose or site rotation at {t} s"
                break
            coincide = max(coincide, dist(a_world, b_world))
            parent_frame = qmul(qunit(wp[1]), qunit(rot(ps["rotation_wxyz"])))
            child_frame = qmul(qunit(wc[1]), qunit(rot(cs["rotation_wxyz"])))
            relative = qmul(qconj(parent_frame), child_frame)
            if relative[0] < 0:  # q and -q are one rotation: fix the sign before reading the angle
                relative = [-x for x in relative]
            theta = 2 * math.atan2(math.fsum(x * y for x, y in zip(relative[1:], unit_axis)), relative[0])
            ideal = [math.cos(theta / 2), *[x * math.sin(theta / 2) for x in unit_axis]]
            aligned = max(aligned, ORACLE.quaternion_angle(relative, ideal))
            per_time[t] = theta
        if ok:
            angles[_key(h.get("key"))] = per_time
        low, high = limits
        within = ok and all(low - A <= a <= high + A for a in per_time.values())
        start_error = abs(per_time[0.0] - initial) if ok else None
        rows.extend([
            _row(checks[0], f"hinges/{hinge_label}", ok and coincide <= P, reason, coincide, P, origin + "/hinge"),
            _row(checks[1], f"hinges/{hinge_label}", ok and aligned <= A, reason, aligned, A, origin + "/hinge"),
            _row(checks[2], f"hinges/{hinge_label}", within, reason,
                 None if not ok else [min(per_time.values()), max(per_time.values())], [low, high, A], origin + "/hinge"),
            _row(checks[3], f"hinges/{hinge_label}", ok and start_error <= A, reason, start_error, A, origin + "/hinge")])

    def placement(index, record, label, origin):
        node = obs.nodes[index]
        if "placement" not in record:
            if node["parent"] is None:
                rows.append(_row("each root node has a placement claim", f"objects/{label}/placement", False,
                                 "a root node without a placement claim"))
            return
        claim = record["placement"] if type(record["placement"]) is dict else {}
        position, rotation = pos(claim.get("position_m")), rot(claim.get("rotation_wxyz"))
        w = obs.world(index, 0.0)
        ok = (node["parent"] is None and w is not None and _vec(position, 3) and _vec(rotation, 4)
              and math.hypot(*rotation) > 0 and math.hypot(*w[1]) > 0)
        p_error = dist(w[0], position) if ok else None
        a_error = ORACLE.quaternion_angle(w[1], rotation) if ok else None
        rows.append(_row("placement claim equals the decoded pose at 0 s on a root node", f"objects/{label}/placement",
                         ok and p_error <= P and a_error <= A,
                         None if ok else "not a root node, no decoded pose at 0 s, or no claimed position and rotation",
                         [p_error, a_error], [P, A], origin + "/placement"))

    def lengths(index, record, label, origin):
        params = record.get("parameters") if type(record.get("parameters")) is dict else {}
        if "length" not in params:
            return
        length = params["length"].get("value") if type(params["length"]) is dict else None
        blade = index if record.get("definition") == "blade" else None
        if record.get("definition") == "finger":
            h = record.get("hinge") if type(record.get("hinge")) is dict else {}
            owners = sites.get(_key(h.get("child_site")), [])
            blade = owners[0][0] if len(owners) == 1 else None
        box = obs.bounds(blade) if blade is not None else None
        check = "length parameter equals its blade's decoded extent along X"
        if box is None or not _num(length):
            rows.append(_row(check, f"objects/{label}/parameters/length", False, "no blade mesh or no length value"))
            return
        error = abs((box[1][0] - box[0][0]) - length)
        rows.append(_row(check, f"objects/{label}/parameters/length", error <= P, None, error, P, origin + "/parameters/length"))

    def primitive(index, record, label, origin):
        if "primitive" not in record:
            return
        claim = record["primitive"]
        box, mesh = obs.bounds(index), obs.meshes.get(index)
        check = "declared primitive agrees with the decoded mesh"
        if type(claim) is dict and claim.get("kind") == "box" and _vec(size(claim.get("size_m")), 3) and box:
            error = dist([b - a for a, b in zip(*box)], size(claim["size_m"]))
        elif type(claim) is dict and claim.get("kind") == "sphere" and _num(claim.get("radius_m")) and mesh:
            error = max(abs(math.hypot(*v) - claim["radius_m"]) for v in mesh["vertices_m"])
        else:
            rows.append(_row(check, f"objects/{label}/primitive", False, "no decoded mesh or no usable primitive claim"))
            return
        rows.append(_row(check, f"objects/{label}/primitive", error <= P, None, error, P, origin + "/primitive"))

    def appearance(index, record, label, origin):
        mesh = obs.meshes.get(index)
        claim = record.get("appearance_rgba")
        materials = obs.reading["materials"]
        material = materials[mesh["material"]] if mesh and mesh.get("material") is not None else None
        stored = material["baseColorFactor"] if material else [1.0, 1.0, 1.0, 1.0]
        ok = _vec(claim, 4) and _vec(stored, 4)
        rows.append(_row("appearance rounded to float32 equals the material's stored base color", f"objects/{label}/appearance",
                         ok and f32(claim) == f32(stored), None if ok else "no appearance claim or no stored color",
                         origin=material["baseColorPointer"] if material else "glTF default material"))

    for index, record in sorted(obs.records.items()):
        label = "/".join(record["key"]) if _key(record.get("key")) else f"node {index}"
        origin = f"/nodes/{index}/extras/assembly"
        if "follow" in record:
            guarded("follow offset, mount_offset and offset rotation hold in the decoded motion", f"follows/{label}",
                    lambda: follow(index, record, label, origin))
        guarded("site against the decoded mesh", f"sites of {label}", lambda: site_checks(index, record, origin))
        if "hinge" in record:
            guarded("hinge against the decoded motion", f"hinges of {label}", lambda: hinge(index, record, label, origin))
        guarded("placement claim against the decoded pose", f"objects/{label}/placement", lambda: placement(index, record, label, origin))
        guarded("length parameter against the decoded mesh", f"objects/{label}/parameters/length", lambda: lengths(index, record, label, origin))
        guarded("declared primitive against the decoded mesh", f"objects/{label}/primitive", lambda: primitive(index, record, label, origin))
        guarded("appearance against the material", f"objects/{label}/appearance", lambda: appearance(index, record, label, origin))

    rec = obs.scene_record if type(obs.scene_record) is dict else {}

    def tween(action, label, where):
        duration = action.get("duration_s")
        per_time = angles.get(_key(action.get("joint")))
        goal = _angle(action.get("target"))
        joint = next((r["hinge"] for r in obs.records.values() if type(r.get("hinge")) is dict
                      and _key(r["hinge"].get("key")) == _key(action.get("joint"))), None)
        initial = _angle(joint.get("initial")) if joint else None
        check = "tween target reached from its duration on, initial angle at 0 s"
        if per_time is None or not _num(goal) or not _num(duration) or not _num(initial):
            rows.append(_row(check, f"actions/{label}", False, "no decoded hinge angle, target, duration or initial angle"))
            return
        after = [abs(per_time[t] - goal) for t in times if t >= duration]
        start = abs(per_time[0.0] - initial)
        worst = max(after) if after else None
        rows.append(_row(check, f"actions/{label}", bool(after) and worst <= A and start <= A, None, [worst, start], [A, A], where))

    def move(action, label, where):
        duration = action.get("duration_s")
        index = obs.node_of(action.get("object"))
        velocity = pos(action.get("velocity_mps"))
        start = obs.world(index, 0.0) if index is not None else None
        check = "move velocity times elapsed time equals the decoded displacement"
        if start is None or not _vec(velocity, 3) or not _num(duration):
            rows.append(_row(check, f"actions/{label}", False, "no decoded pose, velocity or duration"))
            return
        worst = 0.0
        for t in times:
            w = obs.world(index, t)
            if w is None:
                rows.append(_row(check, f"actions/{label}", False, f"no decoded pose at {t} s"))
                return
            worst = max(worst, dist([p - s for p, s in zip(w[0], start[0])], [v * min(t, duration) for v in velocity]))
        rows.append(_row(check, f"actions/{label}", worst <= P, None, worst, P, where))

    for i, action in enumerate(rec.get("actions", []) if type(rec.get("actions")) is list else []):
        if type(action) is not dict:
            continue
        label = "/".join(action["key"]) if _key(action.get("key")) else f"action {i}"
        where = f"/scenes/0/extras/assembly/actions/{i}"
        if action.get("kind") == "tween":
            guarded("tween against the decoded hinge angle", f"actions/{label}", lambda: tween(action, label, where))
        elif action.get("kind") == "move":
            guarded("move against the decoded displacement", f"actions/{label}", lambda: move(action, label, where))
    channels = obs.reading["animation"]["channels"]
    last = max((c["times"][-1] for c in channels if c["times"]), default=None)
    duration = rec.get("duration_s")
    rows.append(_row("scene duration equals the animation's last stored time", "scene/duration_s",
                     last is not None and _num(duration) and abs(last - duration) <= T,
                     None if last is not None else "no animation",
                     None if last is None or not _num(duration) else abs(last - duration), T, "/scenes/0/extras/assembly/duration_s"))
    generator = c255.exporter_generator(dependency)
    rows.append(_row("asset.generator names the recorded exporter", "asset/generator",
                     obs.reading["asset"]["generator"] == generator,
                     f"observed {obs.reading['asset']['generator']!r}, recorded {generator!r}", origin="/asset/generator"))
    extra = []
    for node in obs.nodes:
        if node["hasExtras"] and not (type(node["extras"]) is dict and set(node["extras"]) == {"assembly"}):
            extra.append(node["pointer"] + "/extras")
    if obs.reading["sceneHasExtras"] and not (type(obs.reading["sceneExtras"]) is dict and set(obs.reading["sceneExtras"]) == {"assembly"}):
        extra.append("/scenes/0/extras")
    for item in obs.reading["extras"]:
        p = item["pointer"]
        if p.startswith("/meshes/") or p.startswith("/materials/") or (p.startswith("/scenes/") and not p.startswith("/scenes/0/")):
            extra.append(p)
    rows.append(_row("no node, mesh, material or scene carries extras other than the two assembly records", "extras",
                     not extra, ", ".join(extra) if extra else None))
    return rows, angles


# -- the profile statements of contract 3.4 that the reader reports as observed ------------------
def profile_checks(reading: dict) -> list:
    rows = []
    def add(statement, passed, detail=None, code=None):
        """``code`` names the fault a failing row raises; rows without one raise CHECK_FAILED."""
        rows.append({"check": statement, "property": "profile (contract 3.4)", "outcome": "passed" if passed else "failed",
                     **({"detail": detail} if detail else {}), **({"code": code} if code else {})})
    counts = reading["counts"]
    add("asset.version is 2.0", reading["asset"]["version"] == "2.0", f"observed {reading['asset']['version']!r}")
    add("no extensionsUsed and no extensions object", not reading["extensionsUsed"] and not reading["extensionPointers"],
        str(reading["extensionsUsed"] or reading["extensionPointers"]) if reading["extensionsUsed"] or reading["extensionPointers"] else None)
    add("no camera, light, skin or morph target",
        not counts["cameras"] and not counts["skins"] and not any(n["camera"] is not None or n["skin"] is not None or n["weights"] is not None for n in reading["nodes"])
        and not any(p["targets"] for m in reading["meshes"] for p in m["primitives"]) and not any(m["weights"] for m in reading["meshes"]))
    add("scene 0 is the only scene and the default scene", reading["sceneCount"] == 1 and reading["sceneIndex"] == 0,
        f"{reading['sceneCount']} scenes, default {reading['sceneIndex']}")
    unreachable = [n["index"] for n in reading["nodes"] if not n["inScene0"]]
    parented_roots = [r for r in reading["roots"] if reading["nodes"][r]["parent"] is not None]
    add("every node belongs to scene 0's tree and its roots have no parent", not unreachable and not parented_roots,
        f"outside the scene: {unreachable}; parented roots: {parented_roots}" if unreachable or parented_roots else None)
    bad = []
    for node in reading["nodes"]:
        if node["mesh"] is None:
            bad.append(f"node {node['index']} has no mesh")
            continue
        mesh = reading["meshes"][node["mesh"]]
        if len(mesh["primitives"]) != 1:
            bad.append(f"mesh {mesh['index']} has {len(mesh['primitives'])} primitives")
            continue
        primitive = mesh["primitives"][0]
        if "POSITION" not in primitive["attributes"] or primitive["indices"] is None or not set(primitive["attributes"]) <= {"POSITION", "NORMAL"}:
            bad.append(f"mesh {mesh['index']} attributes {primitive['attributes']}, indices {primitive['indices']}")
    for g in reading["geometry"]:
        if g.get("observed") and g["normalCount"] is not None and g["normalCount"] != len(g["vertices_m"]):
            bad.append(f"node {g['node']}: NORMAL and POSITION counts differ")
    add("each node has one mesh with one primitive of float32 POSITION, indices and optionally NORMAL", not bad, "; ".join(bad) or None)
    add("exactly one animation", reading["animation"]["count"] == 1, f"{reading['animation']['count']} animations")
    # Contract 3.4's node statements (review M1): exactly 18 nodes, each with its object record, and
    # scene 0's roots exactly the two racks. An unkeyed node is no object of the delivery.
    nodes = reading["nodes"]
    add("exactly 18 nodes, one for each object, and no other node", len(nodes) == NODE_COUNT,
        None if len(nodes) == NODE_COUNT else f"{len(nodes)} nodes", code="NODE_COUNT")
    unkeyed = [f"node {n['index']} ({n['name']!r})" for n in nodes if n["key"] is None]
    add("every node carries its object record with a key in extras.assembly", not unkeyed,
        ("nodes without a key in extras.assembly: " + ", ".join(unkeyed)) if unkeyed else None, code="NODE_UNKEYED")
    root_keys = sorted(tuple(nodes[r]["key"]) if nodes[r]["key"] is not None else ("<no key>", f"node {r}") for r in reading["roots"])
    add("scene 0's root nodes are exactly the two racks", root_keys == sorted(RACK_KEYS),
        None if root_keys == sorted(RACK_KEYS) else f"roots of scene 0: {[list(k) for k in root_keys]}", code="SCENE_ROOTS")
    # O2, for parity with C256: strictly increasing input times and every stored rotation's norm.
    unordered = [c["pointer"] for c in reading["animation"]["channels"]
                 if any(b <= a for a, b in zip(c["times"], c["times"][1:]))]
    add("every channel's sampler input times strictly increase", not unordered,
        ("not strictly increasing: " + ", ".join(unordered)) if unordered else None, code="INPUT_TIMES")
    bad_norms = []
    for c in reading["animation"]["channels"]:
        if c["path"] == "rotation":
            for k, q in enumerate(c["values"]):
                if not abs(math.hypot(*q) - 1) <= ROTATION_RESIDUAL:
                    bad_norms.append(f"{c['pointer']} keyframe {k} (norm {math.hypot(*q)!r})")
    for n in nodes:
        if n["rotation_xyzw"] is not None and not abs(math.hypot(*n["rotation_xyzw"]) - 1) <= ROTATION_RESIDUAL:
            bad_norms.append(f"{n['pointer']}/rotation (norm {math.hypot(*n['rotation_xyzw'])!r})")
    add("every stored rotation, each keyframe and each static rotation, has a unit norm within 1e-6", not bad_norms,
        ("; ".join(bad_norms[:8]) + (f"; and {len(bad_norms) - 8} more" if len(bad_norms) > 8 else "")) if bad_norms else None,
        code="ROTATION_NORM")
    scaled = sorted({c["node"] for c in reading["animation"]["channels"] if c["path"] == "scale"}
                    | {n["index"] for n in reading["nodes"] if n["scale"] is not None})
    rows.append({"check": "stored scales (judged by C255's pose predicates, not here)", "property": "profile (contract 3.4)",
                 "outcome": "observed", "detail": f"nodes with a stored scale: {scaled}" if scaled else "none"})
    rows.append({"check": "stored times at the seven observation times (a missing one leaves its pose missing)",
                 "property": "profile (contract 3.4)", "outcome": "observed",
                 "detail": f"{len(reading['missingPoses'])} missing poses" + (f": {reading['missingPoses'][:3]}" if reading["missingPoses"] else "")})
    if reading["animation"]["notes"]:
        rows.append({"check": "animation channels", "property": "profile (contract 3.4)", "outcome": "observed",
                     "detail": "; ".join(reading["animation"]["notes"])})
    return rows


# -- C255's predicates and the per-property table -----------------------------------------------
def _call(function, *args):
    try:
        function(*args)
        return {"outcome": "passed"}
    except ORACLE.Fault as error:
        return {"outcome": "failed", "fault": {"code": error.code, "detail": error.detail}}
    except (KeyError, TypeError, ValueError, IndexError, OverflowError, ZeroDivisionError, RecursionError, AttributeError) as error:
        return {"outcome": "failed", "fault": {"code": "MALFORMED", "detail": type(error).__name__}}


def _pose_row_check(row, target, artifacts, program):
    """C255 pose_check's per-row predicates, with C255's own helpers, for one row of the table only.

    The verdict is C255's ``pose_check`` itself; this replica only localizes a failure to an
    object and time, and the table's agreement with the verdict is checked.
    """
    O = ORACLE
    O.keys(row, ("id", "time_s", "side", "position_m", "rotation_wxyz", "scale", "matrix", "origin"), "pose")
    time = O.numeric(row["time_s"], "pose time")
    O.require(abs(time - target["time_s"]) <= O.DELIVERY_TIME, "POSE_TIME", "original time/tolerance")
    O.exact(row["side"], "after", "pose/side")
    O.exact(row["scale"], [1, 1, 1], "pose/scale")
    position = O.vector(row["position_m"], 3, "position")
    for a, e in zip(position, target["position_m"]):
        O.close(a, e, O.DELIVERY_POSITION, "pose position")
    rotation = O.vector(row["rotation_wxyz"], 4, "quaternion")
    norm = math.hypot(*rotation)
    O.require(norm > 0 and abs(norm - 1) <= 1e-6, "QUATERNION_NORM", "raw unit quaternion")
    O.require(O.quaternion_angle(rotation, target["rotation_wxyz"]) <= O.DELIVERY_ANGLE, "POSE_ROTATION", "inclusive original angle")
    matrix = O.vector(row["matrix"], 16, "raw matrix")
    O.exact(matrix[12:], [0, 0, 0, 1], "raw affine last row")
    columns = [[matrix[c + 4 * r] for r in range(3)] for c in range(3)]
    for column in columns:
        O.require(abs(math.hypot(*column) - 1) <= 1e-6, "RAW_SCALE", "unit column")
    for i, j in ((0, 1), (0, 2), (1, 2)):
        O.require(abs(math.fsum(a * b for a, b in zip(columns[i], columns[j]))) <= 1e-6, "RAW_SHEAR", "orthogonal columns")
    a, b, c = columns
    determinant = a[0] * (b[1] * c[2] - b[2] * c[1]) - b[0] * (a[1] * c[2] - a[2] * c[1]) + c[0] * (a[1] * b[2] - a[2] * b[1])
    O.require(determinant > 0, "RAW_REFLECTION", "proper orientation")
    unit = [x / norm for x in rotation]
    for i, (actual, wanted) in enumerate(zip(matrix, O.matrix_for(position, unit))):
        O.close(actual, wanted, 1e-6, f"raw/decomposed {i}")
    for i, wanted in zip((3, 7, 11), target["position_m"]):
        O.close(matrix[i], wanted, O.DELIVERY_POSITION, "raw position")
    O.require(O.quaternion_angle(O.raw_rotation_quaternion(matrix), target["rotation_wxyz"]) <= O.DELIVERY_ANGLE,
              "RAW_ROTATION", "original angle independently")
    O.check_origin(row["origin"], artifacts, program)


def semantic_table(observed: dict, expected: dict, origins: dict) -> list:
    """C272's localization: one entry of the expectation replaced by its observation, judged by C255."""
    rows = []

    def judge(label, replace, observed_value, expected_value, origin_key, kind):
        trial = copy.deepcopy(expected)
        row = {"property": label, "observation": observed_value, "origin": origins.get(origin_key, []),
               "expected": expected_value, "derivation": DERIVATIONS[kind]}
        replace(trial)
        row.update(_call(ORACLE.semantic_check, trial, expected))
        rows.append(row)
    for field in ("units", "frame", "scene", "events"):
        if field not in observed:
            rows.append({"property": f"semantic.{field}", "outcome": "incomplete", "reason": "not observed in the delivery",
                         "expected": expected[field], "derivation": DERIVATIONS[field]})
            continue
        judge(f"semantic.{field}", lambda t, f=field: t.__setitem__(f, copy.deepcopy(observed[f])), observed[field], expected[field], field, field)
    for collection in ("objects", "sites", "follows", "hinges", "actions"):
        wanted = {tuple(r["id"]): i for i, r in enumerate(expected[collection])}
        got = {}
        rows_in = observed.get(collection)
        for r in rows_in if type(rows_in) is list else []:
            key = _key(r.get("id")) if type(r) is dict else None
            got.setdefault(key, []).append(r)
        for key, index in wanted.items():
            label = f"semantic.{collection}[{'/'.join(key)}]"
            if len(got.get(key, [])) != 1:
                rows.append({"property": label, "outcome": "failed" if got.get(key) else "incomplete",
                             "reason": "duplicated identity" if got.get(key) else "not observed in the delivery",
                             "expected": expected[collection][index], "derivation": DERIVATIONS[collection]})
                continue
            judge(label, lambda t, c=collection, i=index, r=got[key][0]: t[c].__setitem__(i, copy.deepcopy(r)), got[key][0],
                  expected[collection][index], f"{collection}[{'/'.join(key)}]", collection)
        for key in sorted(set(got) - set(wanted), key=lambda k: (k is None, k or ())):
            rows.append({"property": f"semantic.{collection}[{'/'.join(key) if key else 'no identity'}]", "outcome": "failed",
                         "reason": "an identity that the requested meaning does not admit", "observation": got[key],
                         "derivation": DERIVATIONS[collection]})
    return rows


def _expected_targets(expected):
    return {(tuple(x["id"]), x["time_s"]): x for x in expected["poses"]}


def score(raw: bytes, case_id: str, phase: str, origin_revision: str, check_artifacts: dict, check_program: str,
          artifact_name: str, dependency: dict, source_scan: list | None) -> dict:
    """One delivery's score. ``check_artifacts``/``check_program`` are what C255's origin check compares with."""
    expected = c255.expected(case_id, phase)
    result = {"schema": SCHEMA, "contractVersion": c255.CONTRACT_VERSION, "caseId": case_id, "phase": phase,
              "artifact": {"name": artifact_name, "bytes": len(raw) if type(raw) is bytes else None,
                           "sha256": glb_reader.sha256(raw) if type(raw) is bytes else None},
              "originRevision": origin_revision, "pass": False, "faults": [], "c255": {}, "profile": [], "crossChecks": [],
              "derived": [], "table": [], "largestErrors": {}, "notEvaluated": [], "observation": None,
              "statement": ("Agreement at seven sampled times on one previously exposed assembly family; "
                            "an aid for tests and controls, never a case result (contract 4.1).")}
    try:
        reading = glb_reader.read_glb(raw, artifact_name)
    except glb_reader.ReaderFault as error:
        result["faults"].append({"part": "reader", "code": error.code, "detail": error.detail})
        result["table"] = [{"property": "every property", "outcome": "incomplete",
                            "reason": f"the reader refused the file ({error.code}: {error.detail}); no observation"}]
        result["reading"] = None
        return result
    result["reading"] = {"nodes": len(reading["nodes"]), "poses": len(reading["poses"]), "missingPoses": reading["missingPoses"],
                         "generator": reading["asset"]["generator"]}
    try:
        return _judge(result, reading, expected, case_id, phase, origin_revision, check_artifacts, check_program,
                      artifact_name, dependency, source_scan)
    except (TypeError, KeyError, ValueError, AttributeError, IndexError, ZeroDivisionError, OverflowError, RecursionError) as error:
        result["faults"].append({"part": "mapping", "code": "MALFORMED", "detail": f"{type(error).__name__}: {error}"})
        result["table"] = [{"property": "every property", "outcome": "incomplete",
                            "reason": f"the delivery's records could not be mapped ({type(error).__name__}); no observation"}]
        result["pass"] = False
        return result


def _judge(result, reading, expected, case_id, phase, origin_revision, check_artifacts, check_program, artifact_name,
           dependency, source_scan):
    obs = Observation(reading, origin_revision, artifact_name, source_scan)
    semantic = obs.semantic
    verdicts = {
        "semantic": _call(ORACLE.semantic_check, semantic, expected["semantic"]),
        "geometry": _call(ORACLE.geometry_check, obs.geometry, expected["semantic"], check_artifacts, check_program),
        "poses": _call(ORACLE.pose_check, obs.pose_rows, expected["poses"], "delivery", check_artifacts, check_program),
    }
    result["c255"] = verdicts
    profile = profile_checks(reading)
    crosses, angles = cross_checks(obs, dependency)
    table = semantic_table(semantic, expected["semantic"], obs.origins)
    geometry_rows = {}
    for target in expected["semantic"]["objects"]:
        oid = tuple(target["id"])
        meshes = [g for g in obs.geometry if _key(g["id"]) == oid]
        row = {"property": f"geometry[{'/'.join(oid)}]", "expected": target["primitive"], "derivation": DERIVATIONS["geometry"],
               "observation": [{"vertices": len(g["vertices_m"]), "triangles": len(g["triangles"])} for g in meshes],
               "origin": [g["origin"]["location"] for g in meshes]}
        if len(meshes) != 1:
            row.update(outcome="incomplete" if not meshes else "failed",
                       reason="no decoded mesh for this identity" if not meshes else "duplicated identity")
        else:
            row.update(_call(ORACLE.geometry_check, meshes, {"objects": [target]}, check_artifacts, check_program))
        geometry_rows[oid] = row
        table.append(row)
    wanted_ids = {tuple(o["id"]) for o in expected["semantic"]["objects"]}
    extra_meshes = [g for g in obs.geometry if _key(g["id"]) not in wanted_ids]
    if extra_meshes:
        row = {"property": "geometry (extra identities)", "outcome": "failed", "derivation": DERIVATIONS["geometry"],
               "reason": f"{len(extra_meshes)} decoded meshes of identities that the requested meaning does not admit",
               "observation": [g["id"] for g in extra_meshes]}
        geometry_rows[("extra",)] = row
        table.append(row)
    targets = _expected_targets(expected)
    by_object = {}
    for r in obs.pose_rows:
        by_object.setdefault(_key(r["id"]), []).append(r)
    largest = {"pose_position_m": None, "pose_angle_rad": None}
    pose_rows_ok = True
    for target in expected["semantic"]["objects"]:
        oid = tuple(target["id"])
        rows = by_object.get(oid, [])
        entry = {"property": f"poses[{'/'.join(oid)}]", "derivation": DERIVATIONS["poses"], "observation": [], "origin": []}
        failures, slots = [], set()
        for r in rows:
            slot = [t for t in glb_reader.TIMES if _num(r["time_s"]) and abs(r["time_s"] - t) <= T]
            if len(slot) != 1 or (oid, slot[0]) in slots:
                failures.append({"time_s": r["time_s"], "fault": {"code": "POSE_IDENTITY", "detail": "duplicate or unmatched slot"}})
                continue
            slots.add((oid, slot[0]))
            want = targets.get((oid, slot[0]))
            p_err = dist(r["position_m"], want["position_m"]) if _vec(r["position_m"], 3) else None
            a_err = ORACLE.quaternion_angle(r["rotation_wxyz"], want["rotation_wxyz"]) if _vec(r["rotation_wxyz"], 4) and math.hypot(*r["rotation_wxyz"]) > 0 else None
            entry["observation"].append({"time_s": r["time_s"], "position_m": r["position_m"], "rotation_wxyz": r["rotation_wxyz"],
                                         "positionError_m": p_err, "angleError_rad": a_err})
            entry["origin"].append(r["origin"]["location"])
            for name, value in (("pose_position_m", p_err), ("pose_angle_rad", a_err)):
                if value is not None and (largest[name] is None or value > largest[name]["value"]):
                    largest[name] = {"value": value, "id": list(oid), "time_s": r["time_s"]}
            check = _call(_pose_row_check, r, want, check_artifacts, check_program)
            if check["outcome"] != "passed":
                failures.append({"time_s": r["time_s"], "fault": check["fault"]})
        missing = [t for t in glb_reader.TIMES if (oid, t) not in slots]
        if missing:
            entry.update(outcome="incomplete" if not failures else "failed", reason=f"no observed pose at {missing} s", failures=failures)
        elif failures:
            entry.update(outcome="failed", failures=failures)
        else:
            entry["outcome"] = "passed"
        pose_rows_ok = pose_rows_ok and entry["outcome"] == "passed"
        table.append(entry)
    extra_pose_ids = sorted(k for k in by_object if k not in {tuple(o["id"]) for o in expected["semantic"]["objects"]} and k is not None)
    if extra_pose_ids:
        table.append({"property": "poses (extra identities)", "outcome": "failed", "reason": f"{len(extra_pose_ids)} extra identities"})
        pose_rows_ok = False
    # Derived rows of contract 4.4.
    hinge_axes = [r for r in crosses if r["check"] == "decoded relative rotation is about the declared axis"]
    frame_ok = (reading["asset"]["version"] == "2.0" and verdicts["poses"]["outcome"] == "passed"
                and bool(hinge_axes) and all(r["outcome"] == "passed" for r in hinge_axes))
    derived = [{"property": "frame (derived)", "outcome": "passed" if frame_ok else "failed",
                "observation": "glTF 2.0's frame, established by the 126 decoded poses (C255 pose_check) and every hinge axis cross-check",
                "origin": ["/asset/version", "the 126 pose origins", "the hinge rows of the cross-checks"]}]
    for target in expected["semantic"]["objects"]:
        oid = tuple(target["id"])
        g = geometry_rows[oid]
        derived.append({"property": f"sites[{'/'.join(oid)}/@system/origin] (derived)", "outcome": "passed" if g.get("outcome") == "passed" else "failed",
                        "observation": "the node itself and its centred decoded mesh (C255 geometry_check of this object)",
                        "origin": g.get("origin", [])})
    matter_delivery = not obs.declarations
    if source_scan is None:
        derived.append({"property": "matter and initial velocities (derived)", "outcome": "passed" if matter_delivery else "failed",
                        "observation": "the delivery's part: no physics extension and no mass, body or velocity key in any object record",
                        "declarations": obs.declarations,
                        "note": "the closure's source scan is not part of this bytes-only aid; judge.judge_case adds it"})
        result["notEvaluated"].append("the closure's source scan for matter (contract 4.2): judge.judge_case")
    else:
        derived.append({"property": "matter and initial velocities (derived)", "outcome": "passed" if matter_delivery and not source_scan else "failed",
                        "observation": "the delivery and the closure's source scan of contract 4.2",
                        "declarations": obs.declarations + list(source_scan)})
    result["notEvaluated"] += ["the extension's record checks, recomputed source revisions, provenance join and locality gate: judge.judge_case"]
    table += [dict(r, property=f"{r['property']} - {r['check']}") for r in crosses]
    table += derived
    table += [dict(r, property=f"{r['property']} - {r['check']}") for r in profile if r["outcome"] != "observed"]
    # The table must agree with C255's verdicts.
    semantic_rows = [r for r in table if r["property"].startswith("semantic.")]
    consistent = ((verdicts["semantic"]["outcome"] == "passed") == all(r["outcome"] == "passed" for r in semantic_rows)
                  and (verdicts["geometry"]["outcome"] == "passed") == all(r.get("outcome") == "passed" for r in geometry_rows.values())
                  and (verdicts["poses"]["outcome"] == "passed") == pose_rows_ok)
    if not consistent:
        result["faults"].append({"part": "table", "code": "TABLE_INCONSISTENT", "detail": "the per-property table disagrees with C255's verdicts"})
    for part, verdict in verdicts.items():
        if verdict["outcome"] != "passed":
            result["faults"].append({"part": f"c255.{part}", **verdict["fault"]})
    for r in crosses + profile + derived:
        if r["outcome"] == "failed":
            result["faults"].append({"part": "cross-check" if r in crosses else "profile" if r in profile else "derived",
                                     "code": r.get("code", "CHECK_FAILED"),
                                     "detail": f"{r['property']}: {r.get('check', '')}".strip(": ")})
    result.update(profile=profile, crossChecks=crosses, derived=derived, table=table,
                  largestErrors={**largest, "crossChecks": {f"{r['property']} - {r['check']}": r["maxError"] for r in crosses if "maxError" in r}},
                  observation={"semantic": semantic, "poses": obs.pose_rows,
                               "geometry": [{"id": g["id"], "vertices": len(g["vertices_m"]), "triangles": len(g["triangles"]),
                                             "origin": g["origin"]} for g in obs.geometry],
                               "origins": obs.origins, "notes": obs.notes, "declarations": obs.declarations})
    result["pass"] = not result["faults"]
    result["_internal"] = {"reading": reading, "observation": obs}
    return result


def public(result: dict) -> dict:
    """The result without the in-memory reading and observation."""
    return {k: v for k, v in result.items() if k != "_internal"}


def score_delivery(raw: bytes, case_id: str, phase: str, source_revision: str, artifact_name: str = ARTIFACT) -> dict:
    """Score one GLB's bytes against C255's expectations for a case and phase.

    An aid for tests and controls, never a case result (contract 4.1). The origins of the
    observation carry ``source_revision`` and C255's origin check compares them with the same
    value, so here that check is only one of consistency; ``judge.judge_case`` binds both to the
    record's bytes. ``pass`` is the delivery-level verdict; ``notEvaluated`` names the parts that
    only the case judgment evaluates.
    """
    dependency, _ = c255.committed_dependency()
    return public(score(raw, case_id, phase, source_revision, {artifact_name: raw}, source_revision, artifact_name,
                        dependency, None))
