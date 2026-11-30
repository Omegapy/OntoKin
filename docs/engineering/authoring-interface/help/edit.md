<!-- Generated from ontokin/authoring/registry.py. -->

# edit

edit sets authored values: {"request_id": "your-unique-id", "expected_revision": <accepted_revision>, "set": [{"path": <inspection path of a parameter>, "value": <source text, e.g. 0.75[m]>}]}. The path must name a parameter whose value is an authored literal. The result gives the outcome, the accepted revision, the source changes, the changed parts (more with changes) and a GLB handle. Use a new request_id for every new edit; reuse one only to repeat the same edit safely.

Operations: changes, edit.
