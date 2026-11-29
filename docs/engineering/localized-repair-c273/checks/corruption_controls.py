"""C273 corruption controls of the reader and the scoring step (TASK-016; contract version 3).

Each control alters the actual GLB bytes **before the reader runs** and is judged end to end by
the scoring step; each has a clean twin that goes through the same edit path without the fault.
They are evaluator controls, never case outcomes.

* Fault controls (each must be detected; its twin must be judged as the unaltered file):
  a moved pose sample, a changed vertex, a renamed object, a duplicated object, a removed time,
  a nonfinite value, a scaled transform, a reflected transform, a truncated file, and a single
  node's stored rotation turned by more than C255's 0.001 rad limit.
* A positive control: every stored rotation keyframe of a **single** node negated (q and -q are
  one rotation) must be judged exactly as the unaltered file (memory record
  ``memory-c272-sign-equivalence-control``: single nodes, actual bytes, end to end).

"Detected" means the reader refuses the altered file, or the altered file's judgment has a
failing row that the twin's has not. "Judged as the unaltered file" means the same verdict and
the same set of failing rows. On a correct delivery this is "the twin passes and the fault
fails"; on a probe that is not the assembly (whose baseline fails), it still shows that each
fault adds its own failure.

Standard library only; it imports no OntoKin product module and nothing of the Blender design.
"""
from __future__ import annotations

import hashlib
import json
import math

import c255
import glb_edit
import score_route

SCHEMA = "ontokin.c273.corruption-controls/1"
SELECTED_BLADE = ["keyed-rack", "demo", "first", "fingers", "middle", "blade"]
SECOND_RACK = ["keyed-rack", "demo", "second"]
TURN = 0.002  # rad: twice C255's delivery angle limit
OFFSET = 0.01  # m: ten times C255's delivery position limit


def _reading_parts(reading) -> dict:
    """Digests of what the reader reported, part by part, to show where an alteration appears."""
    if reading is None:
        return {}
    parts = {"nodes": [[n["name"], n["keyObserved"], n["parent"], n["translation"], n["rotation_xyzw"], n["scale"]] for n in reading["nodes"]],
             "geometry": [[g.get("vertices_m"), g.get("triangles")] for g in reading["geometry"]],
             "poses": [[p["node"], p["time_s"], p["position_m"], p["rotation_wxyz"], p["scale"], p["matrix"]] for p in reading["poses"]],
             "missingPoses": reading["missingPoses"],
             "materials": [m["baseColorFactor"] for m in reading["materials"]]}
    return {k: hashlib.sha256(json.dumps(v, allow_nan=True).encode()).hexdigest() for k, v in parts.items()}


def _judge(raw: bytes, case_id: str, phase: str, source_revision: str, dependency: dict) -> dict:
    result = score_route.score(raw, case_id, phase, source_revision, {"assembly.glb": raw}, source_revision, "assembly.glb", dependency, None)
    failing = sorted({(r["property"], r.get("outcome"), (r.get("fault") or {}).get("code"))
                      for r in result["table"] if r.get("outcome") not in ("passed", "observed")})
    reader = next((f for f in result["faults"] if f["part"] == "reader"), None)
    reading = (result.get("_internal") or {}).get("reading")
    return {"pass": result["pass"], "reader": reader, "failing": failing, "faults": len(result["faults"]),
            "codes": sorted({f.get("code") for f in result["faults"]}), "parts": _reading_parts(reading)}


def _summary(j: dict) -> dict:
    return {"pass": j["pass"], "readerFault": j["reader"], "failingRows": len(j["failing"]), "faultCodes": j["codes"]}


def _targets(document: dict) -> dict:
    """Nodes to alter, chosen from the document: the selected blade when present, else the first fit."""
    nodes = document.get("nodes", [])
    def animated(path):
        for a in document.get("animations", []):
            for c in a.get("channels", []):
                if c["target"].get("path") == path and "node" in c["target"]:
                    yield c["target"]["node"]
    blade = glb_edit.node_by_key(document, SELECTED_BLADE)
    rotation_nodes = list(animated("rotation"))
    translation_nodes = list(animated("translation"))
    rotated = blade if blade in rotation_nodes else (rotation_nodes[0] if rotation_nodes else None)
    moved = blade if blade in translation_nodes else (translation_nodes[0] if translation_nodes else None)
    static = glb_edit.node_by_key(document, SECOND_RACK)
    if static is None:
        static = next((i for i, n in enumerate(nodes) if i not in translation_nodes and i not in rotation_nodes), 0)
    box = next((i for i, n in enumerate(nodes) if "mesh" in n), None)
    return {"rotated": rotated, "moved": moved, "static": static, "mesh": box,
            "duplicate": next((i for i, n in enumerate(nodes) if not n.get("children") and i not in rotation_nodes), 0)}


def _keyframe(document, binary, node, path, t):
    found = glb_edit.channel(document, node, path)
    if found is None:
        return None
    _, sampler = found
    times = glb_edit.read(document, binary, sampler["input"])
    hits = [k for k, (x,) in enumerate(times) if abs(x - t) <= 1e-6]
    return (sampler, hits[0]) if len(hits) == 1 else None


def _edits(document: dict, binary: bytes) -> list:
    """(id, description, expected detection, fault edit, twin edit) for this document."""
    targets = _targets(document)
    edits = []

    def moved(delta):
        def change(doc, binary):
            sampler, k = _keyframe(doc, binary, targets["moved"], "translation", 0.5)
            value = glb_edit.read(doc, binary, sampler["output"])[k]
            glb_edit.write(doc, binary, sampler["output"], k, [value[0] + delta, value[1], value[2]])
        return change
    if targets["moved"] is not None:
        edits.append(("C01", f"one translation keyframe of node {targets['moved']} at 0.5 s moved by {OFFSET} m in x",
                      "a pose or cross-check row fails", moved(OFFSET), moved(0.0)))

    def vertex(delta):
        def change(doc, binary):
            mesh = doc["meshes"][doc["nodes"][targets["mesh"]]["mesh"]]
            accessor = mesh["primitives"][0]["attributes"]["POSITION"]
            value = glb_edit.read(doc, binary, accessor)[0]
            glb_edit.write(doc, binary, accessor, 0, [value[0] + delta, value[1], value[2]])
        return change
    if targets["mesh"] is not None:
        edits.append(("C02", f"vertex 0 of node {targets['mesh']}'s mesh moved by {OFFSET} m in x",
                      "a geometry or primitive row fails", vertex(OFFSET), vertex(0.0)))

    def rename(suffix):
        def change(doc, binary):
            node = doc["nodes"][targets["static"]]
            node["name"] = str(node.get("name", "")) + suffix
        return change
    edits.append(("C03", f"node {targets['static']} renamed", "an object row fails (its path)", rename("-renamed"), rename("")))

    def duplicate(real):
        def change(doc, binary):
            if real:
                glb_edit.duplicate_node(doc, targets["duplicate"])
        return change
    edits.append(("C04", f"node {targets['duplicate']} duplicated (same key, same parent)",
                  "an identity, geometry or pose row fails", duplicate(True), duplicate(False)))

    def remove_time(real):
        def change(doc, binary):
            node = targets["moved"] if targets["moved"] is not None else targets["rotated"]
            path = "translation" if targets["moved"] is not None else "rotation"
            sampler, k = _keyframe(doc, binary, node, path, 0.5)
            times = glb_edit.read(doc, binary, sampler["input"])
            values = glb_edit.read(doc, binary, sampler["output"])
            out_type = doc["accessors"][sampler["output"]]["type"]
            if real:
                times, values = times[:k] + times[k + 1:], values[:k] + values[k + 1:]
            sampler["input"] = glb_edit.append(doc, binary, times, 5126, "SCALAR", minmax=True)
            sampler["output"] = glb_edit.append(doc, binary, values, 5126, out_type)
        return change
    if targets["moved"] is not None or targets["rotated"] is not None:
        edits.append(("C05", "the keyframe at 0.5 s removed from one sampler (new accessors appended)",
                      "the pose at 0.5 s goes missing", remove_time(True), remove_time(False)))

    def nonfinite(real):
        def change(doc, binary):
            mesh = doc["meshes"][doc["nodes"][targets["mesh"]]["mesh"]]
            accessor = mesh["primitives"][0]["attributes"]["POSITION"]
            value = glb_edit.read(doc, binary, accessor)[0]
            glb_edit.write(doc, binary, accessor, 0, [math.nan if real else value[0], value[1], value[2]])
        return change
    if targets["mesh"] is not None:
        edits.append(("C06", "one stored vertex coordinate set to NaN", "the reader refuses (NONFINITE)", nonfinite(True), nonfinite(False)))

    def scale(value):
        def change(doc, binary):
            doc["nodes"][targets["static"]]["scale"] = value
        return change
    edits.append(("C07", f"node {targets['static']} given the stored scale [1.01, 1, 1]", "a pose row fails (scale)",
                  scale([1.01, 1, 1]), scale([1, 1, 1])))
    edits.append(("C08", f"node {targets['static']} given the reflecting stored scale [-1, 1, 1]", "a pose row fails (reflection)",
                  scale([-1, 1, 1]), scale([1, 1, 1])))

    def turn(angle):
        def change(doc, binary):
            _, sampler = glb_edit.channel(doc, targets["rotated"], "rotation")
            values = glb_edit.read(doc, binary, sampler["output"])
            s, c = math.sin(angle / 2), math.cos(angle / 2)
            for k, (x, y, z, w) in enumerate(values):  # q * (rotation about local X by angle), xyzw
                glb_edit.write(doc, binary, sampler["output"], k, [w * s + x * c, y * c + z * s, z * c - y * s, w * c - x * s])
        return change
    if targets["rotated"] is not None:
        edits.append(("C10", f"every stored rotation keyframe of node {targets['rotated']} turned by {TURN} rad",
                      "a pose or hinge row fails (rotation)", turn(TURN), turn(0.0)))
    return edits


def run_controls(raw: bytes, case_id: str, phase: str, source_revision: str) -> dict:
    """Run every control on one GLB's actual bytes; see the module text."""
    dependency, _ = c255.committed_dependency()
    baseline = _judge(raw, case_id, phase, source_revision, dependency)
    result = {"schema": SCHEMA, "contractVersion": c255.CONTRACT_VERSION, "caseId": case_id, "phase": phase,
              "artifact": {"bytes": len(raw), "sha256": score_route.glb_reader.sha256(raw)},
              "baseline": _summary(baseline), "controls": [],
              "statement": "Evaluator controls on altered actual bytes; never case outcomes and never route evidence."}
    if baseline["reader"] is not None:
        result["allControlsPassed"] = False
        result["note"] = "the reader refused the unaltered file, so no byte control can be judged"
        return result
    document, binary = glb_edit.split(raw)
    for cid, description, expected, fault, twin in _edits(document, bytes(binary)):
        row = {"id": cid, "kind": "fault", "description": description, "expected": expected}
        try:
            faulty_raw = glb_edit.rewrite(raw, fault)
            twin_raw = glb_edit.rewrite(raw, twin)
        except (AssertionError, KeyError, IndexError, TypeError) as error:
            row.update(controlPassed=False, error=f"the edit could not be applied: {type(error).__name__}")
            result["controls"].append(row)
            continue
        faulty, clean = _judge(faulty_raw, case_id, phase, source_revision, dependency), _judge(twin_raw, case_id, phase, source_revision, dependency)
        by_scoring = faulty["reader"] is not None or bool(set(faulty["failing"]) - set(clean["failing"]))
        reported = sorted(k for k in clean["parts"] if faulty["parts"].get(k) != clean["parts"][k]) if faulty["reader"] is None else []
        twin_same = clean["pass"] == baseline["pass"] and clean["failing"] == baseline["failing"]
        if baseline["pass"]:
            passed = by_scoring and twin_same and not faulty["pass"]
            detected_by = "reader refusal" if faulty["reader"] else "scoring step" if by_scoring else None
        else:  # a probe that is not the assembly: rows that need the assembly's expectations are already incomplete
            passed = (by_scoring or bool(reported)) and twin_same and not faulty["pass"]
            detected_by = ("reader refusal" if faulty["reader"] else "scoring step" if by_scoring
                           else "reader only (the alteration appears in the reading; its row is already incomplete on this probe)"
                           if reported else None)
        row.update(faulty=_summary(faulty), twin=_summary(clean), detected=bool(detected_by), detectedBy=detected_by,
                   readerPartsChanged=reported, twinJudgedAsUnaltered=twin_same,
                   twinReadingPartsDifferingFromUnaltered=sorted(k for k in baseline["parts"] if clean["parts"].get(k) != baseline["parts"][k]),
                   newFailures=sorted(set(faulty["failing"]) - set(clean["failing"]))[:8], controlPassed=passed)
        result["controls"].append(row)
    truncated, whole = raw[: len(raw) // 2], raw
    faulty, clean = _judge(truncated, case_id, phase, source_revision, dependency), _judge(whole, case_id, phase, source_revision, dependency)
    result["controls"].append({"id": "C09", "kind": "fault", "description": f"the file truncated to {len(truncated)} of {len(raw)} bytes",
                               "expected": "the reader refuses (GLB_TRUNCATED)", "faulty": _summary(faulty), "twin": _summary(clean),
                               "detected": faulty["reader"] is not None, "twinJudgedAsUnaltered": clean["failing"] == baseline["failing"],
                               "controlPassed": faulty["reader"] is not None and faulty["reader"]["code"] == "GLB_TRUNCATED"
                               and clean["pass"] == baseline["pass"] and clean["failing"] == baseline["failing"]})
    targets = _targets(document)
    if targets["rotated"] is not None:
        def negate(doc, binary):
            _, sampler = glb_edit.channel(doc, targets["rotated"], "rotation")
            for k, value in enumerate(glb_edit.read(doc, binary, sampler["output"])):
                glb_edit.write(doc, binary, sampler["output"], k, [-x for x in value])
        negated = _judge(glb_edit.rewrite(raw, negate), case_id, phase, source_revision, dependency)
        same = negated["pass"] == baseline["pass"] and negated["failing"] == baseline["failing"]
        changed = sorted(k for k in baseline["parts"] if negated["parts"].get(k) != baseline["parts"][k])
        result["controls"].append({"id": "P01", "kind": "positive",
                                   "description": f"every stored rotation keyframe of the single node {targets['rotated']} negated in the bytes",
                                   "expected": "judged exactly as the unaltered file (q and -q are one rotation)",
                                   "altered": _summary(negated), "readerPartsChanged": changed, "judgedAsUnaltered": same,
                                   "controlPassed": same and "poses" in changed})
    else:
        result["controls"].append({"id": "P01", "kind": "positive", "controlPassed": False,
                                   "description": "no node with stored rotation keyframes; the sign control cannot run"})
    result["allControlsPassed"] = all(c["controlPassed"] for c in result["controls"])
    return result
