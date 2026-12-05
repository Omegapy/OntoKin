"""An opening at the first knot of a closed profile (C283, TASK-010 and TASK-011; REQ-012, REQ-031).

SPECIFICATION section 4.3: a loft of a closed profile may have an opening whose knot span begins at the profile's
first knot. Before C283 its tessellation failed inside the backend (``OKA-E-INTERNAL``, a ``KeyError`` in the seam's
collection). This module builds one loft from one closed profile in every cyclic order of its knots, delivers each
admitted order as a GLB, and compares the orders on the delivered geometry: the triangles agree within row T6's
0.00001 m, the opening's four curves stand at the same places, and the independent GLB checker passes on each.
"""
from __future__ import annotations

import importlib.util
import json
import math
import struct
import unittest
from pathlib import Path

from parametric_support import ROOT, bundle, source

TOLERANCE_M = 0.00001                      # row T6
# A rounded box like C282's enclosure case, in its own numbers: (name, depth, height) in mm.
KNOTS = (("back-high", -60, 40), ("back-low", -60, -40), ("bottom-back", -45, -55), ("bottom-front", 45, -55),
         ("front-low", 60, -40), ("front-high", 60, 40), ("top-front", 45, 55), ("top-back", -45, 55))
SECTIONS = (("left", 0), ("display-left", 60), ("display-right", 180), ("right", 240))
OPENING = 'opening("display", "display-left", "display-right", "front-low", "front-high")'
FIRST, LAST = "front-low", "front-high"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_parametric_glb", ROOT / "tools" / "verify_parametric_glb.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VERIFY = _load_verifier()


def rotation(start: int) -> list:
    return list(KNOTS[start:] + KNOTS[:start])


def admitted(order) -> bool:
    names = [k[0] for k in order]
    return names.index(FIRST) < names.index(LAST)


def geometry(order) -> str:
    def section(name, station):
        knots = ",\n            ".join(f'knot("{k}", vec3({x}[mm], {y}[mm], 0[m]), "smooth")' for k, x, y in order)
        return f'section("{name}", {station}[mm], cubic_profile("closed",\n            {knots}))'
    sections = ",\n        ".join(section(n, s) for n, s in SECTIONS)
    return (f'section_loft("case", "open_surface", "both", 6, 6, material("paint", rgba(0.2, 0.22, 0.25, 1), 0.0, 0.5),\n'
            f'        {sections},\n        {OPENING})')


def deliver(order):
    """The GLB and the sidecar of the loft in one knot order, through compilation and delivery."""
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb, build_sidecar
    import hashlib
    b = load_bundle(bundle(source(geometry(order))))
    compiler = program_runtime.compile_program(b, profile="parametric-0.1")
    data, _ = build_glb(compiler, program_revision=b.program_revision, entry_sha256=b.entry.revision)
    sidecar = build_sidecar(compiler, program_revision=b.program_revision, glb_sha256=hashlib.sha256(data).hexdigest())
    return data, json.loads(sidecar)


def delivered_geometry(data):
    """Triangles (as position triples) of every region, and the positions of each named curve, read from the GLB."""
    document, binary = VERIFY.read_glb(data)
    problems = []
    entry = document["extras"]["ontokin"]["objects"][0]
    node = next(n for n in document["nodes"] if n.get("name") == entry["path"])
    mesh = document["meshes"][node["mesh"]]
    regions, triangles = {}, []
    for region in entry["regions"]:
        primitive = mesh["primitives"][region["primitive"]]
        positions = VERIFY.read_accessor(document, binary, primitive["attributes"]["POSITION"], problems)
        indices = [i[0] for i in VERIFY.read_accessor(document, binary, primitive["indices"], problems)]
        regions[region["name"]] = positions
        triangles += [tuple(positions[indices[k + m]] for m in range(3)) for k in range(0, len(indices), 3)]
    curves = {}
    for curve in entry.get("curves", []):
        curves[curve["name"]] = [regions[on["region"]][i] for on in curve["on"] for i in on["vertices"]]
    assert not problems, problems
    return triangles, curves, (document, binary)


def _key(p):
    return tuple(round(c / TOLERANCE_M) for c in p)


def _near(points_a, points_b) -> float:
    """The largest distance from a point of either set to the nearest point of the other (a Hausdorff distance)."""
    grid = {}
    for p in points_b:
        grid.setdefault(_key(p), []).append(p)

    def nearest(p, pool, grid_):
        k = _key(p)
        best = math.inf
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for q in grid_.get((k[0] + dx, k[1] + dy, k[2] + dz), ()):
                        best = min(best, math.dist(p, q))
        if best == math.inf:            # farther than the grid's reach: search all
            best = min(math.dist(p, q) for q in pool)
        return best

    grid_a = {}
    for p in points_a:
        grid_a.setdefault(_key(p), []).append(p)
    return max(max(nearest(p, points_b, grid) for p in points_a), max(nearest(q, points_a, grid_a) for q in points_b))


def triangle_distance(tris_a, tris_b) -> float:
    """Triangles compared as centroid-and-corners: each triangle's centroid in one set has a counterpart in the other
    within the distance returned, and so has every corner; the counts must agree."""
    if len(tris_a) != len(tris_b):
        return math.inf
    cen = lambda t: tuple(sum(v[k] for v in t) / 3 for k in range(3))
    corners_a = {c for t in tris_a for c in t}
    corners_b = {c for t in tris_b for c in t}
    return max(_near([cen(t) for t in tris_a], [cen(t) for t in tris_b]), _near(list(corners_a), list(corners_b)))


def compare_orders() -> dict:
    """Every cyclic order, its acceptance, and for each admitted order the comparison with the reference order (the
    profile written from its first-listed knot, which does not touch the seam). Used by the tests and by the scope's
    evidence script (docs/engineering/stage3-geometry-repair-c283/checks/seam_cases.py)."""
    from ontokin.diagnostics import OntoKinError
    reference = None
    results = []
    for start in range(len(KNOTS)):
        order = rotation(start)
        entry = {"first_knot_written": order[0][0], "admitted_by_rule": admitted(order),
                 "opening_starts_at_first_knot": order[0][0] == FIRST}
        try:
            data, sidecar = deliver(order)
        except OntoKinError as error:
            entry.update(accepted=False, code=error.code)
            results.append(entry)
            continue
        except Exception as error:          # an internal failure is the defect this case guards against
            entry.update(accepted=False, code="INTERNAL", error=repr(error))
            results.append(entry)
            continue
        triangles, curves, (document, binary) = delivered_geometry(data)
        verdict = VERIFY.check(document, binary)
        verdict["normals"] = VERIFY.check_normals(document, binary, sidecar)
        entry.update(accepted=True, triangles=len(triangles), free_edges=verdict["objects"][0].get("free_edges"),
                     checker_passed=verdict["passed"] and verdict["normals"]["passed"],
                     checker_problems=verdict["problems"] + verdict["objects"][0]["problems"],
                     opening_curves={k: len(v) for k, v in curves.items() if k.startswith("display:")},
                     seam_vertices=len(curves.get("case:seam", [])))
        if reference is None:
            reference = (order[0][0], triangles, curves)
        else:
            entry["compared_with"] = reference[0]
            entry["largest_surface_distance_m"] = triangle_distance(triangles, reference[1])
            entry["opening_curve_distance_m"] = {
                name: _near(curves[name], reference[2][name]) for name in sorted(curves) if name.startswith("display:")}
        results.append(entry)
    return {"tolerance_m": TOLERANCE_M, "opening": OPENING, "orders": results}


class SeamOpening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = compare_orders()

    def test_every_admitted_order_is_accepted_and_none_is_internal(self):
        for entry in self.result["orders"]:
            with self.subTest(first_knot_written=entry["first_knot_written"]):
                self.assertNotEqual(entry.get("code"), "INTERNAL", entry.get("error"))
                self.assertEqual(entry["accepted"], entry["admitted_by_rule"], entry)

    def test_the_order_from_the_opening_is_among_them(self):
        starts = [e for e in self.result["orders"] if e["opening_starts_at_first_knot"]]
        self.assertEqual(len(starts), 1)
        self.assertTrue(starts[0]["accepted"])

    def test_a_wrapping_order_is_refused_by_the_rule(self):
        refused = [e for e in self.result["orders"] if not e["admitted_by_rule"]]
        self.assertEqual([e["first_knot_written"] for e in refused], [LAST])
        self.assertEqual(refused[0]["code"], "OKL-E-PARAMETRIC-OPENING")

    def test_the_orders_agree_on_the_delivered_surface_and_opening(self):
        for entry in self.result["orders"]:
            if "compared_with" not in entry:
                continue
            with self.subTest(first_knot_written=entry["first_knot_written"]):
                self.assertLessEqual(entry["largest_surface_distance_m"], TOLERANCE_M)
                self.assertEqual(set(entry["opening_curve_distance_m"]),
                                 {f"display:{n}" for n in ("display-left", "display-right", FIRST, LAST)})
                for name, distance in entry["opening_curve_distance_m"].items():
                    self.assertLessEqual(distance, TOLERANCE_M, name)

    def test_the_independent_checker_passes_on_each_delivery(self):
        for entry in self.result["orders"]:
            if entry["accepted"]:
                with self.subTest(first_knot_written=entry["first_knot_written"]):
                    self.assertTrue(entry["checker_passed"], entry["checker_problems"])
                    self.assertGreater(entry["free_edges"], 0)

    def test_the_seam_holds_only_spans_with_both_sides(self):
        by_start = {e["first_knot_written"]: e for e in self.result["orders"]}
        full = by_start[KNOTS[0][0]]["seam_vertices"]
        # Written from the opening, the seam is absent over the opening's one section span of three.
        self.assertEqual(by_start[FIRST]["seam_vertices"], full * 2 // 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
