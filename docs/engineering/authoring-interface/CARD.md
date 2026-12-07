<!-- Generated from ontokin/authoring/registry.py by `python -m ontokin.authoring docs`. -->

# ontokin.author/0.3 (experimental)

One OntoKin project through ontokin.agent/0.2 (construction-0.1 or the experimental parametric-0.1, one for each project). Accepted source is authoritative; results are short; artifacts are handles.

| operation | state | purpose | required arguments |
| --- | --- | --- | --- |
| card | experimental | This card: the operations, their states and help. | none |
| help | experimental | Read one help topic. | topic |
| design | experimental | The design in one answer: objects, values, derived values, parts with bounds. | none |
| components | experimental | The placeable components: parameters, defaults and placement rule. | none |
| inspect | experimental | Scoped, paged inspection of a revision. | fields, selector |
| edit | experimental | Set authored values; returns a short edit result. | expected_revision, request_id, set |
| instantiate | experimental | Add one placeable part to an assembly; returns an edit result. | assembly, component, expected_revision, name, offset, request_id |
| replace | experimental | Exchange an instantiated part for another component; returns an edit result. | assembly, component, expected_revision, name, part, request_id |
| preview | experimental | Render a revision (or a before/after pair) to four-view sheets; images are returned. | none |

Supported: Edit authored literals; add (instantiate) and replace placeable parts; paged inspection (also fields ["parameters"]) and discovery; GLB and sidecar handles; previews and before/after pairs (compare_with) in the pinned Blender 5.2.5.

Limits: One project and one source profile; edits replace authored literals; 20 items per page; 16,384 bytes per result; 30 s per call, 180 s per render; the service's ordinary ceilings.

Known failures: The animated 100-part rack's GLB export passes the 30,000 ms ceiling (stage 4). A parametric part's whole values can pass the result bound; inspect one property's path. Smooth knots can overshoot (the curved panel: about 14 mm). Large curved scenes can exceed the tessellation budget.

Help topics: artifacts, construction, design, edit, inspect, limits, materials, overview, parametric, preview, refusals, replace. Call help with one topic.
