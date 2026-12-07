---
schema_version: 2
trd_id: "TRD-20261206-1B10A61C"
title: "Authoring interface repair: ontokin.author/0.3"
slug: "authoring-interface-repair-ontokin-author-0-3"
created_at: "2026-12-06T20:48:39-07:00"
updated_at: "2026-12-06T20:50:07-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-06 ('I approve') for revision 1 as presented (SHA-256 4db206ed...89f8)."
---

# Task Requirement Document: Authoring interface repair: ontokin.author/0.3

## Destination

Repair OntoKin's concise authoring interface so that a model can see what a design contains, and change it, in far fewer requests, and deliver the repair as `ontokin.author/0.3`, which replaces `ontokin.author/0.2`. The scope has a box of two working days and stays inside `ontokin/authoring/` with its specification, card, help and tests. It ends with a before-and-after engineering measurement on the twenty development cases, an exit measure that says whether a second measurement is worth proposing, one separate review and a decision record. The second measurement is a separate, later scope.

## Captured user intent

U01: On 2026-12-06 at 20:27 (America/Denver; 03:27Z on 2026-12-07) the project owner invoked the to-trd skill with one text as its only argument and no further instruction. The text is the beginning of a reply that an earlier local session had given the owner at 03:18Z, after the owner had asked that session: “Examine the project and give a very detailed and comprehensive set of recommendations on what the next step or task should be”. This document calls that reply RR, the repair recommendation.

The argument holds RR's first two paragraphs, its section on where the project stands, the introduction of its first table and that table's first row, as the terminal displayed them. It ends in the middle of that table. Apart from the terminal's rendering, it equals the beginning of RR word for word. RR is 10,293 characters long. The capture read all of it from the record of the session that wrote it, and it takes the whole reply as the subject of this document, as the capture of C285's requirements did with the recommendation it was given. The capture told the owner so before it asked its questions.

RR is not a file of the repository. The parts of RR that carry requirements are reproduced below, or quoted in the requirements, in RR's words. In this document a passage in curly quotation marks is word for word from its source, apart from line breaks.

U02 to U05: RR ends with six decisions for the owner. Four of them change what the requirements say, so the capture asked those four in one dialog. The owner answered all four at about 03:35Z on 2026-12-07 (20:35 on 2026-12-06, America/Denver).

- U02, the version. Asked: “Should ontokin.author/0.3 replace 0.2 as the one interface the adapter serves, or should 0.2 stay available beside it?” The owner chose “0.3 replaces 0.2 (Recommended)”, which the dialog described so: “The adapter, specification, card, help and tests move to 0.3. Version 0.2 remains only in the records of C276 to C285. C284's frozen runner checks the served hash, so it will no longer start an OntoKin attempt.” Not chosen: “Keep 0.2 beside 0.3”, described so: “The adapter serves either version on request, and the 0.2 tests stay as they are. This is more code to build and maintain inside the two-day box, but 0.2 could still be run for a fresh baseline.”
- U03, the literals. Asked: “A value such as "220 mm" is refused today because the source form is 220[mm]. Should 0.3 only show and name the source form, or also accept "220 mm"?” The owner chose “Show and name only (Recommended)”, described so: “The design view shows every value in source form, and a refusal names the form it expects. "220 mm" stays refused. The before-and-after then shows whether that is enough.” Not chosen: “Also accept "220 mm"”, described so: “The interface rewrites a number followed by a unit into the source form before it submits the edit. The language does not change, but the interface gains a rule of its own for the spellings it accepts.”
- U04, the fixtures. Asked: “May the ten scored variants of C285, which are spent, be used as development fixtures beside the ten practice cases?” The owner chose “Yes, all twenty (Recommended)”, described so: “C285's 30 attempts per route become the baseline, and the repaired interface is run on the same ten variants. They cannot serve a later measurement in any case.” Not chosen: “Practice cases only”, described so: “Only the ten practice cases are used. The baseline is then C284's single practice attempt per case and route, which is thinner than C285's three attempts.”
- U05, the exit measure. Asked: “After the repair, what should decide whether the project goes on to a second measurement?” The owner chose “At most twice (Recommended)”, described so: “Go on when the OntoKin route's median counted tokens are at most twice Blender/Python's C285 median on every one of the five kinds of task. Otherwise the scope revises the design or records the decision.” Not chosen: “Within the rule's 1.43”, described so: “The same test with the frozen rule's threshold of 1.43 in place of 2. By the recommendation's arithmetic this needs the fixed context to shrink to about 3,000 tokens as well.” Also not chosen: “No fixed threshold”, described so: “The scope reports the before-and-after figures by kind of task, and you decide then whether a second measurement follows.”

### What preceded RR

C285 closed on 2026-12-06 (America/Denver). It ran, once, the measured pilot that C284 had frozen. The pilot compares two ways in which the same AI model works on the same 3D design tasks: through OntoKin's concise authoring interface, `ontokin.author/0.2`, and through ordinary Python scripts that build the object in Blender. It used ten scored variants of two assemblies, a workbench and a lamp post, three times on each route. The frozen rule returned its outcome 5. C285's report (R285) states the result so: “the Blender/Python route used fewer counted tokens than OntoKin's `ontokin.author/0.2` route, by a median paired ratio of 8.20 (OntoKin over Blender/Python; bootstrap interval 7.39 to 23.00), conditional on a quality of success that the pilot cannot resolve.” Success was 30 of 30 on the Blender/Python route and 29 of 30 on the OntoKin route.

Before the run the owner had adopted, with the words “Adopt as written”, a record of what follows each outcome (FU; decision D3 of C285). Its row for this outcome gives the follow-up as: “The repair scope below, then a second measurement. Skip the 73-per-route study: it would settle non-inferiority of success, which does not change what to do about a gap this large.” FU sketches that repair in these words: “**Repair.** Fix the six causes above as a versioned successor of `ontokin.author/0.2`. The largest is one call that returns what `assembly.py` gives the other route: the objects, the parts with their classes, and each editable parameter with its source literal. Measure the practice cases before and after as an engineering measurement, not a result.”

"The six causes" are those that an earlier recommendation of 2026-12-06 (LR) listed from C284's practice attempts, as C285's requirements document (T285) reproduces them: no single call shows the design; the literal form is not shown where it is needed; an oversized result is an error and not a fitted page; the fixed context is twice the other route's; construction adds one part per call; and the help examples come from the car.

C285's decision record (D285) proposes the same next scope and leaves it to the owner: “**Proposed next scope (awaiting the owner's direction):** the repair of the OntoKin authoring interface as a versioned successor of `ontokin.author/0.2`, following LR's sketch, then a second measurement under a new freeze and a new admission with fresh reserved tasks.” The current checkpoint (CUR) names no active task. RR takes up that proposal after reading the 60 raw attempt records, and says what the repair should contain.

### RR's recommendation

RR's first paragraph in full: “**Recommendation: make the repair of the authoring interface the next scope, as `ontokin.author/0.3`, in a box of two working days, and keep the second measurement as a separate scope after it.** This is the first half of the follow-up you adopted before the pilot (FOLLOW-UPS row 1). C285's raw records show what to repair, and a second measurement is only worth freezing once a before-and-after on the development cases shows the gap has closed.”

Its second paragraph states what the session did and did not do: “This was a read-only review: it declares no execution mode and selects no scope. I changed nothing in the repository (the tree is clean at `7bba2214`) and ran no test suite. I read the 60 attempt directories in `OntoKin-local/c285/attempts`, which the spent state of the ten scored variants now allows.”

### RR on what the raw records show

RR first explains why reading is costly: “Counted tokens are the sum, over an attempt's model requests, of the context each request reads (M01: 1,617,790 of its 1,618,382). So whatever a call returns is paid for again by every later request.” It says of its own figures: “The figures below are my decomposition of the 60 `stream.jsonl` and `calls.json` files; they describe C285's attempts and are not a new result.” RR's table follows, unchanged.

| Observation | OntoKin | Blender/Python |
|---|---:|---:|
| Request that first changes the design, median, on the four edit kinds | 6th to 8.5th | 2nd to 3rd |
| Share of tokens spent by that request, edit kinds | 61 to 75 % | 40 to 61 % |
| Requests per construction, median | 26.5 | 4.5 |
| Changing calls in the six constructions | 55 | 12 |
| Context at the first request, median tokens | 4,520 | 2,120 |
| Tool definitions, characters (tools) | 6,564 (13) | 2,059 (9) |
| Previews rendered | 15, in 9 attempts, 309 s | 0 |

RR then names four things that the records show, in these words:

- “**The model cannot read the design in one call.** On Blender/Python one `read` of `assembly.py` (2,080 characters) shows every dimension, derived value and part. The OntoKin equivalent, the scene block of the accepted source, is 3,677 characters, and no call returns it.”
- “**`inspect` carries the cost.** It is 213 of the 475 calls, 62 % of all returned characters and 53 of the 54 errors. With an empty selector, the parameters view returns the first 10 of 308 elements, all marked "Not an object".”
- “**Construction is a chain.** Each `instantiate` adds one part and needs the previous revision's hash, so the parts cannot go in one request. Its offset takes numbers only, so a bound offset needs a second `edit`.”
- “**The literal form is not shown.** `Expected ';'; found 'mm'` came back 8 times, in 8 of the 30 attempts.”

It continues: “LR's six causes hold on the measured attempts. The records add four:”

- “**A component's placement rule is invisible.** In M22 the model set offsets on top of the rule the `Leg` class already applies, previewed, and reset them. M01, the one failure, ended with `rail_back` 540 mm out, which equals the workbench's `span_z`; reading that as the same confusion is my inference.”
- “**Checking a placement needs a render.** The Blender route's `submit` lists each part's bounds in text. The OntoKin route has no such view, and the model asked for field groups that do not exist (`bounds`, `placement`, `pose`, `position_m`).”
- “**Change results are long.** An accepted edit returns 1,400 to 1,600 characters (four hashes and a GLB handle with an absolute path), against 90 for a Blender edit.”
- “**Paging is fragile.** A cursor is about 700 characters, is repeated in the next call, and fails when the field set changes (5 errors).”

### RR's recommended scope

RR's table of changes follows, unchanged. Each row is one change and the observation that it answers.

| Change | What it answers |
|---|---|
| One call that shows the design: objects, authored values in source form, derived values with their expressions, parts with component, bindings and bounds | The 6 to 8.5 requests before the first change |
| One call that shows the components: parameters, defaults and the placement rule each applies | The double placement; 34 `discover` calls |
| Several parts added in one atomic change, with offsets and values as source expressions | 55 changing calls against 12; M01's tool-call limit |
| A result that fits the bound instead of an error, and short cursors | 33 `result_too_large`, 5 cursor errors |
| Short change results that give each changed part's bounds; handles on request | Result length; the 15 previews |
| The literal form shown in the design view and named in the refusal | The 8 literal refusals |
| A lean tool set and shorter schemas | The 2,400 extra tokens on every request; `changes` and `cancel` were never called |
| Help examples taken from the open project | C284's review finding F7 |

Six further points give the scope its shape, in RR's words:

- “**Boundary.** The work stays in `ontokin/authoring/` (`interface.py`, `registry.py`, `mcp_server.py`), its specification, card, help and tests. The language, the service `ontokin.agent/0.2`, the store, the exporters and every limit stay unchanged. Every change still names the revision it expects, and a refused batch changes nothing.”
- “**Existing code to build on.** `_declared_parameters` (`ontokin/authoring/interface.py:171`) already parses the entry and finds each object's source span. The semantic sidecar already holds each part's position.”
- “**Before and after.** The ten practice cases and the ten spent variants are now development fixtures, with C285's three attempts per route as the baseline and its breakdown script as the measure. This is an engineering measurement, not a result.”
- “**Exit measure (my proposal).** Go on to a second measurement when the OntoKin route's median counted tokens are at most twice Blender/Python's C285 median on every kind. Otherwise revise the design or record the decision.”
- “**Checks.** A change under `ontokin/` needs the routine driver, whose unit suite took 36 minutes in C285. Add the 28 protocol cases, the interface documents check and a scripted replay of the car's C283 exercises.”
- “**Proportion.** C285 carried 26 requirements and 116 acceptance lines for a one-day run. About a dozen requirements and one reviewer in one reading would fit this scope.”

### RR on what the repair can reach

“This is arithmetic on C285's medians, not a prediction. Suppose the repaired route matched Blender/Python's requests and context growth but kept its extra 2,400 tokens of fixed context. A local edit would then cost about 1.7 times Blender/Python's, still above the rule's 1.43. With the fixed context near 3,000 tokens it would be about 1.3. So the lean tool set is not optional: at equal round trips it decides which side of the threshold the ratio falls on.”

"The rule's 1.43" is the frozen decision rule's threshold for a difference of 30 % in the Blender/Python route's favour: a ratio of counted tokens, OntoKin over Blender/Python, above 1.43 (R285, section 4).

### RR on the second measurement, afterwards

RR keeps the second measurement out of this scope and says what it needs: “It needs a new freeze, a new admission, and fresh assemblies with fresh reserved tasks, because the interface will have been tuned on the present two.” It asks that three points are recorded now for that later scope:

- “**A larger assembly.** At 2 KB, reading the whole file is the cheapest possible method, so the present tasks cannot show whether scoped inspection helps at scale.”
- “**A smaller model as a second arm.** Success of 29 and 30 of 30 cannot separate the routes.”
- “**The larger study becomes cheap.** At repaired costs, 73 attempts per route would count about 3 million tokens by my estimate, a third of C285's 9.5 million. If the gap closes, non-inferiority of success starts to matter, so the decision to skip that study deserves a second look then.”

It adds: “One caution: on small tasks the best this repair can do is parity. GOAL says a mature comparison without a useful advantage leads to a documented scope reduction. The second measurement should therefore include tasks where OntoKin's design could plausibly win or lose.”

### RR on housekeeping and on what waits

Under "Housekeeping, as small separate tasks" RR lists four subjects: five plan trackers that are not retired; six worktrees, three local work branches and three stale remote-tracking refs, with one commit (`74e28c0a`) to preserve before a branch is removed; main's baseline of two failing tests, three skips and one broken link; and the size of `STATUS.md` and `CURRENT.json`. It says of them: “None of these blocks the repair.”

Under "What waits" RR says: “Stages 4 and 5 run through the same authoring loop, so they should follow the repair.” It names three known obstacles that their later requirements will need to carry, and ends: “The OpenUSD-native route and surfaces designed by the model stay deferred.” This document takes none of these subjects into its scope.

### RR's questions to the owner

RR ends with six questions under the heading "Decisions for you":

1. “Select the interface repair as the next scope, in a two-day box, limited to `ontokin/authoring/`?”
2. “Should `0.3` replace `0.2` as the one current interface? I recommend yes: C284's freeze is spent and stays as history.”
3. “For literals, show and name the form only, or also accept `220 mm`? I recommend showing first and measuring.”
4. “Use the ten spent variants as development fixtures beside the practice cases?”
5. “Adopt the exit measure above, or set another?”
6. “Approve the four housekeeping tasks, with `74e28c0a` preserved before any branch is deleted?”

The owner answered questions 2 to 5 at this capture (U02 to U05). This document does not answer question 1 for the owner: the selection of the scope stays a separate act of the owner (REQ-001), while the box of two working days and the boundary of the change are requirements (REQ-001, REQ-003). Question 6 concerns the housekeeping, which is out of scope.

### RR's own limits

RR separates what it observed from what it proposes, estimates or infers. It calls its figures “my decomposition” of the raw records, the exit measure “(my proposal)”, its reading of the one failed attempt “my inference”, the section on what the repair can reach “arithmetic” that is “not a prediction”, and the cost of a larger study a figure “by my estimate”. The capture recomputed RR's figures from the 60 raw attempt records. The table "RR's statements checked at capture" gives the result.

## Context and sources

### Source labels

Repository files were read at `7bba221489cf896628b412ff6853faf3c4770388`, which is main in the owner's clone and on the remote at capture, and the revision that RR names. C285's records lie in `docs/engineering/measured-pilot-c285/` and C284's in `docs/engineering/route-comparison-c284/`.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-06 | That RR is the subject of this document |
| U02 to U05 | The owner's four answers of 2026-12-06 to the capture's dialog | The version, the literals, the fixtures and the exit measure |
| RR | The repair recommendation, cited by its opening, its two tables, its eight observations, its six points on the scope, its sections on the second measurement, on housekeeping and on what waits, and its six questions | The scope, its box, its changes, its boundary, its measurement, its checks and what stays outside |
| RAW | The 60 attempt directories of C285's measured pilot, outside the repository in `OntoKin-local/c285/attempts`: for each attempt `given.json`, `stream.jsonl`, `calls.json` and `ATTEMPT-RECORD.json` | What the capture recomputed of RR's figures |
| G | Live observation at capture, from 03:27Z on 2026-12-07 until this document was saved: `git status`, `git rev-parse`, `git ls-remote --heads origin`, `git worktree list`, the catalog's `validate`, a reading of the files that this document cites, read-only scripts over RAW, and an import of `ontokin.authoring.registry` to measure the tool definitions | The heads, the clone's state, and what RR states about the records and the code |
| FU, OD285 | C285's `FOLLOW-UPS.md` and `OWNER-DECISIONS.md` | The follow-up that the owner adopted before the pilot, and decision D2 as the form of an authorization of model attempts |
| D285, R285 | C285's `DECISION.md` and `REPORT.md` | The outcome, the medians by kind of task, the cost breakdown, the limits, the proposed next scope, and that the scored variants are spent |
| BD | C285's `BREAKDOWN-SPEC.md` and `checks/breakdown.py` | The quantities of the cost breakdown and the kind of every tool |
| T285 | TRD-20261206-83403990 at revision 2, SHA-256 `33f80db4905583caaf6c02a825922a8bf3c47db04debea8422757eb6fda4fb62` | LR's six causes as reproduced there, and precedent for the process requirements |
| SPEC, UG | `docs/engineering/authoring-interface/SPECIFICATION.md` with the generated `CARD.md` and `help/`, and `docs/user-guide/authoring-interface.md` | The operations, the declared bounds, the refusals and the version rule of `ontokin.author/0.2` |
| CODE | `ontokin/authoring/` (`registry.py`, `interface.py`, `mcp_server.py`, `__main__.py`) and `tests/test_authoring_*.py` | What exists today: the thirteen tools, the documents command and the executed protocol cases |
| RD284, CP, MAN, RV284, D284 | C284's `README.md`, `PROTOCOL.md`, `MANIFEST.json`, `evidence/review/REVIEW.md` and `DECISION.md` | What the frozen runner checks, what a model receives, counted tokens, the verdicts' tolerances, the twenty tasks with their hashes, the review's finding F7, and how a working day is counted |
| R283 | `docs/engineering/stage3-geometry-repair-c283/REPORT.md` with `checks/exercises.py` | The car's five exercises and how they were judged |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The time boxes and the current priority |
| GL | `GOAL.md` | The rule on engineering measurements, the invariants, the ceilings, and what a comparison without advantage leads to |
| CUR | `docs/workflow/CURRENT.json` | That no task is active and that the next action awaits the owner |
| AG | `AGENTS.md` | The execution modes, the check table, the rule on main's known failures and the preservation rules |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, verification, independent review, integration, the lease and the local closing state |

### RR's statements checked at capture

The capture recomputed RR's figures from RAW with scripts of its own, and read the code and the records that RR cites. Most figures agree exactly. The rows marked "differs" do not change a requirement.

| RR states | The capture found |
| --- | --- |
| The request that first changes the design is, at the median, the 6th to 8.5th on OntoKin and the 2nd to 3rd on Blender/Python, on the four edit kinds | Agrees: 6, 8, 8.5 and 7 on OntoKin, and 2, 2, 3 and 2 on Blender/Python, for local edit, dependent change, replacement and recovery |
| The share of tokens spent by that request is 61 to 75 % and 40 to 61 % | Differs at the upper ends. With the context of every request up to and including that one, over the attempt's sum, and the median by kind: 61 to 80 % and 40 to 64 %. No requirement uses this figure |
| Requests per construction, median: 26.5 and 4.5 | Agrees |
| Changing calls in the six constructions: 55 and 12 | Agrees, and R285 section 9 gives the same: 36 `instantiate`, 15 `edit` and 4 `replace` against 6 `edit` and 6 `submit` |
| Context at the first request, median: 4,520 and 2,120 tokens | 4,523.5 and 2,123.5, as R285 gives them; RR rounds. The difference is 2,400 tokens, which is RR's "2,400 extra tokens on every request" |
| Tool definitions: 6,564 characters for 13 tools and 2,059 for 9 | Differs by 14 characters on OntoKin: the registry's definitions of the 13 tools are 6,578 characters as compact JSON at the capture's revision. Blender/Python agrees: 9 tools, 2,059 characters |
| Previews: 15, in 9 attempts, 309 s; none on Blender/Python | Agrees (309.6 s) |
| One `read` of `assembly.py` is 2,080 characters; the scene block of the accepted source is 3,677 characters, and no call returns it | The largest `read` of `assembly.py` returned 2,080 characters. The scene block of the assembled workbench's starting source is 3,676 characters |
| `inspect` is 213 of the 475 calls, 62 % of all returned characters and 53 of the 54 errors | Agrees: 62.5 % of 1,250,488 characters; the other error is a `discover` |
| With an empty selector, the parameters view returns the first 10 of 308 elements, all marked "Not an object" | 45 such calls in 28 attempts. They returned the first 10 or 20 of 77, 102, 190 or 308 elements. Of the 40 that were answered without an error, 36 held only entries with that note and 4 held one object each |
| `Expected ';'; found 'mm'` came back 8 times, in 8 of the 30 attempts | Agrees: M04, M20, M23, M27, M34, M39, M56 and M60; seven on `edit` and one on `replace` |
| 33 `result_too_large`; a cursor is about 700 characters and fails when the field set changes (5 errors) | 33, as R285 gives. 29 calls carried a cursor of 700 to 800 characters. Six errors name an invalid cursor, five on `inspect` and one on `discover`, each returned as `service_error` |
| An accepted edit returns 1,400 to 1,600 characters, against 90 for a Blender edit | The 74 accepted change results are 1,428 to 2,557 characters long, median 1,496.5 (`instantiate` 1,428 to 1,482; `edit` 1,438 to 2,557; `replace` 1,744 to 1,835). Each of the 36 Blender/Python `edit` results is 90 characters; an accepted `submit` returns 435 to 813 |
| 34 `discover` calls; `changes` and `cancel` were never called | Agrees |
| M01: 1,617,790 of its 1,618,382 counted tokens are context that its requests read | Agrees: input of 82, 69,844 and 1,547,864 tokens. R285 marks M01's output, and so its counted tokens, as a lower bound |
| In M22 the model set offsets on top of the rule that the `Leg` class applies, previewed, and reset them | Agrees with M22's record: three edits set offsets of legs and rails, previews follow, and one edit sets the offsets back to zero. That M01's failure has the same cause stays RR's inference |
| The model asked for field groups that do not exist: `bounds`, `placement`, `pose`, `position_m` | Agrees: asked 2, 4, 2 and 2 times |
| The routine driver's unit suite took 36 minutes in C285 | C285's checks record gives 2,276 s for the driver's whole run |
| "the 28 protocol cases" | Not reproduced. At the capture's revision the five files `tests/test_authoring_mcp_cases*.py` hold 39 test methods (13, 10, 5, 5 and 6), among 145 in `tests/test_authoring_*.py` (REQ-014, D12) |
| The housekeeping table, the three obstacles of stages 4 and 5, the estimate of about 3 million tokens for a larger study, and the arithmetic on what the repair can reach | Not checked. None carries a requirement here |

### Facts that RR does not state

- The source form of a length is a number with its unit in square brackets, for example `80[mm]` (the workbench's source; SPEC's example is `0.75[m]`). In M04 the model sent `100 mm`, was refused, and then sent `100[mm]`, which was accepted (RAW).
- A component's placement rule is, in source, the offset expression of its `follow` member. The workbench's `Leg` has the member `mounting`, whose offset adds `self.offset` to a vector that it computes from `x_side`, `span_x`, `z_side` and `span_z` (`examples/authoring/workbench/main.ok`).
- In 0.2, `instantiate` takes its offset as “three numbers in metres” and its bounds begin: “One occurrence for each call” (SPEC). The two construction practice cases add five parts (WB-P1: the top and four legs) and four parts (LP-P1: the base, the pole, the crossbar and the middle lantern).
- 0.2 states its rule for an oversized result so: “No result is cut in the middle: a result that would exceed the text bound is replaced by the error `result_too_large`.” Its bounds stand in one table, of which SPEC says: “Each bound is fixed here before the test that checks it.”
- SPEC keeps an identifier while every earlier client keeps working, by the rule that it cites as “REQ-033: a version follows compatibility”. When C277 moved 0.1 to 0.2, 0.1 was not kept beside it.
- Before it starts the client, C284's frozen runner checks “the OntoKin interface's served hash against the frozen one” (RD284). It will therefore start no OntoKin attempt once the interface has changed. C284's freeze permits a change of a frozen file only by an entry of `FREEZE-CHANGES.json` that names the owner's decision, or by a new freeze. D285 says of the scored variants: “The ten scored variants (WB-S1 to WB-S5, LP-S1 to LP-S5) reached the model in the 60 measured attempts and are spent.”
- The comparison's system text, the same for both routes, holds “the instruction to start with the `card` tool” (CP, section 3).
- C285's breakdown counts each call under its tool's kind from a table, and BD says: “A tool that is not in the table counts as `other`.”
- C284's scorer reads each part's bounds from the delivered GLB and judges geometry with a tolerance of “0.5 mm on each of the six bounds” (CP, section 8).
- `python -m ontokin.authoring docs DIRECTORY --check` compares the committed card and help with what the registry generates (CODE).
- In C283 a model performed five declared exercises on the car in recorded sessions, and `checks/exercises.py` judged them from the store and the delivered GLBs (R283).
- The client executable of C284 and C285, version 2.1.332, is still kept beside the clone at `OntoKin-local/tools/claude-code-2.1.332/claude` (G).
- C285's checks record classifies as main's known baseline two failing tests and three skips of the routine driver, and one link of T285 (line 446) that fails the documentation verifier.
- R285, section 4, gives the medians of counted tokens by kind of task over the six attempts of each route. The last two columns are the capture's arithmetic on them.

| Kind of task | OntoKin, C285 median | Blender/Python, C285 median | Ratio of the two medians | Twice the Blender/Python median |
| --- | ---: | ---: | ---: | ---: |
| construction | 896,548.5 | 20,329.5 | 44.1 | 40,659 |
| local edit | 83,807.5 | 10,263.5 | 8.2 | 20,527 |
| dependent change | 99,525 | 13,061 | 7.6 | 26,122 |
| replacement | 145,689.5 | 19,003 | 7.7 | 38,006 |
| recovery | 117,674 | 14,825.5 | 7.9 | 29,651 |

### Terms

- **Route.** One of the two ways of working that C284 compares: the OntoKin route (the concise authoring interface) and the Blender/Python route.
- **Counted tokens.** An attempt's input and output tokens as the client reports them at the end of the attempt, with uncached, cache-creation and cache-read input counted once each (CP, section 7).
- **Request.** One call of the model. Each request reads the whole conversation so far, so the context of a request includes every earlier tool result.
- **A call that reads, a call that changes.** BD's two groups of tool calls: reference, inspection, looking and artifacts on one side; editing, checking, submission and cancelling on the other.
- **Kind of task.** One of the comparison's five: construction, local edit, dependent change, replacement, and recovery from an invalid edit.
- **Development cases.** The twenty tasks of C284's manifest: the ten practice cases (WB-P1 to WB-P5, LP-P1 to LP-P5) and the ten scored variants that C285 spent (WB-S1 to WB-S5, LP-S1 to LP-S5).
- **Baseline.** The kept raw records of C284's 20 practice attempts and of C285's 60 measured attempts.
- **After-measurement.** Attempts of the model on the spent variants through the repaired interface, made in this scope.
- **Engineering measurement.** A before-and-after figure on the same fixtures, used to steer development. It is no result of the comparison and supports no claim of advantage (GL).
- **Design view, component view.** This document's names for the two answers of REQ-004 and REQ-005. They name outcomes, not operations: planning decides how 0.3 offers them.
- **Bounds.** The axis-aligned bounds of a part's delivered geometry.

### State observed at capture

- Main in the owner's clone and on the remote is `7bba221489cf896628b412ff6853faf3c4770388`. The working tree was clean before this document was written, and the remote holds no branch but main.
- CUR names C285 as the latest task. Its `active_task` and `execution_mode` are null, and its next action has the status `awaiting_user_direction`.
- The catalog of requirements documents held 18 documents, all `trd_done`, and validated.
- The capture changed nothing in the repository except this document and the catalog's index. It ran no test suite, started no model attempt and declared no execution mode.

## In scope

- The versioned decision for `ontokin.author/0.3` and its specification, written before the implementation (REQ-002).
- The changes of the interface inside `ontokin/authoring/`: one call that shows the design, one call that shows the components, several parts in one atomic change, fitted pages and short cursors, short change results with bounds, the literal form shown and named, a lean tool set, and help examples from the open project (REQ-004 to REQ-011).
- The generated card and help, the user guide, and the interface's tests and executed protocol cases (REQ-002, REQ-014).
- Records and tools of the scope's own: a runner for its attempts, scripted references of the development cases, the before-and-after record and the checks record (REQ-012, REQ-014).
- The after-measurement on the OntoKin route, within the owner's authorization, and the exit measure with the decision record (REQ-012, REQ-013).
- One separate review, the integration under the lease and the closing (REQ-015).

## Out of scope

- The second measurement: a new freeze, a new admission, fresh assemblies and reserved tasks, a larger assembly, a second model, and the larger study of at least 73 attempts per route. REQ-013 carries it forward as a proposal only.
- Any change of the language, of the service `ontokin.agent/0.2`, of the store, of an exporter, of a declared limit or of the parametric geometry (REQ-003).
- Keeping `ontokin.author/0.2` served beside 0.3 (U02), and accepting another spelling of a literal such as `220 mm` (U03).
- Running a baseline attempt or a Blender/Python attempt again, and any change of C284's or C285's records, freeze, admission, scorer, analysis or decision rule.
- Any claim of an advantage of either route, and any new outcome of the frozen rule. The scope's figures are engineering measurements.
- Changes of the preview, of its renderer or of the highlight-line diagnostic.
- The housekeeping that RR lists: the plan trackers, the worktrees and branches with commit `74e28c0a`, main's two failing tests, three skips and broken link, and the size of `STATUS.md` and `CURRENT.json`. These are the owner's to select as separate small tasks.
- Stage 4, stage 5 and their three known obstacles, an OpenUSD-native route, and surfaces designed by the model.

## Task requirements

### REQ-001 — One bounded local scope of two working days, started by the owner's selection
- Requirement: The repair runs as one bounded scope in local mode on the owner's persistent clone, with a task record, a branch and a records directory of its own, which are created only after the owner selects the scope for execution. The scope has a box of two working days, which is a scope-control limit and no promise that the work fits it.
- Source: RR, opening: “make the repair of the authoring interface the next scope, as `ontokin.author/0.3`, in a box of two working days”; RR, question 1: “Select the interface repair as the next scope, in a two-day box, limited to `ontokin/authoring/`?”
- Source: CUR: `active_task` and `execution_mode` are null; AG, "Execution modes"; DR, "Time boxes": “Implementation scopes are time-boxed in working days and end with an inspectable result” and “A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task.”; D284: “A working day is a calendar day in America/Denver on which the scope's session works.”; T285 REQ-001, REQ-002 and REQ-023 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256. No task record, branch or worktree of the scope exists before the owner's selection, and the approval of this document is not that selection.
- Acceptance: The opening record lists every difference between the base revision and `7bba221489cf896628b412ff6853faf3c4770388` in a file that this document cites, or says that there is none.
- Acceptance: The plan states the box of two working days with an estimate for each phase, and the task record counts the working days used as D284 counts them.
- Acceptance: When the box is exhausted, when the owner does not authorize the model attempts, or when the review does not accept, the scope closes with the result reached so far committed and the blocker named by requirement ID. No further working day or model attempt is used without the owner's recorded decision, and no check, bound or measure is weakened to reach a result.
- Depends on: None.

### REQ-002 — `ontokin.author/0.3` replaces `ontokin.author/0.2` by a recorded versioned decision
- Requirement: The repaired interface is `ontokin.author/0.3`, and it is the one concise interface that the adapter serves. `ontokin.author/0.2` is served no longer and remains only in the records of C276 to C285. The specification records the change of version, with every operation, argument, result field, outcome and error that is removed, renamed or changed in meaning, before the implementation that it describes.
- Source: U02; RR, opening; RR, question 2: “Should `0.3` replace `0.2` as the one current interface? I recommend yes: C284's freeze is spent and stays as history.”; FU, adopted by the owner: “**Repair.** Fix the six causes above as a versioned successor of `ontokin.author/0.2`.”
- Source: SPEC, "Changes": “REQ-033: a version follows compatibility”; AG: “Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests.”
- Acceptance: The registry, `card`, `state`, the `interface` field of every result, the generated card and help, the specification and the user guide name `ontokin.author/0.3`, and nothing that the adapter serves names another version as current.
- Acceptance: The specification's entry for 0.3 is committed before the code that implements it. It lists each difference from 0.2 with its reason, and says for each removed operation what now serves its purpose.
- Acceptance: The expectation of an existing test changes only where that entry names the changed behaviour. Every other test of the interface passes with no change but the identifier.
- Depends on: REQ-001

### REQ-003 — The change stays inside the authoring interface, and what it rests on stays unchanged
- Requirement: The scope changes only the code of `ontokin/authoring/` and the interface's specification, generated card and help, user guide and tests, and it adds records and tools of its own. The language, the service `ontokin.agent/0.2`, the store, the exporters, every declared limit and the records of earlier scopes stay unchanged. Every change of a design still names the revision that it expects, and a refused change changes nothing.
- Source: RR, "Boundary": “The work stays in `ontokin/authoring/` (`interface.py`, `registry.py`, `mcp_server.py`), its specification, card, help and tests. The language, the service `ontokin.agent/0.2`, the store, the exporters and every limit stay unchanged. Every change still names the revision it expects, and a refused batch changes nothing.”
- Source: GL: “Failed edits preserve accepted source/artifacts” and “Ordinary source execution ceilings: **100,000 operations and 30,000 ms**.”; AG, "Preserve meaning and evidence"; RD284, D285 and the freeze rule, as "Facts that RR does not state" gives them.
- Acceptance: The difference between the base revision and the candidate under `ontokin/` names files of `ontokin/authoring/` only, and `pyproject.toml` keeps its bytes.
- Acceptance: The bounds that the specification declares for 0.2 keep their values, among them 16,384 bytes for the text of one result, 262,144 bytes for one request, 30 s for a call that renders nothing and 180 s for a render, under the service's ceilings of 100,000 operations and 30,000 ms. A bound that 0.3 adds is declared in the specification before the test that checks it.
- Acceptance: Executed protocol cases show, for every operation of 0.3 that changes a design: a change against a stale revision is refused; a candidate that is invalid in whole or in one member is refused whole, and the accepted revision and every stored artifact keep their bytes; the same request under the same `request_id` is applied at most once; and an outcome that did not arrive in time can still be settled by its `request_id`.
- Acceptance: A request that names one of the 22 historical routes `ontokin.agent/0.1` to `ontokin.agent/0.22` is answered as before, and the command line's default stays `ontokin.agent/0.1`.
- Acceptance: No file under `docs/engineering/route-comparison-c284/` or `docs/engineering/measured-pilot-c285/` changes, no entry is added to `FREEZE-CHANGES.json`, and no new freeze or admission is built. The scope's records say that C284's freeze check names the product as changed from this scope on, which follows from the repair and is no fault of it.
- Depends on: REQ-002

### REQ-004 — One call shows the design
- Requirement: One call of `ontokin.author/0.3` returns what a model needs to know about a design before it changes it: the objects, every authored value in its source form, every derived value with its expression, and every part with its component, its bindings and its bounds.
- Source: RR, table of changes: “One call that shows the design: objects, authored values in source form, derived values with their expressions, parts with component, bindings and bounds”, which answers “The 6 to 8.5 requests before the first change”; RR: “**The model cannot read the design in one call.** On Blender/Python one `read` of `assembly.py` (2,080 characters) shows every dimension, derived value and part. The OntoKin equivalent, the scene block of the accepted source, is 3,677 characters, and no call returns it.”
- Source: FU: “The largest is one call that returns what `assembly.py` gives the other route: the objects, the parts with their classes, and each editable parameter with its source literal.”; RR: “**Checking a placement needs a render.** The Blender route's `submit` lists each part's bounds in text. The OntoKin route has no such view”; CP, section 8, for the tolerance.
- Acceptance: On the assembled starting state of the workbench and on that of the lamp post, one call returns all of the above within the result bound of 16,384 bytes, and it holds no entry for an element that is neither an object nor a part of one.
- Acceptance: Every authored value appears as source text that the editing operation accepts unchanged (for example `80[mm]`), together with the path by which it is edited. Every derived value appears with its expression as source text.
- Acceptance: Each part's bounds are the axis-aligned bounds of its delivered geometry, with their unit and frame named, and they agree within 0.5 mm with the bounds that C284's scorer reads from the delivered GLB of the same revision. Where the bounds of a revision are not available, the answer says so and gives no bounds of another revision as current.
- Acceptance: On a design whose whole view passes the result bound, such as C277's 103-part static assembly, the call returns a first page that fits, with the total and a cursor, and no error (REQ-007).
- Depends on: REQ-002, REQ-003

### REQ-005 — One call shows the components and the placement rule that each applies
- Requirement: One call returns, for the components of the open project that can be placed as parts, each component's parameters with their types and their defaults in source form, and the placement rule that the component itself applies.
- Source: RR, table of changes: “One call that shows the components: parameters, defaults and the placement rule each applies”, which answers “The double placement; 34 `discover` calls”; RR: “**A component's placement rule is invisible.** In M22 the model set offsets on top of the rule the `Leg` class already applies, previewed, and reset them.”
- Acceptance: On the workbench and on the lamp post, one call lists every placeable component with its public parameters, their types and their defaults as source text, within the result bound.
- Acceptance: For each component the answer gives, as source text, the expression by which the component places itself from its `offset` and its other parameters. For the workbench's `Leg` this is the offset expression of its member `mounting`, so that a reader can tell what an offset is added to.
- Acceptance: The scripted references of the two construction practice cases, WB-P1 and LP-P1 (REQ-014), choose and place their parts from this answer and make no `discover` call.
- Depends on: REQ-002, REQ-003

### REQ-006 — Several parts are added in one atomic change, with offsets and values as source expressions
- Requirement: One changing request can add several parts to an assembly as one edit, under one request identity and one expected revision. Each part's offset and values may be given as source expressions, so that a part follows the assembly's named values without a second request.
- Source: RR, table of changes: “Several parts added in one atomic change, with offsets and values as source expressions”, which answers “55 changing calls against 12; M01's tool-call limit”; RR: “**Construction is a chain.** Each `instantiate` adds one part and needs the previous revision's hash, so the parts cannot go in one request. Its offset takes numbers only, so a bound offset needs a second `edit`.”
- Source: SPEC, on `instantiate` in 0.2: “One occurrence for each call” and an offset of “three numbers in metres”; RR, "Boundary", for the refused batch.
- Acceptance: One request adds the five parts of WB-P1, and one request adds the four parts of LP-P1. Each gives one accepted revision whose delivered result the frozen scorer passes (the scripted references of REQ-014).
- Acceptance: An offset or a value may be a source expression under the rules that 0.2 already applies to a value of `set` (a bounded length; no statement separator, brace, line break or comment marker), including one that names a parameter of the assembly's object. The accepted source holds the expression, and a later edit of the named parameter moves the part.
- Acceptance: A request in which one part is invalid (a duplicate name, a component that cannot be placed, a value of the wrong dimension, or geometry made invalid) is refused whole. No part is added, the accepted revision and its artifacts keep their bytes, and the diagnostics name the part and the cause.
- Acceptance: The number of parts in one request has a declared bound. Each added part has an identity of its own, as `instantiate` gives it in 0.2, and the existing parts keep theirs.
- Depends on: REQ-002, REQ-003

### REQ-007 — A long answer is a fitted page, and a cursor is short and safe
- Requirement: A request whose full answer would pass the result bound returns the largest page that fits, with the total and a cursor, in place of the error `result_too_large`. A cursor is short, and a cursor that does not belong to its request is refused with a reason of its own.
- Source: RR, table of changes: “A result that fits the bound instead of an error, and short cursors”, which answers “33 `result_too_large`, 5 cursor errors”; RR: “**Paging is fragile.** A cursor is about 700 characters, is repeated in the next call, and fails when the field set changes (5 errors).”
- Source: SPEC: “No result is cut in the middle: a result that would exceed the text bound is replaced by the error `result_too_large`.”
- Acceptance: For every operation of 0.3 that returns a list, a request whose full answer passes 16,384 bytes returns whole items up to the bound, the total, and a cursor for the rest. No item is cut in the middle.
- Acceptance: `result_too_large` remains only for one item that alone passes the bound, and it then names the narrower request.
- Acceptance: A protocol case repeats, in its 0.3 form and on the workbench's assembled state, a listing of all objects that 0.2 answered with `result_too_large` in C285's attempts, and it receives a fitted page.
- Acceptance: The specification declares the greatest length of a cursor before the test that checks it, and that length is below the 700 characters of 0.2's cursors in C285's attempts. A cursor that does not belong to the request it is sent with is answered with an error of its own, which names the cause and how to start the listing again, and never with `service_error` or with items of another listing.
- Depends on: REQ-002, REQ-003

### REQ-008 — The result of a change is short and gives each changed part's bounds
- Requirement: The result of an accepted change is short. It states the outcome, the new accepted revision, what changed in the source, and each changed part with its bounds. Artifact handles, paths and further detail are given only on request.
- Source: RR, table of changes: “Short change results that give each changed part's bounds; handles on request”, which answers “Result length; the 15 previews”; RR: “**Change results are long.** An accepted edit returns 1,400 to 1,600 characters (four hashes and a GLB handle with an absolute path), against 90 for a Blender edit.”; RR: “**Checking a placement needs a render.** The Blender route's `submit` lists each part's bounds in text. The OntoKin route has no such view, and the model asked for field groups that do not exist (`bounds`, `placement`, `pose`, `position_m`).”
- Acceptance: The result of an accepted change holds no artifact handle, URI or path unless the request asks for one. A revision's GLB and semantic sidecar stay reachable by handle on request.
- Acceptance: The specification declares a bound for the result of a change of one part before the test that checks it, and that bound is below 1,428 characters, the length of the shortest accepted change result of 0.2 in C285's attempts.
- Acceptance: Each changed part's bounds follow the rule of REQ-004. In a scripted case that places a part away from its declared place, the result's bounds show the displacement without a `preview` call.
- Acceptance: A refused change still returns its reason, the unchanged accepted revision and its first diagnostics. A change whose outcome is not known still names its request identity and how to settle it.
- Depends on: REQ-003, REQ-004

### REQ-009 — The literal form is shown and named, and no other spelling is accepted
- Requirement: The interface shows the source form of a value where a model reads the design, and the refusal of a value in another spelling names the form that is accepted. A value such as `220 mm` stays refused, and the interface rewrites no value.
- Source: U03; RR, table of changes: “The literal form shown in the design view and named in the refusal”, which answers “The 8 literal refusals”; RR: “**The literal form is not shown.** `Expected ';'; found 'mm'` came back 8 times, in 8 of the 30 attempts.”; RR, question 3: “For literals, show and name the form only, or also accept `220 mm`? I recommend showing first and measuring.”
- Acceptance: The design view gives every authored value in its source form (REQ-004), and the card or the help of the editing operation states the form with an example from the open project.
- Acceptance: An edit with the value `220 mm` is refused and changes nothing, and its first diagnostic names the accepted form, for example `220[mm]`.
- Acceptance: The before-and-after record counts the refusals for the spelling of a literal before (8, in 8 of 30 attempts) and after.
- Depends on: REQ-004

### REQ-010 — A lean tool set and shorter schemas
- Requirement: The tools that the adapter offers to a model, with their schemas and descriptions, are reduced to what the development cases and the preserved guarantees need, so that the fixed context of every request shrinks.
- Source: RR, table of changes: “A lean tool set and shorter schemas”, which answers “The 2,400 extra tokens on every request; `changes` and `cancel` were never called”; RR, on what the repair can reach: “So the lean tool set is not optional: at equal round trips it decides which side of the threshold the ratio falls on.”
- Source: CP, section 3: “the instruction to start with the `card` tool”; GL, for the guarantees.
- Acceptance: The record gives, before and after, the number of tools, the length of their definitions as the adapter lists them (13 tools and 6,578 characters of compact JSON at capture) and the context at the first request of an attempt (a median of 4,523.5 tokens in C285's OntoKin attempts, against 2,123.5 on the Blender/Python route).
- Acceptance: The specification's entry for 0.3 names every tool that is removed or merged and what now serves its purpose. Nothing that a guarantee of REQ-003 needs is lost: the outcome of a request can still be settled by its identity, a running request can still be cancelled, and artifacts and previews stay reachable.
- Acceptance: A tool named `card` stays as the entry, because the development cases' system text tells a model to start with it. It names every offered tool and no tool that is not offered.
- Depends on: REQ-002, REQ-003

### REQ-011 — Help examples come from the open project
- Requirement: The examples in the card and the help that the adapter serves name objects, parts and parameters of the open project, or are marked as general placeholders. They name nothing of another project.
- Source: RR, table of changes: “Help examples taken from the open project”, which answers “C284's review finding F7”; RV284, F7: “The `parametric` and `materials` topics give examples from the car (`wheel_tire.tire.outer_radius`, the car's paint) that do not exist in these projects.”
- Acceptance: On the workbench and on the lamp post, no served card or help topic names `wheel_tire`, the car's paint or any other path that the open project does not have. A test checks every served example path against the open project.
- Acceptance: The committed card and help, which belong to no project, mark their examples as placeholders or name the example project that they come from, and `python -m ontokin.authoring docs` with `--check` passes on them.
- Depends on: REQ-002

### REQ-012 — A before-and-after engineering measurement on the twenty development cases
- Requirement: The scope measures the OntoKin route before and after the repair on the same fixtures, the ten practice cases and the ten spent scored variants of C284's comparison. The baseline is the kept raw records of C284's practice attempts and of C285's measured attempts, the measure is C285's cost breakdown, and the figures are an engineering measurement and never a result of the comparison.
- Source: U04; RR, "Before and after": “The ten practice cases and the ten spent variants are now development fixtures, with C285's three attempts per route as the baseline and its breakdown script as the measure. This is an engineering measurement, not a result.”; FU: “Measure the practice cases before and after as an engineering measurement, not a result.”
- Source: GL: “engineering measurements (response bytes, round trips, edit-to-preview latency, interventions, invalid-edit recovery, geometry checks) and real model use continue, measured before and after on the same fixture and never presented as an advantage result.”; OD285, decision D2, and T285 REQ-007 as precedent for the authorization; RD284 for the runner; BD for the measure.
- Acceptance: The statements, the system text, the starting states and the declarations of the twenty cases are used with the SHA-256 values that C284's manifest and start-state record name, and C284's scorer judges every attempt unchanged. C284's runner and C285's driver stay as they are: the scope runs its attempts with a runner of its own, outside their directories.
- Acceptance: The after-measurement runs the repaired interface on the ten spent variants, three attempts each, with the model, the effort, the client executable and the limits of an attempt that C285 used, and each attempt's record names them. An identity that cannot be kept is named, and the attempts then wait for the owner's decision. No baseline attempt is run again, and the Blender/Python route is not run: its C285 figures are the reference.
- Acceptance: No model attempt starts before the owner's recorded authorization, which names the model, the effort, the client, the number of attempts, the limits of an attempt and a ceiling in counted tokens. Development attempts on practice cases count against the same ceiling. No figure in money is stated.
- Acceptance: The kind of every tool of 0.3 is declared for the breakdown before the first attempt of the after-measurement. The record gives, by kind of task, before and after: requests, the context at the first and at the last request, calls that read, calls that change, refusals, errors by code and counted tokens, with the frozen scorer's success count beside them. Every started attempt stays in its count, and a usage figure that the client did not report is marked as a lower bound.
- Acceptance: Each measurement names the interface code identity that it ran on. Every table and sentence that gives one of its figures calls it an engineering measurement on development cases that the interface was tuned on. No record states an advantage of either route or a new outcome of the frozen rule.
- Acceptance: The raw records of every attempt are kept unchanged outside every checkout.
- Depends on: REQ-002, REQ-003

### REQ-013 — One exit measure, fixed in advance, and a decision record
- Requirement: The scope's decision record applies one exit measure, which this document fixes before any measurement. The project goes on to propose a second measurement when, in the after-measurement, the OntoKin route's median counted tokens are at most twice the Blender/Python route's C285 median on every one of the five kinds of task. Otherwise the scope revises the design within its box, or it records the decision for the owner.
- Source: U05; RR, "Exit measure (my proposal)": “Go on to a second measurement when the OntoKin route's median counted tokens are at most twice Blender/Python's C285 median on every kind. Otherwise revise the design or record the decision.”
- Source: R285, section 4, for the medians; RR, opening: “keep the second measurement as a separate scope after it”; RR on the second measurement, as "Captured user intent" reproduces it; GL: “Mature comparison without useful advantage → documented scope reduction”
- Acceptance: The decision record gives, for each of the five kinds, the OntoKin median of the after-measurement over the six started attempts of that kind, the Blender/Python C285 median, their ratio, and whether the ratio is at most 2. In counted tokens the limits are 40,659 for a construction, 20,527 for a local edit, 26,122 for a dependent change, 38,006 for a replacement and 29,651 for a recovery.
- Acceptance: The measure is read from the after-measurement of the candidate that goes to review. The success counts stand beside the ratios, and each unsuccessful attempt is named with the cause of its end.
- Acceptance: When the measure is met on every kind, the record proposes the second measurement as a later scope of its own, with a new freeze, a new admission and fresh assemblies with fresh reserved tasks. It carries RR's three points for that scope (a larger assembly, a smaller model as a second arm, and a second look at the larger study) and RR's caution that on small tasks the best this repair can do is parity. The proposal selects nothing.
- Acceptance: When the measure is missed on a kind, the scope either revises the design and measures again within its box and its authorized ceiling, or the record states the ratios reached, the kinds that miss, what the breakdown shows about the cause, and the options for the owner. The factor of 2 is not moved, and no kind or attempt is left out to meet it.
- Depends on: REQ-012

### REQ-014 — The required checks run, and what 0.3 keeps is shown to be kept
- Requirement: The checks that the project's rules require for a change under `ontokin/` run on the owner's prepared environment, together with the interface's executed protocol cases, its documents check, a scripted replay of the car's exercises of C283 and scripted references of the development cases. Main's known failures are classified and not repaired here, and the owner is told before each long run.
- Source: RR, "Checks": “A change under `ontokin/` needs the routine driver, whose unit suite took 36 minutes in C285. Add the 28 protocol cases, the interface documents check and a scripted replay of the car's C283 exercises.”
- Source: AG, the check table: “Execute actual protocol cases, including failure/retry; schemas are insufficient.”; AG: “Only a new or worsened failure blocks.” and “Fixing main's known failures is separate work, never a precondition of another branch.”; T285 REQ-024 as precedent.
- Acceptance: A checks record lists, each with its command, its revision and its result: the routine driver `tools/check_local.py`; the unit suite and the conformance run where the driver does not run them; the documentation verifier; the workflow check; and the focused tests of every tool that the scope adds, seen to run and not to skip.
- Acceptance: The interface's executed protocol cases run against the running adapter of 0.3 with a scripted client and no model. They cover every operation of 0.3 and its failures and retries: a stale revision, an invalid candidate, an outcome that is not known and its settlement, a repeated request identity and a cancellation. The record gives their number beside the 39 test methods that `tests/test_authoring_mcp_cases*.py` held at capture.
- Acceptance: `python -m ontokin.authoring docs` with `--check` passes on the committed card and help.
- Acceptance: A scripted client performs C283's five exercises on the car's prepared project through 0.3, and each exercise's declaration is met, judged from the store and the delivered GLBs as C283 judged them.
- Acceptance: A scripted client completes each of the twenty development cases through 0.3, the frozen scorer passes each, and the record gives for each case the number of calls that read and of calls that change.
- Acceptance: The candidate's run is compared with main's recorded run by test ID and reason, and only a failure that main does not show counts as new. Before a long or visible run the owner is told in a message of its own what runs and for how long.
- Depends on: REQ-002, REQ-003

### REQ-015 — One separate review in one reading, integration under the lease, and effort in proportion
- Requirement: A separate reviewer, who took no part in the implementation or in the measurement, checks the candidate in one reading: the specification against the code and the tests, the before-and-after figures against the raw records, and the claims against this document. After the review accepts, the work is integrated into main under the main integration lease, and the scope closes on the local closing state. The effort stays in proportion to a scope of two working days.
- Source: RR, "Proportion": “C285 carried 26 requirements and 116 acceptance lines for a one-day run. About a dozen requirements and one reviewer in one reading would fit this scope.”
- Source: WF, `ROLE.md`: “Independence requires an actual separate worker inspecting the candidate.”; WF, PROTOCOL section 5: “Resolve mandatory findings; re-review affected changes; self-review cannot close this gate.”; WF, HANDOFF: “**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report.”
- Source: AG, "Coordinate parallel workers and main integration"; AG: “When checking would cost far more than the change it checks, tell the owner plainly before going on.”; T285 REQ-020, REQ-025 and REQ-026 as precedent.
- Acceptance: The reviewer works in a checkout and an environment of its own and starts no model attempt. Its record names the inspected revision, what it ran, each finding with its severity, and whether it accepts. It computes the before-and-after table and the exit measure again from the raw records and reports every difference.
- Acceptance: The review is one reading. A further reading is made only of what a mandatory finding changed. A mandatory finding is corrected and read again, or it is closed by the owner's recorded decision.
- Acceptance: An integration record gives the lease, the merge against the exact observed head without force, its readback and the checks of the resulting main. The task record agrees with the actual acceptance, the scope's own branch and worktrees are resolved, and the learning closeout is applied.
- Acceptance: The closing report names what was delivered, the checks that ran, the limits and the one proposed next action. A step that would cost far more than what it protects is put to the owner with an estimate before it is taken.
- Depends on: REQ-012, REQ-013, REQ-014

## Decisions

- D01: One document for one scope. RR recommends the repair as the next scope and keeps the second measurement as a separate scope after it. This capture made one document, for the repair. REQ-013 carries the second measurement forward as a proposal.
- D02: RR is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RR the subject of this document (U01). They are settled by the owner's approval of this document, not by this capture. The argument of the invocation holds the beginning of RR only. The capture read the whole reply, takes all of it as the subject, and said so to the owner before it asked its questions.
- D03: No selection and no authorization is recorded here. CUR says that the next action awaits the owner's direction. U01 is a request for requirements, and U02 to U05 answer questions about what they contain. The selection of the scope (REQ-001) and the authorization of the model attempts (REQ-012) are separate acts of the owner.
- D04: RR's six questions. Questions 2 to 5 are answered by U02 to U05 and carried by REQ-002, REQ-009, REQ-012 and REQ-013. Question 1 is split: the selection stays the owner's act, and the box and the boundary are requirements. Question 6, the housekeeping, is out of scope.
- D05: What "replaces" means (U02). The adapter serves one concise interface, 0.3. No client of 0.2 is promised that it keeps working, and the records of C276 to C285 keep their words. C284's frozen runner starts no OntoKin attempt once the served hash differs, which the dialog told the owner. The scope therefore runs its attempts with a runner of its own, outside C284's and C285's directories. Whether that runner is a copy of C284's under a new name or a new program is left to planning.
- D06: How 0.3 offers its answers. This document fixes outcomes, not operation names. Whether the design view and the component view are new operations or new forms of `inspect` and `discover`, whether several parts are added by a new form of `instantiate`, and which tools are merged or removed, is left to planning within REQ-003 to REQ-010. One name is fixed: `card` stays, because the comparison's system text tells a model to start with it and that text is used unchanged (REQ-010, REQ-012).
- D07: What "bounds" are. RR asks for each part's bounds and names the Blender/Python route's text listing as the model. This document defines them as the axis-aligned bounds of the part's delivered geometry and checks them against the reading of C284's scorer, with the scorer's own tolerance of 0.5 mm (REQ-004). That makes RR's word observable and adds no outcome.
- D08: Numbers that this document does not set. The greatest length of a cursor, the bound of a one-part change result, the number of parts in one request, the number of development attempts and the ceiling of the authorization are proposed by the plan. The specification declares each bound before its test, and the owner authorizes the attempts (REQ-012). Two limits are taken from the records so that "short" can be checked: a cursor below the 700 characters of 0.2's cursors, and a one-part change result below the 1,428 characters of 0.2's shortest accepted change result.
- D09: The shape of the after-measurement. U04's answer makes C285's 30 attempts per route the baseline and says that the repaired interface is run on the same ten variants. The exit measure compares medians by kind, which in C285 are medians of six attempts. REQ-012 therefore asks for three attempts on each of the ten spent variants on the OntoKin route, and for no Blender/Python attempt. The practice cases serve the development loop and the scripted references.
- D10: Success beside the measure. The exit measure is one of counted tokens, as RR proposes it and U05 adopts it. This capture adds no condition on success to it. REQ-012 and REQ-013 require the frozen scorer's success counts beside every figure, so that a fall in success is visible to the owner when the decision record is read. The medians are taken over all started attempts, as R285 section 4 takes them.
- D11: The scripted references are this capture's addition. RR asks for a scripted replay of the car's exercises. REQ-014 also asks that a scripted client completes each of the twenty development cases through 0.3. This shows without a model that every case can be completed through the repaired interface and with how many calls, before model attempts are spent, and REQ-005 and REQ-006 use it. C284 kept scripted references of every task for 0.2.
- D12: RR's "28 protocol cases". The capture found 39 test methods in the five files of executed protocol cases and could not tell which 28 RR means. REQ-014 asks for the executed protocol cases of every operation of 0.3 with its failures and retries, and for their count beside the 39, and fixes no number.
- D13: The scene block is not the answer. RR observes that no call returns the scene block of the accepted source. REQ-004 does not ask for the source text of the scene. It asks for the design's content in a form that also carries what the source alone does not show: derived values' expressions, each part's component and each part's bounds.
- D14: One reviewer, one reading. RR asks for one reviewer in one reading. PROTOCOL section 5 requires that mandatory findings are resolved and the affected changes reviewed again. REQ-015 holds both, as T285 did: one planned reading, and a further reading only of what a mandatory finding changed.
- D15: Acceptance lines that go beyond the words of a source only make a sourced requirement observable. They add no new outcome. Examples are the two construction cases in REQ-006, the listing of objects in REQ-007, the limits in counted tokens in REQ-013 and the failures and retries in REQ-014. The process requirements REQ-001, REQ-014 and REQ-015 follow T285 and PROTOCOL.
- D16: The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001) and the authorization of the model attempts with their ceiling (REQ-012). Only if they arise: an identity of the after-measurement that cannot be kept (REQ-012), what follows a missed exit measure (REQ-013), a mandatory review finding that is closed by decision (REQ-015), and what follows a miss of the box (REQ-001). This document records none of them.
- D17: How RR's parts and the other sources map to this document's requirements:

| Source | This document |
| --- | --- |
| RR, opening | REQ-001, REQ-002, REQ-013 |
| RR, "What the raw records show" | REQ-004 to REQ-010; otherwise context |
| RR, the table of changes, rows 1 to 8 | REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, in that order |
| RR, "Boundary" | REQ-003 |
| RR, "Existing code to build on" | Context; left to planning |
| RR, "Before and after" | REQ-012 |
| RR, "Exit measure" | REQ-013 |
| RR, "Checks" | REQ-014 |
| RR, "Proportion" | REQ-015 |
| RR, "What the repair can reach" | REQ-010; otherwise context |
| RR, "The second measurement, afterwards" | REQ-013; otherwise out of scope |
| RR, housekeeping and what waits | Out of scope |
| RR, the six questions | REQ-001, REQ-002, REQ-003, REQ-009, REQ-012, REQ-013; question 6 out of scope |
| U02, U03, U04, U05 | REQ-002, REQ-009, REQ-012, REQ-013 |
| FU and D285 | REQ-002, REQ-004, REQ-012, REQ-013 |
| The repository's workflow and policies | REQ-001, REQ-003, REQ-014, REQ-015 |

- D18: Left to implementation planning, within the requirements: the task's identifier, its branch and its directories; the names and forms of 0.3's operations, apart from `card`; the values of the bounds that D08 names; whether a new piece builds on `_declared_parameters` and the semantic sidecar, as RR suggests; the form of the scope's runner, of the scripted references and of the before-and-after record; the adaptation of the breakdown to 0.3's tools; the order of the after-measurement's attempts; where the raw records lie; who reviews, provided that REQ-015 is met; and the estimates of the phases. None of these changes what the owner receives or how success is recognized.
- D19: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They cite this document by its identifier, revision and SHA-256.
- D20: What follows needs its own approval. The second measurement needs the owner's selection and requirements of its own. A change that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RR, "a box of two working days" counts a working day as C284 and C285 did: a calendar day in America/Denver on which the scope's session works. Basis: D284.
- Accepted: In RR and in U04, "the ten practice cases" and "the ten spent variants" are the twenty tasks of C284's manifest, WB-P1 to WB-P5, LP-P1 to LP-P5, WB-S1 to WB-S5 and LP-S1 to LP-S5. Basis: MAN and D285.
- Accepted: In RR and in U05, "every kind" means the comparison's five kinds of task, and "Blender/Python's C285 median" is the median of counted tokens by kind that R285 gives in its section 4. Basis: R285.
- Accepted: In RR, "its breakdown script" is `docs/engineering/measured-pilot-c285/checks/breakdown.py` with the quantities of `BREAKDOWN-SPEC.md`. Basis: BD.
- Accepted: In RR and in FU, "LR's six causes" and "the six causes above" are the six causes that T285 reproduces under "LR on what the practice records show". Basis: T285 and FU.
- Accepted: In RR, "the routine driver" is `tools/check_local.py`, and "the interface documents check" is the `docs` command of `ontokin.authoring` with `--check`. Basis: AG's check table and CODE.
