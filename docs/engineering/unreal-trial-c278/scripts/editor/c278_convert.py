"""Declared conversion between source frames and the engine (pure Python; no `unreal` import).

Used inside the Unreal editor by the C278 editor scripts and tested outside it
(test_convert.py). Source: right-handed, +Y up, meters, quaternions (w, x, y, z).
Engine: left-handed, +Z up, centimeters, quaternions (x, y, z, w).
C: p_engine = 100 P p_source with P swapping the second and third axes; R_engine = P R P;
(w, x, y, z) -> (x, y, z, w) = (-x, -z, -y, w). See REFERENCE-AND-TOLERANCES.md.
"""
from __future__ import annotations

import math

CM_PER_M = 100.0


def position_to_engine(p_m):
    x, y, z = p_m
    return (CM_PER_M * x, CM_PER_M * z, CM_PER_M * y)


def position_from_engine(p_cm):
    x, y, z = p_cm
    return (x / CM_PER_M, z / CM_PER_M, y / CM_PER_M)


def direction_to_engine(v):
    x, y, z = v
    return (x, z, y)


def size_to_engine(size_m):
    """Box full extents along the source axes -> along the engine axes, in cm."""
    a, b, c = size_m
    return (CM_PER_M * a, CM_PER_M * c, CM_PER_M * b)


def quat_wxyz_to_engine_xyzw(q):
    w, x, y, z = q
    return (-x, -z, -y, w)


def quat_xyzw_source_to_engine_xyzw(q):
    x, y, z, w = q
    return (-x, -z, -y, w)


def quat_engine_xyzw_to_source_wxyz(q):
    x, y, z, w = q
    return (w, -x, -z, -y)


def gravity_z_to_engine(gravity_m_per_s2):
    """The source's gravity vector must point along -Y; the engine's GlobalGravityZ in cm/s^2."""
    gx, gy, gz = gravity_m_per_s2
    if abs(gx) > 1e-12 or abs(gz) > 1e-12 or gy > 0:
        raise ValueError("the trial maps only a gravity along -Y")
    return CM_PER_M * gy


def inertia_to_engine(principal_kg_m2):
    """Principal inertia along the source axes -> along the engine axes, in kg cm^2."""
    ixx, iyy, izz = principal_kg_m2
    return (ixx * 1e4, izz * 1e4, iyy * 1e4)


def quat_xyzw_rotate(q, v):
    x, y, z, w = q
    # v' = q v q*
    tx, ty, tz = 2 * (y * v[2] - z * v[1]), 2 * (z * v[0] - x * v[2]), 2 * (x * v[1] - y * v[0])
    return (v[0] + w * tx + (y * tz - z * ty), v[1] + w * ty + (z * tx - x * tz), v[2] + w * tz + (x * ty - y * tx))


def degrees(rad):
    return rad * 180.0 / math.pi
