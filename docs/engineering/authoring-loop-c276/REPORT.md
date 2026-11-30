# C276 report: the authoring loop on the keyed rack, and the adoption of the 2026-11-30 direction

State: **integrated development** (OK-ENG-009) for the concise interface, the MCP adapter and the
render path once merged; **experimental**; no release, no destination qualification and no product
acceptance. Task record: [docs/workflow/tasks/C276](../../workflow/tasks/C276/task.json).
Requirements: TRD-20261130-430113A4. Plan: PLAN-20261130-50B5C661.

## Result

1. **The direction is on record.** The dated [decision record](../direction-20261130/DECISION.md)
   adopts the owner's direction of 2026-11-30 (capability first, formal comparison paused with a
   resume condition), and STATUS, CURRENT, docs/README.md, AGENTS.md and README.md point to it.
   GOAL.md's new wording is drafted on the branch and **awaits the owner's approval**; it is not
   integrated before that approval.
2. **A concise, separately identified interface**, `ontokin.author/0.1`
   ([specification](../authoring-interface/SPECIFICATION.md), [card](../authoring-interface/CARD.md)),
   wraps the existing program service at `ontokin.agent/0.2` without changing it. The routine
   one-object edit of the keyed rack returns **1,402 to 1,404 bytes** at the final revision against
   RH's engineering acceptance target of 2,048 bytes; the same edit on the existing route returns
   30,400 bytes ([measures](MEASURES.md)). Refusals name the unchanged accepted revision; a lost or
   late response is an unknown outcome reconciled by the request identity; artifacts are handles.
3. **A production MCP adapter** (`python -m ontokin.authoring serve`, standard library only, in
   one process with the service) passed 13 executed protocol cases, including version agreement,
   bounds, schema refusals, a timeout, a lost response, a cancelled call and resource reads
   ([PROTOCOL-CASES.json](evidence/PROTOCOL-CASES.json)).
4. **A rendered preview** with the pinned Blender 5.2.5 LTS returns one contact sheet of four
   labelled views, bound to its revision, GLB hash, camera, renderer and settings; framing is kept so
   that a 0.1 m change shows as 22 pixels; a failed, timed-out or cancelled render registers nothing
   ([framing control](evidence/FRAMING-CONTROL.json), [import inspection](evidence/IMPORT-INSPECTION.json)).
5. **A model performed the loop.** In three sessions of its own on 2026-11-30, `claude-opus-5-5`
   through Claude Code used only the adapter: it inspected the rack, edited, looked at the preview,
   and made a second edit whose reason refers to what the preview showed; the invalid value and the
   stale revision were refused with nothing changed; and it edited the second object, a small wall
   cabinet. No intervention. ([account](ACCOUNT.md), [sessions](evidence/SESSIONS.json)).

## Limits, in one place

- The interface is **experimental**: one source profile (construction-0.1) through one service
  binding (`ontokin.agent/0.2`); edits replace authored literal initializers only; creating a
  project is a host command.
- **One host** (the owner's Mac, macOS 26.6.2 arm64, CPython 3.12.13).
- **One model** (`claude-opus-5-5`, effort medium, Claude Code 2.1.332 on the owner's subscription)
  in **three sessions**; the client adds its own lines to each thread, the account's email address
  among them, so isolation from the account identity is not established.
- **Two objects**: the keyed rack (18 parts, plus a 100-part variant for scoping) and one small wall
  cabinet. Nothing here supports a statement about other models, objects or hosts.
- A **Blender render is a preview** for inspection, not a destination qualification and no evidence
  about normals.
- **2,048 bytes is an engineering acceptance target** that RH proposed, not a standard; the measured
  values stand beside it. The envelope that the client receives is about 2.2 times the result
  (3,067 bytes for V1), because it carries the result as structured content and again as text.
- **No comparison**: no formal comparative trial ran, X3's remeasurement was not made, no token
  reduction is claimed, and nothing here shows that OntoKin is better than another workflow. No later
  stage (curved geometry, the car, textures, authored motion, Unreal) exists or was started.

## What the interface reaches, and what it does not

- Reachable: `ontokin.agent/0.2` (construction-0.1 source, its program store, `ontokin.glb/0.2`
  delivery and the semantic sidecar built with `build_semantic_manifest`).
- Not reachable through the concise interface, and claimed for nothing: `ontokin.agent/0.1` and
  `ontokin.agent/0.3` to `ontokin.agent/0.22`, their profiles and destinations. They answer exactly
  as before: the C272 qualification and the routine driver are the scope's checks of that
  (`evidence/CHECKS.json`, written with the checks).

## Shared code that changed

| File | Change | Tests that cover it |
| --- | --- | --- |
| `ontokin/*.py` (the historical modules) | **none**; the service's implementation identity stays `sha256:92057574…bb2d80` | the whole unit suite of the routine driver |
| `pyproject.toml` | one package entry, `_ontokin_reference_payload.ontokin.authoring`; `dependencies = []` kept | C272's qualification builds and installs the wheel |
| `tools/check_local.py` | resolves the temporary directory for its child steps (REQ-034) | `tests/test_local_checks.py` (5 new tests) and the routine driver's own run |

All new product code lives in `ontokin/authoring/` (11 files, 2,007 lines). The adapter itself is
`mcp_server.py` (238 lines) with the scripted client `mcp_client.py` (101 lines). From C274's bridge
(62 lines, unchanged) it reuses only the shape of the forwarding loop: one line in, one dispatch,
one line out. It imports nothing from the trial tree, reads no trial variable and opens no socket.

## Rendering, normals and silhouettes

The geometry that Blender renders is the delivered GLB of the accepted revision, obtained through
the service's export; there is no second export path, and the studio script applies no modifier,
merge, normal recalculation or mesh edit. After import, every imported mesh is compared with the
GLB's own accessors under the declared Y-up to Z-up conversion: on the rack, 18 objects with a
largest coordinate difference of 0.0 m, and every one of 23,400 imported corner normals equals a GLB
normal at the same position (0.0 degrees). A control with one vertex moved by 1.0e-3 m fails the
check. The four views of the rack before and after V1 were inspected by eye: the silhouettes match
the source's boxes and spheres, and nothing appears merged or reshaped. **The existing
strict-normal failure stays failed**; no render is cited as evidence about normals.

## The comparison's admission

The trial's admission ([TRIAL-ADMISSION.json](../localized-repair-c274/TRIAL-ADMISSION.json)) binds the
whole `ontokin/` directory and `pyproject.toml`. It no longer matches main once this scope's
product change is merged (the new subpackage and the package entry), and a resumed comparison needs
a new, separately identified admission. The records of C253 to C275 are unchanged.

## Visible output

The contact sheets are generated outputs and stay outside Git (REQ-033). Each is named in
[OUTPUTS.json](evidence/OUTPUTS.json) with its SHA-256 and its place beside the clone, and
`regenerate.py` makes the sheets without a session code again from a fresh checkout:

- the keyed rack before and after V1: `checks/render-1/rack-before-compact.png` and
  `rack-after-compact.png` under `../OntoKin-local/c276/`;
- the rack after the model's edits in session 1 (0.9 m, then 0.7 m) and session 2 (0.70 m), and the
  wall cabinet after session 3 (0.75 m tall): the sessions' own sheets, which print their session
  code, under `../OntoKin-local/c276/sessions/session-N/outputs/artifacts/`;
- the cabinet as committed: the second object's first sheet in the regeneration's reference run.

## Failures, refusals and interruptions

Every one observed in the scope, with its cause:

| What | Cause | Disposition |
| --- | --- | --- |
| The service's GLB export of the 100-part fixture fails with `OKL-E-RESOURCE` (`max_elapsed_ms`) after 32 to 35 s | the existing exporter's time for 100 animated parts exceeds the ordinary 30,000 ms ceiling on this host | reported; the interface grants no larger ceiling; the fixture is not made lighter, because its evaluation (0.8 s) is inside the ceilings and no GLB of it is required |
| A 100-part edit took 32 s inside the first implementation | the edit waited for that export | the edit now waits at most 10 s for the GLB (a bound added to the specification before its test) |
| Three focused tests failed at their first run | test assumptions: `agent_cli` has no `main`; identity pages of 20 exceed 16 KB; the injected delay applies to a retry too | the tests were corrected; no product behavior was changed to pass them |
| The first render probe's import check failed | it matched meshes by name, and four GLB meshes share the name `box` | the check now follows each object's glTF node |
| The first compact sheet came out blank | Blender's `Image.copy().scale()` on a generated image | the compact sheet is now the large one averaged over 2 by 2 pixels |
| The moved-vertex control reported a 1.8 m difference | sorted lists misalign after one moved vertex | on a failure the check now reports the distance to the nearest GLB vertex (1.0e-3 m) |
| The scripted second client's first value was refused (`not_editable`) | `second.placement` is not a parameter with an authored literal | the second client edits `second.mounts` |
| One batch command was refused by the session's safety check | it removed directories through an unguarded shell variable | it was not run; the measurements went to new directories instead |
| Two driver tests fail under the default macOS temporary directory | the known path-related baseline (symlinked `/var`) | they fail identically at the base and pass with a resolved directory, which the driver now gives its steps |
| In the model sessions: four `inspect` calls over the result bound, one with unknown field groups, three by stable ids that returned nothing; two instructed refusals | the model's choices of selector and limit; the instructions | each listed with what the model did next in the [account](ACCOUNT.md) |

No model session failed, timed out or was replaced; three of the six authorized sessions were used.
The checks of the candidate are recorded in `evidence/CHECKS.json` with their own
failures and main's known baseline.

## What the requirements ask the report to list

- The registry covers every operation and source feature that the concise interface exposes; it
  does not cover the 21 other routes, module changes, runs and resets, or surface mesh pages, and
  C221's R05 is not complete.
- The second object is a new assembly, not a variant: a cabinet body, two keyed shelves, a hinged
  door, a knob and an opening action, in one module with no import, built from the kinds of construct
  the rack's modules use. It validates and exports through `ontokin.agent/0.2` unchanged. A search of
  `ontokin/authoring/` finds no branch for either object; the one match of a rack path is an example
  in the `inspect` help text.
- The process items: the driver resolves its temporary directory; the visual-verification profile is
  prepared in the main checkout with Node.js 22.23.5 and reports ready when given that Node
  ([NODE.json](evidence/NODE.json)); the fast focused subset is `tools/check_authoring.py`; and the
  13 obsolete lease paragraphs moved unchanged into [history](history/MAIN-INTEGRATION-LEASE-HISTORY.md).
