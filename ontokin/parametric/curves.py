"""The piecewise cubic rule of SPECIFICATION.md, section 4.1, in binary64."""
from __future__ import annotations

import math


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, s):
    return tuple(x * s for x in a)


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def segments(points, joints, closed):
    """Cubic Bézier control points of every segment of a profile, in knot order."""
    n = len(points)
    count = n if closed else n - 1

    def neighbour(i):
        return points[i % n]

    def tangents(i):
        p = points[i]
        if not closed and i == 0:
            t = sub(points[1], p)
            return t, t
        if not closed and i == n - 1:
            t = sub(p, points[n - 2])
            return t, t
        if joints[i] == "sharp":
            return sub(p, neighbour(i - 1)), sub(neighbour(i + 1), p)
        t = scale(sub(neighbour(i + 1), neighbour(i - 1)), 0.5)
        return t, t

    out = []
    for i in range(count):
        p0, p1 = points[i], neighbour(i + 1)
        t_out = tangents(i)[1]
        t_in = tangents((i + 1) % n)[0]
        out.append((p0, add(p0, scale(t_out, 1 / 3)), sub(p1, scale(t_in, 1 / 3)), p1))
    return out


def point(c, t):
    """Bernstein evaluation; exact at t = 0 and t = 1."""
    s = 1.0 - t
    return add(add(scale(c[0], s * s * s), scale(c[1], 3 * s * s * t)),
               add(scale(c[2], 3 * s * t * t), scale(c[3], t * t * t)))


def derivative(c, t):
    s = 1.0 - t
    return add(add(scale(sub(c[1], c[0]), 3 * s * s), scale(sub(c[2], c[1]), 6 * s * t)),
               scale(sub(c[3], c[2]), 3 * t * t))


def second_bound(c):
    """6 max |Δ²B| bounds |C''| on the segment."""
    return 6 * max(norm(add(sub(c[k], scale(c[k + 1], 2)), c[k + 2])) for k in range(2))


def first_bound_x(c):
    """3 max |Δx| bounds |x'| on the segment."""
    return 3 * max(abs(c[k + 1][0] - c[k][0]) for k in range(3))


def signed_area(points):
    """Shoelace area in the profile plane (x, y); positive for counterclockwise."""
    total = 0.0
    for i, p in enumerate(points):
        q = points[(i + 1) % len(points)]
        total += p[0] * q[1] - q[0] * p[1]
    return total / 2


def across(columns):
    """The across-section rule of section 4.3: one-sided at the ends, central inside."""
    n = len(columns)
    out = []
    for j in range(n):
        if j == 0:
            out.append(sub(columns[1], columns[0]))
        elif j == n - 1:
            out.append(sub(columns[n - 1], columns[n - 2]))
        else:
            out.append(scale(sub(columns[j + 1], columns[j - 1]), 0.5))
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))
