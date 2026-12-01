<!-- Generated from ontokin/authoring/registry.py by `python -m ontokin.authoring docs`. -->

# ontokin.author/0.2 (experimental)

One OntoKin project through ontokin.agent/0.2 (construction-0.1 or parametric-0.1, one for each project). Accepted source is authoritative; results are short; artifacts are handles.

| operation | state | purpose | required arguments |
| --- | --- | --- | --- |
| card | experimental | Read this card: the operations, their states and how to get help. | none |
| help | experimental | Read one help topic. | topic |
| state | experimental | The accepted revision, its part count and the states of its artifacts and preview. | none |
| discover | experimental | The source profile's catalog, filtered and paged. | none |
| inspect | experimental | Scoped inspection of the accepted (or a named) revision, paged. | fields, selector |
| edit | experimental | Set authored values against the accepted revision; returns a short edit result. | expected_revision, request_id, set |
| changes | experimental | The next page of an accepted edit's changed parts. | cursor, request_id |
| reconcile | experimental | The recorded outcome of a request_id, or its full diagnostics. | request_id |
| cancel | experimental | Ask the service to cancel a request_id. | request_id |
| artifact | experimental | A handle to the GLB or the semantic sidecar of a revision (no bytes). | kind |
| preview | experimental | Render a revision to a contact sheet of four views; the image is returned. | none |

Supported: Set authored literal values of construction-0.1 or parametric-0.1 occurrences; inspect and discover with the service's selectors, filters and cursors; GLB and semantic-sidecar handles; previews with the pinned Blender 5.2.5.

Limits: One project; one source profile for each project; edits replace authored literals only; 20 items per page; 16,384 bytes per result; 30 s per call and 180 s per render; the service's ordinary ceilings.

Known failures: The existing GLB export of a 100-part assembly passes the service's 30,000 ms ceiling on the reference Mac, so its GLB handle and its preview fail; edits and inspection still work. A part's whole values can pass the 16,384-byte result bound for parametric geometry; inspect one property's path instead. Parametric tessellation is charged per vertex and triangle of every instance to the 100,000-operation ceiling, so many curved instances can be refused (103 parts: about 291,834).

Help topics: artifacts, edit, inspect, limits, overview, parametric, preview, refusals. Call help with one topic.
