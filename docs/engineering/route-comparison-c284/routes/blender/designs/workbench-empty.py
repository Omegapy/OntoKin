"""The workbench design: its named dimensions, the values derived from them, and its parts.

Lengths are in millimetres. Y is up, X runs along the workbench's length, Z along its depth; the origin
is on the floor at the workbench's centre, and the front is the +Z side. The build makes one part for
each entry of PARTS; the part functions and their parameters are in route/parts.py.
"""
from parts import leg, leg_tapered, rail_long, rail_short, shelf, top

# Named dimensions
length = 1600
depth = 700
height = 900
top_thickness = 40
leg_size = 60
inset = 50
rail_height = 80
rail_thickness = 25
shelf_height = 150
shelf_thickness = 20

# Derived values
leg_length = height - top_thickness
span_x = length - 2 * inset - leg_size
span_z = depth - 2 * inset - leg_size
inner_x = span_x - leg_size
inner_z = span_z - leg_size

# The parts: one call of a part function for each part, with its key and its values
PARTS = [
]
