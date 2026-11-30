<!-- Generated from ontokin/authoring/registry.py. -->

# artifacts

artifact returns a handle {kind, uri, path, revision, sha256, media_type, bytes, state}. state is ready, not_ready, failed or stale. Read the bytes from path if you share the filesystem, otherwise read uri as a resource.

Operations: artifact.
