# Concise authoring interface `ontokin.author/0.3`

**State: experimental.** Delivered by C276 as `ontokin.author/0.1`, extended by C277 to
`ontokin.author/0.2` and repaired by C286 as `ontokin.author/0.3` (the section "Version 0.3"
describes the repair; the changes are listed at the end), as integrated development under
OK-ENG-009, not as a release. Decision: [direction of 2026-11-30](../direction-20261130/DECISION.md),
stages 1 and 2.
Entry document: [authoring-interface.md](../../user-guide/authoring-interface.md). Card and help
topics are generated from the registry: [CARD.md](CARD.md) and the files in `help/`.

## Identity and what it serves

- Identifier and version: **`ontokin.author/0.3`** since C286 (0.2 is served no longer), distinct from the 22 historical routes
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

Version 0.3 adds the bounds of its section D10; the rows above keep their values.

## Operations

Every call is a JSON object of arguments; every result is one JSON object with the field
`interface: "ontokin.author/0.3"` and the field `operation`. No result is cut in the middle: a
list whose whole answer would exceed the text bound is answered with the largest page of whole
items that fits (section D5), and a result that would still exceed it is replaced by the error
`result_too_large`. The adapter lists by default only the operations that section D1 marks listed.

| Operation | Purpose | Required arguments | Optional arguments |
| --- | --- | --- | --- |
| `card` | The short card: operations, states, how to get help | none | none |
| `help` | One help topic | `topic` | none |
| `state` | The accepted revision, part count, artifact and preview states | none | none |
| `design` | The design in one answer: objects, authored and derived values, parts with their bindings and bounds (0.3, section D2) | none | `revision`, `cursor`, `detail` |
| `components` | The placeable components, their parameters and their placement rules (0.3, section D3) | none | `cursor` |
| `discover` | The source profile's catalog, filtered and paged | none | `filter`, `limit`, `cursor` |
| `inspect` | Scoped inspection of a revision, paged; the field group `parameters` (C282, section B below) gives each selected object's parameters without geometry | `selector`, `fields` | `revision`, `limit`, `cursor` |
| `edit` | Set authored values; returns the concise edit result | `request_id`, `expected_revision`, `set` | `budgets`, `detail` |
| `instantiate` | Add one placeable component as a new part of an assembly; returns the concise edit result | `request_id`, `expected_revision`, `assembly`, and either `component`, `name`, `offset` or `parts` (0.3, section D4) | `set`, `detail` |
| `replace` | Exchange a part that `instantiate` added for another placeable component at the same place, as one edit; returns the concise edit result with `replacement` (C282, section C below) | `request_id`, `expected_revision`, `assembly`, `part`, `component`, `name` | `set`, `detail` |
| `changes` | A page of an accepted edit's changed parts | `request_id` | `cursor` (0.3, section D5) |
| `reconcile` | The outcome of a request identity, or its full diagnostics | `request_id` | `view`, `cursor`, `detail` |
| `cancel` | Ask the service to cancel a request identity | `request_id` | none |
| `artifact` | A handle to the GLB or the semantic sidecar of a revision | `kind` | `revision` |
| `preview` | Render a revision to a contact sheet of four views; with `compare_with`, an earlier revision and this one under one camera (C282, section A below) | none | `revision`, `fresh_framing`, `compare_with` |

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
`not_found`, `timeout`, `render_failed`, `renderer_unavailable`, `service_error`, and since 0.3
`invalid_cursor` (section D5).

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
- Tools are the operations above that section D1 marks listed (with `serve --tools all`, every
  operation), listed from the registry, each with an `inputSchema`; a `tools/call` of another
  operation is answered as an unknown tool.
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
  service, and its outcome is then reconciled by its `request_id`. The same holds for `instantiate`
  and `replace`, which submit one edit under the caller's `request_id`; when any of the three passes
  the call's time limit, the `timeout` error carries `outcome: unknown` and the `request_id`.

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
{"operation": "changes", "arguments": {"request_id": "example-edit-1"}}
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

## Additions of C282 (comparable previews, focused inspection, replacement)

Added on 2026-12-03 (America/Denver) by C282 (DEC-008 of PLAN-20261203-80D8687F), before any of them
is implemented. Each is needed by a task of that scope, which
[INTERFACE-ADDITIONS.md](../stage3-static-exterior-c282/INTERFACE-ADDITIONS.md) names. All three are
additive: no existing operation, argument, result field, outcome, refusal or bound changes its meaning,
a client of `ontokin.author/0.2` that names none of them keeps working, and the identifier therefore
stays **`ontokin.author/0.2`** (as for C277's `instantiate`). The declared bounds above keep their
values: the result bound of 16,384 bytes, the page of 20, the 30 s limit of a call that renders nothing
and the 180 s render limit. No addition accepts a script, a path, an argument of the renderer, or
source text for an arbitrary location.

### A. The comparable pair: `preview` with `compare_with`

**Argument.** `preview` takes one more optional argument, `compare_with`: the identity of an earlier
revision of the project (the pattern of a revision, `sha256:` and 64 hexadecimal digits). `revision`
keeps its meaning and its default (the accepted revision); it is the *after* image, `compare_with` the
*before* image. `compare_with` and `fresh_framing: true` together are `invalid_arguments`. A request
without `compare_with` is answered exactly as before.

**What it does.** Both revisions' GLBs are obtained through the service as for a single preview. One
run of the pinned renderer imports both, computes the bounding box of the imported meshes of each at
frame 0 and their union, and fits **one** orthographic camera setup to the union by the framing rule of
the section "The render request" (one scale for each view, the same margin `framing_margin`). It then
renders both contact sheets under that camera setup, the *before* sheet with the *before* GLB alone and
the *after* sheet with the *after* GLB alone, in the procedural studio of the committed settings. The
project's stored framing is neither read nor changed by a pair: the camera is fitted to the pair alone.

**Result.** The fields of a single preview's result describe the *after* sheet; its `framing` is `pair`.
Added fields:

| Field | Meaning |
| --- | --- |
| `pair` | `{"before": {"revision", "image", "large", "state"}, "after": {"revision", "image", "large", "state"}, "camera_sha256", "same_camera": true, "frame_report"}` |
| `pair.frame_report` | For each view and each of the two revisions: the projected width and height against the frame's, and `inside` (true when the whole object lies inside the frame with the margin); the extents are measured about the pair's frame centre, as a single preview's frame report is |

Each sheet's binding record holds the same `camera` and `camera_sha256`, its own revision and GLB hash,
the renderer and the settings' hash; the binding marks it as one half of a pair with the other half's
revision. The adapter delivers the two compact sheets as two `image` items, *before* first. Each image
carries its revision label, as single previews do.

**Bounds.** Two revisions for each request; the wait for both GLBs together is the single preview's
wait for its GLB; one renderer run within the existing render limit of 180 s for both sheets together; each compact sheet within the existing bounds (1,024 by 768 pixels,
524,288 bytes); the existing import and normal checks on both GLBs. A failure of either half registers
no image of either half.

**Refusals.** `invalid_arguments` for a malformed `compare_with` or one given with `fresh_framing`;
`not_found` for a `compare_with` or a `revision` that is not a revision of the project or has no GLB;
`render_failed`, `renderer_unavailable` and `timeout` as for a single preview. Nothing is stored on a
refusal, and the accepted revision is unchanged.

### B. Focused inspection: the field group `parameters`

**Argument.** `inspect` accepts the field group **`parameters`** besides the service's groups. It is an
interface-level group: it is answered from the service's own inspection and is not passed on as a
field name. It may be combined with `identity`; combined with any other group it is `invalid_arguments`,
so that a request for it cannot carry evaluated geometry.

**What it returns.** For each selected object that is an occurrence of a class of the bundle (the
entry's or a package's), the parameters that the class declares (`param` and `derive` members, its own
and inherited; base classes are followed through `extends`, into the bundle's packages by the importing
unit's `import`), base classes' members first, each as:

| Field | Meaning |
| --- | --- |
| `name` | The parameter's name |
| `type` | Its declared type, for example `Length`, `Color`, `Vec3<Length>` |
| `value` | Its evaluated value in canonical units when it is a scalar, a color or a vector of at most four numbers; otherwise `null` with `kind` naming its type |
| `unit` | The canonical unit, where the type has one |
| `origin` | `authored` (an initializer of the occurrence), `defaulted` (the class's default), `derived` or `inherited` |
| `source` | The source text of the expression that sets it, at most 160 characters (longer text is cut with `…` and `source_truncated: true`) |
| `editable` | Whether `edit` can set it: an authored literal initializer, as the section "The edit and its result" requires, written in the declaration of the selected occurrence's top-level object (an initializer in a class definition belongs to no occurrence, and the service refuses an edit of it) |
| `depends_on` | The paths of the values it reads (the service's `effective_value_dependency` records), at most 20, with `depends_on_total` |
| `inherited` | `true` when a base class declares the member (absent otherwise). `origin` stays the category of the value: an inherited parameter that the occurrence sets is `authored`, an inherited `derive` is `derived` |

No evaluated recipe, mesh, region, knot or section appears in it. The paging of `inspect` (`limit` 1 to
20, `cursor`) applies to the selected objects; the parameters of one object are not paged.

**Bounds.** The existing result bound of 16,384 bytes; an object whose parameters would pass it is
answered with `result_too_large` as today, which the help names together with the selector by path
(`inspect` of `PART.PARAM` with `values`) as the narrower request. The 30 s limit applies.

**Refusals.** `invalid_arguments` for `parameters` combined with a group other than `identity`; the
service's own refusals for the selector and the revision, unchanged.

### C. The replacement: the operation `replace`

`replace` exchanges one part that `instantiate` added for an occurrence of another placeable component
at the same place.

- **Arguments.** `request_id` and `expected_revision` as for `edit`. `assembly`: as for `instantiate`.
  `part`: the name of the part to replace (pattern `^[a-z][a-z0-9_]{0,31}$`), a member of the assembly's
  class. `component`: a placeable component of the entry, as for `instantiate`. `name`: the new part's
  name (pattern as for `instantiate`), not already a member of the assembly's class and different from
  `part` (a request with `name` equal to `part` is `invalid_arguments`). `set`: optional, at most 8 entries `{"param", "value"}` with the rules of `instantiate`'s `set`.
- **Which parts are replaceable.** A part whose declaration in the assembly's class has exactly the form
  that `instantiate` writes (`public part NAME @ "KEY": COMPONENT {` with the single line
  `parent_frame = self.frame;` and `}`, where `KEY` is `NAME` with `-` for `_`), and whose occurrence
  initializers in the assembly's object are statements `NAME.PARAM = EXPR;` only. Any other part, a part
  of a class other than the assembly's, or one named elsewhere in the entry than its own declaration and
  the targets of its initializers (a value of its own initializers that names it counts), is
  `not_replaceable`.
- **What it does.** It makes **one** edit of the service, under the client's `request_id` and the
  expected-revision check, with these replacements in the entry unit: the old part's declaration is
  replaced by the new part's declaration in `instantiate`'s form, and the old part's initializers are
  replaced by the new part's. The new initializers are, in order: the old part's `offset` initializer
  with its source text unchanged (the same place); then, for each other old initializer whose parameter
  the new component declares or inherits as public with the same declared type as the old component's
  (base classes followed as in section B), the same source text under the new name (`carried`); then each `set` entry, which replaces a carried value of the same parameter or adds
  one. Old initializers whose parameter the new component does not declare are dropped and listed. A
  removed initializer takes a `//` comment that follows it on its line with it.
  The validation, reconciliation and at-most-once rule are the service's own, as for `edit`.
- **Identity.** The old part's key ends: the accepted revision has no occurrence under it. The new part
  has the new name's key. No occurrence changes class under its key, so the identity rule of LANG-007
  (`OKL-E-ID`) is met and is never bypassed: a request that would keep the old key for another class is
  impossible by the arguments, since `name` must differ from `part`.
- **Result.** The concise edit result of an accepted edit, with `source_changes` naming
  `ASSEMBLY.PART` (removed, from the old component) and `ASSEMBLY.NAME` (added, of the new component),
  and the field `replacement: {"removed": PATH, "added": PATH, "carried": [PARAM...], "set": [PARAM...],
  "dropped": [PARAM...]}`. Changed parts list the old part as `removed` and the new one as `added`.
- **Bounds.** One part for each call; at most 8 `set` entries; the patterns above; the result bound;
  the ordinary ceilings and the profile's tessellation budget.
- **Refusals.** Before submission, with nothing stored: `invalid_arguments`; `not_instantiable` for the
  assembly or the component, as for `instantiate`; `not_replaceable` for a part as above; `duplicate_name`;
  `not_found` for an `expected_revision` that is not in the project (an error result, as for
  `instantiate`). From the service: `stale_revision`,
  `invalid_candidate`, `limit` and `request_id_reused`. Every refusal names the unchanged accepted
  revision.

### Card, help and adapter

The card lists `replace` and names `compare_with` and `parameters`; the help gains the topic
`replace`, and the topics `preview` (or the topic that describes `preview`) and `inspect` describe the
two arguments. The adapter lists `replace` with its `inputSchema`, and `preview`'s and `inspect`'s
schemas accept the new argument and field group. All of it is generated from the registry, as before.

## Version 0.3 (C286): the repair

Decided on 2026-12-06 (America/Denver) by C286 (TRD-20261206-1B10A61C, PLAN-20261207-F8DC3C7B, DEC-007),
before any of it is implemented. **`ontokin.author/0.3` replaces `ontokin.author/0.2`**: the adapter serves
0.3 and no other version, and 0.2 remains only in the records of C276 to C285. The change is not
compatible (REQ-033: a version follows compatibility), so the identifier changes: a client of 0.2 that reads
a handle from a change result, lists every tool, expects `result_too_large` for a long list or passes a
cursor of 0.2 is not promised to keep working. Everything that this section does not change stays as the
sections above describe it, with `ontokin.author/0.3` wherever they name the identifier. The service
`ontokin.agent/0.2`, its store, the exporters, the language and every bound declared above keep their
values. Every change of a design still names the revision it expects, goes through one edit of the service
under the caller's `request_id`, and a refused change changes nothing.

Examples in this section use the workbench of C284 (`examples/authoring/workbench`, assembled) and are
written in the form that the interface serves; `<accepted>` stands for a revision.

### D1. Two listings and the lean tool set

Each operation of the registry carries the mark `listed`: whether the adapter offers it to a model. The
adapter lists and accepts, by default, **only the listed operations**; `tools/list` shows them and a
`tools/call` of another operation is answered as an unknown tool (`-32602`, as 0.2 answers a name it does
not know). Started with `serve --tools all`, the option for hosts and scripted clients, it lists and accepts
every operation. The Python interface (`AuthoringInterface.call`) can always call every operation; the
adapter's own forwarding of a cancellation (below) uses it.

The listed set has nine operations where 0.2 listed thirteen:

| Listed | Purpose |
| --- | --- |
| `card` | The card: the listed operations, the limits and how to get help |
| `help` | One help topic |
| `design` | The design in one answer (D2) |
| `components` | The placeable components and the placement rule of each (D3) |
| `inspect` | Scoped, paged inspection of a revision, unchanged apart from D5 |
| `edit` | Set authored values (D6, D7) |
| `instantiate` | Add one or several parts in one change (D4) |
| `replace` | Exchange a part for another component, unchanged apart from D6 and D7 |
| `preview` | Render a revision, unchanged |

Not listed by default, and what serves their purpose for a model:

| Operation | What serves its purpose |
| --- | --- |
| `state` | The head of `design`: project, revision, accepted revision, profile and number of parts |
| `discover` | `components` for construction; the language catalog stays reachable for hosts |
| `changes` | Every changed part, with its bounds, is in the change result up to the page of 20 and in `design` after the change |
| `reconcile` | The same request sent again under the same `request_id` returns the service's recorded outcome, at most once (the service's own rule, unchanged) |
| `cancel` | The adapter's handling of `notifications/cancelled`, which forwards a cancellation of a running change to the service, unchanged |
| `artifact` | `detail: true` on `design` and on a change gives the GLB and sidecar handles (D6); `preview` stays listed |

The descriptions of the listed tools are short and the state prefix `[experimental]` is dropped from them.
The default listing shows each input schema in its lean form: its types, properties, items, enumerations and
required arguments, without the bounds (lengths, counts, ranges and patterns) and without
`additionalProperties`. The interface checks every call against the registry's whole schema, which keeps
every check of an argument that 0.2 makes, and answers a failed check as 0.2 does (`invalid_arguments`, naming
the argument and the bound); `--tools all` lists the whole schemas. The card names the listed operations and
no other; started with `--tools all`, the card names every operation.

A next step that the interface or the adapter gives in an answer names only operations of the listing that
serves it. In the default listing, a change whose outcome is not known (a lost answer, a call past the time
limit, a request still running, an error of the service) is settled by sending the same request again under
its `request_id`, and the revision is read with `design`; with `--tools all`, the next steps of 0.2, which
name `reconcile`, `state` and `artifact`, are kept.

### D2. The design view: `design`

**Arguments** (all optional): `revision` (default: the accepted revision), `cursor` (a cursor of a previous
`design` answer for the same arguments), `detail` (boolean; true adds the handles of the revision's GLB and
semantic sidecar).

**What it returns**, from the parsed entry of the revision, one inspection of the service and the bounds of
the revision's GLB (D8):

- the head: `project`, `revision`, `accepted_revision`, `profile`, `parts_total` (the number of parts);
- `objects`: each top-level object of the entry's scene, with
  - `name` and `class`;
  - `values`: each parameter that its class declares or inherits (`param` members, `parent_frame` and
    `offset` left out), as `{name, path, source, editable}` (plus `inherited: true` where a base class
    declares it): `source` is the source text of the value as written, the occurrence's initializer
    (for example `1600[mm]`) or, where the occurrence writes none, the class's default; `path` is the
    path by which `edit` sets it (for example `workbench.length`); `editable` is true for an authored
    initializer of the occurrence, which `edit` accepts as written;
  - `derived`: each `derive` member as `{name, source, value}`: its expression as source text and its
    evaluated value, a length written as a source literal in millimetres (for example `1440[mm]`), another
    quantity as a number with its unit;
- `parts`: each part of a top-level object, as `{path, component, bindings, bounds}`: `bindings` maps each
  parameter that the occurrence initializes, `offset` included, to the source text of its value (for
  example `{"offset": "vec3(0.0[m], 0.0[m], 0.0[m])", "length": "workbench.length"}`): the part's own
  initializers in the class (other than `parent_frame`), then those of the object, which take their place;
  `bounds` are the part's six numbers (D8). Each instance of a keyed collection (`parts NAME: C for (key,
  ...) in ...`) is a part of its own, with its path as inspection names it (for example
  `exterior.wheels["front-left"]`) and the collection's component and initializers as source text;
- `bounds`: `{unit: "mm", frame: "scene", state}`, where `state` is `ready`, or `not_ready` when the
  revision's GLB is not available within the wait of an accepted edit (10 s); then no part carries bounds,
  and no bounds of another revision are given.

It holds no entry for an element that is neither a top-level object nor a part of one. Source text longer
than 160 characters is cut with `…` and `truncated: true`, as the field group `parameters` cuts it.

**Paging.** When the whole answer passes the result bound, it returns the head and objects with the
largest first page of whole parts that fits and a `next_cursor`; the following pages, asked
with the same arguments and the cursor, give the head without `objects` and every remaining part once,
all of the same revision.

**Reading.** The view reads the parsed entry; one inspection of the service that lists the revision's
objects by identity, where the entry declares a keyed collection of parts; one inspection of the values of
each top-level object that has derived members; and the bounds of the revision's GLB.

**Example.** `{"operation": "design", "arguments": {}}` on the assembled workbench returns, abridged:
`{"project": ..., "revision": "<accepted>", "profile": "parametric-0.1", "parts_total": ..., "objects": [{"name":
"workbench", "class": "Workbench", "values": [{"name": "length", "path": "workbench.length", "source":
"1600[mm]", "editable": true}, ...], "derived": [{"name": "leg_length", "source": "self.height -
self.top_thickness", "value": "860[mm]"}, ...]}], "parts": [{"path": "workbench.top", "component": "Top",
"bindings": {"offset": "vec3(0.0[m], 0.0[m], 0.0[m])", "length": "workbench.length", ...}, "bounds": [x0, y0,
z0, x1, y1, z1]}, ...], "bounds": {"unit": "mm", "frame": "scene", "state": "ready"}}`.

### D3. The component view: `components`

**Arguments** (all optional): `cursor`. **Returns** for each placeable component of the entry (the
structural rule of `instantiate`, unchanged: a public class of the entry with the public parameters
`parent_frame: FrameRef` and `offset: Vec3<Length>`), in the entry's order:

- `name`;
- `params`: each public parameter that the class declares or inherits other than `parent_frame`, as
  `{name, type, default}`, `default` the source text of its default;
- `derived`: its `derive` members as `{name, source}`, where it has any;
- `placement`: the source text of the `offset` of the class's one `follow` member, the expression by which
  the component places itself from its `offset` and its other parameters (for the workbench's `Leg`:
  `pose(self.parent_frame, self.offset + vec3(self.x_side * self.span_x / 2, 0[m], self.z_side *
  self.span_z / 2), quat(1, 0, 0, 0))`). A component with no `follow` member, or more than one, has
  `placement: null` and `placement_note` saying what was found; nothing is guessed.

Source text is cut as in D2. A long answer is paged as in D5.

### D4. Several parts in one change: `instantiate` with `parts`

`instantiate` takes either its 0.2 form (`component`, `name`, `offset`, optional `set`), which stays valid,
or **`parts`**: a list of 1 to 16 entries `{component, name, offset, set?}`, each with the rules of the 0.2
form. Exactly one form is given; both or neither is `invalid_arguments`. In both forms:

- `offset` is either three numbers in metres from -8 to 8, as in 0.2, or a **source expression** of at most
  160 characters, written as the occurrence's initializer as it stands (for example `"vec3(0[m],
  workbench.shelf_height, 0[m])"`);
- each value of `set` is a source expression under the rules of 0.2 (at most 96 characters, no `;`, `{`,
  `}`, line break or comment marker), and may name a parameter of the assembly's object
  (`workbench.leg_size`), so that the part follows that parameter's later edits; the offset expression
  follows the same rules.

All parts go into **one edit** of the service, under the one `request_id` and the one `expected_revision`:
one insertion of all declarations before the closing brace of the assembly's class, and one insertion of all
initializers before the closing brace of the assembly's object, in the order of `parts`. The service accepts
or refuses them together. Each added part has its own identity, its name with `-` for `_`, as in 0.2; the
existing parts keep theirs. A request in which one part is invalid is refused whole, and nothing is added:
before submission, `duplicate_name` (a name that the class has, or a name given twice), `not_instantiable`
and `invalid_arguments` name the part by its index and name; from the service, `invalid_candidate` (a value
of the wrong dimension, a geometry made invalid), whose diagnostics carry `part` where their source span
lies in one part's inserted text. The result's `source_changes` has one entry for each part.

### D5. Fitted pages and short cursors

Every operation that returns a list (`inspect`, `discover`, `design`, `components`, `changes`, and
`reconcile` with `view: diagnostics`) answers a request whose full answer would pass the result bound with
**the largest page of whole items that fits**, at most `limit`, with the total and a cursor for the rest, in
place of `result_too_large`. For `inspect` and `discover` the interface asks the service again with the
smaller limit and takes that answer's cursor, so that no item between the page and the cursor is skipped.
No item is cut in the middle. `result_too_large` remains only for **one item that alone passes the bound**,
and its `next` then names the narrower request (for `inspect`, one property's path with `["values"]`).

A **cursor** is a short token that the interface issues (`c` and hexadecimal digits, at most 16
characters), in place of the service's cursor of several hundred characters, which the interface keeps. It
belongs to the operation and the arguments (other than `cursor` and `limit`) of the request that received
it, and to the adapter's process. A cursor sent with another request, one the interface did not issue, or
one it no longer holds is answered with the error **`invalid_cursor`**, which names the cause and says to
call again without `cursor` to start the listing again; it is never answered with `service_error` or with
items of another listing. The interface holds at most 256 cursors and forgets the oldest first. The field
that carries the cursor keeps its name: `next_cursor` for `inspect`, `discover`, `design` and `components`,
`cursor` for `changes` and `reconcile`. Since 0.2's numeric cursors are no longer read, the argument `cursor` of
`changes` becomes optional: without it, `changes` returns the first page.

### D6. The short change result

The result of an **accepted** change (`edit`, `instantiate`, `replace`, and `reconcile` of an accepted
change) is short:

| Field | Meaning |
| --- | --- |
| `request_id`, `outcome` | As in 0.2; `outcome` is `accepted` |
| `edit_revision`, `accepted_revision` | As in 0.2 |
| `source_changes` | As in 0.2 |
| `changed_parts` | `items`, each `{part, fields, bounds}`: `fields` as in 0.2, `bounds` the part's six numbers (D8) for a part that is present after the change; `total`; `cursor` when more than 20; and `bounds: "not_ready"` when the GLB of `edit_revision` is not available within the wait of 10 s |
| `diagnostics` | Only when the service gave any, in 0.2's form |
| `replacement` | For `replace`, as in 0.2 |
| `next` | Only when `edit_revision` differs from `accepted_revision`, as in 0.2 |

It holds **no artifact handle, URI or path, no `base_revision`, no `validation` and no `reason`** unless the
request asks for them with **`detail: true`**, an optional argument of `edit`, `instantiate`, `replace`,
`reconcile` and `design`; with it, the result adds `base_revision`, `validation`, `handles` (`glb`,
`semantic` and, for a change, the `inspect` call of 0.2) and `next`, in 0.2's form. A revision's GLB and
semantic sidecar stay reachable by handle in this way and through `artifact` for hosts.

The result of a **refused**, failed, cancelled or unknown change keeps 0.2's form: its reason, the
unchanged accepted revision, the first diagnostics, `next`, and for an unknown outcome the `request_id` and
how to settle it (in 0.3: the same request sent again under the same `request_id`, or `reconcile`).

**Bound.** The result of an accepted change of one part, without `detail`, is at most **1,000 bytes** as
serialized JSON text (0.2's shortest accepted change result in C285's attempts was 1,428 characters).

### D7. The literal form, shown and named

The design view gives every authored value in its source form (D2), and the help of `edit` states the form
with an example from the open project (D9). When a change is refused and one of its submitted values or
offsets is a number followed by a space and a unit (for example `220 mm`), the result's first diagnostic is
the interface's own **`literal_form`**: it names the value as sent, the accepted form (`220[mm]`: the number
and its unit in square brackets) and the part or path it was given for; the service's diagnostics follow
unchanged. The interface rewrites no value and accepts no other spelling: `220 mm` stays refused by the
service and changes nothing.

### D8. Bounds of a part

A part's **bounds** are the axis-aligned bounds of its delivered geometry: the vertices of every mesh node
of the revision's GLB whose name, which the exporter writes as the part's path (for example
`workbench.leg_back_left`, with the element identity in the node's `extras.ontokin`), is the part's path or
a path under it (the path followed by `.` or `[`), after each node's transform and its parents' (TRS or matrix), in **millimetres** in the scene's frame (glTF's frame: Y up),
as six numbers `[min x, min y, min z, max x, max y, max z]` rounded to 0.1 mm. A top-level object's bounds
are those of all its meshes. They are read by the interface's own reader (`ontokin/authoring/bounds.py`,
standard library) from the GLB that the interface already exports and stores for the revision, never from
another revision's file; where a node's transform keeps the axes, the corners of the accessor's declared
limits give the exact bounds, otherwise the vertices are transformed. Agreement within 0.5 mm with the
reading of C284's scorer is shown by a check of C286's own. A part without a mesh has `bounds: null`.

### D9. Examples from the open project

The served card and help take their examples from the open project's accepted revision: an authored value
with its path and source text (the first editable value of the first top-level object), a part, a component
and the assembly. No served text names an object, part, parameter or material of another project. The
committed `CARD.md` and `help/`, which belong to no project, carry the placeholders `‹object›`,
`‹object›.‹parameter›`, `‹value›`, `‹part›` and `‹Component›` in place of those examples and say so in
their first line; `python -m ontokin.authoring docs --check` compares them with the registry as before.

### D10. Bounds added by 0.3

Declared before the tests that check them, beside the table above, whose rows keep their values:

| Bound | Value |
| --- | --- |
| Length of a cursor issued by the interface | at most 16 characters |
| Cursors held by one interface (the adapter's process) | 256; the oldest is forgotten first |
| Result of an accepted change of one part, without `detail` | 1,000 bytes |
| Parts in one `instantiate` request | 16 |
| Offset given as a source expression | 160 characters |
| Source text shown by `design` and `components` for one value | 160 characters, longer cut with `…` |
| Precision of a part's bounds | 0.1 mm (agreement with C284's scorer within 0.5 mm) |
| Listed operations (default listing) | 9 |

### D11. Repairs of the development round

Decided on 2026-12-07 (America/Denver) after C286's development round (TASK-018: the ten practice cases once
through 0.3; development figures, which enter no exit figure), before their code. Each removes a request that
the round's two replacement attempts spent; a model's request costs about its whole context again.

1. **The rules of `replace` in its purpose.** The purpose of `replace` in the registry, which is both its row
   of the card and its tool description, states its rules in brief: the new `name` is not `part`, the old
   offset is kept (so `set` takes no `offset`), and values are carried where the new component has a parameter
   of the same name and type. In the round one attempt was refused twice, first for the name and then for
   `offset` in `set`, and the other read the help of `replace` before its change.
2. **Every problem of a replacement's arguments in one refusal.** A `replace` refused before submission names
   in its diagnostics every problem of its arguments that the interface finds: a `name` equal to `part`
   together with the problem of the placement (a component that is not placeable, or the parameters of `set`
   that cannot be set), and among the parameters of `set` every one that `replace`, or `instantiate`, cannot
   set, not only the first. The `reason` is the first problem's code, and a refusal still changes nothing.
3. **The field groups of `inspect`, checked by the interface.** A field group that the service does not
   support, or a group named twice, is refused by `inspect` as `invalid_arguments` naming the supported groups
   (the service's `identity`, `source`, `values`, `geometry`, `matter`, `relations`, `actions`, `state` and
   `support`, and the interface's `parameters`); its next step says that `design` gives each part's bindings
   and bounds. 0.2 passed the service's refusal on as `service_error`, whose message named no group; in the
   round an attempt asked for the group `bindings`.
4. **The next step of an accepted change with `detail: true`.** In the default listing it says that
   `changed_parts` holds each changed part's bounds and `design` every part's bindings, and that `preview`
   renders the result; with `--tools all` it keeps 0.2's text, which invites an inspection of a changed part.
   In the round the attempt that asked for `detail` followed that text into an inspection of 12,681 bytes.

No bound changes, and the identifier stays `ontokin.author/0.3`.

**Amended on 2026-12-07 (America/Denver), after two further development attempts on the replacement cases,
before the amendment's code.** With items 1 to 4, neither attempt was refused, and both still spent requests
to read the new part's bindings: one asked `inspect` for the field group `parameters`, the other asked for
`bindings`, then `source`, then followed item 4's pointer to `design`. So:

4. (amended) In the default listing the next step of an accepted change with `detail: true` says that
   `changed_parts` holds each changed part's bounds and that `preview` renders the result; it no longer
   points to `design`.
5. **The new part's bindings in a replacement's result.** The `replacement` field of an accepted `replace`,
   short or detailed, adds `bindings`: the new part's initializers in the design view's form (D2), each
   parameter that the new part's occurrence initializes, `offset` first, mapped to the source text of its
   value: the old offset, the carried values and the values of `set`. It is what `design` would show as the
   new part's `bindings` for `edit_revision`. The result of an accepted change of one part (D10's 1,000 bytes)
   is that of `edit` and of `instantiate` of one part; a replacement changes two parts and stays within the
   result bound.

### D12. Repairs after the missed exit measure on construction

Decided on 2026-12-07 (America/Denver) after C286's first after-measurement (A01 to A30 on the candidate
`edc05a91`), before their code. That measurement missed the exit measure on construction alone: the median of
its six construction attempts was 46,402 counted tokens against a limit of 40,659. (Its figures are an engineering
measurement on development cases that the interface was tuned on; they state no advantage of either route and no
outcome of C284's frozen rule.) Under the plan's DEC-013 it
becomes a development measurement, and the exit measure is applied to a second after-measurement on the
repaired candidate. Each repair removes a request that every construction attempt, or most of them, spent. A
construction attempt made five to seven requests, and the ideal is four: the card, then `design` with
`components`, then `instantiate`, then the answer.

- Every attempt read `help` on `construction` (or on `parametric`, `design` or `edit`) after `components`,
  in a request of its own. `components` lists the components, but neither the request form of `instantiate`
  nor the rule that a value may name the assembly's parameter. One attempt wrote `self.pole_radius`, as the
  derived values in `design` are written, and was refused.
- Five of the six attempts read `design` or `inspect` after an accepted `instantiate`, to see the new parts'
  bindings, which the change result does not give.

So:

1. **The request form of `instantiate` in `components`.** The answer of `components` adds `instantiate`, a
   text on every page that states the request form with the open project's examples (D9): the arguments
   `request_id`, `expected_revision`, `assembly` and `parts` (1 to 16 entries `{component, name, offset,
   set}`, with `set` a list of `{param, value}`); that `offset` is `[x, y, z]` in metres or a source
   expression and each value source text; and that a value or offset may name a value or a derived value of
   the assembly's object by its path, as `design` gives it (for example `workbench.leg_size`), never by
   `self.`, so that the part follows the value's edits. It says that the result gives each added part's
   bindings and bounds, and that the help of `construction` has the rules of a refusal. The purpose of
   `components` in the registry, its row of the card and its tool description, adds "and the request form
   of instantiate"; the purpose of `instantiate` adds that `components` gives its request form.
2. **The path of a derived value in `design`.** Each entry of `derived` in the design view (D2) becomes
   `{name, path, source, value}`. `path` is the object's name and the member's name (for example
   `workbench.leg_length`), the path by which a part's value or offset names it. `source` stays the
   expression as written in the class, with `self.`.
3. **Each added part's bindings in the result of `instantiate`.** In the result of an accepted `instantiate`,
   short or detailed, each item of `changed_parts` for an added part (`fields: ["added"]`) adds `bindings`.
   These are the part's initializers in the design view's form (D2): `offset` first, then each parameter that
   `set` gave, each mapped to the source text of its value. They are read from the parsed entry of
   `edit_revision` and are what `design` shows as the part's `bindings` for that revision. A result keeps
   its bounds. When the bindings would make the result of a change of one part pass D10's 1,000 bytes, or
   any result pass the result bound of 16,384 bytes, no item carries them and `changed_parts` says
   `bindings: "left_out"`; `design` then gives them. An accepted change is never answered as
   `result_too_large` because of them.
4. **The next step of an accepted change** with `detail: true` (D11, item 4 amended) in the default listing
   says that `changed_parts` holds each changed part's bounds and each added part's bindings, and that
   `preview` renders the result.

No bound changes, no refusal or outcome changes, and the identifier stays `ontokin.author/0.3`. The card stays
under the 2,560 bytes that the registry's tests check.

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
- **2026-12-03 (America/Denver), C282, before its implementation.** The section "Additions of C282"
  adds the comparable pair (`preview` with `compare_with`), the field group `parameters` of `inspect`
  and the operation `replace` (DEC-008). Each is additive and no declared bound changes, so the
  identifier stays `ontokin.author/0.2`.
- **2026-12-03 (America/Denver), C282, during its implementation (TASK-009 to TASK-011).** Clarifications
  that keep the meaning of the section "Additions of C282": a pair's result says `framing: pair`, its
  frame report measures each revision about the pair's frame centre, and its two GLBs share the single
  preview's wait; `editable` names an authored initializer that the occurrence's top-level object
  declares; `replace` with `name` equal to `part` is `invalid_arguments`, and an unknown
  `expected_revision` is an error result as for `instantiate`. The committed preview settings, and so the
  settings hash of every image, are unchanged.
- **2026-12-03 (America/Denver), C282, after the review of `a9e06b9e..f7705bd3`.** The field group
  `parameters` follows base classes into the bundle's packages, answers for an occurrence of a package
  class and marks a member a base class declares with `inherited: true`; `replace` refuses a part whose
  key is not its name with `-` for `_` and one whose own initializers' values name it, carries
  inherited parameters of the same type, and removes a removed initializer's trailing comment; a pair
  checks both revisions before exporting either and registers both halves or neither; `replace` and
  `instantiate` answer the adapter's timeout and a cancel as `edit` does. The Operations table lists
  `replace` and the new argument and field group. No bound, outcome or settings hash changes.
- **2026-12-06 (America/Denver), C286, before its implementation: `ontokin.author/0.2` to
  `ontokin.author/0.3`.** The section "Version 0.3" (TRD-20261206-1B10A61C, PLAN-20261207-F8DC3C7B,
  DEC-007) adds the operations `design` and `components`, `instantiate` with `parts` and with an offset
  written as a source expression, the bounds of a part (read from the revision's GLB), the
  interface's diagnostic `literal_form` in front of a refused change's diagnostics, the argument
  `detail`, and help examples taken from the open project; it adds the bounds of section D10 and
  changes none of the bounds above. It changes, and so the identifier changes (REQ-033): the adapter
  lists by default the nine operations marked listed, not all thirteen, and answers a call of an
  unlisted one as an unknown tool, while `serve --tools all` keeps every operation for hosts and
  scripted clients (reason: 382 of the 475 OntoKin calls of C285's attempts were reading calls, and a
  listing of thirteen tools with their schemas is carried in every request of a model); a list whose answer passes the
  result bound returns a fitted page with a cursor instead of `result_too_large`, which remains for one
  item that alone passes the bound (reason: 33 of C285's OntoKin errors were `result_too_large`); a
  cursor is a short token held by the interface, and a cursor it does not hold is the new error
  `invalid_cursor` (reason: a cursor of several hundred characters was carried back and forth); an
  accepted change result keeps `request_id`, `outcome`, the two revisions, `source_changes` and
  `changed_parts`, whose items gain `bounds`, and moves `base_revision`, `validation`, `handles` and
  an unneeded `next` under `detail: true` (reason: the shortest accepted change result of C285's attempts was
  1,428 characters, and every one carried handles, a validation record and the base revision); the committed card and help
  show placeholders instead of the car's names. The language, the service `ontokin.agent/0.2`, its
  store, the exporters and every bound above keep their values; the records of C276 to C285 keep the
  words of the versions they used.
- **2026-12-06 (America/Denver), C286, during its implementation (TASK-005), before the reader's code.** Section
  D8 named the mesh nodes of a part by an "`extras.ontokin` path", which the GLB does not carry; it names them
  by the node's name, which the exporters write as the part's path, while `extras.ontokin` carries the
  element identity. The bounds, their unit, frame and precision are unchanged.
- **2026-12-06 (America/Denver), C286, during its implementation (TASK-006), before the design view's code.**
  Section D2 says how a keyed collection's instances are parts (C277's static assembly has 99 parts of its
  top-level object, 98 of them collection instances; its count of 103 is of meshes, among them the 8 parts
  nested in its four wheel sets, which hold no mesh themselves), what the following pages hold, and what the
  view reads; its example writes the offset as `instantiate` writes it, `vec3(0.0[m], 0.0[m], 0.0[m])`.
- **2026-12-06 (America/Denver), C286, during its implementation (TASK-009), before the lean schemas' code.**
  Section D1 said that the listed schemas keep every check of 0.2; it now says that the default listing shows
  each schema's lean form (types, properties, items, enumerations and required arguments) while the interface
  checks every call against the whole schema, which keeps every check of 0.2. Reason: with the whole schemas,
  the nine listed definitions measured 5,894 characters of compact JSON against 6,578 for 0.2's thirteen, and
  most of their length was bounds that a call meets without reading them. No bound, refusal or outcome changes;
  `--tools all` lists the whole schemas.
- **2026-12-06 (America/Denver), C286, during its implementation (TASK-010), before the code of the following
  pages.** Section D5: the argument `cursor` of `changes` is optional, and without it `changes` returns the first
  page, because 0.2's numeric cursor `"0"`, which the worked example sent for the first page, is no longer read;
  the worked example of `changes` omits it. A listing that 0.2 refused as `result_too_large` because the page
  passed the bound is now a fitted page, as section D5 says; the protocol case that showed 0.2's refusal shows
  the fitted page, and the case of one item alone over the bound shows the refusal.
- **2026-12-06 (America/Denver), C286, during its implementation (TASK-015), before the adapter's code.** Section D1
  says that a next step names only operations of the listing that serves it. The interface's next steps already
  followed the listing (TASK-009); the adapter's own answers to a call past its time limit and to an error of the
  interface still named `state` and `reconcile` in the default listing, which does not offer them, and now name
  `design` and the same request sent again. With `--tools all` the texts of 0.2 are kept. No bound, refusal or
  outcome changes.
- **2026-12-07 (America/Denver), C286, after its development round (TASK-018), before the repairs' code.** Section
  D11 adds four repairs that the round's replacement attempts showed: the purpose of `replace` states its rules;
  a replacement refused before submission names every problem of its arguments, and a refusal of `set` names
  every parameter that cannot be set; `inspect` refuses a field group that the service does not support as
  `invalid_arguments` naming the groups, where 0.2 answered `service_error`; and in the default listing the next
  step of an accepted change with `detail: true` points to `changed_parts` and `design` instead of an
  inspection. No bound changes; the identifier stays `ontokin.author/0.3`.
- **2026-12-07 (America/Denver), C286, after two further development attempts, before the amendment's code.**
  D11 is amended: a replacement's `replacement` adds `bindings`, the new part's initializers as source text in
  the design view's form, because both further attempts read the new part's bindings with further requests;
  and the next step of item 4 no longer points to `design`, which one of them followed. No bound changes; the
  identifier stays `ontokin.author/0.3`.
- **2026-12-07 (America/Denver), C286, after its first after-measurement (TASK-020), before the repairs' code.**
  Section D12 is added because the measurement missed the exit measure on construction. `components` gives the
  request form of `instantiate` and the rule that a value names the assembly's value by its path. Each derived
  value in `design` has its path. Each part that `instantiate` adds carries its bindings in the change result,
  or `bindings: "left_out"` where they would pass a bound. The next step with `detail: true` names those
  bindings. Under DEC-013 the first after-measurement becomes a development measurement. No bound, refusal or
  outcome changes; the identifier stays `ontokin.author/0.3`.
