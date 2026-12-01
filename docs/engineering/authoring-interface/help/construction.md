<!-- Generated from ontokin/authoring/registry.py. -->

# construction

instantiate adds one placeable component as a new part of an assembly, as one edit: {"request_id": ..., "expected_revision": ..., "assembly": <a top-level object>, "component": <a class of the project>, "name": <new part name>, "offset": [x, y, z] in metres from the assembly's frame, "set": [{"param": ..., "value": <source text>}] (at most 8)}. A placeable component is a public class of the project's entry with parameters parent_frame (FrameRef) and offset (Vec3<Length>); the assembly's class is in the entry with one object. The new part is "<assembly>.<name>" with its own identity; inspect and edit it like any part. A value may name a parameter of the assembly's object, "<object>.<parameter>", so the part follows its edits. A duplicate name, another kind, a stale revision or an invalid candidate is refused and changes nothing. The part's other parameters keep their class defaults.

Operations: instantiate.
