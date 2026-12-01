"""Build the route test's prescription at the captured times (TASK-017; CAPTURE-ROUTE.md, "Route test").

Runs in OntoKin's environment:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/route_prescription.py RUN_DIR

It reads RUN_DIR/route-test.json (the crate's pose at t = 0 from the sidecar, converted to engine
frames by the declared conversion; the prescribed velocity v in cm/s and the yaw rate in deg/s)
and RUN_DIR/capture.json (the captured times only). It writes RUN_DIR/prescription.json:
p(t) = p_0 + v t and q(t) = q_z(omega t) q_0 in engine frames, converted to source frames
(meters, quaternion w, x, y, z), at every captured time. compare/compare.py route-test reads it.
No captured position or rotation is used.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path


def qmul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz)


def main(argv=None) -> int:
    run = Path((argv or sys.argv[1:])[0])
    info = json.loads((run / "route-test.json").read_text(encoding="utf-8"))
    capture = json.loads((run / "capture.json").read_text(encoding="utf-8"))
    key = info["crate_key"]
    p0 = info["pose_t0"]["engine_location_cm"]
    q0 = info["pose_t0"]["engine_rotation_xyzw"]
    v = info["velocity_cm_s"]
    rate = math.radians(info["yaw_rate_deg_s"])
    tracks = []
    for sample in capture["tracks"][key]["samples"]:
        t = sample["t"]
        p = [p0[i] + v[i] * t for i in range(3)]
        half = 0.5 * rate * t
        # A positive yaw rate turns +X toward +Y about engine +Z; Unreal's quaternion for yaw a is (0, 0, sin(a/2), cos(a/2)).
        qz = (0.0, 0.0, math.sin(half), math.cos(half))
        x, y, z, w = qmul(qz, q0)
        tracks.append({"t": t, "position_m": [p[0] / 100.0, p[2] / 100.0, p[1] / 100.0], "rotation_wxyz": [w, -x, -z, -y]})
    out = {"schema": "ontokin.c278.route-prescription/1", "run": run.name, "key": key, "mode": info["mode"],
           "p0_engine_cm": p0, "q0_engine_xyzw": q0, "velocity_cm_s": v, "yaw_rate_deg_s": info["yaw_rate_deg_s"],
           "tracks": {key: tracks}}
    (run / "prescription.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"samples": len(tracks)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
