"""Focused tests of the C278 reference calculations (no engine needed).

    .venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/reference -v
"""
import json
import math
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import references as ref  # noqa: E402

BAR = ref.CompoundPendulum(mass=1.0, inertia_cm=1.0 / 12 * (0.04 ** 2 + 0.60 ** 2), distance=0.30, gravity=9.81)


class FreeFall(unittest.TestCase):
    def test_closed_form(self):
        self.assertAlmostEqual(ref.free_fall_height(1.10, 0.0, 9.81, 0.4), 1.10 - 0.5 * 9.81 * 0.16, places=12)

    def test_contact_time(self):
        self.assertAlmostEqual(ref.contact_time(1.0, 9.81), 0.4515236409857309, places=12)

    def test_semi_implicit_euler_inside_bound(self):
        # A semi-implicit Euler drop at 1/60 s stays inside the declared bound and needs its first-order term.
        dt, g, y, v = 1 / 60, 9.81, 1.10, 0.0
        worst_ratio = 0.0
        for n in range(1, 25):
            v -= g * dt
            y += v * dt
            t = n * dt
            err = abs(y - ref.free_fall_height(1.10, 0.0, g, t))
            self.assertLessEqual(err, ref.free_fall_tolerance(g, dt, t))
            worst_ratio = max(worst_ratio, err / (0.5 * g * dt * t))
        self.assertAlmostEqual(worst_ratio, 1.0, places=9)

    def test_off_by_one_step_fails(self):
        # A sample whose time is one step late violates the bound at t = 0.4 s.
        dt, g = 1 / 60, 9.81
        t = 0.4
        err = abs(ref.free_fall_height(1.10, 0.0, g, t + dt) - ref.free_fall_height(1.10, 0.0, g, t))
        self.assertGreater(err, ref.free_fall_tolerance(g, dt, t))


class Pendulum(unittest.TestCase):
    def test_inertia_about_hinge(self):
        self.assertAlmostEqual(BAR.inertia_hinge, 0.12013333333333333, places=12)

    def test_small_angle_period_matches_compound_formula(self):
        traj = BAR.integrate(0.001, 0.0, 4.0, h=1e-4)
        period = ref.mean_period(traj.t, traj.theta)
        self.assertAlmostEqual(period, BAR.small_angle_period(), delta=1e-4 * BAR.small_angle_period())

    def test_point_mass_formula_differs(self):
        point = 2 * math.pi * math.sqrt(0.30 / 9.81)
        self.assertGreater(abs(point - BAR.small_angle_period()) / BAR.small_angle_period(), 0.10)

    def test_finite_amplitude_period_longer(self):
        traj = BAR.integrate(math.pi / 6, 0.0, 4.0)
        period = ref.mean_period(traj.t, traj.theta)
        # Series: T = T0 (1 + theta0^2/16 + ...): about 1.7 % longer at 30 degrees.
        expected = BAR.small_angle_period() * (1 + (math.pi / 6) ** 2 / 16 + 11 * (math.pi / 6) ** 4 / 3072)
        self.assertAlmostEqual(period, expected, delta=2e-4 * expected)

    def test_energy_conserved(self):
        traj = BAR.integrate(math.pi / 6, 0.0, 3.0)
        e0 = BAR.energy(traj.theta[0], traj.omega[0])
        drift = max(abs(BAR.energy(th, om) - e0) for th, om in zip(traj.theta, traj.omega))
        self.assertLess(drift / e0, 1e-9)

    def test_from_committed_declaration(self):
        root = HERE.parents[3]
        declaration = json.loads((HERE.parent / "declarations" / "pendulum.json").read_text())
        sidecar = {"joints": [{"path": "pendulum.swing", "child_site": "pendulum.bar.top", "axis_in_parent_site": [0.0, 0.0, 1.0],
                               "initial_rad": math.pi / 6}],
                   "sites": [{"path": "pendulum.bar.top", "pose": {"position_m": [0.0, 0.3, 0.0]}}],
                   "scene": {"gravity_m_per_s2": [0.0, -9.81, 0.0]}}
        pend, theta0, omega0 = ref.pendulum_from_declaration(declaration, sidecar)
        self.assertEqual((pend.mass, pend.distance, theta0, omega0), (1.0, 0.3, math.pi / 6, 0.0))
        self.assertAlmostEqual(pend.inertia_hinge, BAR.inertia_hinge, places=12)
        self.assertTrue(root.joinpath("examples", "unreal-trial", "pendulum", "main.ok").is_file())


if __name__ == "__main__":
    unittest.main()
