"""The lamp post's parts: one function for each part class. Each returns one Part with its mesh.

Lengths are in millimetres. Y is up, the pole stands on the Y axis, the crossbar runs along Z, and the origin is
on the floor at the pole's axis. Solids of revolution turn a closed profile of straight segments, given as
(radius, height) knots, about a vertical axis in 48 equal angular steps, the first at +X; the knots at radius 1 mm
lie on the axis side. Every function takes a ``key``, the part's own name in the design, which must be unique in the
design, and the part's parameters. A value that would give a part a profile radius below 1 mm away from the axis,
knots closer than 0.1 mm, or an extent below 0.1 mm raises PartError, which the build reports as its refusal.
"""
from __future__ import annotations

from common import Part, box, require_extent, require_side, revolve

AXIS_MM = 1.0


def base(key: str, radius: float, height: float) -> Part:
    """The base on the floor: a solid of revolution of the given outer radius and height, narrowing to
    0.7·radius at its top."""
    require_extent(key, radius=radius, height=height)
    mesh = revolve(key, ((AXIS_MM, 0.0), (radius, 0.0), (0.7 * radius, height), (AXIS_MM, height)), 0.0, 0.0)
    return Part(key, "base", {"radius": radius, "height": height}, *mesh)


def pole(key: str, radius: float, length: float, elevation: float) -> Part:
    """The vertical pole: a cylinder of the given radius and length, its foot at ``elevation``."""
    require_extent(key, radius=radius, length=length)
    mesh = revolve(key, ((AXIS_MM, 0.0), (radius, 0.0), (radius, length), (AXIS_MM, length)), elevation, 0.0)
    return Part(key, "pole", {"radius": radius, "length": length, "elevation": elevation}, *mesh)


def crossbar(key: str, length: float, size: float, elevation: float) -> Part:
    """The crossbar: a square bar ``size`` wide along Z, ``length`` long, centred on the pole, its underside at
    ``elevation``."""
    require_extent(key, length=length, size=size)
    mesh = box(-size / 2, size / 2, elevation, elevation + size, -length / 2, length / 2)
    return Part(key, "crossbar", {"length": length, "size": size, "elevation": elevation}, *mesh)


def lantern(key: str, radius: float, height: float, mount: float, station: float, side: int) -> Part:
    """A lantern standing on the crossbar: its underside at ``mount``, its axis at Z = side·station (side -1, 0 or +1);
    a rim of 0.6·radius at its foot, the full radius between 0.2 and 0.8 of its height, a cap of 0.5·radius."""
    require_extent(key, radius=radius, height=height)
    require_side(key, allow_zero=True, side=side)
    profile = ((AXIS_MM, 0.0), (0.6 * radius, 0.0), (radius, 0.2 * height), (radius, 0.8 * height),
               (0.5 * radius, height), (AXIS_MM, height))
    mesh = revolve(key, profile, mount, side * station)
    return Part(key, "lantern", {"radius": radius, "height": height, "mount": mount, "station": station, "side": side},
                *mesh)


def lantern_cone(key: str, radius: float, height: float, mount: float, station: float, side: int) -> Part:
    """A conical lantern of the same mounting as ``lantern``: a rim of 0.5·radius at its foot, widening to the full
    radius at 0.7 of its height, then closing to the axis at its top."""
    require_extent(key, radius=radius, height=height)
    require_side(key, allow_zero=True, side=side)
    profile = ((AXIS_MM, 0.0), (0.5 * radius, 0.0), (radius, 0.7 * height), (AXIS_MM, height))
    mesh = revolve(key, profile, mount, side * station)
    return Part(key, "lantern-cone", {"radius": radius, "height": height, "mount": mount, "station": station,
                                      "side": side}, *mesh)


DARK = {"name": "dark-grey", "base_color": (0.15, 0.17, 0.20, 1.0), "metallic": 0.3, "roughness": 0.5}
WHITE = {"name": "warm-white", "base_color": (0.95, 0.93, 0.85, 1.0), "metallic": 0.0, "roughness": 0.3}
MATERIALS = {"base": DARK, "pole": DARK, "crossbar": DARK, "lantern": WHITE, "lantern-cone": WHITE}
