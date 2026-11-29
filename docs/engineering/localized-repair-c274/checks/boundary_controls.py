#!/usr/bin/env python3
"""End-to-end tolerance boundary controls of both routes (TASK-028; REQ-025).

For each tolerance that the checking path applies to a delivery (C255's 0.001 m per position
component, 0.001 rad of rotation angle and 1e-6 s of time), an actual artifact of each route with
a deviation at the limit must pass and one just beyond it must fail, each through the route's
reader and the unchanged checker:

* **[OntoKin]** C272's unchanged observers (C256's reader, C257, C258, C267, G3) and
  ``score.score_case``, which runs C255's ``evaluate``;
* **[Blender]** C273's unchanged reader, scoring and case judgment (``judge.judge_case``).

Each artifact is made from an actual delivery, the start state of C272's and C273's own scripted
N1 runs (``deliveries.scripted``), by changing actual bytes with the existing editors (C272's
``glb_edit``, C273's ``checks/glb_edit``); the OntoKin sidecar is rebound to the altered GLB with
C272's ``controls.rebind``. The altered GLB stands in the record for the start, the retained
state and the rebuild alike, as the existing corruption controls carry an altered GLB
consistently, so that N1's locality (retained equals start) holds and only the tolerance is
tested. Each control names the binary32 values used at and beyond the limit, the deviation each
gives in exact arithmetic, the side of the limit it lies on, and asserts the verdict and fault
code. Each has a clean twin through the same edit path without the deviation.

The OntoKin route's reader samples the animation at the requested times (interpolating between
stored keyframes), so its pose records carry the requested times exactly and the 1e-6 s limit is
never applied to a stored keyframe time on that route. The control states that finding with its
executed evidence instead of claiming a boundary there.

    python -I -B boundary_controls.py [--write]   # --write updates results/boundary-controls.json

Standard library only; nothing of the product is imported.
"""
from __future__ import annotations

import argparse
import copy
from fractions import Fraction
import json
import math
from pathlib import Path
import struct
import sys

if str(Path(__file__).resolve().parent) not in sys.path:  # run as a script with -I
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import deliveries  # noqa: E402
import reuse  # noqa: E402

SCHEMA = "ontokin.c274.boundary-controls/1"
RESULT = Path(__file__).resolve().parent / "results" / "boundary-controls.json"
LABEL = "evaluator control on actual delivered bytes; not a case outcome, an attempt or a corpus fixture"
POSITION, ANGLE, TIME = 0.001, 0.001, 1e-6
SECOND = ["keyed-rack", "demo", "second"]
LEAF = ["keyed-rack", "demo", "second", "fingers", "top", "blade"]


# -- binary32 arithmetic ------------------------------------------------------------------------
def f32(x: float) -> float:
    return struct.unpack("<f", struct.pack("<f", x))[0]


def bits(x: float) -> str:
    return struct.pack(">f", x).hex()


def step(x: float, direction: int) -> float:
    """The adjacent binary32 value (positive values only)."""
    (n,) = struct.unpack("<I", struct.pack("<f", x))
    return struct.unpack("<f", struct.pack("<I", n + direction))[0]


def describe(x: float) -> dict:
    return {"value": repr(x), "binary32Hex": bits(x), "exact": str(Fraction(x))}


def position_pair() -> tuple[float, float]:
    """The largest binary32 v with v <= 0.001 (as C255 compares, in binary64) and the next one."""
    v = f32(POSITION)
    while v > POSITION:
        v = step(v, -1)
    while step(v, 1) <= POSITION:
        v = step(v, 1)
    return v, step(v, 1)


def unit_w(s: float) -> float:
    """The binary32 w nearest to sqrt(1 - s^2), so that (0, 0, s, w) is a unit quaternion to binary32 precision."""
    return f32(math.sqrt(1.0 - s * s))


def rotation_angles(s: float) -> dict:
    """The turn of the stored quaternion (x, y, z, w) = (0, 0, s, w) as each kind of check measures it.

    ``quaternion``: 2 atan2(s, w), the angle of the normalized quaternion (C255's chord formula and
    the hinge cross-checks). ``matrix``: atan2(2 s w, 1 - 2 s^2), the angle of the raw matrix that
    the Blender reader composes from the stored values as they are (C255's polar factor of it). The
    OntoKin reader normalizes first, so there both are the quaternion's angle.
    """
    w = unit_w(s)
    return {"quaternion": 2.0 * math.atan2(s, w), "matrix": math.atan2(2.0 * s * w, 1.0 - 2.0 * s * s)}


def rotation_angle(s: float) -> float:
    """The larger of the two measured angles: the side of the limit that every check agrees on."""
    return max(rotation_angles(s).values())


def rotation_pair() -> tuple[float, float]:
    """The largest binary32 s whose turn is within 0.001 rad by every measure, and the next s beyond it by every measure."""
    s = f32(math.tan(ANGLE / 2))
    while rotation_angle(s) > ANGLE:
        s = step(s, -1)
    while rotation_angle(step(s, 1)) <= ANGLE:
        s = step(s, 1)
    beyond = step(s, 1)
    while min(rotation_angles(beyond).values()) <= ANGLE:
        beyond = step(beyond, 1)
    return s, beyond


def time_pair() -> tuple[float, float]:
    """1 + k * 2**-23: the largest binary32 time within 1e-6 s after 1 s, and the next one."""
    t = 1.0
    while step(t, 1) - 1.0 <= TIME:
        t = step(t, 1)
    return t, step(t, 1)


# -- OntoKin ------------------------------------------------------------------------------------
def _ontokin_material():
    d = deliveries.scripted("ontokin")["cases"]["N1"]
    if d["rebuild"] is None:
        raise RuntimeError("the OntoKin N1 delivery has no actual rebuild; see deliveries.verified_install_env")
    return d


def _ontokin_judge(d: dict, artifacts: dict) -> dict:
    c272 = reuse.c272()
    score = c272["score"]
    oracle = score.ORACLE
    authority = {"schema": "ontokin.c255.inert-authority/0.1", "attemptId": "c274-boundary-control", "caseId": "N1",
                 "start": {**{k: v for k, v in d["start"].items() if k not in ("sourceFiles", "artifacts")},
                           "sourceFiles": dict(d["start"]["sourceFiles"]), "artifacts": dict(artifacts)},
                 "candidate": {**{k: v for k, v in d["candidate"].items() if k not in ("sourceFiles", "artifacts")},
                               "sourceFiles": dict(d["candidate"]["sourceFiles"]), "artifacts": {}},
                 "retained": {**{k: v for k, v in d["retained"].items() if k not in ("sourceFiles", "artifacts")},
                              "sourceFiles": dict(d["retained"]["sourceFiles"]), "artifacts": dict(artifacts)},
                 "decision": copy.deepcopy(d["decision"])}
    authority["rebuild"] = {"sourceFiles": dict(d["retained"]["sourceFiles"]), "artifacts": dict(artifacts),
                            "cleanWorkspace": d["rebuild"]["record"]["clean"] is True, "declaredInputs": ["hinges.ok", "main.ok"],
                            "determinism": "byte-exact"}
    observed = score.observe_artifacts(d["start"]["sourceFiles"], artifacts)
    workflow = {"runner completed": True, "service decision as required": d["decision"]["status"] == "rejected",
                "rebuild workspace clean": d["rebuild"]["record"]["clean"] is True}
    corpus = _corpus_c272()
    scored = score.score_case(corpus, "N1", authority, observed, observed, observed, dict(artifacts), workflow)
    codes = sorted({f["code"] for f in scored["c255"]["faults"]} | {f.get("code") for f in observed["delivery"]["faults"]}
                   | {c["check"] for c in (observed["semantic"].get("crossChecks") or []) if not c["passed"]})
    poses = scored["poses"]
    return {"pass": scored["passed"], "c255Faults": scored["c255"]["faults"], "codes": [c for c in codes if c],
            "failedWorkflow": [k for k, v in scored["workflowChecks"].items() if not v],
            "largest": {"position_m": max((p.get("position_error_m", 0.0) for p in poses), default=None),
                        "angle_rad": max((p.get("angle_error_rad", 0.0) for p in poses), default=None)}}


_C272_CORPUS = []


def _corpus_c272():
    if not _C272_CORPUS:
        _C272_CORPUS.append(reuse.oracle_c272().load_corpus(reuse.REPO))
    return _C272_CORPUS[0]


def _ontokin_edit(d: dict, change) -> dict:
    c272 = reuse.c272()
    edit, controls = c272["glb_edit"], c272["controls"]
    glb = d["start"]["artifacts"]["scene.glb"]
    document, binary = edit.split(glb)
    data = bytearray(binary)
    change(document, data, edit)
    altered = edit.join(document, bytes(data))
    sidecar = controls.rebind(d["start"]["artifacts"]["scene.semantic.json"], altered)
    return {"scene.glb": altered, "scene.semantic.json": sidecar}


def _ontokin_node(document: dict, key: list) -> int:
    return next(i for i, n in enumerate(document["nodes"]) if n["extras"]["ontokin"]["element_id"] == key)


def _ontokin_sample(document: dict, binary: bytes, edit, node: int, path: str, seconds: float) -> tuple[int, int]:
    sampler = edit.channel(document, node, path)
    start, count = edit.accessor_offset(document, sampler["input"])
    times = struct.unpack_from("<" + "f" * count, binary, start)
    return sampler["output"], times.index(seconds)


def ontokin_controls() -> list[dict]:
    d = _ontokin_material()
    rows = []
    at, beyond = position_pair()

    def position(value):
        def change(document, data, edit):
            node = _ontokin_node(document, SECOND)
            accessor, element = _ontokin_sample(document, data, edit, node, "translation", 1.0)
            start, _ = edit.accessor_offset(document, accessor)
            x, y, z = struct.unpack_from("<3f", data, start + 12 * element)
            if value is not None:
                struct.pack_into("<3f", data, start + 12 * element, x, y, value)
        return change
    rows.append(_control("B-O1", "ontokin", "position", POSITION, "m",
                         "second rack, stored translation sample at 1 s, shared Z component (expected 0 m); only its pose at 1 s moves",
                         lambda v: _ontokin_judge(d, _ontokin_edit(d, position(v))), at, beyond,
                         deviation=lambda v: Fraction(v), expect_code="TOLERANCE"))
    s_at, s_beyond = rotation_pair()

    def rotation(value):
        def change(document, data, edit):
            node = _ontokin_node(document, LEAF)
            accessor, element = _ontokin_sample(document, data, edit, node, "rotation", 1.5)
            start, _ = edit.accessor_offset(document, accessor)
            if value is not None:
                struct.pack_into("<4f", data, start + 16 * element, 0.0, 0.0, value, unit_w(value))
        return change
    rows.append(_control("B-O2", "ontokin", "rotation angle", ANGLE, "rad",
                         "second.fingers[\"top\"].blade, stored rotation sample at 1.5 s set to (x, y, z, w) = (0, 0, s, w(s)), "
                         "w(s) the binary32 nearest sqrt(1 - s^2): a turn about the hinge axis +Z",
                         lambda v: _ontokin_judge(d, _ontokin_edit(d, rotation(v))), s_at, s_beyond,
                         deviation=lambda v: rotation_angle(v), expect_code="POSE_ROTATION", stored_is="s"))
    t_at, t_beyond = time_pair()

    def timing(value):
        def change(document, data, edit):
            sampler = edit.channel(document, 0, "translation")
            start, count = edit.accessor_offset(document, sampler["input"])
            times = list(struct.unpack_from("<" + "f" * count, data, start))
            if value is not None:
                struct.pack_into("<f", data, start + 4 * times.index(1.0), value)
        return change
    row = _control("B-O3", "ontokin", "time", TIME, "s",
                   "the shared animation time accessor's sample at 1 s (all 36 channels)",
                   lambda v: _ontokin_judge(d, _ontokin_edit(d, timing(v))), t_at, t_beyond,
                   deviation=lambda v: Fraction(v) - 1, expect_code=None, beyond_passes=True)
    row["finding"] = ("Not applied on this route: C256's reader samples every channel at the requested times and "
                      "interpolates between stored keyframes, so C255's pose rows carry the requested times exactly and "
                      "C255's 1e-6 s limit never meets a stored keyframe time. A stored time just beyond 1e-6 s is "
                      "interpolated into values far inside the position and angle limits; both artifacts pass.")
    rows.append(row)
    return rows


# -- Blender ------------------------------------------------------------------------------------
def _blender_material():
    return deliveries.scripted("blender_python")["cases"]["N1"]


def _blender_judge(d: dict, glb: bytes) -> dict:
    c273 = reuse.c273()
    judge = c273["judge"]
    manifest_raw = reuse.pinned_bytes(reuse.ROUTE_MANIFEST)
    manifest = c273["route_extension"].parse_manifest(manifest_raw)
    dependency, _ = c273["c255"].committed_dependency()
    authority = copy.deepcopy(d["authority"])
    for part in ("start", "retained", "rebuild"):
        authority[part]["artifacts"] = {"assembly.glb": glb}
    judged = judge.judge_case(authority, manifest, manifest_raw, "N1", dependency)
    final = judged["scores"].get("final", {})
    return {"pass": judged["pass"], "codes": sorted({f.get("code") for f in judged["faults"] if f.get("code")}),
            "faults": [{k: f.get(k) for k in ("part", "code", "detail", "delivery")} for f in judged["faults"]][:12],
            "largest": {k: (final.get("largestErrors") or {}).get(k) for k in ("pose_position_m", "pose_angle_rad")}}


def _blender_edit(d: dict, change) -> bytes:
    edit = reuse.c273_glb_edit()
    glb = d["authority"]["start"]["artifacts"]["assembly.glb"]
    return edit.rewrite(glb, change)


def blender_controls() -> list[dict]:
    d = _blender_material()
    edit = reuse.c273_glb_edit()
    rows = []
    at, beyond = position_pair()

    def position(value):
        def change(document, binary):
            node = edit.node_by_key(document, SECOND)
            if value is not None:
                t = document["nodes"][node].get("translation", [0.0, 0.0, 0.0])
                document["nodes"][node]["translation"] = [t[0], t[1], value]
        return change
    rows.append(_control("B-B1", "blender_python", "position", POSITION, "m",
                         "second rack, its static translation's shared Z component (expected 0 m): the rack and its ten "
                         "descendants at all seven times, and its placement claim",
                         lambda v: _blender_judge(d, _blender_edit(d, position(v))), at, beyond,
                         deviation=lambda v: Fraction(v), expect_code="TOLERANCE"))
    s_at, s_beyond = rotation_pair()

    def rotation(value):
        def change(document, binary):
            node = edit.node_by_key(document, LEAF)
            if value is not None:
                document["nodes"][node]["rotation"] = [0.0, 0.0, value, unit_w(value)]
        return change
    rows.append(_control("B-B2", "blender_python", "rotation angle", ANGLE, "rad",
                         "second.fingers[\"top\"].blade, its static rotation set to (x, y, z, w) = (0, 0, s, w(s)), w(s) the "
                         "binary32 nearest sqrt(1 - s^2): a turn about the hinge axis +Z at all seven times",
                         lambda v: _blender_judge(d, _blender_edit(d, rotation(v))), s_at, s_beyond,
                         deviation=lambda v: rotation_angle(v), expect_code="POSE_ROTATION", stored_is="s"))
    t_at, t_beyond = time_pair()

    def timing(value):
        def change(document, binary):
            if value is None:
                return
            inputs = sorted({s["input"] for a in document.get("animations", []) for s in a["samplers"]})
            for accessor in inputs:
                times = edit.read(document, binary, accessor)
                for k, (x,) in enumerate(times):
                    if x == 1.0:
                        edit.write(document, binary, accessor, k, [value])
        return change
    rows.append(_control("B-B3", "blender_python", "time", TIME, "s",
                         "every animation input accessor's stored time at 1 s (the first rack's travel and the selected blade's flex)",
                         lambda v: _blender_judge(d, _blender_edit(d, timing(v))), t_at, t_beyond,
                         deviation=lambda v: Fraction(v) - 1, expect_code="POSE_COVERAGE"))
    return rows


# -- common -------------------------------------------------------------------------------------
def _control(cid, route, tolerance, limit, unit, where, judge, at, beyond, *, deviation, expect_code, stored_is="the stored value",
             beyond_passes=False) -> dict:
    clean = judge(None)
    got_at, got_beyond = judge(at), judge(beyond)
    dev_at, dev_beyond = deviation(at), deviation(beyond)

    def side(value):
        inside = Fraction(value) <= Fraction(limit) if isinstance(value, Fraction) else value <= limit
        return "inside (at or below the limit)" if inside else "outside (above the limit)"
    exact = lambda value: str(value) if isinstance(value, Fraction) else repr(value)
    if beyond_passes:
        passed = clean["pass"] and got_at["pass"] and got_beyond["pass"]
        expectation = "both pass: the limit is not applied to this quantity on this route (see finding)"
    else:
        passed = clean["pass"] and got_at["pass"] and (not got_beyond["pass"]) and expect_code in got_beyond["codes"]
        expectation = f"clean twin and at-limit artifact pass; the artifact beyond the limit fails with {expect_code}"
    return {"id": cid, "route": route, "tolerance": tolerance, "limit": limit, "unit": unit, "label": LABEL,
            "delivery": "start state of the route's own scripted N1 run (actual bytes)", "altered": where,
            "storedValue": stored_is,
            "atLimit": {"binary32": describe(at), **({"w": describe(unit_w(at)), "angles": rotation_angles(at)} if stored_is == "s" else {}),
                        "deviation": exact(dev_at), "deviationFloat": float(dev_at), "side": side(dev_at),
                        "verdict": "passed" if got_at["pass"] else "failed", "faultCodes": got_at["codes"], "largest": got_at["largest"]},
            "beyondLimit": {"binary32": describe(beyond), **({"w": describe(unit_w(beyond)), "angles": rotation_angles(beyond)} if stored_is == "s" else {}),
                            "deviation": exact(dev_beyond), "deviationFloat": float(dev_beyond),
                            "side": side(dev_beyond), "verdict": "passed" if got_beyond["pass"] else "failed",
                            "faultCodes": got_beyond["codes"], "largest": got_beyond["largest"]},
            "cleanTwin": {"verdict": "passed" if clean["pass"] else "failed", "faultCodes": clean["codes"]},
            "assertion": expectation, "assertedFaultCode": None if beyond_passes else expect_code, "passed": bool(passed)}


def run() -> dict:
    rows = ontokin_controls() + blender_controls()
    o, b = deliveries.scripted("ontokin"), deliveries.scripted("blender_python")
    return {"schema": SCHEMA, "requirement": "REQ-025 (TASK-028)", "label": LABEL,
            "tolerances": {"position_m": POSITION, "angle_rad": ANGLE, "time_s": TIME,
                           "source": "C255 oracle.DELIVERY_POSITION, DELIVERY_ANGLE, DELIVERY_TIME, unchanged; inclusive, no epsilon"},
            "deliveries": {"ontokin": "C272 runner.run_case N1 (start state), the real Agent/0.2 service",
                           "blender_python": "C273 harness client.run_case N1 (start state), the recorded Blender 4.3.2",
                           "rebuildEnvironment": o["info"].get("installEnvironment", {}).get("environment"),
                           "keptRunKey": o["key"] if o["key"] == b["key"] else [o["key"], b["key"]]},
            "editors": {"ontokin": "C272 glb_edit (split, join) and controls.rebind", "blender_python": "C273 checks/glb_edit (rewrite, read, write)"},
            "controls": rows, "allPassed": all(r["passed"] for r in rows),
            "statement": ("End-to-end through each route's reader and the unchanged checker, on actual delivered bytes; "
                          "the seven sampled times of one exposed family. No tolerance was changed.")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="write results/boundary-controls.json")
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, indent=1, ensure_ascii=False, allow_nan=False) + "\n"
    if args.write:
        RESULT.parent.mkdir(exist_ok=True)
        RESULT.write_text(text, encoding="utf-8")
    print(json.dumps({"allPassed": result["allPassed"], "controls": [(r["id"], r["passed"]) for r in result["controls"]]}))
    return 0 if result["allPassed"] else 1


if __name__ == "__main__":
    sys.exit(main())
