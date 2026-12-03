---
schema_version: 2
trd_id: "TRD-20261203-3B4BDCFD"
title: "Stage 3: arch correction of the first body shell after C280"
slug: "stage-3-arch-correction-of-the-first-body-shell-after-c280"
created_at: "2026-12-03T06:47:58-07:00"
updated_at: "2026-12-03T06:55:36-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-03 ('Approve it') for revision 1 as presented."
---

# Task Requirement Document: Stage 3: arch correction of the first body shell after C280

## Destination

Correct the wheel arches of the prepared body components, so that the opening keeps its declared minimum clearance from the tire at every crown clearance the source admits. Then judge the first body shell again: two fresh model sessions, the same rubric, delivery to the same three destinations, and an independent review, all within a box of one working day with a cap of two.

## Captured user intent

- U01: owner, 2026-12-03 (America/Denver), at C280's closing, answering "What follows the failed gate (REQ-035)?": "Arch correction (Recommended)". The option as presented: "A new scope with its own requirements: tie the arch's side sections to the tire radius and the 20 mm minimum, check B2 at every top clearance from 20 mm up, then use the two remaining model sessions".
- U02: owner, 2026-12-03, answering how REQ-008's unmet line of C280 is closed: "Accept as recorded". The line is closed as a known limit and is not work of this scope.
- U03: owner, 2026-12-03, answering how the model's work fits the two remaining sessions: "Two sessions (Recommended)". The option as presented: "Session 1 builds and corrects from a preview (1,800 s, 80 calls). Session 2 makes both edits and meets both refusals (900 s, 40 calls). This uses the last two, leaving none for a failed or interrupted session".
- U04: owner, 2026-12-03, answering the time box: "1 day, cap 2 (Recommended)". The option as presented: "Target one working day, hard cap two; an exhausted box ends the scope with a report and your decision, as before".
- U05: owner, 2026-12-03, through the to-trd skill: "Start arch-correction TRD". The arch correction's requirements are written with this skill.

## Context and sources

### Source labels

- D280: `docs/engineering/stage3-shell-correction-c280/FIRST-SHELL-DECISION.md`, the final decision of C280, at main `7a571161`. Its "The defect that can be observed, and its cause" derives B2's failure. The arch's first and last sections stand at `±0.951 r` from the axle, with `r = tire_radius + arch_crown_clearance`. At hub height the leg clearance is `0.951 (R + c) − R`, which keeps 20 mm only for `c ≥ 37.3 mm`. `arch_minimum_clearance` is used by no expression. Its option table recommends "A bounded correction of the components": "Place the arch's first and last sections by an expression of the tire radius and `arch_minimum_clearance`, so that the legs stand at least the minimum outside the tire for every admitted crown clearance; check B2 over crown clearances from the declared minimum (20 mm) up, not only at 45 and 60 mm, and the arch's top curve between its stations at the same values". It also states: "A declared inequality would add a general refusal path; it is not needed for this defect", and "there is no closed-solid Boolean need".
- REP280, AUD280, OD280: C280's `REPORT.md`, `REQUIREMENTS-AUDIT.md` and `OWNER-DECISIONS.md` (section "At closing") in the same directory.
- TRD280: `TRDs/trd_stage-3-first-body-shell-correction-after-c279_2026-12-02.md` (TRD-20261202-13C76E9A, revision 2). Its requirements on sessions, delivery, destinations, the rubric, the review, outputs, checks and limits (REQ-023 to REQ-042) are the basis that this scope reuses. Where this document narrows them, this document governs.
- RUB: C280's `RUBRIC.md` and its tolerance table in `docs/workflow/tasks/C280/REQUIREMENTS.md` (55 rows, 30 exclusions), unchanged since `a328780f`.
- PP280: the starting project `examples/authoring/corrected-shell` (`main.ok`, `bundle.json`). The arch sections `front-arch-0` to `front-arch-4` and `rear-arch-0` to `rear-arch-4` are placed at `±0.951 r`, `±0.707 r` and `0` from the axle. `car` declares `arch_crown_clearance = 45[mm]` and `arch_minimum_clearance = 20[mm]`.
- MEM: the memory record `memory-c280-declared-minimum-not-constructed`. A readiness gate must cover the admitted range of every model-editable parameter that a declared minimum depends on.
- LEDGER: the cumulative session ledger. C279 used three sessions and C280 three, so six of the eight authorized sessions are used.

### State observed at capture

Main is at `7a571161`, with C280 complete and its plan tracker retired. The parametric profile `parametric-0.1`, the joints `knotwise` and `square` and the sidecar `ontokin.semantic-export/0.4` are integrated as development. The ordinary ceilings are 100,000 operations and 30,000 ms.

### Terms

- Crown clearance (`c`): `arch_crown_clearance`, the radial clearance at the arch's top.
- Declared minimum (`m`): `arch_minimum_clearance`, 20 mm in the prepared project.
- Nominal tire radius (`R`): the tire's nominal outer radius from its declared size (315.95 mm in the prepared project).
- Legs: the profiles of an arch's first and last sections, from the `arch` knot down to the floor.

## In scope

- A new starting project, derived from C280's prepared project, in which the arch's first and last sections, and every arch knot that depends on them, are placed by expressions of `R` and `m`.
- Analytic and numerical evidence that B2 holds at every admitted crown clearance from `m` up, and at a changed tire size.
- A readiness gate before any session.
- Two fresh model sessions, the judged delivery, the views, the three destinations, an independent review, and a new first-shell decision.
- Integration and closing.

## Out of scope

- Any change of the product's representation, of `parametric-0.1`, of the section joints, of the sidecar contracts, of the interface or its help texts, or of a tolerance row.
- A declared inequality or a new refusal path in the source language.
- Booleans, CAD kernels and Manifold.
- Any change of C279's or C280's records, examples, scripts or judged evidence.
- Work on REQ-008's unmet line of C280, which the owner accepted as recorded.
- Detail, interior, materials beyond the existing ones, motion, physics and comparison work.
- The full static exterior beyond the first-shell gate.
- Raising the session ceiling, the call limits or the execution budgets.

## Task requirements

### REQ-001 — Work starts in local mode under scope records of its own, after the owner's selection
- Requirement: The scope runs in local mode on the owner's persistent clone, with its own task record, branch and records directory, created only after the owner selects the scope for execution.
- Source: U01; AGENTS.md "Execution modes"; TRD280 REQ-001 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID and revision.
- Acceptance: No task record, branch or worktree for the scope exists before the owner's selection for execution. The approval of this document is not that selection.
- Depends on: None.

### REQ-002 — One bounded scope, boxed at one working day with a hard cap of two
- Requirement: The scope is boxed at one working day as the target and two as the hard cap, counted in calendar days (America/Denver) on which its session works. When the box is exhausted, the scope ends with a report of where it stands and the owner decides what follows.
- Source: U04.
- Acceptance: The task record counts the working days used. On exhaustion, the closing records state the unmet gates, and no further work starts without the owner's recorded decision.
- Depends on: REQ-001

### REQ-003 — Earlier records and shells stay unchanged and reproducible
- Requirement: C279's and C280's records, scripts, examples and judged evidence keep their bytes. C280's starting project and judged shell stay reproducible as they were.
- Source: TRD280 REQ-004 as precedent; D280 ("No row, tolerance or revision changes").
- Acceptance: A preservation record shows that `docs/engineering/stage3-first-shell-c279/`, `docs/engineering/stage3-shell-correction-c280/` and `examples/authoring/corrected-shell/` are byte-identical between the base revision and the candidate.
- Acceptance: C280's judged revision delivered again at the candidate has the GLB and sidecar SHA-256 recorded in C280's OUTPUTS.json.
- Depends on: REQ-001

### REQ-004 — The correction stays in the prepared components
- Requirement: The correction changes the source of a new starting project only. No product code, interface, help text, section joint, sidecar contract or tolerance row changes. A need that the present representation cannot meet stops the correction, and the record names the missing capability.
- Source: D280: "The constraint is in the prepared components' construction, not in the representation", and its option table; TRD280 REQ-036.
- Acceptance: `git diff` from the base to the candidate shows no change under `ontokin/`, `tools/` or `tests/` other than test or check files that the scope adds for its own records, and no change to a tolerance row.
- Acceptance: If the correction needs anything outside the prepared components, the scope reports the exact missing capability and the owner decides. No product change is made for it in this scope.
- Depends on: REQ-001

### REQ-005 — The arch's legs are placed by the tire radius and the declared minimum
- Requirement: In the new starting project, the stations of each arch's first and last sections, and every arch knot whose place depends on them, are expressions of `R` and `m` as well as `c`. For every crown clearance `c ≥ m`, the legs then stand at least `m` outside the nominal tire wherever they pass beside it.
- Source: U01; D280's recommended option.
- Acceptance: The source places the first and last arch sections of both components by expressions that name `arch_minimum_clearance` and the tire's nominal radius, directly or through declared parameters.
- Acceptance: A dated design note derives, for the leg profile as constructed, the smallest clearance between leg and nominal tire as a function of `R`, `c` and `m`, and shows that it is at least `m` for every `c ≥ m`.
- Acceptance: The derivation's prediction agrees with the measured B2 clearance at every configuration of REQ-007 within 0.05 mm.
- Depends on: REQ-004

### REQ-006 — The whole arch boundary keeps the minimum, between its stations too
- Requirement: Between its stations, the arch's top curve keeps the declared minimum as well, at every configuration of REQ-007. The crown clearance still equals its declared value.
- Source: U01 ("check B2 at every top clearance from 20 mm up"); D280 ("and the arch's top curve between its stations at the same values"); RUB row B2.
- Acceptance: Row B2 is evaluated on the delivered boundary densely enough to include points between the stations, and the record states the sampling. The minimum clearance is at least `m − 0.5 mm` everywhere, by B2's own tolerance, and the crown clearance equals `c` within 0.5 mm.
- Acceptance: A control with the leg station expression reverted to C280's `±0.951 r` fails B2 at `c = 30 mm`.
- Depends on: REQ-005

### REQ-007 — Readiness covers the admitted crown clearances and a changed tire
- Requirement: The whole shell is checked at C280's four dimension sets, each at crown clearances of 20, 30, 45 and 60 mm. One further dimension set is checked with a changed tire size and at least one crown clearance above 60 mm. The extra values are chosen and recorded before the run.
- Source: U01 ("from 20 mm up"); D280; MEM; TRD280 REQ-020 as precedent.
- Acceptance: The configuration record, committed before the run, lists every configuration, including 2,700 mm wheelbase and 1,500 mm height at 30 mm, the configuration at which C280's shell failed.
- Acceptance: At every configuration, all of C280's tolerance rows are evaluated with expected values computed from that configuration's own expressions, and all pass.
- Depends on: REQ-005, REQ-006

### REQ-008 — The readiness gate passes before any model session
- Requirement: Before the first session, a dated readiness record gives a passing verdict for the numerical checks of REQ-007 and for the host's preliminary visual assessment of the whole shell. In the side views that assessment includes the ring between tire and arch at the smallest and largest crown clearances.
- Source: TRD280 REQ-021; C280's review finding A3 (the ring narrowing at the legs) in REP280's account.
- Acceptance: No session starts while either verdict fails. The record states it is the host's assessment, not the gate's.
- Acceptance: The record gives the runtime of the scripted checks and the preparation effort.
- Depends on: REQ-007

### REQ-009 — A new minimal starting project, with the host's change recorded
- Requirement: The sessions start from a new starting project in its own directory. It holds the corrected components, the named dimensions and the wheel references, with no body instantiated. It differs from C280's prepared project only in the arch construction and what that construction requires.
- Source: TRD280 REQ-022; U01.
- Acceptance: The bundle's SHA-256 and program revision are recorded before the first session.
- Acceptance: A record lists every difference from `examples/authoring/corrected-shell`, with its reason, and the preparation effort.
- Acceptance: The record states, for the model's instructions and the project's records, the range of crown clearances for which B2 holds by construction.
- Depends on: REQ-008

### REQ-010 — Two sessions under the authorized configuration, completing the ceiling of eight
- Requirement: The model work runs in exactly two fresh sessions, under the configuration the owner authorized on 2026-12-01: `claude-opus-5-5` at effort medium, through headless Claude Code 2.1.332 on the owner's subscription, with the MCP adapter as the only tool source. Session 1 constructs and corrects, within 1,800 seconds and 80 tool calls. Session 2 makes both declared edits and meets both refusals, within 900 seconds and 40 tool calls. No session is kept in reserve.
- Source: U03; LEDGER; TRD280 REQ-023.
- Acceptance: Before the first launch, the record shows `claude --version` and the launch configuration as observed. A difference from the authorized setup is reported to the owner, and no session starts under it without the owner's decision.
- Acceptance: The cumulative ledger lists all eight sessions and never passes eight. A failed, repeated or interrupted session counts against the ceiling.
- Acceptance: If a session fails or is interrupted, no further session starts. The scope reports the state and the owner decides, including any change of the ceiling.
- Acceptance: No API key is read or used. Raw session records stay outside Git, and the committed account holds no account identifier, email address or home-directory path.
- Depends on: REQ-009

### REQ-011 — The sessions show construction, an image-based correction, two edits and both refusals
- Requirement: Session 1 shows discovery and inspection of the prepared components, construction through `instantiate`, and a preview image reaching the model, followed by a supported correction the model justifies by what it sees. Session 2 shows the wheelbase and height edits, each with a fresh preview and preservation evidence, and an invalid edit and a stale-revision refusal, each preserving the accepted design and followed by recovery. The correction is not prescribed.
- Source: U03; TRD280 REQ-024.
- Acceptance: The acceptance criteria of TRD280 REQ-024 hold, with session 2 carrying the roles of C280's sessions 2 and 3. The account keeps the construction, the edits and the refusals distinguishable.
- Acceptance: Session 2 starts from the revision that session 1 accepted. Any scripted second-client edit that makes a revision stale is declared beforehand and stays off the judged line.
- Depends on: REQ-010

### REQ-012 — Source changes only through the model's calls, under the existing limits and budgets
- Requirement: From each session's starting revision to its judged revision, the source changes only through the model's public tool calls. The interface, the call limits and the ordinary ceilings stay as they are: 100,000 operations and 30,000 ms, with the existing tessellation, memory and response limits.
- Source: TRD280 REQ-025, REQ-026 and REQ-027.
- Acceptance: The store readings and the account satisfy TRD280 REQ-025's acceptance.
- Acceptance: No ceiling, budget, limit or quality setting is raised (preservation record).
- Depends on: REQ-011

### REQ-013 — Fresh outputs for the model's revisions, checked by every row
- Requirement: Every revision the model accepted is delivered fresh and repeatably as GLB and sidecar. It is checked by all of C280's tolerance rows, by the structure, normal and free-edge checks, by the independent deviation bound of 1.0 mm, and by Khronos with Three.js.
- Source: TRD280 REQ-029 and REQ-013; RUB.
- Acceptance: For each accepted revision, two deliveries are byte-identical and equal to the session store's. All rows pass, or each failure is reported with its value and becomes part of the gate's result.
- Acceptance: Engineering measures are recorded beside C280's, as engineering measurements on one host (TRD280 REQ-028).
- Depends on: REQ-011

### REQ-014 — Blender, the web viewer and Unreal, in that order
- Requirement: The judged shell is inspected in Blender, in the running offline web viewer, and by one import through C278's Unreal route, with the methods C280 used. No engine physics enters the scope.
- Source: TRD280 REQ-030 and REQ-031.
- Acceptance: A destinations record gives each destination's check and observations. The owner is told before the Unreal editor starts.
- Depends on: REQ-013

### REQ-015 — The same rubric judges the shell, with bound views
- Requirement: C280's six-part rubric and tolerance rows judge the shell unchanged. The fixed and highlight-line views are bound to revision, GLB and settings, each pair shares one framing, and the whole object is inspected.
- Source: TRD280 REQ-032 and REQ-033; RUB.
- Acceptance: RUBRIC.md's bytes equal C280's. The author's assessment gives six verdicts with evidence. A line or band that the rows pass is tested with controlled renders before it is called a defect.
- Depends on: REQ-013

### REQ-016 — An independent review of the exact candidate
- Requirement: A separate fresh-context reviewer rebuilds the exact candidate in its own worktree, commits its notes on the views before reading the author's assessment, gives its own six verdicts, and reads the changed records again after its findings are answered.
- Source: TRD280 REQ-034.
- Acceptance: The view notes' commit precedes the review record's. A mandatory finding is closed by a change or by the owner's decision. The second reading's result is recorded.
- Depends on: REQ-015

### REQ-017 — The scope ends with one outcome
- Requirement: The scope ends with exactly one outcome, recorded in a decision. Either the first-shell gate passes, or it fails with its kind, the concrete constraint, and the choice that TRD280 REQ-035 sets out. What follows a failure or an exhausted box is the owner's decision.
- Source: U04; TRD280 REQ-035.
- Acceptance: A final decision record states the outcome, the six verdicts of author and reviewer, the box and the ledger.
- Depends on: REQ-016

### REQ-018 — Outputs outside Git, and regeneration verified
- Requirement: GLBs, renders, engine outputs and raw session records stay outside Git under `../OntoKin-local/`, with a manifest of sizes, SHA-256 values, commands and revisions. The sessions' raw records are archived in two places, and a regeneration in a fresh checkout reproduces the judged deliveries and views.
- Source: TRD280 REQ-038.
- Acceptance: The manifest lists every output. No binary is tracked. The regeneration's comparison treats digests with and without a `sha256:` prefix as equal and records the result.
- Depends on: REQ-013

### REQ-019 — Checks, classification and integration under the lease
- Requirement: The required checks run on the owner's prepared environment: the routine driver with `--full`, the documentation verifier, the workflow check and the protocol cases. Main's known failures are classified by test ID and reason. The reviewed work is integrated under the main integration lease, and STATUS and CURRENT state the result and the next unmet gate.
- Source: AGENTS.md "Verify the actual change" and "Main's known failures never block a branch"; TRD280 REQ-039 and REQ-040.
- Acceptance: A checks record compares the candidate's run with main's by test ID. Only a new or worsened failure blocks.
- Acceptance: The integration record names the base, candidate, merge commit, lease, resulting-main checks, and branch and worktree dispositions.
- Acceptance: The scope's own tests are seen to run, not skip, in the verbose log.
- Depends on: REQ-017

### REQ-020 — Results stay within their limits, and deferred work does not start
- Requirement: The records describe the result for one shell, one model, two sessions and one host. They claim no static exterior, no stage 3 pass, no destination support and no comparison. No detail, interior, motion, physics or comparison work starts.
- Source: TRD280 REQ-041 and REQ-042.
- Acceptance: A search of the scope's records finds no claim beyond these limits, and the report states them.
- Depends on: None.

## Decisions

- **The session split.** Session 1 constructs and corrects, and session 2 makes both edits and meets both refusals. No session is kept in reserve. Source: U03.
- **The box.** One working day as the target and two as the cap. Source: U04.
- **No refusal path.** Crown clearances below the declared minimum get no new refusal path or declared inequality, as D280 judged. The admitted range for which B2 holds by construction is stated in the project's records and the model's instructions (REQ-009). B2 is judged unchanged at whatever value the model accepts. Source: D280.
- **Left to planning.** The exact expression for the leg stations, and how the arch knots of the end sections follow it. It must meet REQ-005 and REQ-006, use only the present representation, and keep the arch's centre at the axle and the crown at `c`.
- **Left to planning.** The changed tire size and the extra crown clearance of REQ-007, recorded before the run.
- **Reuse of C280's scripts.** C280's scripts keep their bytes. This scope copies or adapts what it needs into its own directory and confirms that the copied tests run.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
