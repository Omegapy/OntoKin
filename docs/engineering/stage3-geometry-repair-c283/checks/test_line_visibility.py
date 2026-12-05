"""Focused tests of the visual check's measure, checks/line_visibility.py (C283, TASK-013; REQ-010, REQ-011).

    .venv/bin/python -B -m unittest discover -s docs/engineering/stage3-geometry-repair-c283/checks -p test_line_visibility.py -v

Synthetic images: a shaded background with a fixed pseudo-random grain of about two grey levels, a slanted path, and a
bright or a dark line of ``STRENGTH`` grey levels and one to three pixels wide along all or part of it. The strength is
the one that the criteria record declares as detectable (CRITERIA.md).
"""
from __future__ import annotations

import random
import struct
import sys
import unittest
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import line_visibility as L  # noqa: E402

STRENGTH = 12.0
W, H = 200, 160


def path(rows=range(20, 140)):
    return [(90 + 0.15 * r, float(r), True) for r in rows]


def image(line=0.0, width=1, rows=range(20, 140), seed=7):
    rnd = random.Random(seed)
    img = [[60 + 0.4 * c + 0.2 * r + 3 * ((c * 7 + r * 3) % 5 == 0) + rnd.uniform(-2, 2) for c in range(W)] for r in range(H)]
    for r in rows:
        c0 = round(90 + 0.15 * r)
        for c in range(c0 - (width - 1) // 2, c0 + width // 2 + 1):
            img[r][c] += line
    return img


def png(rows, filters=(0, 1, 2, 3, 4)) -> bytes:
    """An 8-bit RGB PNG of grey rows, each row encoded with the next filter of ``filters``."""
    height, width = len(rows), len(rows[0])
    raw, prev = bytearray(), bytearray(width * 3)
    for r, row in enumerate(rows):
        line = bytearray(v for g in row for v in (int(g),) * 3)
        kind = filters[r % len(filters)]
        out = bytearray(len(line))
        for i, x in enumerate(line):
            a = line[i - 3] if i >= 3 else 0
            b = prev[i]
            c = prev[i - 3] if i >= 3 else 0
            if kind == 0:
                pred = 0
            elif kind == 1:
                pred = a
            elif kind == 2:
                pred = b
            elif kind == 3:
                pred = (a + b) // 2
            else:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pred = a if pa <= pb and pa <= pc else b if pb <= pc else c
            out[i] = (x - pred) & 255
        raw += bytes([kind]) + out
        prev = line

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))


def edge_image(step=40.0, offset=0, line=0.0, rows=range(20, 140), seed=7):
    """The background with a step edge ``offset`` columns right of the path: every pixel right of the edge's column
    brighter by ``step``, the edge's column itself half way (a silhouette's antialiased edge); and a line of ``line``
    grey levels, one pixel wide, on the path."""
    img = image(line, 1, rows, seed)
    for r in rows:
        c0 = round(90 + 0.15 * r) + offset
        for c in range(c0, W):
            img[r][c] += step if c > c0 else step / 2
    return img


class Measure(unittest.TestCase):
    def test_a_step_edge_along_the_path_is_no_line(self):
        # readiness run 2, ex5: the path ran along the silhouette (grey 40, 67, 81 across it)
        for step in (40.0, -40.0):
            with self.subTest(step=step):
                m = L.measure(edge_image(step), path())
                self.assertFalse(m["shows_line"], m)

    def test_a_line_beside_a_step_edge_is_still_found(self):
        # a slit along the path with the silhouette 8 columns away: beyond the neighbours that the contrast reads
        for line, kind in ((STRENGTH, "bright"), (-STRENGTH, "dark")):
            with self.subTest(line=line):
                m = L.measure(edge_image(40.0, offset=8, line=line), path())
                self.assertTrue(m["shows_line"], m)
                self.assertEqual(m["line"], kind)

    def test_a_bright_line_is_found(self):
        for width in (1, 2, 3):
            with self.subTest(width=width):
                m = L.measure(image(STRENGTH, width), path())
                self.assertTrue(m["shows_line"], m)
                self.assertEqual(m["line"], "bright")

    def test_a_dark_line_is_found(self):
        for width in (1, 2, 3):
            with self.subTest(width=width):
                m = L.measure(image(-STRENGTH, width), path())
                self.assertTrue(m["shows_line"], m)
                self.assertEqual(m["line"], "dark")

    def test_no_line_is_found_where_there_is_none(self):
        for seed in range(20):
            with self.subTest(seed=seed):
                self.assertFalse(L.measure(image(seed=seed), path())["shows_line"])

    def test_a_line_along_part_of_the_path_is_found(self):
        m = L.measure(image(STRENGTH, 2, rows=range(100, 125)), path())
        self.assertEqual(m["line"], "bright", m)

    def test_a_path_off_the_image_is_not_measurable(self):
        self.assertFalse(L.measure(image(), [(5.0, 300.0, True), (5.0, 301.0, True)])["measurable"])

    def test_points_that_the_camera_does_not_see_are_left_out(self):
        hidden = [(c, r, False) for c, r, _ in path()]
        self.assertFalse(L.measure(image(STRENGTH), hidden)["measurable"])


class Verdict(unittest.TestCase):
    def setUp(self):
        self.bright = L.measure(image(STRENGTH, 2), path())
        self.dark = L.measure(image(-STRENGTH, 2), path())

    def controls(self, **changed):
        return {"c282": self.bright, "open": self.dark} | changed

    def test_a_clean_candidate_passes_with_its_controls(self):
        result = L.verdict(L.measure(image(seed=3), path()), self.controls())
        self.assertEqual(result["result"], "passed")
        self.assertEqual(result["control_lines"], {"c282": "bright", "open": "dark"})

    def test_a_bright_or_a_dark_candidate_fails(self):
        for line in (STRENGTH, -STRENGTH):
            with self.subTest(line=line):
                cand = L.measure(image(line, 2, seed=4), path())
                self.assertEqual(L.verdict(cand, self.controls())["result"], "failed")

    def test_an_undetected_control_is_inconclusive_never_a_pass(self):
        clean = L.measure(image(seed=5), path())
        for changed in ({"c282": clean}, {"open": clean}, {"c282": clean, "open": clean}):
            with self.subTest(changed=sorted(changed)):
                result = L.verdict(L.measure(image(seed=6), path()), self.controls(**changed))
                self.assertEqual(result["result"], "inconclusive")
        self.assertEqual(L.verdict(L.measure(image(seed=6), path()), {})["result"], "inconclusive")

    def test_controls_of_either_kind_count(self):
        both_bright = {"c282": self.bright, "open": self.bright}
        self.assertEqual(L.verdict(L.measure(image(seed=6), path()), both_bright)["result"], "passed")

    def test_an_unmeasurable_image_is_inconclusive(self):
        off = L.measure(image(), [(5.0, 300.0, True)])
        self.assertEqual(L.verdict(off, self.controls())["result"], "inconclusive")


class Png(unittest.TestCase):
    def test_every_filter_is_decoded(self):
        rows = [[(r * 13 + c * 7) % 256 for c in range(23)] for r in range(11)]
        self.assertEqual(L.read_png(png(rows)), [[float(v) for v in row] for row in rows])

    def test_not_a_png_is_unreadable(self):
        with self.assertRaises(L.Unreadable):
            L.read_png(b"GIF89a")


if __name__ == "__main__":
    unittest.main(verbosity=2)
