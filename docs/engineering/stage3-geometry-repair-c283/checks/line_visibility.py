"""The visual check's measure: a bright or a dark line along a declared path in an image (C283, TASK-013; REQ-010,
REQ-011, DEC-008).

The visual check of C282 (row SL) took one column's dip below its neighbours: it saw only a dark line, so the closure
strip's bright line passed it, and where the control showed nothing it still passed the candidate. This measure is
signed and refuses to pass without its controls:

- *The path.* The declared region is a path of image points: the projection, by the render's own camera, of the
  closing end's centre line (``closing_views.py``), keeping the points that the camera sees on the candidate. For each
  image row that the path crosses, the path's column is the mean column of its points in that row.
- *The line's contrast in a row* (two-sided; the owner's decision of 2026-12-05, OWNER-DECISIONS.md). At each of the
  three whole columns nearest the path's column, the pixel's grey level less the mean of its neighbours at ``GAP`` to
  ``GAP + SPAN - 1`` columns on the left, and the same on the right, so that a line up to ``2 * GAP - 1`` pixels wide
  stands against both of its sides. When the pixel is brighter than both sides, the smaller of the two differences;
  when it is darker than both, the one nearer zero; otherwise 0: a step edge, brighter on one side than on the other,
  is no line. Of the three columns, the one of largest magnitude, with its sign: positive for a bright line, negative
  for a dark one. (Until that decision the contrast was the pixel less the mean of both sides, which read a step edge
  along the silhouette as a line: readiness run 2, configuration ``ex5``.)
- *The line's statistic.* The mean contrast over ``WINDOW`` consecutive rows of the path, at the window whose mean has
  the largest magnitude, with its sign, so that a line along part of the region counts as much as one along all of it.
- *The noise.* The same statistic, computed in the same rows at the path moved sideways by each shift from ``NEAR[0]``
  to ``NEAR[1]`` columns on either side; the noise is the largest magnitude among them.
- *The threshold.* ``max(FACTOR * noise, FLOOR)`` grey levels. An image *shows a line* when the magnitude of its
  statistic exceeds its threshold: a bright line when the statistic is positive, a dark one when it is negative.
- *The verdict of a compared set* (``verdict``): the candidate and its defective controls (C282's closing construction
  and the construction without its closing parts), rendered with one camera and measured on one path. The set is
  **inconclusive** when a control shows no line, whatever the candidate shows; the kind of line that each control
  shows, bright or dark, is recorded and either counts (in the preview's studio an open slit or slot shows the lit
  ground through it, so that both controls of the first qualification run showed bright lines). Otherwise the
  candidate **passes** when it shows no line and **fails** when it shows one, bright or dark. The measure never passes
  a candidate because a control shows nothing.

Images are read by ``read_png`` (8-bit greyscale, RGB or RGBA, not interlaced; the standard library's zlib). The grey
level of a pixel is the mean of its red, green and blue values (0 to 255).
"""
from __future__ import annotations

import struct
import zlib

GAP = 3                 # the nearest neighbour column on each side, in pixels from the line's column
SPAN = 3                # neighbour columns on each side: GAP .. GAP + SPAN - 1
WINDOW = 12             # rows of the path over which the line's statistic is averaged
NEAR = (8, 40)          # sideways shifts of the path, in columns on either side, at which the noise is measured
FACTOR = 1.5            # the threshold's multiple of the noise
FLOOR = 1.0             # the smallest threshold, in grey levels
CONTRAST = "two-sided"   # the owner's decision of 2026-12-05; until then "mean of both sides"
PARAMETERS = {"gap": GAP, "span": SPAN, "window": WINDOW, "near": list(NEAR), "factor": FACTOR, "floor": FLOOR,
              "contrast": CONTRAST}


class Unreadable(ValueError):
    pass


def read_png(data: bytes) -> list[list[float]]:
    """An 8-bit PNG's grey levels, rows from the top."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise Unreadable("not a PNG")
    pos, idat, header = 8, bytearray(), None
    while pos < len(data):
        length, kind = struct.unpack_from(">I4s", data, pos)
        body = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat += body
        elif kind == b"IEND":
            break
        pos += 12 + length
    if header is None:
        raise Unreadable("no header")
    width, height, depth, colour, _, _, interlace = header
    channels = {0: 1, 2: 3, 6: 4, 4: 2}.get(colour)
    if depth != 8 or channels is None or interlace:
        raise Unreadable(f"unsupported PNG: depth {depth}, colour type {colour}, interlace {interlace}")
    raw = zlib.decompress(bytes(idat))
    stride = width * channels
    rows, previous = [], bytearray(stride)
    for r in range(height):
        kind = raw[r * (stride + 1)]
        line = bytearray(raw[r * (stride + 1) + 1:(r + 1) * (stride + 1)])
        if kind == 1:
            for i in range(channels, stride):
                line[i] = (line[i] + line[i - channels]) & 255
        elif kind == 2:
            for i in range(stride):
                line[i] = (line[i] + previous[i]) & 255
        elif kind == 3:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                line[i] = (line[i] + (left + previous[i]) // 2) & 255
        elif kind == 4:
            for i in range(stride):
                a = line[i - channels] if i >= channels else 0
                b = previous[i]
                c = previous[i - channels] if i >= channels else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        elif kind != 0:
            raise Unreadable(f"unknown filter {kind}")
        previous = line
        if channels == 1:
            rows.append([float(v) for v in line])
        elif channels == 2:
            rows.append([float(line[i]) for i in range(0, stride, 2)])
        else:
            rows.append([(line[i] + line[i + 1] + line[i + 2]) / 3 for i in range(0, stride, channels)])
    return rows


def path_columns(points, height: int) -> dict:
    """{row: mean column} of the path's visible points, rows inside the image."""
    by_row: dict = {}
    for column, row, *rest in points:
        if rest and not rest[0]:
            continue
        r = int(round(row))
        if 0 <= r < height:
            by_row.setdefault(r, []).append(column)
    return {r: sum(c) / len(c) for r, c in sorted(by_row.items())}


def contrast(image, row: int, column: float) -> float | None:
    """The signed two-sided contrast of the strongest of the three columns nearest ``column``: a pixel counts only as
    far as it stands above, or below, both of its sides."""
    width = len(image[row])
    best = None
    base = int(round(column))
    for c in (base - 1, base, base + 1):
        if c - GAP - SPAN + 1 < 0 or c + GAP + SPAN - 1 >= width:
            continue
        left = sum(image[row][c - GAP - k] for k in range(SPAN)) / SPAN
        right = sum(image[row][c + GAP + k] for k in range(SPAN)) / SPAN
        a, b = image[row][c] - left, image[row][c] - right
        value = min(a, b) if a > 0 and b > 0 else max(a, b) if a < 0 and b < 0 else 0.0
        if best is None or abs(value) > abs(best):
            best = value
    return best


def statistic(image, columns: dict, shift: int = 0) -> float | None:
    """The signed mean contrast over the window of WINDOW consecutive path rows with the largest magnitude."""
    values = []
    for row, column in columns.items():
        v = contrast(image, row, column + shift)
        if v is not None:
            values.append(v)
    if not values:
        return None
    window = min(WINDOW, len(values))
    best = None
    total = sum(values[:window])
    for start in range(len(values) - window + 1):
        if start:
            total += values[start + window - 1] - values[start - 1]
        mean = total / window
        if best is None or abs(mean) > abs(best):
            best = mean
    return best


def measure(image, points) -> dict:
    """One image's line statistic, noise, threshold and finding on a path of (column, row[, visible]) points."""
    columns = path_columns(points, len(image))
    if len(columns) < 2:
        return {"measurable": False, "reason": "the path crosses fewer than two rows of the image", "rows": len(columns)}
    line = statistic(image, columns)
    noise_values = [abs(v) for s in range(NEAR[0], NEAR[1] + 1) for v in (statistic(image, columns, s),
                                                                         statistic(image, columns, -s)) if v is not None]
    if line is None or not noise_values:
        return {"measurable": False, "reason": "the path lies too close to the image's edge", "rows": len(columns)}
    noise = max(noise_values)
    threshold = max(FACTOR * noise, FLOOR)
    shows = abs(line) > threshold
    return {"measurable": True, "rows": len(columns), "row_range": [min(columns), max(columns)],
            "statistic": round(line, 3), "noise": round(noise, 3), "threshold": round(threshold, 3),
            "shows_line": shows, "line": ("bright" if line > 0 else "dark") if shows else None}


def verdict(candidate: dict, controls: dict) -> dict:
    """The compared set's result: passed, failed or inconclusive, with the reason. ``controls``: {name: measure}."""
    for name, m in (("candidate", candidate), *controls.items()):
        if not m.get("measurable"):
            return {"result": "inconclusive", "reason": f"the {name} could not be measured: {m.get('reason')}"}
    missing = [name for name, m in controls.items() if not m["shows_line"]]
    if missing or not controls:
        return {"result": "inconclusive",
                "reason": "no control" if not controls else "the " + " and the ".join(missing) + " showed no line"}
    if candidate["shows_line"]:
        return {"result": "failed", "reason": f"the candidate shows a {candidate['line']} line"}
    return {"result": "passed", "reason": "every control shows its line and the candidate shows none",
            "control_lines": {name: m["line"] for name, m in controls.items()}}
