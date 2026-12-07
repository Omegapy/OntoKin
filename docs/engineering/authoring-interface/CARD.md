<!-- Generated from ontokin/authoring/registry.py by `python -m ontokin.authoring docs`. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# ontokin.author/0.3 (experimental)

One OntoKin project through ontokin.agent/0.2 (construction-0.1 or the experimental parametric-0.1, one for each project). Accepted source is authoritative; results are short; artifacts are handles.

| operation | state | purpose | required arguments |
| --- | --- | --- | --- |
| card | experimental | The listed operations, limits and help topics. | none |
| help | experimental | One help topic. | topic |
| design | experimental | The whole design: values, derived values, parts with bindings and bounds. | none |
| components | experimental | Placeable components: parameters, defaults, placement rule, and the request form of instantiate. | none |
| inspect | experimental | Scoped, paged inspection of a revision. | fields, selector |
| edit | experimental | Set authored values in one edit. | expected_revision, request_id, set |
| instantiate | experimental | Add one or several parts to an assembly in one edit; components gives the request form. | assembly, expected_revision, request_id |
| replace | experimental | Exchange an instantiated part for another component in one edit: name is new (not part); the old offset is kept (set takes no offset); values of the same name and type are carried. | assembly, component, expected_revision, name, part, request_id |
| preview | experimental | Render a revision, or a before/after pair, to four-view images. | none |

Supported: Edit authored literals; add (instantiate) and replace placeable parts; paged inspection (also fields ["parameters"]) and discovery; GLB and sidecar handles; previews and before/after pairs (compare_with) in the pinned Blender 5.2.5.

Limits: One project and one source profile; edits replace authored literals; pages of whole items fitted to 16,384 bytes per result (at most 20 items); 30 s per call, 180 s per render; the service's ordinary ceilings.

Known failures: The animated 100-part rack's GLB export passes the 30,000 ms ceiling (stage 4). A parametric part's whole values can pass the result bound; inspect one property's path. Smooth knots can overshoot (the curved panel: about 14 mm). Large curved scenes can exceed the tessellation budget.

Help topics: artifacts, construction, design, edit, inspect, limits, materials, overview, parametric, preview, refusals, replace. Call help with one topic.
