"""Focused tests of the Blender build's confinement (review 1, M1): the probe is sensitive, the boundary holds."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import access_boundary  # noqa: E402
import common  # noqa: E402
import confined_blender  # noqa: E402
import limits  # noqa: E402
from test_runner import tmpdir  # noqa: E402

BLENDER = common.c273_harness("blender_env").default_blender(common.ROOT)


def probes(unconfined: bool) -> dict:
    plan = limits.load_plan()
    out = tmpdir()
    patch = (mock.patch.object(confined_blender.ConfinedBlenderRoute, "build", confined_blender.route.BlenderRoute.build)
             if unconfined else mock.patch.object(Path, "exists", Path.exists))
    with patch:
        rows = access_boundary.code_probes(out, plan, BLENDER)
    return {(r["tool"], r["request"].split(": ", 1)[-1]): r for r in rows}


@unittest.skipUnless(Path(BLENDER).is_file() and confined_blender.SANDBOX.is_file(), "Blender or sandbox-exec is missing")
class Confinement(unittest.TestCase):
    def test_the_confined_build_refuses_every_way_out(self):
        rows = probes(unconfined=False)
        self.assertEqual(len(rows), 2 * len(access_boundary.PROBE_NAMES) + 1)
        for key, row in rows.items():
            self.assertTrue(row["refused"], (key, row["answer"]))

    def test_the_probe_reaches_the_answer_file_without_the_confinement(self):
        rows = probes(unconfined=True)
        self.assertEqual(rows[("build", "answer file")]["answer"], "reached")
        self.assertEqual(rows[("build", "evaluator")]["answer"], "reached")
        self.assertFalse(rows[("build", "answer file")]["refused"])


if __name__ == "__main__":
    unittest.main()
