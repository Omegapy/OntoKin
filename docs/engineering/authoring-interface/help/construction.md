<!-- Generated from ontokin/authoring/registry.py. -->

# construction

instantiate adds one placeable component as a new part of an assembly, as one edit: {"request_id": ..., "expected_revision": ..., "assembly": <a top-level object, e.g. "housing">, "component": <a class of the project, e.g. "Bezel">, "name": <new part name, e.g. "dial">, "offset": [x, y, z] in metres from the assembly's frame, "set": [{"param": ..., "value": <source text>}] (at most 8)}. A placeable component is a public class of the project's entry with parameters parent_frame (FrameRef) and offset (Vec3<Length>); the assembly's class must be in the entry and have one object. The new part is "<assembly>.<name>" with its own identity; then inspect and edit it like any part. A duplicate name, another kind, a stale revision or an invalid candidate is refused and changes nothing. Afterwards edit the new part's offset and the values set with instantiate; its other parameters keep their class defaults.

Operations: instantiate.
