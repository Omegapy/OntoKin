"""Focused tests of the C278 comparison code, with controls that must fail (no engine needed).

    .venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/compare -v

Synthetic captures are produced from source-frame motion by the forward conversion
(p_engine = 100 P p_source, R_engine = P R P), written to files and read back, so that each control
alters actual capture bytes (memory-c272-sign-equivalence-control).
"""
import json
import math
import random
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compare as cmp  # noqa: E402
import references as ref  # noqa: E402

DT = 1 / 60
CRATE = "unreal-falling-box/drop/crate"
FLOOR = "unreal-falling-box/drop/floor"
ANCHOR = "unreal-pendulum/swing/pendulum"
BAR = "unreal-pendulum/swing/pendulum/bar"


def matrix_to_quat_xyzw(m):
    tr = m[0][0] + m[1][1] + m[2][2]
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2
        w, x, y, z = 0.25 * s, (m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s
    elif m[0][0] > m[1][1] and m[0][0] > m[2][2]:
        s = math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2]) * 2
        w, x, y, z = (m[2][1] - m[1][2]) / s, 0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s
    elif m[1][1] > m[2][2]:
        s = math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2]) * 2
        w, x, y, z = (m[0][2] - m[2][0]) / s, (m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s
    else:
        s = math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1]) * 2
        w, x, y, z = (m[1][0] - m[0][1]) / s, (m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s
    return [x, y, z, w]


def to_engine(p_src, r_src):
    p = [100.0 * c for c in cmp.apply(cmp.P, p_src)]
    r = cmp.matmul(cmp.matmul(cmp.P, r_src), cmp.P)
    return p, matrix_to_quat_xyzw(r)


def rot_y(a):
    return ((math.cos(a), 0, math.sin(a)), (0, 1, 0), (-math.sin(a), 0, math.cos(a)))


def rot_z(a):
    return ((math.cos(a), -math.sin(a), 0), (math.sin(a), math.cos(a), 0), (0, 0, 1))


def capture(case, tracks, tracked=None):
    return {"schema": cmp.CAPTURE_SCHEMA, "case": case, "run": "synthetic", "engine": {}, "route": "synthetic",
            "settings": {"physics_step_s": DT}, "tracked": tracked or list(tracks),
            "tracks": {k: {"engine_object": f"/Game/{k.split('/')[-1]}", "samples": v} for k, v in tracks.items()}}


def falling_box_capture(g=9.81, t_end=0.6, offset_steps=0):
    r0 = rot_y(math.radians(20))
    y, v, samples, floor = 1.10, 0.0, [], []
    for n in range(int(round(t_end / DT)) + 1):
        if n > 0:
            v -= g * DT
            y += v * DT
        t = (n - offset_steps) * DT
        if t < 0:
            continue
        p, q = to_engine((0.0, max(y, 0.10), 0.0), r0)
        samples.append({"t": t, "p": p, "q": q})
        fp, fq = to_engine((0.0, -0.05, 0.0), ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        floor.append({"t": t, "p": fp, "q": fq})
    return capture("falling-box", {CRATE: samples, FLOOR: floor})


BAR_REF = ref.CompoundPendulum(1.0, 1 / 12 * (0.04 ** 2 + 0.60 ** 2), 0.30, 9.81)
PIVOT = (0.0, -0.05, 0.0)
TOP = (0.0, 0.30, 0.0)


def pendulum_capture(theta_fn, duration=3.0, shift=(0.0, 0.0, 0.0)):
    anchor_p = (0.0, 1.50, 0.0)
    ident = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    a, b = [], []
    for n in range(int(round(duration / DT)) + 1):
        t = n * DT
        th = theta_fn(t)
        r = rot_z(th)
        hinge = tuple(anchor_p[i] + PIVOT[i] for i in range(3))
        center = tuple(hinge[i] - cmp.apply(r, TOP)[i] + shift[i] for i in range(3))
        ap, aq = to_engine(anchor_p, ident)
        bp, bq = to_engine(center, r)
        a.append({"t": t, "p": ap, "q": aq})
        b.append({"t": t, "p": bp, "q": bq})
    return capture("pendulum", {ANCHOR: a, BAR: b})


def roundtrip(data):
    """Write the capture to a file and read it back through the loader."""
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "capture.json"
        path.write_text(json.dumps(data))
        return cmp.load_capture(path)


def alter_file(data, fn):
    """Alter the capture's JSON bytes on disk, then load it."""
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "capture.json"
        path.write_text(json.dumps(data))
        raw = json.loads(path.read_bytes())
        fn(raw)
        path.write_bytes(json.dumps(raw).encode())
        return cmp.load_capture(path)


def fb_check(c, g=9.81):
    return cmp.check_falling_box(c, CRATE, y0=1.10, x0=0.0, z0=0.0, r0=rot_y(math.radians(20)), g=g)


class Conversion(unittest.TestCase):
    def test_roundtrip(self):
        r = cmp.quat_wxyz_to_matrix((0.953716950748227, 0.080367005425781, 0.160734010851561, 0.241101016277342))
        p, q = to_engine((0.75, 0.40, -0.35), r)
        self.assertEqual([round(c, 9) for c in p], [75.0, -35.0, 40.0])
        self.assertLess(math.dist(cmp.C.position(p), (0.75, 0.40, -0.35)), 1e-12)
        self.assertLess(cmp.rotation_angle(cmp.C.rotation(q), r), 1e-7)

    def test_quaternion_formula_matches_declaration(self):
        # (w, x, y, z) in the source maps to (w, -x, -z, -y) in the engine.
        w, x, y, z = 0.953716950748227, 0.080367005425781, 0.160734010851561, 0.241101016277342
        _, q = to_engine((0, 0, 0), cmp.quat_wxyz_to_matrix((w, x, y, z)))
        sign = 1 if q[3] > 0 else -1
        self.assertLess(max(abs(a - b) for a, b in zip([sign * c for c in q], [-x, -z, -y, w])), 1e-9)

    def test_mirror_is_a_proper_rotation(self):
        m = cmp.Conversion(mirrored=True).m
        det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
               + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        self.assertEqual(det, 1.0)


class FallingBox(unittest.TestCase):
    def test_semi_implicit_euler_passes(self):
        out = fb_check(roundtrip(falling_box_capture()))
        self.assertTrue(out["passed"], out["worst"])
        self.assertEqual(out["samples_judged"], 24)

    def test_control_altered_beyond_tolerance_fails(self):
        def lift(raw):
            raw["tracks"][CRATE]["samples"][12]["p"][2] += 5.0   # +5 cm in engine Z at t = 0.2 s
        self.assertFalse(fb_check(alter_file(falling_box_capture(), lift))["passed"])

    def test_one_step_late_times_fail(self):
        self.assertFalse(fb_check(roundtrip(falling_box_capture(offset_steps=1)))["passed"])

    def test_negated_quaternion_of_one_sample_still_passes(self):
        def negate(raw):
            s = raw["tracks"][CRATE]["samples"][7]
            s["q"] = [-c for c in s["q"]]
        self.assertTrue(fb_check(alter_file(falling_box_capture(), negate))["passed"])

    def test_rotated_sample_fails(self):
        def turn(raw):
            s = raw["tracks"][CRATE]["samples"][7]
            s["q"] = matrix_to_quat_xyzw(cmp.matmul(cmp.quat_xyzw_to_matrix(s["q"]), rot_z(0.01)))
        self.assertFalse(fb_check(alter_file(falling_box_capture(), turn))["passed"])

    def test_control_gravity(self):
        half = roundtrip(falling_box_capture(g=4.905))
        self.assertTrue(fb_check(half, g=4.905)["passed"])
        self.assertFalse(fb_check(half, g=9.81)["passed"])

    def test_observation(self):
        obs = cmp.observe_falling_box(roundtrip(falling_box_capture(t_end=2.0)), CRATE, size=[0.30, 0.20, 0.25], y0=1.10, g=9.81)
        self.assertAlmostEqual(obs["predicted_contact_s"], 0.4515236409857309, places=9)
        self.assertGreater(obs["first_departure_from_free_fall_s"], 0.40)
        self.assertLess(obs["penetration_m"], 1e-9)


class Pendulum(unittest.TestCase):
    def setUp(self):
        self.traj = BAR_REF.integrate(math.pi / 6, 0.0, 3.5)

    def check(self, c):
        return cmp.check_pendulum(c, ANCHOR, BAR, parent_site=PIVOT, child_site=TOP, pendulum=BAR_REF,
                                  theta0=math.pi / 6, omega0=0.0, duration=3.0)

    def test_reference_motion_passes(self):
        out = self.check(roundtrip(pendulum_capture(self.traj.theta_at)))
        self.assertTrue(out["passed"], out["worst"])
        self.assertLess(out["worst"]["separation"], 1e-9)
        self.assertAlmostEqual(out["period_s"], out["period_ref_s"], delta=1e-3)

    def test_control_angle_altered_beyond_tolerance_fails(self):
        def kick(raw):
            s = raw["tracks"][BAR]["samples"][90]
            s["q"] = matrix_to_quat_xyzw(cmp.matmul(cmp.quat_xyzw_to_matrix(s["q"]), cmp.matmul(cmp.P, cmp.matmul(rot_z(0.08), cmp.P))))
        self.assertFalse(alter_and_check(self, pendulum_capture(self.traj.theta_at), kick))

    def test_separation_fails(self):
        self.assertFalse(self.check(roundtrip(pendulum_capture(self.traj.theta_at, shift=(0.003, 0, 0))))["passed"])

    def test_point_mass_motion_fails(self):
        point = ref.CompoundPendulum(1.0, 0.0, 0.30, 9.81).integrate(math.pi / 6, 0.0, 3.5)
        out = self.check(roundtrip(pendulum_capture(point.theta_at)))
        self.assertFalse(out["passed"])
        self.assertFalse(out["period_ok"])

    def test_axis_deviation_fails(self):
        def tilt(raw):
            s = raw["tracks"][BAR]["samples"][30]
            s["q"] = matrix_to_quat_xyzw(cmp.matmul(cmp.quat_xyzw_to_matrix(s["q"]), cmp.matmul(cmp.P, cmp.matmul(rot_y(0.02), cmp.P))))
        self.assertFalse(alter_and_check(self, pendulum_capture(self.traj.theta_at), tilt))


def alter_and_check(case, data, fn):
    return case.check(alter_file(data, fn))["passed"]


class Replay(unittest.TestCase):
    def test_identical_passes_and_altered_fails(self):
        c = falling_box_capture(t_end=2.0)
        self.assertTrue(cmp.check_replay(roundtrip(c), roundtrip(c))["passed"])

        def nudge(raw):
            raw["tracks"][CRATE]["samples"][50]["p"][0] += 0.2   # 2 mm
        self.assertFalse(cmp.check_replay(roundtrip(c), alter_file(c, nudge))["passed"])

        def negate(raw):
            s = raw["tracks"][CRATE]["samples"][50]
            s["q"] = [-x for x in s["q"]]
        self.assertTrue(cmp.check_replay(roundtrip(c), alter_file(c, negate))["passed"])

        def drop(raw):
            del raw["tracks"][CRATE]["samples"][50]
        self.assertFalse(cmp.check_replay(roundtrip(c), alter_file(c, drop))["passed"])


class Identity(unittest.TestCase):
    def test_cases(self):
        expected = [CRATE, FLOOR]
        lookup = {CRATE: "/Game/crate", FLOOR: "/Game/floor"}
        objects = dict(lookup)
        self.assertTrue(cmp.check_identity([CRATE, FLOOR], expected, objects, lookup)["passed"])
        self.assertFalse(cmp.check_identity([CRATE], expected)["passed"])                       # missing
        self.assertFalse(cmp.check_identity([CRATE, FLOOR, CRATE], expected)["passed"])         # duplicate
        self.assertFalse(cmp.check_identity([CRATE, FLOOR, "x/y"], expected)["passed"])         # unknown
        swapped = {CRATE: "/Game/floor", FLOOR: "/Game/crate"}
        self.assertFalse(cmp.check_identity([CRATE, FLOOR], expected, swapped, lookup)["passed"])  # exchanged
        shared = {CRATE: "/Game/crate", FLOOR: "/Game/crate"}
        self.assertFalse(cmp.check_identity([CRATE, FLOOR], expected, shared, {CRATE: "/Game/crate"})["passed"])


class RouteTest(unittest.TestCase):
    def prescription(self, offset=0.0):
        rows = []
        for n in range(61):
            t = n * DT
            rows.append({"t": t, "position_m": [0.5 * (t + offset), 1.0, 0.0],
                         "rotation_wxyz": [math.cos((t + offset) / 2), 0.0, math.sin((t + offset) / 2), 0.0]})
        return {"tracks": {"k": rows}}

    def test_route(self):
        rows = self.prescription()["tracks"]["k"]
        samples = []
        for r in rows:
            p, q = to_engine(r["position_m"], cmp.quat_wxyz_to_matrix(r["rotation_wxyz"]))
            samples.append({"t": r["t"], "p": p, "q": q})
        c = roundtrip(capture("route-test", {"k": samples}))
        self.assertTrue(cmp.check_route_test(c, self.prescription())["passed"])
        self.assertFalse(cmp.check_route_test(c, self.prescription(offset=DT))["passed"])   # one step off


class Import(unittest.TestCase):
    def setUp(self):
        self.sidecar = {"binding": {"accepted_program_revision": "sha256:r"},
                        "objects": [{"path": "rig", "element_id": ["unreal-calibration", "calibration", "rig"], "geometry": {"kind": "box", "size": [0.40, 0.10, 0.25]},
                                     "motion_binding": {"initial_world_pose": {"translation": [0.75, 0.40, -0.35],
                                                                               "rotation_xyzw": [0.080367005425781, 0.160734010851561, 0.241101016277342, 0.953716950748227]}},
                                     "geometry_binding": {"primitives": [{"material_values": {"pbrMetallicRoughness": {"baseColorFactor": [0.8, 0.1, 0.1, 1.0], "metallicFactor": 0.0, "roughnessFactor": 0.7}}}]}}],
                        "sites": [{"path": "rig.pivot", "pose": {"position_m": [-0.20, -0.05, 0.125]}}]}
        hx, hy, hz = 0.20, 0.05, 0.125
        self.verts = [(sx * hx, sy * hy, sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        pose = self.sidecar["objects"][0]["motion_binding"]["initial_world_pose"]
        r = cmp.quat_xyzw_to_matrix(pose["rotation_xyzw"])
        p, q = to_engine(pose["translation"], r)
        local_cm = [[100.0 * c for c in cmp.apply(cmp.P, v)] for v in self.verts]
        random.Random(1).shuffle(local_cm)
        self.measured = {"schema": cmp.MEASURE_SCHEMA, "accepted_revision": "sha256:r",
                         "parts": {"unreal-calibration/calibration/rig": {"location_cm": p, "rotation_xyzw": q, "vertices_local_cm": local_cm,
                                                                          "material": {"baseColorFactor": [0.8, 0.1, 0.1, 1.0], "metallicFactor": 0.0, "roughnessFactor": 0.5}}}}
        self.glb = {"unreal-calibration/calibration/rig": {"vertices": self.verts, "translation": pose["translation"], "rotation_xyzw": pose["rotation_xyzw"]}}

    def test_import_passes_and_records_material_difference(self):
        out = cmp.check_import(self.measured, self.sidecar, self.glb)
        self.assertTrue(out["passed"], out)
        part = out["parts"]["unreal-calibration/calibration/rig"]
        self.assertEqual(list(part["material"]["differences"]), ["roughnessFactor"])

    def test_mirrored_conversion_fails(self):
        out = cmp.check_import(self.measured, self.sidecar, self.glb, cmp.Conversion(mirrored=True))
        self.assertFalse(out["passed"])

    def test_wrong_revision_fails(self):
        self.measured["accepted_revision"] = "sha256:other"
        self.assertFalse(cmp.check_import(self.measured, self.sidecar, self.glb)["passed"])

    def test_pivot_at_scene_origin_fails(self):
        part = self.measured["parts"]["unreal-calibration/calibration/rig"]
        # an importer that bakes the node transform into the mesh and leaves the object at the origin
        world = [[c + o for c, o in zip(v, part["location_cm"])] for v in part["vertices_local_cm"]]
        part["vertices_local_cm"], part["location_cm"], part["rotation_xyzw"] = world, [0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]
        self.assertFalse(cmp.check_import(self.measured, self.sidecar, self.glb)["passed"])


if __name__ == "__main__":
    unittest.main()
