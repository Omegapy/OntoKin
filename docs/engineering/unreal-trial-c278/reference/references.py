"""Reference calculations of the C278 trial (REQ-012, TASK-013).

Pure Python and OntoKin-side only; nothing here runs inside the Unreal editor (REQ-009) and
nothing here is ever entered as captured motion (REQ-017). Units: m, kg, s, rad; source frames.
"""
from __future__ import annotations

import bisect
import math
from dataclasses import dataclass


# -- falling box ---------------------------------------------------------------------------------
def free_fall_height(y0: float, v0: float, g: float, t: float) -> float:
    """Closed-form height under constant gravity of magnitude g (> 0), pointing down -Y."""
    return y0 + v0 * t - 0.5 * g * t * t


def free_fall_tolerance(g: float, dt: float, t: float, base: float = 0.001) -> float:
    """Bound of REFERENCE-AND-TOLERANCES.md: first-order stepping error 1/2 g dt t plus 1 mm."""
    return 0.5 * abs(g) * dt * t + base


def contact_time(drop: float, g: float) -> float:
    """Time at which a body released at rest falls the distance ``drop``."""
    return math.sqrt(2.0 * drop / g)


# -- pendulum ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class CompoundPendulum:
    """A rigid body about a fixed hinge: I_h theta'' = -m g d sin(theta)."""
    mass: float          # kg
    inertia_cm: float    # kg m^2, about the center of mass, about the hinge axis direction
    distance: float      # m, hinge to center of mass
    gravity: float       # m/s^2, magnitude

    @property
    def inertia_hinge(self) -> float:
        return self.inertia_cm + self.mass * self.distance ** 2

    @property
    def omega0(self) -> float:
        return math.sqrt(self.mass * self.gravity * self.distance / self.inertia_hinge)

    def small_angle_period(self) -> float:
        return 2.0 * math.pi / self.omega0

    def acceleration(self, theta: float) -> float:
        return -self.omega0 ** 2 * math.sin(theta)

    def energy(self, theta: float, omega: float) -> float:
        """Kinetic plus potential energy, zero potential at the lowest position."""
        return 0.5 * self.inertia_hinge * omega ** 2 + self.mass * self.gravity * self.distance * (1.0 - math.cos(theta))

    def integrate(self, theta0: float, omega0: float, t_end: float, h: float = 1e-4) -> "Trajectory":
        """Fourth-order Runge-Kutta on a fixed grid of step h."""
        n = int(round(t_end / h))
        ts, th, om = [0.0], [theta0], [omega0]
        theta, omega = theta0, omega0
        a = self.acceleration
        for i in range(n):
            k1t, k1o = omega, a(theta)
            k2t, k2o = omega + 0.5 * h * k1o, a(theta + 0.5 * h * k1t)
            k3t, k3o = omega + 0.5 * h * k2o, a(theta + 0.5 * h * k2t)
            k4t, k4o = omega + h * k3o, a(theta + h * k3t)
            theta += h / 6.0 * (k1t + 2 * k2t + 2 * k3t + k4t)
            omega += h / 6.0 * (k1o + 2 * k2o + 2 * k3o + k4o)
            ts.append((i + 1) * h)
            th.append(theta)
            om.append(omega)
        return Trajectory(ts, th, om)


@dataclass(frozen=True)
class Trajectory:
    t: list
    theta: list
    omega: list

    def theta_at(self, t: float) -> float:
        """Linear interpolation on the fine grid (error ~ theta'' h^2 / 8, about 3e-8 rad here)."""
        if t <= self.t[0]:
            return self.theta[0]
        if t >= self.t[-1]:
            return self.theta[-1]
        i = bisect.bisect_right(self.t, t) - 1
        t0, t1 = self.t[i], self.t[i + 1]
        w = (t - t0) / (t1 - t0)
        return self.theta[i] * (1 - w) + self.theta[i + 1] * w


def zero_crossings(ts: list, values: list) -> list:
    """Times at which the series crosses zero in either direction, by linear interpolation."""
    out = []
    for i in range(len(ts) - 1):
        a, b = values[i], values[i + 1]
        if (a < 0.0 <= b) or (a > 0.0 >= b):
            out.append(ts[i] + (ts[i + 1] - ts[i]) * (-a) / (b - a))
    return out


def mean_period(ts: list, values: list, crossings: int = 5) -> float | None:
    """Twice the mean interval between the first ``crossings`` zero crossings in either direction.

    Five crossings span four half periods, which is two periods; for the trial's pendulum they fall
    at T/4 to 9T/4, about 0.32 s to 2.9 s, inside the case's 3.0 s.
    """
    z = zero_crossings(ts, values)
    if len(z) < crossings:
        return None
    return 2.0 * (z[crossings - 1] - z[0]) / (crossings - 1)


def pendulum_from_declaration(declaration: dict, sidecar: dict) -> tuple[CompoundPendulum, float, float]:
    """Build the reference from the committed declaration and the sidecar (no other source).

    Returns the pendulum, the initial angle and the initial angular velocity.
    """
    values = declaration["values"]

    def trial(part, name):
        for v in values:
            if v.get("part") == part and v["value"].startswith(name):
                return v["declared"]
        raise KeyError((part, name))

    mass = trial("pendulum.bar", "mass")
    inertia = trial("pendulum.bar", "principal inertia")
    com = trial("pendulum.bar", "center of mass")
    joint = next(j for j in sidecar["joints"] if j["path"] == "pendulum.swing")
    site = next(s for s in sidecar["sites"] if s["path"] == joint["child_site"])
    axis = joint["axis_in_parent_site"]
    if [abs(a) for a in axis] != [0.0, 0.0, 1.0]:
        raise ValueError("the reference assumes a hinge about the site's Z axis")
    distance = math.dist(site["pose"]["position_m"], com)
    gravity = math.hypot(*sidecar["scene"]["gravity_m_per_s2"])
    omega = trial("pendulum.bar", "initial angular velocity")["angular"][2]
    return CompoundPendulum(mass, inertia[2], distance, gravity), joint["initial_rad"], omega
