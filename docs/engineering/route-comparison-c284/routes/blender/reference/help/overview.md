# overview

The design is `assembly.py`. It imports the part functions from `route/parts.py`, defines the assembly's named
dimensions and the values derived from them as Python variables (millimetres), and lists the parts in `PARTS`: one
call of a part function for each part, with the part's key (its own name, unique in the design) and its values.
A part whose values are bound to the named dimensions and derived values follows them when they change.

Work on the working copy with `read`, `edit` or `write`; check it with `build`; look at it with `preview`; make it the
accepted design with `submit`. Your result is the accepted design when you stop.
