# The concise authoring interface (experimental)

`ontokin.author/0.2` lets an AI model's client inspect one OntoKin project, set authored values,
add a placeable component as a new part of an assembly (`instantiate`), exchange such a part for
another component at the same place (`replace`), read small results, fetch artifacts by handle and
look at a rendered preview, or at two revisions side by side under one camera. It is
**experimental**: integrated development, not a release. It serves construction-0.1 source
through the existing `ontokin.agent/0.2` service and its store, delivering `ontokin.glb/0.2`
with the semantic sidecar, and, since C277, sources of the experimental curved-geometry profile
[parametric-0.1](../engineering/parametric-geometry/SPECIFICATION.md) through the same envelope,
delivering `ontokin.parametric-glb/0.1` with the sidecar `ontokin.semantic-export/0.2`. Why it
exists: the [direction of 2026-11-30](../engineering/direction-20261130/DECISION.md).

- What it does, every bound and every error: [SPECIFICATION](../engineering/authoring-interface/SPECIFICATION.md).
- The card a model reads first: [CARD](../engineering/authoring-interface/CARD.md).

## Start it

Run these from the root of a checkout whose `.venv` is ready (`tools/doctor_local.py`). The
store and the outputs go to a directory outside the checkout.

```bash
DEMO="${TMPDIR:-/tmp}/ontokin-author-demo"
```

Create a project from a bundle. This is a host command; the interface itself edits, it does not
create.

```bash
.venv/bin/python -m ontokin.authoring create --store "$DEMO/store" --project rack --outputs "$DEMO/outputs" --bundle docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json
```

Check the adapter as a client would (no model, no effect):

```bash
.venv/bin/python -m ontokin.authoring smoke --store "$DEMO/store" --project rack --outputs "$DEMO/outputs"
```

It prints the agreed protocol version `2025-11-25`, the thirteen tools and the accepted revision.

Print the card:

```bash
.venv/bin/python -m ontokin.authoring card
```

## Connect a client

The adapter speaks the Model Context Protocol over standard input and output. A client starts
it with a command line like this one; give previews the pinned Blender 5.2.5 executable, which
lies beside the clone (`../OntoKin-local/tools/blender-5.2.5-macos-arm64/`):

```json
{"mcpServers": {"ontokin-author": {"command": "<checkout>/.venv/bin/python",
  "args": ["-B", "-m", "ontokin.authoring", "serve", "--store", "<store>", "--project", "rack",
           "--outputs", "<outputs>", "--blender", "<Blender.app>/Contents/MacOS/Blender"],
  "cwd": "<checkout>"}}}
```

Without `--blender`, `preview` answers `renderer_unavailable` and everything else works. The
adapter writes its log to standard error, and to a file with `--log FILE`.

## Three narrower requests (C282)

- `inspect` with `fields: ["parameters"]` (alone or with `"identity"`) lists each selected object's
  parameters, inherited ones included (also from a package's base classes): name, type, value, unit,
  origin, source text, whether `edit` can set it, and what it depends on, without evaluated geometry.
  Use it where `["values"]` of a whole part would pass the 16,384-byte result bound.
- `replace` exchanges a part that `instantiate` added (for example `housing.dial`) for another
  placeable component under a new name, as one edit: the old part's key ends, the offset stays, values
  of the same parameter and type are carried, and the result lists what was carried, set and dropped.
  `help` with topic `replace` gives its arguments.
- `preview` with `compare_with: <an earlier revision>` renders that revision and `revision` (by default
  the accepted one) under one camera fitted to both; the adapter returns the two sheets, the earlier
  first. The project's stored framing is not used or changed.

## Limits

One project and one source profile for each project (construction-0.1 or parametric-0.1); edits replace
authored literals only; a preview is a picture for inspection, not a destination qualification
or evidence about normals; no comparative advantage is claimed. The specification lists the
known limits and the scope's report lists what was observed.
