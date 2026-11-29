"""C273 case judgment for the Blender route (contract version 3, section 4.1; TASK-018, REQ-016).

A case is judged from the accepted-state record and the route manifest only, never from values a
caller passes beside them:

1. the extension's checks of the record against the manifest (``route_extension.check_case``);
2. every source revision recomputed from the closure bytes in the record (A.2);
3. the scoring of the GLB bytes found **in the record** (the start's, the retained and the
   rebuild's artifact), each against C255's expectations of its phase;
4. the provenance join in place of C255's ``provenance_check``: for each scored delivery, the
   observation's accepted revision, source revision, source and artifact hashes and every
   origin's artifact hash equal those of the record's state that holds those bytes;
5. the locality gate of contract 4.5.

The case passes only when all of them pass. Standard library only, with C255 loaded from its
pinned bytes; it imports no OntoKin product module and nothing of the Blender design.
"""
from __future__ import annotations

import copy

import c255
import route_extension
import score_route

ORACLE = c255.oracle()
SCHEMA = "ontokin.c273.case-judgment/1"
ARTIFACT = "assembly.glb"
# The selected occurrence of the requested meaning (contract section 1), as C272 names it.
SELECTED_FINGER = ("keyed-rack", "demo", "first", "fingers", "middle")
SELECTED_BLADE = SELECTED_FINGER + ("blade",)
SELECTED_BASE = SELECTED_BLADE + ("base",)
EDIT = "<the edit>"


def _same(a, b) -> bool:
    """Structural equality of observed values: numbers compare by value (not bool), everything else by type and value."""
    if type(a) is dict or type(b) is dict:
        return type(a) is dict and type(b) is dict and set(a) == set(b) and all(_same(a[k], b[k]) for k in a)
    if type(a) is list or type(b) is list:
        return type(a) is list and type(b) is list and len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    numbers = (int, float)
    if type(a) in numbers or type(b) in numbers:
        return type(a) in numbers and type(b) in numbers and a == b
    return type(a) is type(b) and a == b


def _same_rotation(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return _same(a, b) or _same(a, [-x for x in b])


def _differences(a, b, path="") -> list:
    if _same(a, b):
        return []
    if type(a) is dict and type(b) is dict:
        out = []
        for k in sorted(set(a) | set(b)):
            out += _differences(a.get(k), b.get(k), f"{path}/{k}") if k in a and k in b else [f"{path}/{k}"]
        return out
    if type(a) is list and type(b) is list and len(a) == len(b):
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += _differences(x, y, f"{path}/{i}")
        return out
    return [path or "/"]


def _mask_edit(semantic: dict) -> dict:
    """The semantic record with the four fields the edit may change replaced by one marker (contract 4.5)."""
    masked = copy.deepcopy(semantic)
    for obj in masked.get("objects", []) if type(masked.get("objects")) is list else []:
        key = tuple(obj["id"]) if type(obj) is dict and type(obj.get("id")) is list else None
        if key in (SELECTED_FINGER, SELECTED_BLADE) and type(obj.get("parameters")) is dict and "length" in obj["parameters"]:
            obj["parameters"]["length"] = EDIT
        if key == SELECTED_BLADE and type(obj.get("primitive")) is dict and type(obj["primitive"].get("size_m")) is list \
                and obj["primitive"]["size_m"]:
            obj["primitive"]["size_m"][0] = EDIT
    for site in masked.get("sites", []) if type(masked.get("sites")) is list else []:
        if type(site) is dict and type(site.get("id")) is list and tuple(site["id"]) == SELECTED_BASE \
                and type(site.get("position_m")) is list and site["position_m"]:
            site["position_m"][0] = EDIT
    return masked


def _node_view(reading: dict, index: int, with_extras: bool) -> dict:
    """A node's stored properties, keyframes and mesh data, for the locality comparison."""
    node = reading["nodes"][index]
    geometry = next((g for g in reading["geometry"] if g["node"] == index), None)
    material = None
    if geometry and geometry.get("observed") and geometry.get("material") is not None:
        material = reading["materials"][geometry["material"]]["baseColorFactor"]
    channels = {c["path"]: {"times": c["times"], "values": c["values"]} for c in reading["animation"]["channels"] if c["node"] == index}
    view = {"name": node["name"], "translation": node["translation"], "rotation": node["rotation_xyzw"], "scale": node["scale"],
            "camera": node["camera"], "skin": node["skin"], "weights": node["weights"],
            "mesh": None if not (geometry and geometry.get("observed")) else
            {"vertices": geometry["vertices_m"], "triangles": geometry["triangles"], "normals": geometry["normals"],
             "material": material},
            "channels": channels}
    if with_extras:
        view["extras"] = node["extras"]
    return view


def _same_node(a: dict, b: dict) -> list:
    """Mismatched node properties; rotations (static and keyframes) are equal up to sign."""
    out = []
    for field in a:
        if field == "rotation":
            if not _same_rotation(a["rotation"], b["rotation"]):
                out.append("rotation")
        elif field == "channels":
            if set(a["channels"]) != set(b["channels"]):
                out.append("animated properties")
                continue
            for path, ca in a["channels"].items():
                cb = b["channels"][path]
                if not _same(ca["times"], cb["times"]) or len(ca["values"]) != len(cb["values"]):
                    out.append(f"{path} keyframe times")
                elif path == "rotation":
                    if not all(_same_rotation(x, y) for x, y in zip(ca["values"], cb["values"])):
                        out.append("rotation keyframes")
                elif not _same(ca["values"], cb["values"]):
                    out.append(f"{path} keyframes")
        elif not _same(a[field], b[field]):
            out.append(field)
    return out


def locality(case_id: str, ext: dict, start_score: dict, final_score: dict) -> dict:
    """Contract 4.5: the start and final deliveries, both from the record, differ in nothing but the edit."""
    if case_id == "N1":
        row = next((r for r in ext["rows"] if r["check"].startswith("N1: retained equals the start")), None)
        passed = row is not None and row["outcome"] == "passed"
        return {"passed": passed, "rule": "N1: the retained record equals the start in every byte (appendix A.3)",
                "basis": "the extension's check of retained == start"}
    result = {"rule": "contract 4.5", "passed": False}
    closure_row = next((r for r in ext["rows"] if r["check"] == "source locality by tokens (A.3)"), None)
    result["closure"] = {"passed": closure_row is not None and closure_row["outcome"] == "passed",
                         "basis": "the closures differ only in assembly.py, within the manifest's patch (the extension's token rule)"}
    if not (start_score.get("_internal") and final_score.get("_internal")):
        result["reason"] = "a delivery was not observed"
        return result
    start_obs, final_obs = start_score["_internal"]["observation"], final_score["_internal"]["observation"]
    a, b = _mask_edit(start_obs.semantic), _mask_edit(final_obs.semantic)
    changed = _differences(a, b)
    result["semantic"] = {"passed": not changed, "changedOutsideTheEdit": changed[:50]}
    sr, fr = start_score["_internal"]["reading"], final_score["_internal"]["reading"]

    def index_of(reading, key):
        found = [n["index"] for n in reading["nodes"] if n["key"] is not None and tuple(n["key"]) == key]
        return found[0] if len(found) == 1 else None
    unrelated = [tuple(o["id"]) for o in c255.expected(case_id, "start")["semantic"]["objects"]
                 if tuple(o["id"]) not in (SELECTED_FINGER, SELECTED_BLADE)]
    mismatched = {}
    for key in unrelated + [SELECTED_FINGER]:
        i, j = index_of(sr, key), index_of(fr, key)
        if i is None or j is None:
            mismatched["/".join(key)] = ["not identified once in both deliveries"]
            continue
        diff = _same_node(_node_view(sr, i, key != SELECTED_FINGER), _node_view(fr, j, key != SELECTED_FINGER))
        if diff:
            mismatched["/".join(key)] = diff

    def node_set(reading):
        return sorted(("/".join(n["key"]) if n["key"] is not None else f"<no key: {n['name']!r}>") for n in reading["nodes"])
    if node_set(sr) != node_set(fr) or sr["roots"] and len(sr["roots"]) != len(fr["roots"]):
        mismatched["the node set"] = [f"start {len(sr['nodes'])} nodes, final {len(fr['nodes'])} nodes; "
                                      f"only in one: {sorted(set(node_set(sr)) ^ set(node_set(fr)))[:8]}"]
    result["nodes"] = {"passed": not mismatched, "unrelatedObjects": len(unrelated),
                       "unrelatedUnchanged": sum(1 for k in unrelated if "/".join(k) not in mismatched),
                       "selectedFingerUnchanged": "/".join(SELECTED_FINGER) not in mismatched, "mismatched": mismatched}
    result["passed"] = result["closure"]["passed"] and result["semantic"]["passed"] and result["nodes"]["passed"]
    return result


def _join(score: dict, state: dict, accepted: str, recorded_revision: str, recomputed_revision: str) -> dict:
    """The provenance join of contract 4.1 for one scored delivery."""
    row = {"check": f"provenance join: {score['phase']} delivery of {score['artifact']['name']}"}
    try:
        internal = score.get("_internal")
        ORACLE.require(internal is not None, "PROVENANCE_JOIN", "the delivery was not observed")
        observation = internal["observation"]
        ORACLE.exact({"acceptedRevision": accepted, "sourceRevision": recomputed_revision,
                      "sourceHashes": {n: route_extension.sha256(b) for n, b in state["sourceFiles"].items()},
                      "artifactHashes": {ARTIFACT: observation.sha}},
                     {"acceptedRevision": accepted, "sourceRevision": recorded_revision,
                      "sourceHashes": {n: route_extension.sha256(b) for n, b in state["sourceFiles"].items()},
                      "artifactHashes": {n: route_extension.sha256(b) for n, b in state["artifacts"].items()}}, "provenance join")
        for record in observation.geometry + observation.pose_rows:
            ORACLE.check_origin(record["origin"], state["artifacts"], recorded_revision)
        row["outcome"] = "passed"
        row["detail"] = (f"accepted revision {accepted}; source revision recomputed from the closure equals the record's; "
                         f"{len(observation.geometry)} geometry and {len(observation.pose_rows)} pose origins bind the record's "
                         f"artifact {observation.sha[:12]}...")
    except ORACLE.Fault as error:
        row.update(outcome="failed", fault={"code": error.code, "detail": error.detail})
    except (KeyError, TypeError, AttributeError) as error:
        row.update(outcome="failed", fault={"code": "MALFORMED", "detail": type(error).__name__})
    return row


def judge_case(authority: dict, manifest: dict, manifest_raw: bytes, case_id: str, dependency: dict) -> dict:
    """Contract 4.1's case judgment from the record and the manifest; see the module text."""
    ext = route_extension.check_case(authority, manifest, manifest_raw, case_id, dependency)
    rows = [dict(r, part="extension") for r in ext["rows"]]
    faults = list(ext["faults"])
    scores, tables, largest = {}, {}, {}
    committed, _ = c255.committed_dependency()
    plan = (("start", "start", "start", "start"), ("final", "retained", "final", "retained"), ("rebuild", "rebuild", "final", "retained"))
    for label, part, phase, accepted_part in plan:
        state = authority.get(part) if type(authority) is dict else None
        accepted_state = authority.get(accepted_part) if type(authority) is dict else None
        raw = state.get("artifacts", {}).get(ARTIFACT) if type(state) is dict and type(state.get("artifacts")) is dict else None
        if type(raw) is not bytes or type(accepted_state) is not dict or type(state.get("sourceFiles")) is not dict:
            rows.append({"part": "scoring", "check": f"{label} delivery scored", "outcome": "incomplete",
                         "reason": f"no {ARTIFACT} bytes or closure in the record's {part}"})
            faults.append({"part": "scoring", "check": label, "code": "MISSING_DELIVERY", "detail": f"no {ARTIFACT} in {part}"})
            continue
        try:
            recomputed = route_extension.source_revision(state["sourceFiles"])
            scan = route_extension.source_scan(state["sourceFiles"])["declarations"]
        except (ORACLE.Fault, TypeError, AttributeError) as error:
            rows.append({"part": "scoring", "check": f"{label} delivery scored", "outcome": "failed",
                         "reason": f"the closure cannot be read: {getattr(error, 'code', type(error).__name__)}"})
            faults.append({"part": "scoring", "check": label, "code": "CLOSURE", "detail": str(error)})
            continue
        recorded = accepted_state.get("sourceRevision")
        score = score_route.score(raw, case_id, phase, recomputed, accepted_state.get("artifacts") if part != "rebuild" else state["artifacts"],
                                  recorded, ARTIFACT, committed, scan)
        scores[label] = score
        tables[label] = score["table"]
        largest[label] = score["largestErrors"]
        rows.append({"part": "scoring", "check": f"{label} delivery scored against C255's {phase} expectations",
                     "outcome": "passed" if score["pass"] else "failed", "faults": len(score["faults"])})
        faults += [dict(f, delivery=label) for f in score["faults"]]
        join = _join(score, state if part != "rebuild" else state, accepted_state.get("acceptedRevision"), recorded, recomputed)
        rows.append(dict(join, part="provenance"))
        if join["outcome"] != "passed":
            faults.append({"part": "provenance", "check": label, **join.get("fault", {})})
    local = locality(case_id, ext, scores.get("start", {}), scores.get("final", {}))
    rows.append({"part": "locality", "check": "locality gate (contract 4.5)", "outcome": "passed" if local["passed"] else "failed"})
    if not local["passed"]:
        faults.append({"part": "locality", "code": "LOCALITY", "detail": "the start and final deliveries differ outside the edit"})
    passed = (ext["pass"] and all(label in scores and scores[label]["pass"] for label in ("start", "final", "rebuild"))
              and all(r["outcome"] == "passed" for r in rows if r["part"] in ("provenance", "scoring")) and local["passed"])
    return {"schema": SCHEMA, "contractVersion": c255.CONTRACT_VERSION, "caseId": case_id,
            "attemptId": authority.get("attemptId") if type(authority) is dict else None,
            "pass": passed, "faults": faults, "rows": rows, "table": tables.get("final", []), "tables": tables,
            "largestErrors": largest, "locality": local, "extension": ext,
            "scores": {k: score_route.public(v) for k, v in scores.items()},
            "manifestSha256": ext["manifestSha256"],
            "statement": ("The case judgment of contract 4.1 on inert records: consistency of the harness's record, the "
                          "manifest and the bytes they carry with C255's independent expectations. It does not show that a "
                          "build ran, and it certifies only the seven sampled times of one exposed family.")}
