# C280: the account of the corrected shell's sessions

The account of REQ-023 to REQ-026 (TASK-030 to TASK-033). Its data is in
[evidence/SESSIONS.json](evidence/SESSIONS.json), built by [sessions/session_entry.py](sessions/session_entry.py)
from each session's raw records after [sessions/verify_session.py](sessions/verify_session.py) read its store.
The raw records stay outside Git (REQ-038) as the archive `c280-sessions.tar.gz`:

- 87 files, 674,690,634 bytes before compression; the archive 208,955,131 bytes, SHA-256
  `f4006e61…8e9a4d`, extracted and verified file by file against its inventory (SHA-256 `0f4a3e62…5928`);
- held in two places: `OntoKin-local/c280/archive` and "Mac internal disk", a new directory of its own,
  apart from C275 to C279's copies, whose copy has the same SHA-256.

**Model and client.** One model, `claude-opus-5-5` at effort `medium`, reported by the client for every
message. The client was Claude Code 2.1.332, run headless on the owner's subscription under the owner's
authorization of 2026-12-01, as [MODEL-SESSIONS.md](MODEL-SESSIONS.md) records. No API key was read or used.

**Ceiling.** Three sessions of this scope; with C279's three, six of the authorized eight; two remain. None
was repeated, none failed, none was stopped by a limit, and none had an intervention.

| Session | Started (UTC) | Seconds | Tool calls | Limits |
| --- | --- | ---: | ---: | --- |
| 1 construction | 2026-12-03T02:51:21Z | 180.39 | 34 | 1,800 s, 80 |
| 2 edits | 2026-12-03T02:54:53Z | 119.54 | 34 | 900 s, 40 |
| 3 refusals | 2026-12-03T02:57:17Z | 63.03 | 17 | 900 s, 40 |

**Failed tool calls.** Two tool calls returned an error; in each the accepted revision was unchanged and
the answer named it, and the model's next request of the same kind succeeded:

- session 1, call 9, `discover`: `service_error` with `OKL-E-REVISION`, "The cursor is invalid or belongs to
  a different immutable inspection context". The model had sent the cursor of call 8 without call 8's
  filter; it sent it again with the filter (call 10), which succeeded.
- session 2, call 5, `inspect` of every object's identity: `result_too_large`, 25,310 bytes against 16,384,
  with a suggested limit of 4. The model read the help on `edit` and asked again with that limit (call 7).

Session 3's four `inspect` calls with hyphenated paths (calls 6, 7, 9 and 10) returned no item and no error;
the model then found the parameters by element identity. The two refusals of session 3 are the ones its
instructions ask for, and they are listed under it.

The instructions' new parenthesis ("each tool result has a size bound, so inspect a few items or field
groups at a time", REQ-026) stands against C279's four `result_too_large` errors and its editing session's 40
of 40 calls: this scope's sessions met one such error, and the editing session used 34 of 40 calls. These
are three sessions of one model; they show no cause.

**Repository revision.** All three sessions ran at `4c7b7225`, the checkpoint at the end of PHASE-006. Two
new check scripts, used by no session, were untracked in the worktree while they ran
(`checks/noncar_check.py` and `measure/measure_sessions.py`). Every action of the model on the project was a
tool call of the production adapter, the client had no tool of its own, and no change was made to the
judged source by hand between calls.

This account supports no statement about other models, other objects, the repeatability of sampling, or an
advantage over another workflow.

## Session 1: construction (180.39 s, 34 tool calls; limits 1,800 s and 80)

The instructions: [sessions/INSTRUCTIONS-1-construction.md](sessions/INSTRUCTIONS-1-construction.md), C279's
text with the parenthesis.

**Starting revision.** The prepared project, `sha256:ec9939b5…ea63` ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)).
It holds no body component.

**What the model did.**

1. It read the card and the help on construction and parametric geometry, then discovered the placeable
   components and inspected them and the dimensions of `car`.
2. It added the three body components with `instantiate`, each dimension parameter given the same-named
   dimension of `car`, and left `closure_gap` at its declared 0.25 mm "because `car` has no matching
   dimension":
   - `car.front_body` (FrontBody), revision `e79abf68…`;
   - `car.cabin` (Cabin), revision `a403b010…`;
   - `car.rear_body` (RearBody), with `roof_height` bound to `car.roof_height`, revision `65d3e06a…`.
3. It inspected the binding (`car.rear_body.arch_radius` resolves to 0.36095 m and depends on
   `car.arch_radius`), requested a preview and quoted the code `756A`, printed only in the image.

**Its reading of the first preview**, in its words: "a smooth three-box sedan shell", whose parts "join
without visible seams", with two observations: the cabin is "the same flat grey as the body, so no windows
show", which it judged could not be changed by an ordinary edit, and "a visible ring of clearance between
each tire and its arch".

**The correction from the preview.** The model chose it itself; the instructions name no component,
parameter or value. It changed `car.arch_crown_clearance` from 45 mm to 30 mm, "still above
`car.arch_minimum_clearance` (20 mm)", "to make the arches hug the 205/55 R16 tires more closely"; the
answer listed the front body, the cabin and the rear body as changed (revision `56ba7910…`). Of the second
preview it said the gap "is narrower, but at this image size the difference is small", with "no breaks and
no wheel interference".

The correction moves the shell to a crown clearance of 30 mm, which none of the readiness gate's eight
configurations (45 and 60 mm) covers. The judged revision is checked at its own dimensions in PHASE-008
(`evidence/SHELL-CHECKS.json`); [EDITS.md](EDITS.md)'s tables, computed at 45 mm, are compared from the
judged revision's own expressions, and the differences that follow from 30 mm are not findings against the
model.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0 |  |
| 2 | help | 1050 | 0.0 |  |
| 3 | help | 1110 | 0.0 |  |
| 4 | discover | 3306 | 0.09 |  |
| 5 | state | 562 | 0.29 |  |
| 6 | discover | 6195 | 0.14 |  |
| 7 | discover | 6749 | 0.13 |  |
| 8 | discover | 7473 | 0.13 |  |
| 9 | discover | 421 | 0.07 | error: `service_error`, `OKL-E-REVISION` (a cursor sent without its filter) |
| 10 | discover | 7578 | 0.18 |  |
| 11 | discover | 2932 | 0.17 |  |
| 12 | inspect | 3228 | 0.13 |  |
| 13 | inspect | 1697 | 0.13 |  |
| 14 | inspect | 2929 | 0.13 |  |
| 15 | inspect | 2276 | 0.13 |  |
| 16 | inspect | 1440 | 0.11 |  |
| 17 | inspect | 4032 | 0.14 |  |
| 18 | instantiate | 1440 | 5.34 | accepted |
| 19 | instantiate | 1412 | 6.48 | accepted |
| 20 | instantiate | 1435 | 9.37 | accepted |
| 21 | inspect | 1093 | 0.16 |  |
| 22 | inspect | 2988 | 0.15 |  |
| 23 | preview | 1920 | 22.74 | (image) |
| 24 | inspect | 2109 | 0.19 |  |
| 25 | help | 672 | 0.0 |  |
| 26 | help | 609 | 0.0 |  |
| 27 | discover | 902 | 0.15 |  |
| 28 | inspect | 549 | 0.15 |  |
| 29 | inspect | 1030 | 0.18 |  |
| 30 | inspect | 3120 | 0.16 |  |
| 31 | inspect | 2306 | 0.16 |  |
| 32 | inspect | 1035 | 0.16 |  |
| 33 | edit | 1537 | 11.08 | accepted |
| 34 | preview | 1921 | 22.49 | (image) |

## Session 2: the two declared edits (119.54 s, 34 tool calls; limits 900 s and 40)

The instructions: [sessions/INSTRUCTIONS-2-edits.md](sessions/INSTRUCTIONS-2-edits.md). The store is session
1's, continued; the starting revision is session 1's last, `sha256:56ba7910…af69`.

**Edit 1, the wheelbase**, request `wheelbase-2700-a1`, accepted at `sha256:61d7c8e6…66e9`. The store read
shows the cabin's and the front body's geometry changed and the front wheel references moved; the rear body
and the rear wheels unchanged. The model reported the overall length 4.4 m and the front axle station
3.55 m, with both overhangs 0.85 m. It wrote the value as `2.7[m]`, not `2700[mm]`, and said so itself:
"The value is the same; only the unit spelling differs from the rest of the source." This is recorded as a
finding of the session; the value is the declared one.

**Edit 2, the overall height**, request `height-1500-a1`, accepted at `sha256:81923f59…33f7`, the judged
shell. The store read shows the cabin's and the rear body's geometry changed; the front body and every wheel
unchanged. The model reported the roof height 1.5 m.

Both previews reported a changed framing (the longer car, then the taller one); the model said that the two
contact sheets "can't be compared pixel for pixel". The comparable pairs are rendered under one framing in
PHASE-008 (`evidence/VIEWS.json`). It quoted the code `CSRL`.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0 |  |
| 2 | state | 821 | 3.0 |  |
| 3 | help | 1110 | 0.0 |  |
| 4 | help | 531 | 0.0 |  |
| 5 | inspect | 335 | 0.18 | error: `result_too_large` (25,310 bytes against 16,384) |
| 6 | help | 609 | 0.0 |  |
| 7 | inspect | 9963 | 0.15 |  |
| 8 | inspect | 1403 | 0.15 |  |
| 9 | inspect | 275 | 0.16 |  |
| 10 | inspect | 1011 | 0.15 |  |
| 11 | inspect | 1008 | 0.18 |  |
| 12 | inspect | 1011 | 0.16 |  |
| 13 | inspect | 1903 | 0.15 |  |
| 14 | inspect | 1697 | 0.16 |  |
| 15 | inspect | 1462 | 0.17 |  |
| 16 | inspect | 1440 | 0.16 |  |
| 17 | inspect | 1463 | 0.17 |  |
| 18 | inspect | 1457 | 0.15 |  |
| 19 | inspect | 1464 | 0.15 |  |
| 20 | edit | 1826 | 10.1 | accepted |
| 21 | inspect | 1903 | 0.2 |  |
| 22 | inspect | 1711 | 0.16 |  |
| 23 | inspect | 1462 | 0.15 |  |
| 24 | inspect | 1011 | 0.17 |  |
| 25 | inspect | 1008 | 0.15 |  |
| 26 | inspect | 1440 | 0.17 |  |
| 27 | preview | 2053 | 22.6 | (image) |
| 28 | edit | 1473 | 10.18 | accepted |
| 29 | inspect | 1439 | 0.19 |  |
| 30 | inspect | 1464 | 0.15 |  |
| 31 | inspect | 1903 | 0.15 |  |
| 32 | inspect | 995 | 0.17 |  |
| 33 | inspect | 1711 | 0.15 |  |
| 34 | preview | 2053 | 22.78 | (image) |

## Session 3: the two refusals (63.03 s, 17 tool calls; limits 900 s and 40)

The instructions: [sessions/INSTRUCTIONS-3-refusals.md](sessions/INSTRUCTIONS-3-refusals.md), with
`{STALE_REVISION}` replaced by `sha256:81923f59…33f7`, the revision at which session 2 ended. The store is
a copy of session 2's. Before the model started, the launcher, as the scripted second client, made the
declared edit `car.rear_track = 1560[mm]` (request `second-client-1`), accepted at `sha256:3dfd7a0e…83f4`;
that edit and session 3's own are not on the judged line.

1. **The value without a unit**, `car.ground_clearance = 150` (request `gc-150-unitless-1`): refused,
   `invalid_candidate`, `OKL-E-UNIT` "Expected Length, received Int", with the accepted revision
   `3dfd7a0e…` unchanged. The model sent `150[mm]` against the same revision (request `gc-150mm-2`):
   accepted, `sha256:c41cd634…b222`.
2. **The replaced revision**, `car.body_width = 1820[mm]` expecting `81923f59…` (request
   `bw-1820-stale-1`): refused, `stale_revision`, `OKL-E-REVISION`, naming the accepted revision
   `c41cd634…` and "Inspect the accepted revision and edit against accepted_revision". The model inspected
   that revision and sent the edit against it (request `bw-1820-2`): accepted, `sha256:c1d35a62…508b`.

The store read confirms for each refusal that the accepted revision is the same before and after and that
the refused candidate was never accepted. The model described the replaced revision as that "of an earlier
preview, which the service had already marked out of date": its own description; the revision is the one
the instructions gave. The session made no preview, so its code `VBWB` was never shown to it, and its report
does not quote one.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0 |  |
| 2 | state | 819 | 3.04 |  |
| 3 | help | 609 | 0.0 |  |
| 4 | help | 1110 | 0.0 |  |
| 5 | inspect | 3393 | 0.16 |  |
| 6 | inspect | 275 | 0.15 | no item (a hyphenated path) |
| 7 | inspect | 275 | 0.15 | no item (a hyphenated path) |
| 8 | help | 531 | 0.0 |  |
| 9 | inspect | 275 | 0.16 | no item (a hyphenated path) |
| 10 | inspect | 275 | 0.15 | no item (a hyphenated path) |
| 11 | inspect | 1439 | 0.19 |  |
| 12 | edit | 945 | 0.49 | refused `invalid_candidate`, `OKL-E-UNIT` |
| 13 | edit | 1519 | 11.33 | accepted |
| 14 | edit | 710 | 0.33 | refused `stale_revision`, `OKL-E-REVISION` |
| 15 | inspect | 998 | 0.15 |  |
| 16 | inspect | 1017 | 0.16 |  |
| 17 | edit | 1508 | 11.24 | accepted |

## The judged shell

The revision at which session 2 ends, `sha256:81923f5931e1b79e6f19445dbfb9839da212a9cf2406c32cfbb94c376b7a33f7`:
the model's construction, its correction from the preview (crown clearance 30 mm) and the two declared edits
(wheelbase 2,700 mm, overall height 1,500 mm). It is delivered fresh and judged in PHASE-008.
