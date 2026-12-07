<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# overview

ontokin.author/0.3 is an experimental, concise interface to one OntoKin project. Accepted .ok source is authoritative; every change names the revision it expects. Start with design (the whole design: the accepted revision, values, parts and their bounds) and components (what instantiate can place). An accepted change returns its revisions, source changes and changed parts with bounds; detail: true adds the base revision, validation and GLB and sidecar handles. An outcome that did not arrive is settled by sending the same request again with the same request_id: the recorded outcome returns and nothing is applied twice. Cancelling a running call cancels its change. preview renders images. Hosts and scripted clients can list every operation (serve --tools all): state, discover, changes, reconcile, cancel and artifact.

Operations: card, help.
