<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# replace

replace exchanges a part that instantiate added for another placeable component at the same place, as one edit: {"request_id": ..., "expected_revision": ..., "assembly": <top-level object>, "part": <part to replace>, "component": <placeable class>, "name": <new name, not part>, "set": [{"param": ..., "value": ...}] (at most 8)}. The new part keeps the old offset; other values are carried where the new component has a public parameter of the same type, set overrides them, the rest are dropped (replacement.carried, set, dropped; replacement.bindings gives the new part's values as source text). The old part's identity ends; the new name has its own. Only a part in instantiate's form (key = name with - for _) that nothing else in the entry names, its own values included, is replaceable (else not_replaceable). A refusal changes nothing.

Operations: replace.
