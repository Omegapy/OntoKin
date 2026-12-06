"""What every part shares: the Part record, the validity rules and the meshes (boxes, prisms, solids of revolution).

Lengths are in millimetres; the build converts them to metres. Meshes are explicit lists of vertices and faces, so
that the same design always gives the same GLB.
"""
from __future__ import annotations

import dataclasses
import math

MIN_EXTENT_MM = 0.1     # no extent, and no distance between neighbouring knots, below this
MIN_RADIUS_MM = 1.0     # a revolved profile keeps at least this radius
ANGULAR_STEPS = 48


class PartError(ValueError):
    """A value that the part rejects. ``key`` names the part, ``parameter`` the value."""

    def __init__(self, key: str, parameter: str, message: str):
        super().__init__(message)
        self.key, self.parameter, self.message = key, parameter, message


@dataclasses.dataclass
class Part:
    key: str
    part_class: str
    values: dict
    vertices: list      # (x, y, z) in millimetres, Y up
    faces: list         # tuples of vertex indices, counter-clockwise seen from outside


def require_extent(key: str, **values) -> None:
    for name, value in values.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
            raise PartError(key, name, f"part {key}: {name} must be a number of millimetres, not {value!r}")
        if value < MIN_EXTENT_MM:
            raise PartError(key, name, f"part {key}: {name} is {value:g} mm; it must be at least {MIN_EXTENT_MM:g} mm")


def require_side(key: str, allow_zero: bool = False, **values) -> None:
    allowed = (-1, 0, 1) if allow_zero else (-1, 1)
    for name, value in values.items():
        if value not in allowed:
            raise PartError(key, name, f"part {key}: {name} is {value!r}; it must be one of {list(allowed)}")


def box(x0, x1, y0, y1, z0, z1):
    """An axis-aligned box: 8 vertices and 6 quads."""
    return quad_prism(((x0, y0), (x1, y0), (x1, y1), (x0, y1)), z0, z1)


def quad_prism(corners, z0, z1):
    """A prism along Z of a quadrilateral given in X and Y (counter-clockwise seen from +Z), from z0 to z1."""
    vertices = [(x, y, z0) for x, y in corners] + [(x, y, z1) for x, y in corners]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return vertices, faces


def revolve(key: str, profile, y0: float, cz: float):
    """A closed profile of (radius, height) knots turned about the vertical axis through (0, cz) in ANGULAR_STEPS
    steps, the first at +X, raised by y0. Rejects a knot below the axis radius and neighbouring knots that are
    closer than MIN_EXTENT_MM."""
    for i, (r, h) in enumerate(profile):
        if r < MIN_RADIUS_MM - 1e-9:
            raise PartError(key, "profile", f"part {key}: a profile radius is {r:g} mm; it must be at least {MIN_RADIUS_MM:g} mm")
        r2, h2 = profile[(i + 1) % len(profile)]
        if math.hypot(r2 - r, h2 - h) < MIN_EXTENT_MM:
            raise PartError(key, "profile", f"part {key}: two neighbouring profile knots are {math.hypot(r2 - r, h2 - h):g} mm "
                                            f"apart; they must be at least {MIN_EXTENT_MM:g} mm apart")
    vertices, faces, count = [], [], len(profile)
    for step in range(ANGULAR_STEPS):
        angle = 2 * math.pi * step / ANGULAR_STEPS
        c, s = round(math.cos(angle), 15), round(math.sin(angle), 15)
        for r, h in profile:
            vertices.append((r * c, y0 + h, cz - r * s))
    for step in range(ANGULAR_STEPS):
        nxt = (step + 1) % ANGULAR_STEPS
        for k in range(count):
            k2 = (k + 1) % count
            faces.append((step * count + k, nxt * count + k, nxt * count + k2, step * count + k2))
    return vertices, faces
