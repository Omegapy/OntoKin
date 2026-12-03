# C281: the account of the arch-corrected shell's sessions

The account of REQ-010 to REQ-012 (TASK-011 to TASK-013). Its data is in
[evidence/SESSIONS.json](evidence/SESSIONS.json), built by [sessions/session_entry.py](sessions/session_entry.py)
from each session's raw records after [sessions/verify_session.py](sessions/verify_session.py) read its store.
The focused tests of the entry builder, which were skipped until this evidence existed, now run: 8 tests, 8
pass, none skipped (CHECKS.md).

The raw records stay outside Git (REQ-010) as the archive `c281-sessions.tar.gz`:

- 47 files, 364,171,795 bytes before compression; the archive 114,612,741 bytes, SHA-256
  `a5ae236a…7888`, extracted and verified file by file against its inventory (SHA-256 `858c921d…cbde5`);
- held in two places: `OntoKin-local/c281/archive` and "Mac internal disk", a new directory of its own,
  apart from C275 to C280's copies, whose copy has the same SHA-256.

**Model and client.** One model, `claude-opus-5-5` at effort `medium`, reported by the client for every
message. The client was Claude Code 2.1.332, run headless on the owner's subscription under the owner's
authorization of 2026-12-01 and the owner's choice of two sessions on 2026-12-03, as
[MODEL-SESSIONS.md](MODEL-SESSIONS.md) records. No API key was read or used.

**Ceiling.** Two sessions of this scope. With C279's three and C280's three, all eight of the authorized
ceiling are used, and none remains. Neither session was repeated, failed, stopped by a limit or had an
intervention.

| Ledger (cumulative, from C279) | Session | Seconds | Tool calls | Limits |
| --- | --- | ---: | ---: | --- |
| C279 | 1 construction | 165.59 | 37 | 1,800 s, 80 |
| C279 | 2 edits | 127.37 | 40 | 900 s, 40 |
| C279 | 3 refusals | 56.99 | 14 | 900 s, 40 |
| C280 | 1 construction | 180.39 | 34 | 1,800 s, 80 |
| C280 | 2 edits | 119.54 | 34 | 900 s, 40 |
| C280 | 3 refusals | 63.03 | 17 | 900 s, 40 |
| C281 | 1 construction, started 2026-12-03T15:13:40Z | 211.4 | 38 | 1,800 s, 80 |
| C281 | 2 edits and refusals, started 2026-12-03T15:17:27Z | 180.12 | 28 | 900 s, 40 |
| | **8 of 8 used; 0 remaining** | | | |

**Repository revision.** Both sessions ran at `bd483b7f`, the commit that recorded readiness and declared
the sessions. Every action of the model on the project was a tool call of the production adapter. The client
had no tool of its own, and no change was made to the source by hand between calls (`verify_session.py`:
`every_action_is_an_adapter_tool_call`, no interventions).

**Failed tool calls.** Two tool calls returned an error, both in session 2 and both `result_too_large`. In
each the accepted revision was unchanged and the answer named it with a suggested limit of 1, and the model's
next request of the kind succeeded. Three `inspect` calls (session 1, calls 13 and 19; session 2, call 9)
returned no item and no error; the model then found what it wanted by another selector. The two refusals of
session 2 are the ones its instructions ask for, and they are listed under it.

This account supports no statement about other models, other objects, the repeatability of sampling, or an
advantage over another workflow.

## Session 1: construction (211.4 s, 38 tool calls; limits 1,800 s and 80)

The instructions: [sessions/INSTRUCTIONS-1-construction.md](sessions/INSTRUCTIONS-1-construction.md), C280's
text with the arch's admitted range.

**Starting revision.** The prepared project, `sha256:07302dad…7e06` ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)).
It holds no body component.

**What the model did.**

1. It read the card and the help on construction and parametric geometry, then discovered the placeable
   components and inspected them and the dimensions of `car`, including `arch_minimum_clearance` (20 mm)
   and `arch_crown_clearance` (45 mm).
2. It added the three body components with `instantiate`, each dimension parameter given the same-named
   dimension of `car`, including the two new ones, `tire_radius` and `arch_minimum_clearance`, on FrontBody
   and RearBody. It left `closure_gap` at its declared 0.25 mm because it "is not a dimension of `car`":
   - `car.front_body` (FrontBody), request `add-front-body-1`, revision `9dbabdf6…`;
   - `car.cabin` (Cabin), request `add-cabin-1`, revision `77796683…`;
   - `car.rear_body` (RearBody), request `add-rear-body-1`, revision `306f436a…`.

   The store read shows each request adding its own part and changing no other node.
3. It inspected the binding (for example, `car.front_body.front_axle_station` depends on
   `car.front_axle_station`, `car.wheelbase` and `car.rear_overhang`), requested a preview and quoted the
   code `TYH8`, printed only in the image.

**Its reading of the first preview**, in its words: "a three-box sedan with a low hood, a sloped windshield,
a flat roof and a short trunk", with the wheels "centred in their arches". It made two observations: "The
whole shell is one matte clay grey with no window openings", which it judged an ordinary edit cannot change,
and "The arch crowns sit close over the tread, leaving only a thin dark line above each tire."

**The correction from the preview.** The model chose it itself; the instructions name no component,
parameter or value. Request `arch-crown-60mm-1` set `car.arch_crown_clearance` from 45 mm to 60 mm "to open
up that thin gap above the tires", noting that "The value stays inside the 20–85 mm range the components are
designed for." It was accepted at `sha256:5729cdf7…4def`. The store read shows the front body's, the cabin's
and the rear body's geometry changed, with no wheel and no other node changed. The model wrote the value as
`0.06[m]`, not `60[mm]`. This is recorded as a finding of the session; the value is the one it chose. Of the
second preview, at the same framing, it said: "slightly taller, rounder wheel openings and a little more
space above each tire. Nothing else changed."

The correction moves the shell to a crown clearance of 60 mm, a value that four of the readiness gate's 18
configurations cover. The judged revision is checked at its own dimensions in PHASE-005
(`evidence/SHELL-CHECKS.json`).

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0 |  |
| 2 | help | 1050 | 0.0 |  |
| 3 | help | 1110 | 0.0 |  |
| 4 | discover | 3306 | 0.09 |  |
| 5 | state | 562 | 0.32 |  |
| 6 | discover | 6794 | 0.16 |  |
| 7 | discover | 6778 | 0.14 |  |
| 8 | discover | 6220 | 0.13 |  |
| 9 | discover | 3801 | 0.13 |  |
| 10 | discover | 3816 | 0.14 |  |
| 11 | help | 531 | 0.0 |  |
| 12 | inspect | 3658 | 0.11 |  |
| 13 | inspect | 275 | 0.13 | no item (an element identity the selector did not match) |
| 14 | inspect | 1727 | 0.15 |  |
| 15 | inspect | 3009 | 0.11 |  |
| 16 | inspect | 2742 | 0.11 |  |
| 17 | inspect | 1460 | 0.12 |  |
| 18 | inspect | 1045 | 0.11 |  |
| 19 | inspect | 275 | 0.12 | no item (a class name the selector did not match) |
| 20 | discover | 2649 | 0.13 |  |
| 21 | inspect | 1483 | 0.11 |  |
| 22 | instantiate | 1440 | 5.56 | accepted |
| 23 | instantiate | 1412 | 7.13 | accepted |
| 24 | instantiate | 1435 | 10.06 | accepted |
| 25 | inspect | 1805 | 0.15 |  |
| 26 | inspect | 2676 | 0.14 |  |
| 27 | inspect | 1103 | 0.14 |  |
| 28 | preview | 1920 | 24.5 | (image) |
| 29 | inspect | 2329 | 0.16 |  |
| 30 | help | 672 | 0.0 |  |
| 31 | inspect | 676 | 0.14 |  |
| 32 | inspect | 11124 | 0.16 |  |
| 33 | help | 609 | 0.0 |  |
| 34 | inspect | 14129 | 0.17 |  |
| 35 | inspect | 1040 | 0.15 |  |
| 36 | edit | 1533 | 12.35 | accepted |
| 37 | preview | 1921 | 24.66 | (image) |
| 38 | inspect | 3078 | 0.17 |  |

## Session 2: edits and refusals (180.12 s, 28 tool calls; limits 900 s and 40)

The instructions: [sessions/INSTRUCTIONS-2-edits-and-refusals.md](sessions/INSTRUCTIONS-2-edits-and-refusals.md),
with `{STALE_REVISION}` replaced by `sha256:5729cdf7…4def`, the revision session 2 starts from, as
MODEL-SESSIONS.md declared before the launch. The store is session 1's, continued in place. No second client
edited it, so every revision of both sessions lies on one line.

**Edit 1, the wheelbase**, request `wheelbase-2700`, written `2700[mm]`, accepted at `sha256:3519bbf2…0949`.
The store read shows the cabin's and the front body's geometry changed and the two front wheel references
moved, each with its tire and rim; the rear body and the rear wheels are unchanged. The model reported the
overall length going from 4.3 m to 4.4 m and the front axle station going to 3.55 m, with both overhangs
staying at 0.85 m.

**Edit 2, the overall height**, request `height-1500`, accepted at `sha256:a992c4d9…210c`, the judged shell.
The store read shows the cabin's and the rear body's geometry changed; the front body and every wheel are
unchanged. The model reported the roof height going from 1.45 m to 1.5 m.

Both previews reported a changed framing, and the model said that the 50 mm "can't be compared reliably by
eye". The comparable pairs are rendered under one framing in PHASE-005 (`evidence/VIEWS.json`). It quoted
the code `6N5K`.

**The two refusals and their recoveries.**

1. **The value without a unit**, `car.ground_clearance = 150` against `a992c4d9…` (request
   `clearance-150-bare`): refused, `invalid_candidate`, `OKL-E-UNIT` "Expected Length, received Int". The
   accepted revision `a992c4d9…` was unchanged. The model sent `150[mm]` against the same revision (request
   `clearance-150-mm`), accepted at `sha256:d467c8f3…aa13`.
2. **The replaced revision**, `car.body_width = 1820[mm]` expecting `5729cdf7…` (request
   `width-1820-stale`): refused, `stale_revision`, `OKL-E-REVISION`, naming the accepted revision
   `d467c8f3…`. The model inspected `car.body_width` at that revision and sent the edit against it (request
   `width-1820`), accepted at `sha256:724e5bd9…a0ff`.

The store read confirms for each refusal that the accepted revision is the same before and after and that
the refused candidate was never accepted (`fed176a6…`, the refused unitless candidate, is stored with
`accepted_once` = 0). Each recovery changed the front body's, the cabin's and the rear body's geometry and no
wheel. The session made no preview after the refusals, as its instructions did not ask for one.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0 |  |
| 2 | state | 821 | 3.23 |  |
| 3 | help | 1110 | 0.0 |  |
| 4 | help | 531 | 0.0 |  |
| 5 | help | 609 | 0.0 |  |
| 6 | inspect | 335 | 0.22 | error: `result_too_large` (35,087 bytes against 16,384) |
| 7 | inspect | 3853 | 0.15 |  |
| 8 | inspect | 1005 | 0.14 |  |
| 9 | inspect | 275 | 0.16 | no item (a property relation the selector did not match) |
| 10 | inspect | 10828 | 0.16 |  |
| 11 | inspect | 335 | 0.18 | error: `result_too_large` (21,684 bytes against 16,384) |
| 12 | inspect | 16224 | 0.15 |  |
| 13 | inspect | 1943 | 0.15 |  |
| 14 | inspect | 1027 | 0.16 |  |
| 15 | edit | 1825 | 11.37 | accepted |
| 16 | inspect | 1943 | 0.22 |  |
| 17 | inspect | 1741 | 0.14 |  |
| 18 | inspect | 1021 | 0.16 |  |
| 19 | preview | 2053 | 24.41 | (image) |
| 20 | edit | 1470 | 11.63 | accepted |
| 21 | inspect | 1459 | 0.17 |  |
| 22 | inspect | 1943 | 0.16 |  |
| 23 | preview | 2053 | 24.03 | (image) |
| 24 | edit | 946 | 0.54 | refused `invalid_candidate`, `OKL-E-UNIT` |
| 25 | edit | 1525 | 12.29 | accepted |
| 26 | edit | 711 | 0.36 | refused `stale_revision`, `OKL-E-REVISION` |
| 27 | inspect | 1008 | 0.15 |  |
| 28 | edit | 1509 | 12.46 | accepted |

## The judged shell and the line of revisions

All nine revisions lie on one line in one store:

| # | Revision | Made by | What it holds |
| ---: | --- | --- | --- |
| 0 | `07302dad…` | the prepared project | no body component |
| 1 | `9dbabdf6…` | session 1 | the front body |
| 2 | `77796683…` | session 1 | the front body and the cabin |
| 3 | `306f436a…` | session 1 | the constructed shell (first preview) |
| 4 | `5729cdf7…` | session 1 | the correction from the preview, crown clearance 60 mm (second preview) |
| 5 | `3519bbf2…` | session 2 | wheelbase 2,700 mm |
| 6 | `a992c4d9…` | session 2 | overall height 1,500 mm: **the judged shell** |
| 7 | `d467c8f3…` | session 2 | ground clearance 150 mm, after the refusal without a unit |
| 8 | `724e5bd9…` | session 2 | body width 1,820 mm, after the stale-revision refusal |

The judged shell, `sha256:a992c4d9e659aedeb4da7e709d06249c234c4737688361c559276f6678d0210c`, holds the
model's construction, its correction from the preview and the two declared edits. Every revision the model
accepted, numbers 1 to 8, is delivered fresh and checked in PHASE-005 (REQ-013).
