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


def limited(tangent, before, after):
    """The bounded joint (SPECIFICATION.md, section 4.6), coordinate by coordinate: zero at a local
    extreme of the three points, otherwise at most three times the shorter neighbouring step."""
    out = []
    for t, d0, d1 in zip(tangent, before, after):
        if d0 * d1 <= 0:
            out.append(0.0)
        else:
            out.append(math.copysign(min(abs(t), 3 * abs(d0), 3 * abs(d1)), d1))
    return tuple(out)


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
        if joints[i] == "bounded":
            t = limited(t, sub(p, neighbour(i - 1)), sub(neighbour(i + 1), p))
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


def across(columns, factors=None):
    """The across-section rule of section 4.3: one-sided at the ends, central inside; at a bounded
    section scaled by that section's factors (section 4.6, ``section_factors``)."""
    n = len(columns)
    out = []
    for j in range(n):
        if j == 0:
            out.append(sub(columns[1], columns[0]))
        elif j == n - 1:
            out.append(sub(columns[n - 1], columns[n - 2]))
        else:
            t = scale(sub(columns[j + 1], columns[j - 1]), 0.5)
            if factors is not None and factors[j] is not None:
                t = tuple(x * f for x, f in zip(t, factors[j]))
            out.append(t)
    return out


def section_factors(columns_by_point, joint_of):
    """The bounded across-section rule (section 4.6): for each interior bounded section, one factor for each coordinate, common to every control point of the section: the largest factor
    in [0, 1] for which each control point's tangent meets the bounded limit (zero when any of them is at
    a local extreme in that coordinate). One factor keeps the section's profile shape between sections, so
    the surface keeps its continuity along the knots' iso-curves."""
    sections = len(next(iter(columns_by_point)))
    factors = [None] * sections
    for j in range(1, sections - 1):
        if joint_of(j) != "bounded":
            continue
        f = [1.0, 1.0, 1.0]
        for column in columns_by_point:
            t = scale(sub(column[j + 1], column[j - 1]), 0.5)
            d0, d1 = sub(column[j], column[j - 1]), sub(column[j + 1], column[j])
            for c in range(3):
                if d0[c] * d1[c] <= 0:
                    if t[c] != 0.0:
                        f[c] = 0.0
                elif abs(t[c]) > 0:
                    f[c] = min(f[c], 3 * abs(d0[c]) / abs(t[c]), 3 * abs(d1[c]) / abs(t[c]))
        factors[j] = tuple(f)
    return factors


def _limit_interval(column, j, c):
    """Section 4.7: the interval of a column's tangent at interior section j in coordinate c, which is
    section 4.6's limit written as a set; it always contains zero."""
    d0 = column[j][c] - column[j - 1][c]
    d1 = column[j + 1][c] - column[j][c]
    if d0 * d1 <= 0:
        return 0.0, 0.0
    m = 3 * min(abs(d0), abs(d1))
    return (0.0, m) if d1 > 0 else (-m, 0.0)


def _closest(value, low, high):
    return min(max(value, low), high)


def apply_section_joints(controls, tangents, section_joints, knot_joints, closed):
    """The knotwise and square section joints (SPECIFICATION.md, section 4.7, C280), applied in place to
    the across-section tangents ``tangents[segment][i][section]`` that ``across`` gave. A loft that names
    neither value is left exactly as it was.

    At an interior knotwise section, each smooth or bounded knot with two handles P + e and P - e takes
    the tangent closest to the smooth rule's for which the knot and both handles can meet their limits,
    settled first; the change of its offset is then the closest for which they do. Every other control
    point (an end knot of an open profile and its handle, a sharp knot and its handles) is limited on its
    own interval. At a square end every column keeps its one-sided tangent with the station component
    set to zero."""
    count = len(section_joints)
    if not any(joint in ("knotwise", "square") for joint in section_joints):
        return
    seg_count = len(controls[0])
    n = len(knot_joints)
    columns = {(seg, i): [controls[s][seg][i] for s in range(count)] for seg in range(seg_count) for i in range(4)}
    groups = []
    for k in range(n):
        knot = [key for key in ((k, 0) if k < seg_count else None,
                                ((k - 1) % n, 3) if (k > 0 or closed) else None) if key is not None]
        out = (k, 1) if k < seg_count else None
        inc = ((k - 1) % n, 2) if (k > 0 or closed) else None
        groups.append((knot, out, inc, out is not None and inc is not None and knot_joints[k] != "sharp"))
    for j in range(1, count - 1):
        if section_joints[j] != "knotwise":
            continue
        smooth = {key: scale(sub(col[j + 1], col[j - 1]), 0.5) for key, col in columns.items()}
        for knot, out, inc, paired in groups:
            if paired:
                t_knot, t_offset = [], []
                for c in range(3):
                    lo_k, hi_k = _limit_interval(columns[knot[0]], j, c)
                    lo_o, hi_o = _limit_interval(columns[out], j, c)
                    lo_i, hi_i = _limit_interval(columns[inc], j, c)
                    t = _closest(smooth[knot[0]][c], max(lo_k, (lo_o + lo_i) / 2), min(hi_k, (hi_o + hi_i) / 2))
                    e = _closest(smooth[out][c] - smooth[knot[0]][c], max(lo_o - t, t - hi_i), min(hi_o - t, t - lo_i))
                    t_knot.append(t)
                    t_offset.append(e)
                for seg, i in knot:
                    tangents[seg][i][j] = tuple(t_knot)
                tangents[out[0]][out[1]][j] = tuple(t + e for t, e in zip(t_knot, t_offset))
                tangents[inc[0]][inc[1]][j] = tuple(t - e for t, e in zip(t_knot, t_offset))
            else:
                for seg, i in knot + [h for h in (out, inc) if h is not None]:
                    tangents[seg][i][j] = tuple(_closest(smooth[(seg, i)][c], *_limit_interval(columns[(seg, i)], j, c))
                                                for c in range(3))
    for j in (0, count - 1):
        if section_joints[j] == "square":
            for seg in range(seg_count):
                for i in range(4):
                    t = tangents[seg][i][j]
                    tangents[seg][i][j] = (t[0], t[1], 0.0)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))
