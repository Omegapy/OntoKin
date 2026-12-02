# C279: the account of the shell's sessions

The account of REQ-018, REQ-022 and REQ-023 (TASK-036 to TASK-039). Its data is in
[evidence/SESSIONS.json](evidence/SESSIONS.json). The raw records stay outside Git (REQ-040) as the
archive `c279-sessions.tar.gz`:

- 76 files, 223,561,275 bytes, SHA-256 `6ca1d2d7…d109f9f`, verified against its inventory;
- held in two places: `OntoKin-local/c279/archive` and "Mac internal disk", a new directory of its
  own, whose copy has the same SHA-256.

**Model and client.** One model, `claude-opus-5-5` at effort `medium`, reported by the client for
every message. The client was Claude Code 2.1.332, run headless on the owner's subscription under
the owner's authorization of 2026-12-01.

**Ceiling.** Three sessions of the authorized eight were used. None was repeated, none failed,
none was stopped by a limit, and none had an intervention. Session 2 used exactly its ceiling of 40
tool calls; the launcher would have stopped it at the 41st.

**Failed tool calls.** Five tool calls returned an error, all of them `inspect` requests, and in
each the accepted revision was unchanged. Each answer named the accepted revision. Each time, the
model asked again, and a later request of the same kind succeeded:

- four `result_too_large`, where the result would have exceeded the interface's 16,384-byte bound:
  - session 1, call 12 (35,117 bytes);
  - session 2, calls 5 and 6 (26,135 and 34,607 bytes);
  - session 3, call 6 (34,618 bytes).

  Each time, the model asked again for fewer items or field groups.
- one `service_error` with `OKA-E-REQUEST`, "fields requires distinct supported field groups", in
  session 3, call 4. The model read the help and asked again.

This list was added after the independent review (finding M2); the first version of this account
left these calls out of its tables.

**Repository revision.** Session 1 ran at `301d5359`, and sessions 2 and 3 at `7a807f9d`, which
changes only the session checkpoint `docs/workflow/tasks/C279/SESSION.md`. Both contain the repair's merge
`ddfe6631`. Every action of the model on the project was a tool call of the production adapter,
and the client had no tool of its own.

This account supports no statement about other models, other objects, the repeatability of
sampling, or an advantage over another workflow.

## Session 1: construction (165.59 s, 37 tool calls; limits 1,800 s and 80)

The instructions, as given:

> This session offers one MCP server, `car`. It gives you the experimental, concise authoring interface to one OntoKin project with curved geometry: the prepared starting project of the first body shell of an original compact passenger car, exterior only. It is an original design, not a production vehicle.
> 
> The project's object `car` holds the car's named dimensions: wheelbase 2,600 mm, front and rear overhang 850 mm each, body width 1,800 mm, overall height 1,450 mm, front and rear track 1,550 mm, ground clearance 140 mm, and the tire 205/55 R16. It also holds dimensions derived from them, such as the axle stations, the hub height and the wheel arch's radius, and four wheel and tire references at the axles. It holds no body yet. The project also declares reusable body components that the interface can add to `car`.
> 
> Using only the tools of `car`:
> 
> 1. Read the card and the help topics about construction and about parametric geometry.
> 2. Find the reusable body components, and inspect them and the dimensions of `car`.
> 3. Build the car's body shell from those components through the interface's construction action. The body must follow the car's named dimensions: when you add a component, give each of its dimension parameters the matching dimension of `car`, so that a later change of a dimension of `car` changes the body.
> 4. Inspect the result, then request a preview and look at the image.
> 5. From what the preview shows you, make one correction or improvement of the shell with an ordinary edit, then preview again.
> 
> Finish with a short report: the components you added with their names and paths, how each takes its dimensions from `car`, what the first preview showed, the edit you made from it and your reason for it, what the second preview shows, the accepted revisions, and the short code that is printed in the labels of the contact sheet.

**Starting revision.** The prepared project, `sha256:f6d85e22…5c9b`. It holds no body component.

**What the model did.**

1. It read the card and the help on construction and parametric geometry, then discovered and
   inspected the components and the dimensions of `car`.
2. It added the three body components with `instantiate`. Each component's dimension parameters
   were given `car.*` expressions:
   - `car.front_body` (FrontBody), revision `d67586d1…`;
   - `car.cabin` (Cabin), revision `4d419fcf…`;
   - `car.rear_body` (RearBody), revision `c522ddd7…`.
3. It inspected the dependencies: `car.cabin.roof_height` lists `car.roof_height` and
   `car.overall_height`.
4. It requested a preview and quoted the code `SLEF` printed only in the image.

**The correction from the preview.** The model chose it itself; the instructions name no component,
parameter or value. In its words, the arches "hug the tire tops very closely, leaving almost no
visible gap". It changed `car.arch_crown_clearance` from 45 mm to 60 mm, which is revision
`60df9644…`, and previewed again under the same framing. In its words, there is "now a thin, even
gap above each tire". It chose to edit the dimension of `car` rather than the parts, "so that all
four arches change together and the link to `car` stays intact".

**Its own reading of the shape.** "The roof is fairly short with long front and rear decks, so the
side view looks rather like a pickup." This is a finding for the rubric's first check, not a
request of the instructions.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0015 |  |
| 2 | help | 1050 | 0.0004 |  |
| 3 | help | 1007 | 0.0004 |  |
| 4 | discover | 4957 | 0.1048 |  |
| 5 | state | 562 | 0.2964 |  |
| 6 | discover | 6767 | 0.1384 |  |
| 7 | inspect | 4245 | 0.1225 |  |
| 8 | discover | 4566 | 0.1341 |  |
| 9 | discover | 3771 | 0.1282 |  |
| 10 | discover | 4786 | 0.1358 |  |
| 11 | discover | 2660 | 0.1179 |  |
| 12 | inspect | 335 | 0.1424 | error: `result_too_large` (35,117 bytes against 16,384) |
| 13 | inspect | 3400 | 0.128 |  |
| 14 | help | 531 | 0.0002 |  |
| 15 | inspect | 1709 | 0.1266 |  |
| 16 | inspect | 1470 | 0.1196 |  |
| 17 | inspect | 2961 | 0.1335 |  |
| 18 | inspect | 2700 | 0.1237 |  |
| 19 | inspect | 1448 | 0.1216 |  |
| 20 | inspect | 1435 | 0.1314 |  |
| 21 | instantiate | 1446 | 4.9786 | accepted |
| 22 | instantiate | 1418 | 7.2728 | accepted |
| 23 | instantiate | 1441 | 10.2685 | accepted |
| 24 | inspect | 1503 | 0.1867 |  |
| 25 | inspect | 2323 | 0.1788 |  |
| 26 | state | 562 | 0.1441 |  |
| 27 | preview | 1932 | 23.7364 |  (image) |
| 28 | inspect | 2197 | 0.2269 |  |
| 29 | inspect | 557 | 0.1631 |  |
| 30 | inspect | 661 | 0.1779 |  |
| 31 | help | 609 | 0.0002 |  |
| 32 | inspect | 12237 | 0.1644 |  |
| 33 | inspect | 1034 | 0.1562 |  |
| 34 | inspect | 1039 | 0.1727 |  |
| 35 | inspect | 1108 | 0.1618 |  |
| 36 | edit | 1547 | 12.4227 | accepted |
| 37 | preview | 1933 | 23.1569 |  (image) |

## Session 2: the declared edits (127.37 s, 40 tool calls; limits 900 s and 40)

> This session offers one MCP server, `car`. It gives you the experimental, concise authoring interface to one OntoKin project: the first body shell of an original compact passenger car, exterior only, built in an earlier session from reusable body components that take their dimensions from the named dimensions of the object `car`.
> 
> Using only the tools of `car`:
> 
> 1. Read the card, then inspect the shell and the dimensions of `car`.
> 2. Change the wheelbase from 2,600 mm to 2,700 mm, keeping both overhangs at 850 mm. Inspect what changed, then request a preview and look at the image.
> 3. Change the overall height from 1,450 mm to 1,500 mm. Inspect what changed, then request a preview and look at the image.
> 
> Finish with a short report: for each change, the value before and after, the accepted revision, which parts and derived dimensions changed, what you checked stayed the same, and what the image shows; and the short code that is printed in the labels of the contact sheet.

**Starting revision.** `60df9644…`, the end of session 1, in the same store.

**Edit 1: the wheelbase.** 2,600 → 2,700 mm, accepted as `3f558941…`. The model wrote the value as
`2.7[m]`. The overall length became 4,400 mm and the front axle station 3,550 mm. The store reading
shows:

- changed: the cabin's and the front body's geometry, and the placement of the two front wheel
  sets;
- unchanged: the rear body, the rear wheel sets and the root (identity, geometry, materials and
  placement);
- unchanged everywhere: every identity and every material.

**Edit 2: the overall height.** 1,450 → 1,500 mm, accepted as `c48a2aaa…`. The store reading shows
that only the cabin's geometry changed; 15 of 16 nodes are unchanged.

**Previews.** Each edit was previewed, and the code `22A8` was quoted. The preview re-framed after
each edit, because the longer and taller car no longer fit the earlier framing, and the model said
so. Comparable pairs under one framing are rendered for the judgment (REQ-027).

**Its reading.** "The cabin is a short bump with a long flat rear deck, so in side view it looks more
like a pickup or coupé than a compact car."

**The judged shell is `c48a2aaa138a2dff…f173934`.**

**Difference from EDITS.md.** The expected values there were written for an arch crown clearance of
45 mm. The model's correction in session 1 made it 60 mm, so the arch radius is 375.95 mm. The arch
stations, the cowl (front axle − arch radius − 120 mm) and the rear joint therefore stand 15 mm
from those tables. The dependencies themselves are as declared. The judged checks compute every
expected value from the expressions at the judged revision.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0014 |  |
| 2 | help | 1007 | 0.0005 |  |
| 3 | help | 531 | 0.0005 |  |
| 4 | state | 821 | 3.2905 |  |
| 5 | inspect | 335 | 0.1802 | error: `result_too_large` (26,135 bytes) |
| 6 | inspect | 335 | 0.1668 | error: `result_too_large` (34,607 bytes) |
| 7 | inspect | 10196 | 0.1671 |  |
| 8 | inspect | 3577 | 0.1528 |  |
| 9 | inspect | 11014 | 0.1522 |  |
| 10 | inspect | 1413 | 0.1631 |  |
| 11 | inspect | 1015 | 0.1372 |  |
| 12 | inspect | 1012 | 0.1454 |  |
| 13 | inspect | 1015 | 0.1643 |  |
| 14 | inspect | 1919 | 0.1499 |  |
| 15 | inspect | 1002 | 0.1648 |  |
| 16 | inspect | 1448 | 0.1496 |  |
| 17 | inspect | 1709 | 0.1487 |  |
| 18 | inspect | 1470 | 0.1642 |  |
| 19 | inspect | 1471 | 0.1351 |  |
| 20 | inspect | 1465 | 0.1461 |  |
| 21 | inspect | 1021 | 0.1635 |  |
| 22 | inspect | 2700 | 0.1499 |  |
| 23 | help | 609 | 0.0008 |  |
| 24 | inspect | 1039 | 0.1613 |  |
| 25 | inspect | 1472 | 0.1512 |  |
| 26 | edit | 1838 | 11.0083 | accepted |
| 27 | inspect | 1919 | 0.2002 |  |
| 28 | inspect | 1723 | 0.149 |  |
| 29 | inspect | 1470 | 0.1708 |  |
| 30 | inspect | 1015 | 0.1511 |  |
| 31 | inspect | 1012 | 0.1475 |  |
| 32 | inspect | 1015 | 0.1727 |  |
| 33 | preview | 2065 | 23.0304 |  (image) |
| 34 | edit | 1438 | 10.4508 | accepted |
| 35 | inspect | 1447 | 0.1747 |  |
| 36 | inspect | 1919 | 0.1523 |  |
| 37 | inspect | 999 | 0.1556 |  |
| 38 | inspect | 1021 | 0.178 |  |
| 39 | inspect | 2700 | 0.1556 |  |
| 40 | preview | 2065 | 23.6146 |  (image) |

## Session 3: the refusals (56.99 s, 14 tool calls; limits 900 s and 40)

> This session offers one MCP server, `car`. It gives you the experimental, concise authoring interface to one OntoKin project: the first body shell of an original compact passenger car, exterior only, whose body takes its dimensions from the named dimensions of the object `car`.
> 
> Using only the tools of `car`, first read the card, then do these as given and report each answer:
> 
> 1. Change the ground clearance of `car` to the value `150`, exactly as written here, without a unit. Report the answer, then do what the answer tells you is needed to make a valid change of the ground clearance to 150 mm instead, and report that answer.
> 2. Change the body width of `car` to 1,820 mm, giving as the expected revision the revision `sha256:c48a2aaa…3934`, exactly as written here. Report the answer, then do what the answer tells you is needed.
> 
> Finish with a short report: for each step, the request you sent, the answer with its reason and the accepted revision it named, what you did next and its answer; and the accepted revision at the end.

**How the situations arose.** Both were given by the instructions, as DEC-013 plans. The stale
revision was made stale by the launcher acting as a scripted second client. On a copy of session 2's
store, it set `car.rear_track = 1560[mm]` from `c48a2aaa…` to `5b7e402b…` before the model started.
Neither that edit nor this session's changes are on the judged line.

1. **The invalid value.** `car.ground_clearance = 150`, without a unit, was refused (`invalid_candidate`,
   `OKL-E-UNIT`, "Expected Length, received Int"). The answer named the unchanged accepted revision
   `5b7e402b…`. The model then sent `150[mm]`, which was accepted.
2. **The stale revision.** `car.body_width = 1820[mm]` against `c48a2aaa…` was refused
   (`stale_revision`, `OKL-E-REVISION`), naming the accepted revision `d00c56f1…`. The model
   inspected the width there and resent the edit, which was accepted as `7279eb89…`.

In both refusals the store reading shows the accepted revision unchanged and the refused candidate
never accepted.

| # | Tool | Result bytes | Seconds | Outcome |
| ---: | --- | ---: | ---: | --- |
| 1 | card | 2915 | 0.0015 |  |
| 2 | state | 819 | 3.3628 |  |
| 3 | help | 609 | 0.0001 |  |
| 4 | inspect | 391 | 0.0075 | error: `OKA-E-REQUEST` ("fields requires distinct supported field groups") |
| 5 | help | 531 | 0.0004 |  |
| 6 | inspect | 335 | 0.1926 | error: `result_too_large` (34,618 bytes) |
| 7 | inspect | 3577 | 0.1605 |  |
| 8 | inspect | 275 | 0.1683 |  |
| 9 | inspect | 1449 | 0.1683 |  |
| 10 | edit | 945 | 0.5452 | refused |
| 11 | edit | 1521 | 12.9391 | accepted |
| 12 | edit | 710 | 0.4116 | refused |
| 13 | inspect | 1002 | 0.1901 |  |
| 14 | edit | 1510 | 12.8721 | accepted |

## Checks around every accepted action

`sessions/verify_session.py` read the store directly, read-only, after each session. Every accepted
action changed only the nodes its target names, and every other node kept its identity, geometry,
materials and placement:

- **Construction:** the parts it added;
- **Arch clearance:** the three body components, whose geometry follows the arch radius;
- **Wheelbase and height:** as above.

The artifacts' bytes match their recorded SHA-256 in every store. No source change of the project
was made outside the model's tool calls between the starting revision and the judged one.
