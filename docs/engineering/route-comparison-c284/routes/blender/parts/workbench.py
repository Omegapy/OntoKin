"""The workbench's parts: one function for each part class. Each returns one Part with its mesh.

Lengths are in millimetres. Y is up, X runs along the workbench's length, Z along its depth; the origin is on
the floor at the workbench's centre, and the front is the +Z side. Every function takes a ``key``, the part's own
name in the design, which must be unique in the design, and the part's parameters. A value that would give a part
an extent below 0.1 mm in any direction raises PartError, which the build reports as its refusal.
"""
from __future__ import annotations

from common import Part, box, quad_prism, require_extent, require_side


def top(key: str, length: float, depth: float, thickness: float, elevation: float) -> Part:
    """The work surface: a box of the given length (X) and depth (Z), its underside at ``elevation``."""
    require_extent(key, length=length, depth=depth, thickness=thickness)
    mesh = box(-length / 2, length / 2, elevation, elevation + thickness, -depth / 2, depth / 2)
    return Part(key, "top", {"length": length, "depth": depth, "thickness": thickness, "elevation": elevation}, *mesh)


def leg(key: str, size: float, length: float, span_x: float, span_z: float, x_side: int, z_side: int) -> Part:
    """A square leg standing on the floor, ``size`` wide, ``length`` long, its axis at
    (x_side·span_x/2, z_side·span_z/2); x_side and z_side are -1 or +1."""
    require_extent(key, size=size, length=length)
    require_side(key, x_side=x_side, z_side=z_side)
    cx, cz = x_side * span_x / 2, z_side * span_z / 2
    mesh = box(cx - size / 2, cx + size / 2, 0.0, length, cz - size / 2, cz + size / 2)
    return Part(key, "leg", {"size": size, "length": length, "span_x": span_x, "span_z": span_z,
                             "x_side": x_side, "z_side": z_side}, *mesh)


def leg_tapered(key: str, size: float, length: float, span_x: float, span_z: float, x_side: int, z_side: int,
                foot: float = 40.0) -> Part:
    """A leg placed like ``leg`` that narrows toward the floor: ``size`` wide along X at its top and ``foot`` wide
    at the floor; along Z it is ``size`` deep throughout."""
    require_extent(key, size=size, length=length, foot=foot)
    require_side(key, x_side=x_side, z_side=z_side)
    cx, cz = x_side * span_x / 2, z_side * span_z / 2
    mesh = quad_prism(((cx - foot / 2, 0.0), (cx + foot / 2, 0.0), (cx + size / 2, length), (cx - size / 2, length)),
                      cz - size / 2, cz + size / 2)
    return Part(key, "leg-tapered", {"size": size, "length": length, "span_x": span_x, "span_z": span_z,
                                     "x_side": x_side, "z_side": z_side, "foot": foot}, *mesh)


def rail_long(key: str, run: float, height: float, thickness: float, top: float, span_z: float, z_side: int) -> Part:
    """A rail along X, ``run`` long, centred on X = 0, its upper face at ``top``, centred on Z = z_side·span_z/2."""
    require_extent(key, run=run, height=height, thickness=thickness)
    require_side(key, z_side=z_side)
    cz = z_side * span_z / 2
    mesh = box(-run / 2, run / 2, top - height, top, cz - thickness / 2, cz + thickness / 2)
    return Part(key, "rail-long", {"run": run, "height": height, "thickness": thickness, "top": top,
                                   "span_z": span_z, "z_side": z_side}, *mesh)


def rail_short(key: str, run: float, height: float, thickness: float, top: float, span_x: float, x_side: int) -> Part:
    """A rail along Z, ``run`` long, centred on Z = 0, its upper face at ``top``, centred on X = x_side·span_x/2."""
    require_extent(key, run=run, height=height, thickness=thickness)
    require_side(key, x_side=x_side)
    cx = x_side * span_x / 2
    mesh = box(cx - thickness / 2, cx + thickness / 2, top - height, top, -run / 2, run / 2)
    return Part(key, "rail-short", {"run": run, "height": height, "thickness": thickness, "top": top,
                                    "span_x": span_x, "x_side": x_side}, *mesh)


def shelf(key: str, length: float, depth: float, thickness: float, elevation: float) -> Part:
    """The lower shelf: a box of the given length (X) and depth (Z), its underside at ``elevation``."""
    require_extent(key, length=length, depth=depth, thickness=thickness)
    mesh = box(-length / 2, length / 2, elevation, elevation + thickness, -depth / 2, depth / 2)
    return Part(key, "shelf", {"length": length, "depth": depth, "thickness": thickness, "elevation": elevation}, *mesh)


MATERIAL = {"name": "wood", "base_color": (0.55, 0.40, 0.25, 1.0), "metallic": 0.0, "roughness": 0.6}
MATERIALS = {cls: MATERIAL for cls in ("top", "leg", "leg-tapered", "rail-long", "rail-short", "shelf")}
