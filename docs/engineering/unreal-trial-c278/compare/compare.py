"""Comparison of C278 captures and import measurements with their references (TASK-013).

OntoKin-side, pure Python; it reads files that the editor scripts wrote and never runs inside the
editor (REQ-009). Tolerances and their derivations are in ../REFERENCE-AND-TOLERANCES.md. Engine
values (cm, left-handed, +Z up, quaternion xyzw) are converted into source frames (m, right-handed,
+Y up) by the declared conversion C: p_engine = 100 P p_source with P swapping Y and Z.

    .venv/bin/python -B compare.py falling-box CAPTURE --inputs DIR [--gravity 9.81]
    .venv/bin/python -B compare.py pendulum CAPTURE --inputs DIR
    .venv/bin/python -B compare.py replay CAPTURE REPLAY
    .venv/bin/python -B compare.py identity CAPTURE --sidecar SIDECAR
    .venv/bin/python -B compare.py route-test CAPTURE PRESCRIPTION
    .venv/bin/python -B compare.py import MEASURED --inputs DIR
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reference"))
import references as ref  # noqa: E402

TOL_M = 0.001
TOL_RAD = 0.001
CAPTURE_SCHEMA = "ontokin.c278.capture/1"
MEASURE_SCHEMA = "ontokin.c278.import-measurement/1"

# -- linear algebra (3 x 3 as tuples of rows) ---------------------------------------------------
P = ((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 0.0))
MIRROR = ((1.0, 0.0, 0.0), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0))   # negates the engine's Y axis


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def apply(a, v):
    return tuple(sum(a[i][k] * v[k] for k in range(3)) for i in range(3))


def quat_xyzw_to_matrix(q):
    x, y, z, w = q
    n = math.sqrt(x * x + y * y + z * z + w * w)
    x, y, z, w = x / n, y / n, z / n, w / n
    return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
            (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
            (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))


def quat_wxyz_to_matrix(q):
    w, x, y, z = q
    return quat_xyzw_to_matrix((x, y, z, w))


def rotation_angle(a, b) -> float:
    """Geodesic angle between two rotation matrices; q and -q give the same matrix."""
    r = matmul(transpose(a), b)
    c = max(-1.0, min(1.0, (r[0][0] + r[1][1] + r[2][2] - 1.0) / 2.0))
    if c > 0.999:  # small angles: use the antisymmetric part for precision
        s = math.sqrt((r[2][1] - r[1][2]) ** 2 + (r[0][2] - r[2][0]) ** 2 + (r[1][0] - r[0][1]) ** 2) / 2.0
        return math.asin(min(1.0, s))
    return math.acos(c)


class Conversion:
    """Engine pose -> source pose under C, or under the mirrored control C' = MIRROR after C."""

    def __init__(self, mirrored: bool = False):
        self.m = matmul(MIRROR, P) if mirrored else P      # engine = 100 m p_source
        self.mt = transpose(self.m)

    def position(self, p_cm):
        return tuple(c / 100.0 for c in apply(self.mt, p_cm))

    def rotation(self, q_xyzw):
        return matmul(matmul(self.mt, quat_xyzw_to_matrix(q_xyzw)), self.m)

    def direction(self, v):
        return apply(self.mt, v)


C = Conversion()


# -- captures -----------------------------------------------------------------------------------
def load_capture(path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema") != CAPTURE_SCHEMA:
        raise ValueError(f"{path}: not a {CAPTURE_SCHEMA} capture")
    if not isinstance(data.get("tracked"), list) or not isinstance(data.get("tracks"), dict):
        raise ValueError(f"{path}: a capture names its tracked parts and holds its tracks")
    if "physics_step_s" not in data.get("settings", {}):
        raise ValueError(f"{path}: a capture records its physics step")
    for key, track in data["tracks"].items():
        ts = [s["t"] for s in track["samples"]]
        if ts != sorted(ts) or len(set(ts)) != len(ts):
            raise ValueError(f"{path}: track {key}: times are not strictly increasing")
        for s in track["samples"]:
            if len(s["p"]) != 3 or len(s["q"]) != 4:
                raise ValueError(f"{path}: track {key}: malformed sample at t={s['t']}")
    return data


def source_samples(capture: dict, key: str, conversion: Conversion = C):
    for s in capture["tracks"][key]["samples"]:
        yield s["t"], conversion.position(s["p"]), conversion.rotation(s["q"])


def physics_step(capture: dict) -> float:
    return float(capture["settings"]["physics_step_s"])


# -- identity (REQ-020) -------------------------------------------------------------------------
def check_identity(keys, expected, objects: dict | None = None, lookup: dict | None = None) -> dict:
    """Every track belongs to exactly one source part and every tracked part has exactly one track.

    With ``objects`` (key -> engine object of each track) and ``lookup`` (the import's recorded
    element ID -> engine object), a track whose engine object is not the one that the import
    looked up for its key (an exchanged identity) also fails, as do two keys on one engine object.
    """
    keys, expected = list(keys), list(expected)
    duplicates = sorted({k for k in keys if keys.count(k) > 1})
    missing = sorted(set(expected) - set(keys))
    unknown = sorted(set(keys) - set(expected))
    exchanged, shared = [], []
    if objects is not None and lookup is not None:
        exchanged = sorted(k for k in keys if k in lookup and objects.get(k) != lookup[k])
        values = [objects[k] for k in keys if k in objects]
        shared = sorted({v for v in values if values.count(v) > 1})
    return {"passed": not (duplicates or missing or unknown or exchanged or shared), "tracks": sorted(set(keys)),
            "duplicates": duplicates, "missing": missing, "unknown": unknown, "exchanged": exchanged,
            "engine_objects_with_two_keys": shared}


def sidecar_ids(sidecar: dict, paths=None) -> dict:
    """path -> element ID string for the sidecar's objects (optionally a subset of paths)."""
    out = {o["path"]: "/".join(o["element_id"]) for o in sidecar["objects"]}
    return {p: out[p] for p in paths} if paths else out


# -- falling box (REQ-014, REQ-017) ---------------------------------------------------------------
def check_falling_box(capture: dict, key: str, *, y0: float, x0: float, z0: float, r0, g: float,
                      window: float = 0.40, conversion: Conversion = C) -> dict:
    dt = physics_step(capture)
    rows, worst = [], {"height": 0.0, "height_ratio": 0.0, "drift": 0.0, "rotation": 0.0}
    passed = True
    count = 0
    for t, p, r in source_samples(capture, key, conversion):
        if not (0.0 < t <= window + 1e-9):
            continue
        count += 1
        err = abs(p[1] - ref.free_fall_height(y0, 0.0, g, t))
        tol = ref.free_fall_tolerance(g, dt, t)
        drift = max(abs(p[0] - x0), abs(p[2] - z0))
        rot = rotation_angle(r0, r)
        ok = err <= tol and drift <= TOL_M and rot <= TOL_RAD
        passed &= ok
        worst["height"] = max(worst["height"], err)
        worst["height_ratio"] = max(worst["height_ratio"], err / tol)
        worst["drift"] = max(worst["drift"], drift)
        worst["rotation"] = max(worst["rotation"], rot)
        rows.append({"t": t, "y": p[1], "y_ref": ref.free_fall_height(y0, 0.0, g, t), "error": err, "tolerance": tol, "ok": ok})
    if count == 0:
        passed = False
    return {"passed": passed, "samples_judged": count, "window_s": window, "gravity": g, "physics_step_s": dt,
            "worst": worst, "rows": rows}


def observe_falling_box(capture: dict, key: str, *, size, y0: float, g: float, conversion: Conversion = C) -> dict:
    """Contact, penetration and rest, as observed (not judged)."""
    dt = physics_step(capture)
    samples = list(source_samples(capture, key, conversion))
    first_contact = None
    lowest = math.inf
    half = [s / 2.0 for s in size]
    corners = [(sx * half[0], sy * half[1], sz * half[2]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    for t, p, r in samples:
        if first_contact is None and abs(p[1] - ref.free_fall_height(y0, 0.0, g, t)) > ref.free_fall_tolerance(g, dt, t):
            first_contact = t
        low = min(p[1] + apply(r, c)[1] for c in corners)
        lowest = min(lowest, low)
    t_end = samples[-1][0]
    tail = [(t, p) for t, p, _ in samples if t >= t_end - 0.5]
    speed = 0.0
    for (ta, pa), (tb, pb) in zip(tail, tail[1:]):
        speed = max(speed, math.dist(pa, pb) / (tb - ta))
    final_t, final_p, final_r = samples[-1]
    return {"first_departure_from_free_fall_s": first_contact, "predicted_contact_s": ref.contact_time(y0 - half[1], g),
            "lowest_corner_m": lowest, "penetration_m": max(0.0, -lowest),
            "final": {"t": final_t, "position_m": final_p}, "max_speed_last_0.5_s_m_per_s": speed}


# -- pendulum (REQ-015) ---------------------------------------------------------------------------
def check_pendulum(capture: dict, anchor_key: str, bar_key: str, *, parent_site, child_site, pendulum, theta0, omega0,
                   duration: float, conversion: Conversion = C) -> dict:
    """Separation, axis deviation, period and angle against the compound-pendulum reference."""
    anchor = {t: (p, r) for t, p, r in source_samples(capture, anchor_key, conversion)}
    traj = pendulum.integrate(theta0, omega0, duration + 0.5)
    ez = (0.0, 0.0, 1.0)
    ts, thetas, rows = [], [], []
    worst = {"separation": 0.0, "axis": 0.0, "angle": 0.0}
    passed = True
    for t, p, r in source_samples(capture, bar_key, conversion):
        if t > duration + 1e-9:
            break
        pa, ra = anchor.get(t, next(iter(anchor.values())))
        parent_world = tuple(pa[i] + apply(ra, parent_site)[i] for i in range(3))
        child_world = tuple(p[i] + apply(r, child_site)[i] for i in range(3))
        separation = math.dist(parent_world, child_world)
        rel = matmul(transpose(ra), r)
        axis_dev = math.acos(max(-1.0, min(1.0, apply(rel, ez)[2])))
        theta = math.atan2(rel[1][0], rel[0][0])
        err = abs(theta - traj.theta_at(t))
        ok = separation <= 0.002 and axis_dev <= 0.01 and err <= 0.05
        passed &= ok
        worst["separation"] = max(worst["separation"], separation)
        worst["axis"] = max(worst["axis"], axis_dev)
        worst["angle"] = max(worst["angle"], err)
        ts.append(t)
        thetas.append(theta)
        rows.append({"t": t, "theta": theta, "theta_ref": traj.theta_at(t), "separation_m": separation, "axis_rad": axis_dev, "ok": ok})
    period = ref.mean_period(ts, thetas)
    period_ref = ref.mean_period(traj.t, traj.theta)
    period_ok = period is not None and abs(period - period_ref) <= 0.01 * period_ref
    passed &= period_ok and len(rows) > 0
    late = [abs(th) for t, th in zip(ts, thetas) if period_ref is not None and t >= 2 * period_ref]
    return {"passed": passed, "samples": len(rows), "duration_s": duration, "worst": worst,
            "period_s": period, "period_ref_s": period_ref, "period_ok": period_ok,
            "small_angle_period_s": pendulum.small_angle_period(),
            "observed_amplitude_after_two_periods_rad": max(late) if late else None, "rows": rows}


# -- replay (REQ-019) -----------------------------------------------------------------------------
def check_replay(capture: dict, replay: dict, conversion: Conversion = C) -> dict:
    worst_p, worst_r, compared, missing = 0.0, 0.0, 0, []
    for key in capture["tracks"]:
        if key not in replay["tracks"]:
            missing.append(key)
            continue
        played = {round(t, 9): (p, r) for t, p, r in source_samples(replay, key, conversion)}
        for t, p, r in source_samples(capture, key, conversion):
            other = played.get(round(t, 9))
            if other is None:
                missing.append(f"{key}@{t}")
                continue
            compared += 1
            worst_p = max(worst_p, math.dist(p, other[0]))
            worst_r = max(worst_r, rotation_angle(r, other[1]))
    passed = compared > 0 and not missing and worst_p <= TOL_M and worst_r <= TOL_RAD
    return {"passed": passed, "compared_samples": compared, "missing": missing[:20], "missing_count": len(missing),
            "worst_position_m": worst_p, "worst_rotation_rad": worst_r}


# -- capture route test (REQ-018) -----------------------------------------------------------------
def check_route_test(capture: dict, prescription: dict, conversion: Conversion = C) -> dict:
    """Prescription: {key: [{"t", "position_m", "rotation_wxyz"}]} in source frames at the recorded times."""
    worst_p, worst_r, compared, missing = 0.0, 0.0, 0, []
    for key, expected in prescription["tracks"].items():
        if key not in capture["tracks"]:
            missing.append(key)
            continue
        got = {round(t, 9): (p, r) for t, p, r in source_samples(capture, key, conversion)}
        for e in expected:
            other = got.get(round(e["t"], 9))
            if other is None:
                missing.append(f"{key}@{e['t']}")
                continue
            compared += 1
            worst_p = max(worst_p, math.dist(e["position_m"], other[0]))
            worst_r = max(worst_r, rotation_angle(quat_wxyz_to_matrix(e["rotation_wxyz"]), other[1]))
    passed = compared > 0 and not missing and worst_p <= TOL_M and worst_r <= TOL_RAD
    return {"passed": passed, "compared_samples": compared, "missing": missing[:20], "missing_count": len(missing),
            "worst_position_m": worst_p, "worst_rotation_rad": worst_r}


# -- calibration import (REQ-013) -----------------------------------------------------------------
def check_import(measured: dict, sidecar: dict, glb_parts: dict, conversion: Conversion = C) -> dict:
    """measured: {"schema", "accepted_revision", "parts": {ID: {...}}} as the import script writes it.

    glb_parts: {ID: {"vertices": [[x,y,z]...] in the node's local frame (m), "normals": [...],
    "translation": [...], "rotation_xyzw": [...]}} read from the delivered GLB.
    """
    if measured.get("schema") != MEASURE_SCHEMA:
        raise ValueError("not an import measurement")
    ids = sidecar_ids(sidecar)
    results = {"identity": check_identity(measured["parts"].keys(), ids.values()),
               "revision_equal": measured.get("accepted_revision") == sidecar["binding"]["accepted_program_revision"],
               "parts": {}}
    passed = results["identity"]["passed"] and results["revision_equal"]
    sites = {s["path"]: s for s in sidecar["sites"]}
    for obj in sidecar["objects"]:
        key = "/".join(obj["element_id"])
        m = measured["parts"].get(key)
        if m is None:
            passed = False
            continue
        pose = obj["motion_binding"]["initial_world_pose"]
        p_src = tuple(pose["translation"])
        r_src = quat_xyzw_to_matrix(pose["rotation_xyzw"])
        p_eng = conversion.position(m["location_cm"])
        r_eng = conversion.rotation(m["rotation_xyzw"])
        verts = [conversion.position(v) for v in m["vertices_local_cm"]]
        size = [max(v[i] for v in verts) - min(v[i] for v in verts) for i in range(3)]
        centroid = [sum(v[i] for v in verts) / len(verts) for i in range(3)]
        expected_size = obj["geometry"]["size"]
        pivot = sites[f"{obj['path']}.pivot"]["pose"]["position_m"] if f"{obj['path']}.pivot" in sites else None
        part = {
            "position_error_m": math.dist(p_src, p_eng),
            "rotation_error_rad": rotation_angle(r_src, r_eng),
            "size_error_m": max(abs(a - b) for a, b in zip(size, expected_size)),
            "local_origin_offset_m": math.sqrt(sum(c * c for c in centroid)),
        }
        if pivot is not None:
            want = tuple(p_src[i] + apply(r_src, pivot)[i] for i in range(3))
            got = tuple(p_eng[i] + apply(r_eng, pivot)[i] for i in range(3))
            part["pivot_site_error_m"] = math.dist(want, got)
        g = glb_parts.get(key)
        if g is not None:
            gr = quat_xyzw_to_matrix(g["rotation_xyzw"])
            gw = [tuple(g["translation"][i] + apply(gr, v)[i] for i in range(3)) for v in g["vertices"]]
            ew = [tuple(p_eng[i] + apply(r_eng, v)[i] for i in range(3)) for v in verts]
            # Vertex order may differ after import: match each GLB vertex to its nearest engine vertex.
            part["vertex_error_m"] = max(min(math.dist(a, b) for b in ew) for a in gw)
            if m.get("normals_local") and g.get("normals"):
                en = [apply(r_eng, conversion.direction(n)) for n in m["normals_local"]]
                gn = [apply(gr, n) for n in g["normals"]]
                worst = 0.0
                for a, na in zip(gw, gn):
                    # the engine normals at the engine vertices that coincide with this GLB vertex
                    near = [nb for b, nb in zip(ew, en) if math.dist(a, b) <= 1e-4]
                    if near:
                        best = min(math.acos(max(-1.0, min(1.0, sum(x * y for x, y in zip(na, nb)) / (math.hypot(*na) * math.hypot(*nb))))) for nb in near)
                        worst = max(worst, best)
                part["normal_max_angle_rad"] = worst
                part["normal_method"] = "for each GLB vertex, the smallest angle to an engine normal at a coinciding vertex (1e-4 m), mapped to world; the largest over all vertices is reported"
        part["passed"] = (part["position_error_m"] <= TOL_M and part["rotation_error_rad"] <= TOL_RAD and part["size_error_m"] <= TOL_M
                          and part["local_origin_offset_m"] <= TOL_M and part.get("pivot_site_error_m", 0.0) <= TOL_M
                          and part.get("vertex_error_m", 0.0) <= TOL_M)
        mat_engine = m.get("material")
        mat_source = obj["geometry_binding"]["primitives"][0]["material_values"]["pbrMetallicRoughness"]
        if mat_engine is not None:
            part["material"] = {"source": mat_source, "engine": mat_engine,
                                "differences": {k: [mat_source[k], mat_engine.get(k)] for k in mat_source
                                                if mat_engine.get(k) is None or (
                                                    max(abs(a - b) for a, b in zip(mat_source[k], mat_engine[k])) > 0.001
                                                    if isinstance(mat_source[k], list) else abs(mat_source[k] - mat_engine[k]) > 0.001)}}
        passed &= part["passed"]
        results["parts"][key] = part
    results["passed"] = passed
    return results


# -- command line ---------------------------------------------------------------------------------
def _inputs(directory: Path, name: str):
    sidecar = json.loads((directory / name / f"{name}.semantic.json").read_text())
    declaration = json.loads((HERE.parent / "declarations" / f"{name}.json").read_text())
    return sidecar, declaration


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="C278 comparisons")
    parser.add_argument("kind", choices=["falling-box", "pendulum", "replay", "identity", "route-test", "import"])
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--inputs", type=Path, help="the delivery directory with OBJECT/OBJECT.semantic.json")
    parser.add_argument("--sidecar", type=Path)
    parser.add_argument("--lookup", type=Path, help="IDENTITY-LOOKUP.json of the import")
    parser.add_argument("--gravity", type=float, help="override |g| for the control run (default: the sidecar's)")
    parser.add_argument("--glb-parts", type=Path, help="GLB vertices per part for the import check")
    parser.add_argument("--mirrored", action="store_true", help="use the mirrored control conversion")
    parser.add_argument("--rows", action="store_true", help="keep the per-sample rows in the output")
    args = parser.parse_args(argv)
    conv = Conversion(mirrored=args.mirrored)
    if args.kind == "falling-box":
        sidecar, _ = _inputs(args.inputs, "falling-box")
        capture = load_capture(args.files[0])
        ids = sidecar_ids(sidecar)
        crate = next(o for o in sidecar["objects"] if o["path"] == "crate")
        pose = crate["motion_binding"]["initial_world_pose"]
        g = args.gravity if args.gravity is not None else math.hypot(*sidecar["scene"]["gravity_m_per_s2"])
        out = check_falling_box(capture, ids["crate"], y0=pose["translation"][1], x0=pose["translation"][0], z0=pose["translation"][2],
                                r0=quat_xyzw_to_matrix(pose["rotation_xyzw"]), g=g, conversion=conv)
        out["observed"] = observe_falling_box(capture, ids["crate"], size=crate["geometry"]["size"], y0=pose["translation"][1], g=g, conversion=conv)
    elif args.kind == "pendulum":
        sidecar, declaration = _inputs(args.inputs, "pendulum")
        capture = load_capture(args.files[0])
        ids = sidecar_ids(sidecar)
        pend, theta0, omega0 = ref.pendulum_from_declaration(declaration, sidecar)
        sites = {s["path"]: s for s in sidecar["sites"]}
        joint = next(j for j in sidecar["joints"] if j["path"] == "pendulum.swing")
        out = check_pendulum(capture, ids["pendulum"], ids["pendulum.bar"],
                             parent_site=sites[joint["parent_site"]]["pose"]["position_m"],
                             child_site=sites[joint["child_site"]]["pose"]["position_m"],
                             pendulum=pend, theta0=theta0, omega0=omega0,
                             duration=float(sidecar["scene"]["duration_seconds"]), conversion=conv)
    elif args.kind == "replay":
        out = check_replay(load_capture(args.files[0]), load_capture(args.files[1]), conv)
    elif args.kind == "identity":
        sidecar = json.loads(args.sidecar.read_text())
        capture = load_capture(args.files[0])
        lookup = json.loads(args.lookup.read_text())["lookup"] if args.lookup else None
        expected = capture["tracked"]
        unknown_to_sidecar = sorted(set(expected) - set(sidecar_ids(sidecar).values()))
        objects = {k: t.get("engine_object") for k, t in capture["tracks"].items()}
        out = check_identity(capture["tracks"].keys(), expected, objects, lookup)
        out["tracked_not_in_sidecar"] = unknown_to_sidecar
        out["passed"] = out["passed"] and not unknown_to_sidecar
    elif args.kind == "route-test":
        out = check_route_test(load_capture(args.files[0]), json.loads(args.files[1].read_text()), conv)
    else:
        sidecar, _ = _inputs(args.inputs, "calibration")
        measured = json.loads(args.files[0].read_text())
        glb_parts = json.loads(args.glb_parts.read_text()) if args.glb_parts else {}
        out = check_import(measured, sidecar, glb_parts, conv)
    if not args.rows:
        out.pop("rows", None)
    print(json.dumps(out, indent=2))
    return 0 if out.get("passed") else 1


if __name__ == "__main__":
    sys.exit(main())
