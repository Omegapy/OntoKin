"""The lamp post design: its named dimensions, the values derived from them, and its parts.

Lengths are in millimetres. Y is up, the pole stands on the Y axis, the crossbar runs along Z, and the
origin is on the floor at the pole's axis. The build makes one part for each entry of PARTS; the part
functions and their parameters are in route/parts.py.
"""
from parts import base, crossbar, lantern, lantern_cone, pole

# Named dimensions
pole_height = 3000
crossbar_length = 1200
pole_radius = 50
lantern_radius = 90
base_radius = 180
base_height = 120
crossbar_size = 60
lantern_height = 220
lantern_margin = 100

# Derived values
crossbar_elevation = base_height + pole_height
mount = crossbar_elevation + crossbar_size
station = crossbar_length / 2 - lantern_margin

# The parts: one call of a part function for each part, with its key and its values
PARTS = [
    base("base", radius=base_radius, height=base_height),
    pole("pole", radius=pole_radius, length=pole_height, elevation=base_height),
    crossbar("crossbar", length=crossbar_length, size=crossbar_size, elevation=crossbar_elevation),
    lantern("lantern_minus_z", radius=lantern_radius, height=lantern_height, mount=mount, station=station, side=-1),
    lantern("lantern_middle", radius=lantern_radius, height=lantern_height, mount=mount, station=station, side=0),
    lantern("lantern_plus_z", radius=lantern_radius, height=lantern_height, mount=mount, station=station, side=1),
]
