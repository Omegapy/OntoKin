# Second object: a wall cabinet (C276)

A small new assembly, not a variant of the keyed rack: a cabinet body, two shelves as keyed parts,
a door on a hinge joint, a knob and one authored action that opens the door. It uses only the
kinds of construct that the keyed rack's modules use (box and sphere geometry, sites, keyed parts
with a follow mounting, a hinge joint and a method that returns a tween), in one construction-0.1
module with no import.

It was written after the focused tests of the concise interface, the adapter and the render path
had passed on the keyed rack, and none of those tests was developed against it (C276, REQ-029). It
is prepared as source; the interface edits it but does not create it. The bundle `bundle.json`
carries `main.ok` unchanged. It is meant to be reused as the non-car generalization case of later
stages.
