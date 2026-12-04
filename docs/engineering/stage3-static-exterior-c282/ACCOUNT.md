# C282: the account of the sessions

The account of TASK-030 and TASK-031 (REQ-025, REQ-012, REQ-022, REQ-018, REQ-023, REQ-024, REQ-021,
REQ-039). Its data is in [evidence/SESSIONS.json](evidence/SESSIONS.json). For each session the entry
was built by [sessions/session_entry.py](sessions/session_entry.py) from the raw records, after
[sessions/verify_session.py](sessions/verify_session.py) had read the store. The counts were derived by
[sessions/session_counts.py](sessions/session_counts.py) from each session's event stream, and that script
checks them against the adapter's log. The tests of the session tools ran against this evidence: 12 tests,
12 passed, none skipped.

The raw records stay outside Git as the archive `c282-sessions.tar.gz`:

- **Contents.** 154 files, 1,228,953,275 bytes before compression. The archive is 374,335,092 bytes, SHA-256
  `11fb7189…109e`.
- **Verification.** It was extracted into a new directory and verified file by file against its inventory
  (SHA-256 `53a89ab5…2282`): no file missing, changed or extra.
- **Two places.** `OntoKin-local/c282/archive` on the external disk, and "Mac internal disk", a new directory
  of its own apart from C275 to C281's copies. The second copy has the same SHA-256.

**Model and client.** One model, `claude-opus-5-5` at effort `medium`, which the client reported for every
message. The client was Claude Code 2.1.332, run headless on the owner's subscription under the owner's
authorization of 2026-12-03 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md), TASK-002), as
[MODEL-SESSIONS.md](MODEL-SESSIONS.md) records. No API key was read or used.

**Repository revision.** All five sessions ran at `3eb0f35c`, with a clean tree. That commit holds the
readiness record, the criteria's hashes and the scope's checks as of `4f3c450b`. The interface served was
the frozen one (`sha256:f3172cca…1f86`), which the launcher checked at each start. Every action of the
model on a project was a tool call of the production adapter. The client had no tool of its own, and
no change was made to a source by hand between calls (`verify_session.py`:
`every_action_is_an_adapter_tool_call`; no interventions).

## The ledger and the ceilings

Six sessions were authorized: five planned and one contingency, the latter only on a failure. All five
planned sessions finished with `success`. None failed, was interrupted, stopped at a limit or was
repeated, and none had an intervention. The contingency session was not used.

| Session | Started (UTC) | Seconds | Tool calls | Output tokens | Cache-read tokens | Limits: seconds, calls, output, cache-read |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 body | 2026-12-04T05:59:44Z | 174.93 | 37 | 11,926 | 696,269 | 1,800; 80; 40,000; 3,000,000 |
| 2 detail | 2026-12-04T06:03:03Z | 258.19 | 40 | 13,412 | 1,241,929 | 1,800; 80; 40,000; 3,000,000 |
| 3 edits | 2026-12-04T06:07:45Z | 339.72 | 36 | 8,483 | 870,517 | 1,200; 60; 25,000; 1,600,000 |
| 4 recoveries | 2026-12-04T06:14:28Z | 133.72 | 16 | 3,696 | 201,288 | 900; 40; 25,000; 1,600,000 |
| 5 enclosure | 2026-12-04T06:17:00Z | 168.85 | 30 | 7,561 | 363,416 | 900; 40; 25,000; 1,600,000 |
| **5 of 6 used; the contingency remains** | | **1,075.21** | **159** | | | |

The tokens are those the client reported in its final `result` event. Every one is within its ceiling.

## The counts

From [sessions/session_counts.py](sessions/session_counts.py) on the five raw directories:

- **Totals.** 159 tool calls, every one answered. 7 errors, 3 refusals, 1 rejected candidate, 1 `not_found`
  and 0 interventions.
- **Agreement.** In each session the adapter's log has the same number of calls and the same calls flagged
  as errors.

| Session | Call | Tool | Answer | What the model did next |
| --- | ---: | --- | --- | --- |
| 1 | 18 | `inspect` | error `service_error`: "fields requires distinct supported field groups" (it asked for `source`, `members` and `signature` of a class) | probed `reconcile` (call 19), then asked for `source` alone, which succeeded |
| 1 | 19 | `reconcile` | `not_found` for its own made-up request id `probe`: nothing committed | went on reading the Hood's source |
| 1 | 21 | `instantiate` | refused, `not_instantiable`: a parameter `zz_probe` that Hood does not have. Its own probe of the refusal form; not submitted, the accepted revision unchanged | discovered the components, then added the five panels, each accepted at the first request |
| 2 | 35 | `inspect` | error `result_too_large` (37,156 bytes against 16,384) for every value of the cabin | asked for `car.cabin.mounting` and then `car.cabin.geometry` alone, which succeeded |
| 3 | 25 | `inspect` | error `service_error`: `position_m` is no field group | asked the same of the replaced wheel (call 26) |
| 3 | 26 | `inspect` | the same error | tried `placement` (call 27) |
| 3 | 27 | `inspect` | the same error | read `help limits`, then asked for `identity` and `parameters`, which succeeded |
| 4 | 5 | `edit` | refused, `invalid_candidate`, `OKL-E-UNIT` "Expected Length, received Int.". The rejected candidate `sha256:f355a4f0…`; the accepted revision unchanged | sent `1500[mm]` against the same revision, accepted |
| 4 | 8 | `inspect` | error `result_too_large` (51,096 bytes) for the identity of every object | inspected `car.windshield` alone, which succeeded |
| 4 | 13 | `edit` | refused, `stale_revision`, `OKL-E-REVISION`; it named the accepted revision `b6669f75…` | inspected the ground clearance at that revision, then sent the edit against it, accepted |
| 5 | 9 | `discover` | error `service_error`: a cursor sent without the filter that produced it ("belongs to a different immutable inspection context") | discovered by name (`Case.`, `DisplayGlass.`, `KnobPointer.`), which succeeded |

**How the invalid value arose.** Session 4's value `1500` without a unit came from its instructions,
which asked for it "exactly as written here". Its stale revision also came from its instructions (the
revision the session started from, `{STALE_REVISION}` filled in by the launcher), and the session's own
first accepted edit had made it stale. Every other error was the model's own request, and each was
answered by a bound or a rule of the interface, with the accepted revision unchanged.

## Session 1: the body (174.93 s, 37 tool calls)

Instructions: [sessions/INSTRUCTIONS-1-body.md](sessions/INSTRUCTIONS-1-body.md). Starting revision: the
prepared project `sha256:ec6eea48…9a35` ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)), with no component.

- **Reading.** It read the card and the help on construction, parametric geometry and inspection,
  discovered the components, and inspected `car` and the Hood's parameters. It probed the refusal form
  twice (calls 19 and 21 above).
- **Construction.** It added the five body panels with `instantiate`. Each dimension parameter was set
  to the same-named dimension of `car`, and its paint to `car.paint`:
  - `car.hood` (`add-hood-1`): `f52c26d4…`;
  - `car.cabin`: `ea9e4f53…`;
  - `car.rear_quarter`: `e3b79173…`;
  - `car.front_bumper`: `29d59d7c…`;
  - `car.rear_bumper`: `ca859a30…`.
- **Left at their defaults.** `arch_leg`, `greenhouse`, `cabin_start`, `cabin_length` and `closure_gap`,
  which have no same-named dimension in `car`. It did not add the closure strips: each bumper creates
  its own, and it saw that a separate one would duplicate it.
- **Its reading of the preview.** It said the body is "one connected shell" and that the arches sit at the
  axle stations. It also noted that the window openings were empty and that the thin roof hardly shows in
  the front and side views. It made no correction. The host's look at the same image: the roof is one
  surface, level at its middle, so the orthographic front and side views see it edge on. The three-quarter
  view shows it. The readiness views recorded the same thing ("no roof rail").
- **Session code.** It quoted `G3GN`, printed only in the image.

## Session 2: glazing, lamps and wheels (258.19 s, 40 tool calls)

Instructions: [sessions/INSTRUCTIONS-2-detail.md](sessions/INSTRUCTIONS-2-detail.md). Starting revision:
session 1's last, `ca859a30…`, in the same store.

- **Construction.** It added ten components, each accepted at the first request, ending at `3afc59c6…`:
  the windshield, the side glazing, the rear window, the head lamps, the tail lamps and the four
  `WheelSet`s. Every dimension parameter was set to the matching value of `car`, for the wheels
  `axle_station`, `track_offset`, `hub_height`, `rim_diameter`, `outer_radius` and `section_width`. Each
  wheel's `side` was set as a literal, 1 or −1.
- **Inspection.** It checked the binding by inspection: the windshield, the side glazing and its `.left`,
  `car.head_lamps.left` and `car.wheel_rear_right`. It hit the result bound once (call 35).
- **Its reading of the preview.** It checked the side window's opening against the cabin's values (1.380 to
  2.216 m along the car, 0.92 to 1.45 m high) and the glass's cover of it. It saw the lamps on the nose
  and the rear face, and the hubs centred in the arches. It made no correction. The host's look agrees:
  the complete exterior, with glass at all three openings, lamps at both ends and four wheels in their
  arches.
- **Session code.** It quoted `K7PK`.

## Session 3: the dimension change, the replacement and the appearance change (339.72 s, 36 tool calls)

Instructions: [sessions/INSTRUCTIONS-3-edits.md](sessions/INSTRUCTIONS-3-edits.md). Starting revision:
`3afc59c6…`.

1. **Exercise 1, the wheelbase 2,600 → 2,700 mm**, one edit, accepted at `f47e99b7…`. It reported that the
   overall length went from 4.3 to 4.4 m and the front axle station from 3.45 to 3.55 m, that the overhangs
   stayed, and that 15 front parts changed while the rear parts stayed. It previewed the pair with
   `compare_with`.
2. **Exercise 2, the four wheel sets `WheelSet` → `WheelSetDished`**, with `replace` under new names
   (`dished_front_left` and the others). The last was accepted at `331906fb…`. In each request it set all
   seven bound values itself, so the result lists them under `set`, with `carried` empty and `dropped`
   empty. Its report that "the tool carried no values over automatically" describes its own choice: no
   value was left for the interface to carry. It compared the old and new rims and previewed the pair.
3. **Exercise 3, the paint** `rgba(0.1, 0.22, 0.42, 1)` → `rgba(0.55, 0.08, 0.06, 1)`, one edit of
   `car.paint`, accepted at `3dc401e0…`. It reported 7 painted parts changed and the glazing, lamps and
   wheels unchanged. It previewed the pair.

The **judged revision** is `3dc401e0…cfaa`, the last revision of exercise 3. It quoted `G494`.

**The model's observation of the comparison's frame report.** It noted that the pair's frame report gives
the "before" side view a width of 4.4 m, where the car before the change was 4.3 m long, and that it
"relied on the images and parameters". The record bears it out: the frame report gives the same extents for
both halves. The cause is in `ontokin/authoring/blender_studio.py` (`projected_extents`). Each half's width
is measured as twice its furthest reach from the shared frame centre. That decides correctly whether the half
lies inside the frame, which is all that `pair.frame_report` claims ("says per view whether each lies
inside"). But the field names `width_m` and `height_m` read as the half's own size. Session 4's model
noticed the same in the height pair (1.502 m for both halves). This is a finding against the frozen
interface, recorded and not repaired between sessions. It changes no verdict: the camera, the frame and
the containment are right, and the images show the true sizes. A preview's description says that it "is
for looking, not proof of geometry".

**Its remark on the paint.** In the rear view the red tail lamps "barely stand out against the red paint".
It is carried to the judged views.

## Session 4: the invalid edit and the stale revision (133.72 s, 16 tool calls)

Instructions: [sessions/INSTRUCTIONS-4-recoveries.md](sessions/INSTRUCTIONS-4-recoveries.md). Starting
revision: the judged revision `3dc401e0…`.

- **Exercise 4.**
  - The edit of `car.overall_height` to `1500`, as instructed, was refused (call 5) with the unit
    diagnostic. The accepted revision kept its bytes.
  - It then sent `1500[mm]`, accepted at `b6669f75…`. It reported the cabin, the rear quarter, the
    windshield, the rear window and both side glazing parts as changed, and the other 25 parts as
    unchanged. It said that the glazing followed the cabin, both reading `car.roof_height`.
  - The comparing preview showed only the roof and the glass taller.
- **Exercise 5.**
  - The ground clearance to `150[mm]` against `3dc401e0…`, as instructed, was refused as stale (call 13),
    and the answer named `b6669f75…`.
  - It inspected the clearance there, then sent the edit against it, accepted at `dd3e1ff9…`.
  - It reported the cabin, both bumpers, the hood and the rear quarter as changed, and the height change
    kept.
- **Session code.** It quoted `Q9WZ`.

## Session 5: the non-car enclosure (168.85 s, 30 tool calls)

Instructions: [sessions/INSTRUCTIONS-5-enclosure.md](sessions/INSTRUCTIONS-5-enclosure.md). Starting
revision: the prepared enclosure `sha256:119b4867…`, in a new store ([NONCAR-TASK.md](NONCAR-TASK.md)).

- **Construction.** It added the case, the display glass and two `KnobDome`s, each bound to `enclosure`,
  ending at `5b8f5273…`. Neither the case nor the glass has a value named `display_left` in `enclosure`.
  It bound that parameter to `enclosure.display_margin`, as the prepared plan does, and said this was an
  assumption.
- **Widening.** It widened the enclosure 240 → 300 mm with one edit, accepted at `eef1eef6…`. It reported
  `display_right` 170 → 230 mm and `control_station` 205 → 265 mm, as NONCAR-TASK.md expects, and previewed
  the pair.
- **Replacement.** It replaced the upper knob with `KnobPointer` as `knob_upper_pointer`, accepted at
  `50a6667e…`. Here it set nothing: `station`, `face`, `height` and `side` were carried, and none was
  dropped. It previewed the pair.
- **The view labels.** It noted that the label "SIDE" shows the enclosure's front face. The contact
  sheet's views are named for the car's axes, and the enclosure's front face looks along the car's side
  axis. It is an observation of the naming, not a fault of the delivery.
- **Its own count.** It quoted `QUP7`, and reported using "28 of the 40 tool calls". The record shows 30.

## What the host supplied and what the model constructed

| The host supplied | The model constructed |
| --- | --- |
| The prepared starting projects: the car's named dimensions and paint with no component ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)), and the enclosure's ([NONCAR-TASK.md](NONCAR-TASK.md)) | Every part of the exterior and of the enclosure, added by its own `instantiate` and `replace` requests (5 in session 1, 9 in session 2, 4 replacements in session 3, 4 instantiations and 1 replacement in session 5) |
| The reusable components, declared in the projects: the five body panels with their closure strips, the glazing, the lamps, the two wheel sets, the case, the glass and the two knobs | The binding of every component parameter to the object's named values, chosen by the model, including `display_left` to `display_margin` |
| The instructions of each session and the system text ([sessions/](sessions/)) | Every edit of the five exercises and the enclosure's widening, and the recovery from each refusal |
| The interface: 13 tools of the production adapter, its help, its bounds and its renderer | Its reading of each preview and each comparison, and its decision to make no correction |
| The launcher, the store between sessions 1 and 4, and the stale revision's value in session 4's instructions | Nothing else: no intervention, no edit by hand, no second client |

This account supports no statement about other models, other objects, the repeatability of sampling, or an
advantage over another workflow.
