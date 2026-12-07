<!-- Generated from ontokin/authoring/registry.py. -->

# design

design returns the design in one answer: the project, its revision and accepted revision, the profile and parts_total; each top-level object with its class, its values ({name, path, source, editable}: source is the text as written, path is what edit takes, editable is true for the object's own initializer) and its derived values ({name, source, value}: the expression and its evaluated value, a length as N[mm]); and each part with its path, component, bindings (its initializers as source text) and bounds: [min x, min y, min z, max x, max y, max z] in mm in the scene's frame (Y up), from the revision's own GLB. bounds.state not_ready means the GLB was not ready; no part then carries bounds. A long answer gives a first page of parts and next_cursor; send the same arguments with cursor for the rest. detail: true adds the GLB and sidecar handles. revision: an earlier revision. components lists the components that instantiate can place: each with its params ({name, type, default} as source text), its derived members and placement: the offset expression of its follow member, by which it places itself from offset and its other parameters (null, with placement_note, when it has none or several).

Operations: components, design.
