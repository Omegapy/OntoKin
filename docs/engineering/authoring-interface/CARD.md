<!-- Generated from ontokin/authoring/registry.py by `python -m ontokin.authoring docs`. -->

# ontokin.author/0.2 (experimental)

One OntoKin project through ontokin.agent/0.2 (construction-0.1 or the experimental parametric-0.1, one for each project). Accepted source is authoritative; results are short; artifacts are handles.

| operation | state | purpose | required arguments |
| --- | --- | --- | --- |
| card | experimental | Read this card: the operations, their states and how to get help. | none |
| help | experimental | Read one help topic. | topic |
| state | experimental | The accepted revision, its part count and the states of its artifacts and preview. | none |
| discover | experimental | The source profile's catalog, filtered and paged. | none |
| inspect | experimental | Scoped inspection of the accepted (or a named) revision, paged. | fields, selector |
| edit | experimental | Set authored values against the accepted revision; returns a short edit result. | expected_revision, request_id, set |
| instantiate | experimental | Add one placeable part to an assembly; returns an edit result. | assembly, component, expected_revision, name, offset, request_id |
| changes | experimental | The next page of an accepted edit's changed parts. | cursor, request_id |
| reconcile | experimental | The recorded outcome of a request_id, or its full diagnostics. | request_id |
| cancel | experimental | Ask the service to cancel a request_id. | request_id |
| artifact | experimental | A handle to the GLB or the semantic sidecar of a revision (no bytes). | kind |
| preview | experimental | Render a revision to a contact sheet of four views; the image is returned. | none |

Supported: Edit authored literals; add placeable parts (instantiate); scoped inspection and discovery with the service's selectors and cursors; GLB and sidecar handles; previews in the pinned Blender 5.2.5.

Limits: One project and one source profile; edits replace authored literals; 20 items per page; 16,384 bytes per result; 30 s per call, 180 s per render; the service's ordinary ceilings.

Known failures: The animated 100-part rack's GLB export passes the 30,000 ms ceiling, so its GLB and preview fail (an owned limitation for stage 4); edits and inspection work. A parametric part's whole values can pass the result bound; inspect one property's path. Smooth knots can overshoot beside level ones (the curved panel: about 14 mm). Many distinct curved recipes can pass the tessellation budget.

Help topics: artifacts, construction, edit, inspect, limits, materials, overview, parametric, preview, refusals. Call help with one topic.
