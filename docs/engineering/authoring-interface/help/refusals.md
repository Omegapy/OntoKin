<!-- Generated from ontokin/authoring/registry.py. -->

# refusals

A refused edit leaves the accepted revision and its artifacts unchanged and names that revision: stale_revision means another edit was accepted first (inspect again and edit against accepted_revision); invalid_candidate means the new source is not valid (read the diagnostics). outcome unknown means the answer did not arrive in time: the edit may or may not have committed; call reconcile with the same request_id before doing anything else. cancel asks the service to stop a request.

Operations: cancel, reconcile.
