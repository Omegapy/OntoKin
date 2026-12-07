<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# construction

instantiate adds parts to an assembly as one edit: {"request_id", "expected_revision", "assembly": "‹object›", "parts": [{"component": "‹Component›", "name", "offset", "set"}] (1 to 16)}, or one part with component, name, offset and set at the top. offset is [x, y, z] in metres or a source expression; a set value is source text (at most 8 per part). Either may name a parameter of the assembly's object, "<object>.<parameter>", so the part follows its edits. A component is placeable when it is a public class of the entry with parent_frame (FrameRef) and offset (Vec3<Length>); components lists them with their placement rule. Each new part is "<assembly>.<name>" with its own identity. One invalid part (a duplicate name, a component that is not placeable, a wrong unit, invalid geometry) refuses the whole request, names the part and changes nothing.

Operations: instantiate.
