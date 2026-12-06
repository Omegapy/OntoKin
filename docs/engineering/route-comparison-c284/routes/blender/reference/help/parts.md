# parts

`route/parts.py` holds one function for each part class of the assembly, with its parameters, their units
(millimetres) and what each places. Read it with `read` and path `route/parts.py`. `route/common.py` holds the
shared mesh and validity helpers. A part rejects a value that would give it an extent below 0.1 mm, a profile radius
below 1 mm away from its axis, or neighbouring profile knots closer than 0.1 mm; the build then refuses the design.
