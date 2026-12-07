<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# design

design gives the whole design: each top-level object's values {name, path, source, editable} (edit takes path and a source in the same form) and derived values {name, source, value}, and each part's path, component, bindings (source text) and bounds [min x, min y, min z, max x, max y, max z] in mm, Y up, from the revision's GLB (bounds.state not_ready: none given). A long answer gives next_cursor: call again with the same arguments and cursor. detail: true adds GLB and sidecar handles. components lists what instantiate can place: params {name, type, default} and placement, the expression by which the component places itself from offset and its other params (null with placement_note when it has no single follow member).

Operations: components, design.
