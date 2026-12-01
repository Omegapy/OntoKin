# Concise authoring interface `ontokin.author/0.2`

**State: experimental.** Delivered by C276 as `ontokin.author/0.1` and extended by C277 to
`ontokin.author/0.2` (the changes are listed at the end), as integrated development under
OK-ENG-009, not as a release. Decision: [direction of 2026-11-30](../direction-20261130/DECISION.md),
stages 1 and 2.
Entry document: [authoring-interface.md](../../user-guide/authoring-interface.md). Card and help
topics are generated from the registry: [CARD.md](CARD.md) and the files in `help/`.

## Identity and what it serves

- Identifier and version: **`ontokin.author/0.2`**, distinct from the 22 historical routes
  `ontokin.agent/0.1` to `ontokin.agent/0.22`. It is entered only by a client that names it:
  the module `python -m ontokin.authoring` or the MCP adapter it starts. A request that names a
  historical route is answered by that route exactly as before; the command line default stays
  `ontokin.agent/0.1`.
- It is a wrapper around the existing program service bound to **`ontokin.agent/0.2`**. A project
  serves one source profile, read from its entry's header:
  - **construction-0.1**: the service's own binding, the existing program store, GLB contract
    **`ontokin.glb/0.2`** and the semantic sidecar built with the product's own
    `build_semantic_manifest`;
  - **parametric-0.1** (C277): the service's parametric binding (`ontokin/parametric/service.py`)
    with the same envelope, store schema, request identities and revision checks, GLB contract
    **`ontokin.parametric-glb/0.1`** and sidecar **`ontokin.semantic-export/0.2`**
    ([parametric geometry](../parametric-geometry/SPECIFICATION.md)).

  It adds no `ontokin.agent/0.N` route and no store schema. `state` and `card` name the
  project's profile and destination.
- Request identities, revision checks, receipts, `status` and `cancel` are the service's own.
  The interface keeps no second store of request identities.
- Code identity: `interface_code_sha256`, a SHA-256 over the names and bytes of the Python
  files of `ontokin/authoring/`, reported by `card` and `state` beside the service's own
  implementation identity. C277 changed that identity by two gated blocks in shared modules
  ([entry boundary](../parametric-geometry/ENTRY-BOUNDARY.md)); the interface itself changes none.
- Ceilings: every service request runs under the service's host policy, ordinarily **100,000
  operations and 30,000 ms**. An optional `budgets` object may lower them; it can never raise
  them.

## Declared bounds

Each bound is fixed here before the test that checks it.

| Bound | Value |
| --- | --- |
| Request message (one JSON-RPC line) | 262,144 bytes |
| Text of one tool result (serialized JSON of its structured result) | 16,384 bytes |
| Routine one-object edit result (engineering acceptance target, RH) | 2,048 bytes |
| Entries in one page of a change list, of discovery items and of inspection items | 20 |
| Entries in one page of diagnostics | 20 |
| Diagnostics carried in an edit result before the handle is used | 3 |
| `set` entries in one edit | 20 |
| `request_id` | 1 to 120 characters of `A-Z a-z 0-9 . _ : -` |
| Time limit of a tool call that renders nothing | 30 s |
| Wait for the GLB inside an accepted edit (the export then continues; see below) | 10 s |
| Time limit of a render | 180 s |
| Compact preview | 1,024 by 768 pixels, at most 524,288 bytes (PNG) |
| Larger preview | 2,048 by 1,536 pixels, written to disk only |
| Import check tolerance (render path) | 0.000001 m |
| Normal check of the import (render path) | 0.1 degrees, by face and corner correspondence; enforced for `ontokin.parametric-glb/0.1` |

## Operations

Every call is a JSON object of arguments; every result is one JSON object with the field
`interface: "ontokin.author/0.1"` and the field `operation`. No result is cut in the middle: a
result that would exceed the text bound is replaced by the error `result_too_large`.

| Operation | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `card` | The short card: operations, states, how to get help | none | none |
| `help` | One help topic | `topic` | none |
| `state` | The accepted revision, part count, artifact and preview states | none | none |
| `discover` | The source profile's catalog, filtered and paged | none | `filter`, `limit`, `cursor` |
| `inspect` | Scoped inspection of a revision, paged | `selector`, `fields` | `revision`, `limit`, `cursor` |
| `edit` | Set authored values; returns the concise edit result | `request_id`, `expected_revision`, `set` | `budgets` |
| `instantiate` | Add one placeable component as a new part of an assembly; returns the concise edit result | `request_id`, `expected_revision`, `assembly`, `component`, `name`, `offset` | `set` |
| `changes` | The next page of an accepted edit's changed parts | `request_id`, `cursor` | none |
| `reconcile` | The outcome of a request identity, or its full diagnostics | `request_id` | `view`, `cursor` |
| `cancel` | Ask the service to cancel a request identity | `request_id` | none |
| `artifact` | A handle to the GLB or the semantic sidecar of a revision | `kind` | `revision` |
| `preview` | Render a revision to a contact sheet of four views | none | `revision`, `fresh_framing` |

`selector` and `fields` are those of the service's `inspect` (selector keys `element_id`,
`kind`, `path`, `class_name`, `role`, `relation`, `source_id`; field groups such as `identity`,
`source`, `values`). `filter` is the service's discovery filter (a string or an object with
`kind`, `name`, `capability`). `revision` defaults to the accepted revision. `limit` is 1 to 20.

### The edit and its result

`set` is a list of `{"path": P, "value": V}`. `P` names one authored parameter as the service's
inspection names it, for example `first.fingers["middle"].length`; `V` is the replacement source
text, for example `0.75[m]`. For each entry the interface inspects `P` at `expected_revision`
through the service, finds the authored literal that initializes it (`values.*.origin` with
category `authored`), and builds the byte patch that `ontokin.agent/0.2` accepts. It submits one
service `edit` at level `evaluated` under the client's `request_id`. When the edit is accepted
it computes the changed parts by comparing the evaluated objects of the base revision (validated
under the identity `REQUEST_ID#base`) and the accepted revision, and it exports the GLB through
the service's `export` under the identity `export:` followed by the first 40 hexadecimal digits
of the revision. It waits at most 10 s for that export; when the export is slower (the existing
exporter takes about 5 s for the 18-part rack and more than 30 s for 100 parts on the owner's
Mac), the GLB handle says `not_ready` and the export continues, and `artifact` and `preview`
wait on the same service request. This bound was added during implementation, before its test,
when the 100-part edit was observed to pass the 30 s limit inside the export.

The edit result has these fields:

| Field | Meaning |
| --- | --- |
| `request_id` | The client's identity, as the service recorded it |
| `outcome` | `accepted`, `refused`, `failed`, `cancelled` or `unknown` |
| `reason` | For a refusal or failure: `stale_revision`, `invalid_candidate`, `not_editable`, `request_id_reused`, `limit` or `service_error`; for `unknown`: `timeout`, `lost` or `in_progress`; otherwise `null` |
| `base_revision` | `expected_revision` |
| `edit_revision` | For an accepted edit: the revision that this edit produced (added after review 1, M1) |
| `accepted_revision` | The project's accepted revision when the result is made; for a refusal, the unchanged one. It differs from `edit_revision` when a later edit was accepted before a reconciliation |
| `candidate_revision` | For a refused candidate, its revision; otherwise absent |
| `validation` | The level reached and the state of each stage |
| `source_changes` | For each `set` entry: `path`, `from`, `to` |
| `changed_parts` | `items` (each `{part, fields}`), `total`, `cursor` for `changes` when more than 20 |
| `diagnostics` | `items` (at most 3, each `{code, message, path?, repair?}`), `total`, `complete`; when not complete, `more` names `reconcile` with `view: diagnostics` |
| `handles` | `inspect`: the call that inspects the first changed parameter; `glb`: the GLB handle of the accepted revision (or its absence) |
| `next` | One suggested next action |

The result carries no evaluated state of an unchanged part and no artifact bytes.

### The construction action `instantiate` (C277, REQ-020, DEC-012)

`instantiate` adds one occurrence of a reusable component class of the accepted project as a new
part of a named assembly. It is the supported construction path of stage 2; creating a project
stays a host command.

- **Arguments.** `request_id` and `expected_revision` as for `edit`. `assembly`: the path of a
  top-level object of the accepted revision (pattern `^[a-z][a-z0-9_]{0,63}$`); its class must be
  declared in the entry unit and have exactly one object in the scene, so that the insertion adds
  one occurrence. `component`: the name of a class of the entry unit (pattern
  `^[A-Z][A-Za-z0-9]{0,63}$`) that is **placeable**: public, with the public parameters
  `parent_frame` of type `FrameRef` and `offset` of type `Vec3<Length>`. `name`: the new part's
  name (pattern `^[a-z][a-z0-9_]{0,31}$`), not already a member of the assembly's class; its
  stable key is the name with `_` written as `-`. `offset`: three numbers in metres, each from -8
  to 8, the part's position in the assembly's frame. `set`: at most 8 entries `{"param", "value"}`
  naming public parameters of the component other than `parent_frame` and `offset`, each value a
  source expression of at most 96 characters without `;`, `{`, `}`, a line break or a comment
  marker (`//`, `/*`, `*/`). Placeable components are found by this structural rule, which the
  registry states, rather than by a list of class names: DEC-012's "the registry lists as
  instantiable" is met by the registry's rule, so that no specimen's class is named in the code.
- **What it does.** It makes one edit of the service with two insertions in the entry unit:
  before the closing brace of the assembly's class, with the class definition's identity and its
  writable span, the declaration

  ```text
      public part NAME @ "KEY": COMPONENT {
          parent_frame = self.frame;
      }
  ```

  and, before the closing brace of the assembly's object, with the object's identity, the part's
  placement and values as occurrence initializers, which a later `edit` can change:

  ```text
          NAME.offset = vec3(X[m], Y[m], Z[m]);
          NAME.PARAM = VALUE;
  ```

  The expected-revision check, the request identity, reconciliation and the at-most-once rule are
  the service's own. The numbers are written with Python's shortest round-trip representation.
  The result is the concise edit result of an accepted edit, with `source_changes` naming the new
  part's path (`ASSEMBLY.NAME`); the new part is listed among the changed parts as `added`, and the
  existing parts keep their identities.
- **Bounds.** One occurrence for each call; placeable components of the entry only; at most 8
  parameter values; the identifier patterns above; the ordinary ceilings and the tessellation
  budget of the profile.
- **Refusals.** Before submission, with nothing stored: `invalid_arguments` for a pattern, bound
  or type outside the schema; `not_instantiable` for an assembly that is no top-level object of
  the entry with one object, a component that is not placeable, or a parameter that the component
  does not declare or that the action sets itself; `duplicate_name` for a name that the assembly's
  class already has; `not_found` for an `expected_revision` that is not in the project. From the
  service, as for `edit`: `stale_revision`, `invalid_candidate` (for example a value of the wrong
  dimension or a geometry made invalid), `limit` and `request_id_reused`. Every refusal names the
  unchanged accepted revision.

### Refusals, unknown outcomes and reconciliation

- An invalid candidate is refused: `outcome: refused`, `reason: invalid_candidate`, the
  unchanged `accepted_revision`, the candidate's revision and the first diagnostics, each saying
  what is wrong and, where the service gives one, what a valid value needs. The accepted source
  and every stored artifact keep their bytes.
- An edit against a revision that is no longer accepted is refused with `reason:
  stale_revision`, naming the current `accepted_revision`.
- When the service has not answered within the time limit, or the response is lost, the result
  is `outcome: unknown`: it names the `request_id` and says to call `reconcile`. It never says
  that the edit failed or did not commit.
- `reconcile` returns the service's recorded outcome for the identity, in the same form as an
  edit result. For an identity the store does not know it returns `outcome: not_found` with the
  accepted revision: no request with that identity reached the store, and sending the same edit
  again is safe.
- Sending the same edit again with the same `request_id` applies it at most once: the service
  returns its stored response. A different edit under the same `request_id` is refused by the
  service.
- `cancel` passes the service's disposition (`cancelled`, `cancellation_requested`,
  `already_completed`, `unknown_identity`) and the target's concise outcome.

### Errors

An error result has `error: {code, message, accepted_revision?, next}`. Codes:
`invalid_arguments` (with `argument` and `expected`), `unknown_operation`, `unknown_topic`,
`result_too_large` (with `bound`), `request_too_large` (with `bound`), `no_project`,
`not_found`, `timeout`, `render_failed`, `renderer_unavailable`, `service_error`.

### Handles

A handle names an artifact without its bytes:
`{kind, uri, path, revision, sha256, media_type, bytes, state}`. `state` is `ready`,
`not_ready`, `failed` or `stale` (its revision is no longer the accepted one). `path` is a file
that the interface wrote under its output directory, outside every checkout, for a client that
shares the filesystem; `uri` (`ontokin-author://PROJECT/KIND/SHA256`) is readable through the
adapter's `resources/read` for a client that does not. The historical chunked retrieval of
`ontokin.agent/0.2` stays as it is.

### The render request

`preview` renders the GLB of an accepted revision with the pinned Blender 5.2.5 as an external
executable, in a procedural studio from committed settings, and returns a handle to a contact
sheet with the front, side, rear and three-quarter views. The compact image is delivered to the
client as image content; the larger one stays on disk behind its handle. The request accepts
only `revision` and `fresh_framing`; it cannot name a script, a path or an argument of the
executable. Each image is bound to its source revision, the GLB's hash, the camera setup, the
renderer's version and hash and the settings; a preview of an earlier revision is reported
`stale` once a later edit is accepted. A failed, timed-out or cancelled render registers no image
and changes nothing; the previous preview is returned only with its own revision and state.

**Framing (C277, REQ-030, REQ-031).** After the import and before rendering, the bounding box of
the imported meshes at frame 0 is projected into each of the four views. One orthographic scale
fits the widest projection to the image width and the tallest to the image height, each with the
margin `framing_margin` (1.15); Blender's scale is the horizontal extent of a landscape image, so
the vertical extent is the scale times 768 / 1024. The rule is the setting `framing_rule`, part of
every image's settings hash, so images made before C277 are bound to their own settings and are
never presented as current under the new ones. The project's framing is kept while the edited
object's projection still fits it with the margin and the object stays above the stored ground
plane: the result says `framing: kept`. When it does not fit, the image frames the whole object
afresh, the result says `framing: changed` with a `framing_reason`, and the new framing is stored.
A first preview says `new`; `fresh_framing: true` frames again and says `fresh`. Each preview's
binding record holds a `frame_report`: for each view, the projected width and height against the
frame's width and height.

**Normals (C277, REQ-018).** The import check compares the normals that Blender imported with the
GLB's own: where the importer keeps the triangle and corner order (polygon k is GLB triangle k with
its corners in order, which the pinned importer does with `merge_vertices` off), each imported
corner normal is compared with the GLB's NORMAL of that corner; otherwise the nearest GLB normal at
the same position is used and the record says so, since that weaker comparison cannot see a normal
moved to another corner at one position. The setting `normal_check` declares the rule and its
tolerance of 0.1 degrees (T10 of C277) and is part of the settings hash. For a GLB of
`ontokin.parametric-glb/0.1` a larger angle fails the check and registers no image; for other
contracts the angle is reported only. The check applies no modifier, merge or normal
recalculation, and a passing check is no evidence about the historical strict-normal failure,
which stays failed.

## MCP adapter

`python -m ontokin.authoring serve --store DIR --project ID --outputs DIR` speaks the Model
Context Protocol over standard input and output: UTF-8 JSON-RPC 2.0, one message per line, no
embedded newlines, logs to standard error only
([transports, 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)).
It runs in one process with the service and uses the standard library alone.

- **Supported revision: `2025-11-25`**, with its `initialize` handshake and
  `notifications/initialized`
  ([lifecycle, 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)).
  A client that names another revision in `initialize` receives `2025-11-25`, the version the
  adapter implements, as that page requires; it never receives a confirmation of the other one.
  A request that carries a protocol revision in `_meta` (`io.modelcontextprotocol/protocolVersion`,
  the 2026-07-28 form) other than `2025-11-25` is answered with the error `-32022`, "Unsupported
  protocol version", with `data: {supported: ["2025-11-25"], requested}`
  ([versioning](https://modelcontextprotocol.io/specification/versioning),
  [changelog 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
  The client's actual request is recorded in the adapter's log at each model session.
- Methods: `initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`,
  `resources/list`, `resources/read`, `notifications/cancelled`
  ([tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools),
  [resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources),
  [cancellation](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation)).
- Tools are the operations above, listed from the registry, each with an `inputSchema`.
  A `tools/call` result has `structuredContent` (the operation's result) and one text content
  item with the same JSON; `preview` adds one `image` item (`data` in base64, `mimeType`
  `image/png`). An operation's own error is a result with `isError: true`.
- Arguments are validated against the tool's schema before the service is called: a missing,
  extra or wrongly typed argument is refused with `invalid_arguments`, naming the argument and
  what is expected.
- JSON-RPC errors: `-32700` parse error, `-32600` invalid request (also a request over the
  message bound), `-32601` unknown method, `-32602` invalid params (unknown tool, unknown
  resource), `-32022` unsupported protocol version. Each carries one next action in `data.next`.
- `notifications/cancelled` for a running `tools/call` stops the wait and sends no response for
  it, as the cancellation page says; an edit that was in flight is asked to cancel through the
  service, and its outcome is then reconciled by its `request_id`.

## Worked examples

Revision identities are written `<accepted>`; a test substitutes the actual values. Each block
is a call: `{"operation": ..., "arguments": ...}`.

Example `card`:

```json
{"operation": "card", "arguments": {}}
```

Example `help`:

```json
{"operation": "help", "arguments": {"topic": "edit"}}
```

Example `state`:

```json
{"operation": "state", "arguments": {}}
```

Example `discover`:

```json
{"operation": "discover", "arguments": {"filter": "Length", "limit": 5}}
```

Example `inspect`:

```json
{"operation": "inspect", "arguments": {"selector": {"path": "first.fingers[\"middle\"].length"}, "fields": ["values"], "limit": 1}}
```

Example `edit`:

```json
{"operation": "edit", "arguments": {"request_id": "example-edit-1", "expected_revision": "<accepted>", "set": [{"path": "first.fingers[\"middle\"].length", "value": "0.75[m]"}]}}
```

Example `changes`:

```json
{"operation": "changes", "arguments": {"request_id": "example-edit-1", "cursor": "0"}}
```

Example `reconcile`:

```json
{"operation": "reconcile", "arguments": {"request_id": "example-edit-1"}}
```

Example `cancel`:

```json
{"operation": "cancel", "arguments": {"request_id": "example-edit-1"}}
```

Example `artifact`:

```json
{"operation": "artifact", "arguments": {"kind": "glb"}}
```

Example `preview`:

```json
{"operation": "preview", "arguments": {}}
```

## The highlight-line diagnostic (C279)

Added on 2026-12-01 (America/Denver) by C279 (DEC-014 of PLAN-20261201-C5F03166), before its
implementation. It is a **host diagnostic**, not an operation of the interface:

- the adapter's tool list, every operation and every result are unchanged;
- its images are not artifacts of the interface, so no `ontokin-author://` URI names them, the adapter
  lists none, and the model does not receive them.

**The command.** It is run on the host, never by a client:

```text
python -m ontokin.authoring highlight --store STORE --project PROJECT --outputs OUTPUTS \
    --blender PINNED_BLENDER --directory HOST_DIRECTORY [--revision ACCEPTED] [--framing-of IMAGE]
```

**Input.** It renders the GLB of one accepted revision (by default the accepted one). The GLB is
obtained through the service, as for a preview, and is not exported a second way. A revision that was
never accepted is refused, and so is a renderer whose SHA-256 differs from the pin (Blender 5.2.5).
The command takes no script, path or renderer argument from a client. Its settings are committed in
`ontokin/authoring/preview_settings.py` as `HIGHLIGHT_SETTINGS`, and no request can change them.

**The studio.** The preview's renderer, framing rule and import check apply, with three differences:

- for this view only, every imported material is replaced by one polished metal (base color 0.9,
  metallic 1, roughness 0.02);
- there is no ground and there are no lamps;
- the world is a regular pattern of bright and dark bands of elevation, 9 bands with a threshold of
  0.55.

A smooth region then reflects evenly running lines, while an unintended wave, kink or crease
disturbs them. A declared sharp edge or an opening shows as a deliberate break.

**Views.** The sheet holds four views: side, front three-quarter, rear three-quarter, and a top
three-quarter, each labelled with the revision.

**Comparable pairs.** For a before-and-after pair, `--framing-of` keeps the framing of an earlier view.
If the object no longer fits that framing, the view reports `framing_state: changed`, and a second
pair is rendered under the later framing for both revisions.

**The record.** Each view is written, only after Blender has ended with success and its record and
image verify, to the host directory as `SHA256.png` with `SHA256.binding.json` and a line of
`index.jsonl`. The binding names:

- the source revision and the GLB's SHA-256;
- the camera (framing) and the pattern settings;
- the renderer's version and pinned hash;
- the settings' SHA-256.

The PNG carries the same binding in a text chunk. A view is current only for the accepted revision
under the committed settings, and a later accepted revision makes it stale.

**Failure.** A missing or changed renderer, a Blender failure, a passed time limit (300 s by default)
or a failed import check writes nothing to the directory. The revision and its artifacts stay as
they were.

## Limits and known failures

- Experimental: one source profile for each project, construction-0.1 or parametric-0.1, through
  the `ontokin.agent/0.2` envelope; no other historical route is reachable through it.
- Edits set authored literal initializers only; a parameter without an authored literal is
  refused as `not_editable`. Creating a project is a host command, not an operation.
- Changed parts compare the evaluated objects at the end of the validation run; joints, frames
  and actions are not listed separately.
- A preview is a rendering for inspection, not a destination qualification, and no evidence
  about normals. The existing strict-normal failure stays failed.
- Known failures: the existing GLB export of the 100-part animated rack (`examples/authoring/rack-100`,
  `ontokin.glb/0.2`) passes the service's 30,000 ms ceiling on the reference Mac (32.8 s at C277's
  `2b5caab4`; the exporter's validation about 26 s and its motion sampling about 5 s), so its GLB
  handle and its preview fail; edits and inspection still work. It is an owned limitation of the
  scope that selects authored motion (stage 4), to be closed before that stage accepts motion
  delivery (C277, ANIMATED-CASE.json). For parametric geometry, a part's whole values can pass the 16,384-byte result bound;
  inspect one property's path instead. Parametric tessellation is charged to its own budget
  (4,000,000 units, 2,000,000 triangles, 256 MiB of meshes, a 256 MiB GLB; the parametric
  specification, section 5), not to the ordinary operation ceiling, and a repeated recipe reuses
  its mesh; a scene of many distinct curved recipes can still pass that budget and is refused with
  the limit named. Since C279 an edit or a construction of C277's 103-part static assembly
  completes under the ordinary ceilings (about 78,000 counted operations on the reference Mac):
  the parametric binding compares occurrence identities on compiled programs instead of whole
  inspections (the stage 3 identity-comparison note); nothing is claimed for larger assemblies.
  The parametric profile's import check of a preview fails, and registers no image, when an imported
  corner normal differs by more than 0.1 degrees from the GLB's. Smooth parametric knots can overshoot beside level
  neighbours: about 14 mm on the curved panel. `card` and `discover` report the interface's state,
  supported behavior, limits and known failures from the registry. The clipping of C276 (the
  three-quarter view's scale fitted the bounding diagonal to the width only) is corrected by
  C277's framing rule above.
- A preview waits at most min(150 s, the render limit) for its GLB and then the render limit; the
  adapter waits for both and a 15 s margin. A render limit set on the command line is recorded in
  the preview's binding record (`render_timeout_s`); the settings declare 180 s.

## Changes

- **C277 (2026-11-30 and 2026-12-01, America/Denver): `ontokin.author/0.1` to `ontokin.author/0.2`.**
  The interface serves projects of profile parametric-0.1 through the parametric binding, with
  their destination, sidecar and discovery catalog; results name the profile and the
  destination; the help gains the topic `parametric`. The preview's framing fits both image
  dimensions and discloses a change of framing (above). The generated card and help follow; the
  operations, their arguments and their bounds are unchanged. C276's records keep the earlier
  version's words.
- **C277 completion (2026-12-01, America/Denver).** Added, all additive: the operation
  `instantiate` (above) with the help topic `construction`; the help topic `materials`; the
  preview's import check compares normals by face and corner correspondence under the new setting
  `normal_check`, which changes the settings hash (earlier images are reported stale for the
  accepted revision) and makes the import check fail for a parametric GLB beyond 0.1 degrees; the
  interface reads a source's profile from its lexed header (review 1 of the checkpoint, M2); the
  schema validator accepts the type `number`; the known failures name the tessellation budget and
  the static assembly's edit at the operation ceiling. No existing argument, result field or
  outcome changes meaning and a 0.2 client keeps working, so the identifier stays
  `ontokin.author/0.2` (REQ-033: a version follows compatibility). This entry replaces the
  wording of `cd14b57c`, which called the operations unchanged (review 2, M2).
- **2026-12-01 (America/Denver), C279, before the repair's pull request.** The parametric
  binding's identity comparison reads each revision's occurrences from one compilation instead of
  inspecting it whole (`ontokin/parametric/service.py`;
  [design note](../stage3-first-shell-c279/IDENTITY-COMPARISON.md)), so an edit and an
  `instantiate` of the 103-part static assembly complete under the unchanged ceilings; the known
  failures and the card no longer list them. The rule, the refusal (`OKL-E-ID`, LANG-007) and
  every argument, result field and outcome keep their meaning, so the identifier stays
  `ontokin.author/0.2`.
- **2026-12-01 (America/Denver), C279, before its implementation.** The section "The highlight-line
  diagnostic" adds a host command that renders a band-reflection view of an accepted revision's GLB
  (DEC-014). The adapter's tools, operations and results are unchanged, so the identifier stays
  `ontokin.author/0.2`. The discovery catalog and the parametric help name the bounded joint of the
  parametric specification's section 4.6.
