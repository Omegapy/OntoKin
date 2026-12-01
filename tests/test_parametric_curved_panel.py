"""Specimen 2, the curved panel with a real opening (C277, TASK-022, REQ-009, REQ-011, REQ-014, REQ-015)."""
from __future__ import annotations

import unittest

from specimen_support import SpecimenProject, decode, load_tool

PANEL = "panel"


def window_free_loop(document, primitive, region):
    """The free edges of a region that join vertices of the named window curves, by welded position."""
    entry = next(o for o in document["extras"]["ontokin"]["objects"] if o["path"] == PANEL)
    positions, triangles = primitive(PANEL, region)
    window = set()
    for curve in entry["curves"]:
        if curve["kind"] == "opening" and curve["name"].startswith("window:"):
            for on in curve["on"]:
                if on["region"] == region:
                    window |= {positions[i] for i in on["vertices"]}
    directed = {}
    for a, b, c in triangles:
        for u, w in ((a, b), (b, c), (c, a)):
            directed[(positions[u], positions[w])] = directed.get((positions[u], positions[w]), 0) + 1
    free = [(u, w) for (u, w) in directed if (w, u) not in directed and u in window and w in window]
    return window, free, positions, triangles


class CurvedPanel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = SpecimenProject("curved-panel")
        cls.data = cls.project.glb()
        cls.document, primitive = decode(cls.data)
        cls.primitive = staticmethod(primitive)

    @classmethod
    def tearDownClass(cls):
        cls.project.close()

    def test_declared_and_reported_kind_is_open_surface(self):
        recipe = self.project.objects()[PANEL][1]
        self.assertEqual(recipe["declared_kind"], "open_surface")
        entry = next(o for o in self.document["extras"]["ontokin"]["objects"] if o["path"] == PANEL)
        self.assertEqual(entry["declared_kind"], "open_surface")

    def test_the_surface_is_curved(self):
        positions, _ = self.primitive(PANEL, "panel")
        heights = {round(p[1], 6) for p in positions}
        widths = {round(p[0], 6) for p in positions}
        self.assertGreater(len(heights), 50)
        self.assertGreater(len(widths), 50)
        # Not planar: the points do not satisfy one plane through three of them.
        a, b, c = positions[0], positions[len(positions) // 3], positions[2 * len(positions) // 3]
        normal = ((b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1]),
                  (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]),
                  (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
        off = max(abs(sum(n * (p[k] - a[k]) for k, n in enumerate(normal))) for p in positions)
        self.assertGreater(off, 1e-6)

    def test_each_window_is_a_closed_loop_with_no_face_inside(self):
        front, rear = self.project.value("panel.window_front"), self.project.value("panel.window_rear")
        top, bottom = self.project.value("panel.window_top"), self.project.value("panel.window_bottom")
        for region in ("panel", "panel:mirror"):
            with self.subTest(region=region):
                window, free, positions, triangles = window_free_loop(self.document, self.primitive, region)
                self.assertGreater(len(free), 0)
                degree = {}
                for u, w in free:
                    degree[u] = degree.get(u, 0) + 1
                    degree[w] = degree.get(w, 0) + 1
                self.assertTrue(all(d == 2 for d in degree.values()), "the window's free edges form closed loops")
                self.assertEqual(set(degree), window)
                inside = 0
                for tri in triangles:
                    cx, cy, cz = (sum(positions[i][k] for i in tri) / 3 for k in range(3))
                    if front + 0.01 < cz < rear - 0.01 and bottom + 0.01 < cy < top - 0.01 and abs(cx) > 0.6:
                        inside += 1
                self.assertEqual(inside, 0)

    def test_the_halves_share_the_centre_line(self):
        entry = next(o for o in self.document["extras"]["ontokin"]["objects"] if o["path"] == PANEL)
        shared = next(c for c in entry["curves"] if c["kind"] == "shared_boundary")
        self.assertEqual((shared["name"], shared["join"]), ("centre", "smooth"))
        sides = {}
        for on in shared["on"]:
            positions, _ = self.primitive(PANEL, on["region"])
            sides[on["region"]] = {positions[i] for i in on["vertices"]}
        self.assertEqual(sides["panel"], sides["panel:mirror"])

    def test_independent_checkers(self):
        verify = load_tool("verify_parametric_glb")
        result = verify.check(*verify.read_glb(self.data))
        self.assertTrue(result["passed"], result)
        bound = load_tool("parametric_deviation_bound").judge(self.project.sidecar(), self.data)
        self.assertTrue(bound["passed"], bound)


class WindowEdit(unittest.TestCase):
    def test_editing_the_window_moves_the_opening_and_keeps_it_real(self):
        project = SpecimenProject("curved-panel")
        try:
            result = project.edit("shorter-window", "panel.window_rear", "1250[mm]")
            self.assertEqual(result["outcome"], "accepted", result)
            data = project.glb()
            document, primitive = decode(data)
            window, free, _, _ = window_free_loop(document, primitive, "panel")
            self.assertAlmostEqual(max(p[2] for p in window), 1.25, places=6)
            self.assertGreater(len(free), 0)
            verify = load_tool("verify_parametric_glb")
            self.assertTrue(verify.check(*verify.read_glb(data))["passed"])
        finally:
            project.close()


if __name__ == "__main__":
    unittest.main()
