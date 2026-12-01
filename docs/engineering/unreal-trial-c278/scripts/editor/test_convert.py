"""Tests of the declared conversion used by the editor scripts (run outside the editor).

    .venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/scripts/editor -p 'test_*.py'
"""
import math
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "compare"))
import c278_convert as cv  # noqa: E402
import compare as cmp  # noqa: E402


class Convert(unittest.TestCase):
    def test_position_matches_comparison_code(self):
        p = (0.75, 0.40, -0.35)
        self.assertEqual(cv.position_to_engine(p), (75.0, -35.0, 40.0))
        self.assertLess(math.dist(cmp.C.position(cv.position_to_engine(p)), p), 1e-12)
        self.assertLess(math.dist(cv.position_from_engine(cv.position_to_engine(p)), p), 1e-12)

    def test_rotation_matches_comparison_code(self):
        q_src = (0.953716950748227, 0.080367005425781, 0.160734010851561, 0.241101016277342)
        q_eng = cv.quat_wxyz_to_engine_xyzw(q_src)
        self.assertLess(cmp.rotation_angle(cmp.C.rotation(q_eng), cmp.quat_wxyz_to_matrix(q_src)), 1e-9)
        self.assertEqual(cv.quat_engine_xyzw_to_source_wxyz(q_eng), q_src)

    def test_rotate_vector_consistent(self):
        q_src = (0.953716950748227, 0.080367005425781, 0.160734010851561, 0.241101016277342)
        v_src = (-0.20, -0.05, 0.125)
        want = cv.position_to_engine(cmp.apply(cmp.quat_wxyz_to_matrix(q_src), v_src))
        got = cv.quat_xyzw_rotate(cv.quat_wxyz_to_engine_xyzw(q_src), cv.position_to_engine(v_src))
        self.assertLess(math.dist(want, got), 1e-9)

    def test_sizes_inertia_gravity(self):
        self.assertEqual(cv.size_to_engine((0.30, 0.20, 0.25)), (30.0, 25.0, 20.0))
        self.assertEqual(cv.inertia_to_engine((1.0, 2.0, 3.0)), (1e4, 3e4, 2e4))
        self.assertAlmostEqual(cv.gravity_z_to_engine((0.0, -9.81, 0.0)), -981.0)
        with self.assertRaises(ValueError):
            cv.gravity_z_to_engine((0.0, 9.81, 0.0))


if __name__ == "__main__":
    unittest.main()
