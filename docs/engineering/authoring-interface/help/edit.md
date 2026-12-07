<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# edit

edit sets authored values: {"request_id": "your-unique-id", "expected_revision": <accepted_revision>, "set": [{"path": "‹object›.‹parameter›", "value": "‹value›"}]}. The path must name a parameter whose value is an authored literal; design lists each with its path and source. A value is source text: a length is a number and its unit in square brackets, 220[mm], never 220 mm (refused as literal_form). The result gives the outcome, the two revisions, the source changes and each changed part with its bounds in mm; detail: true adds the base revision, validation and GLB and sidecar handles. Use a new request_id for every new edit; send the same request again only to settle it.

Operations: edit.
