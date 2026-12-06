# C284 report: a runnable comparison with direct Blender/Python, prepared and frozen

The report of TASK-029 (REQ-017, REQ-018, REQ-027, REQ-032, REQ-033), written on 2026-12-05 (America/Denver)
by the scope's Director, the local agent session (Claude Code, `claude-opus-5-5`). Every figure below names
its record. The requirements audit is [REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md). The decision follows
the separate review in [DECISION.md](DECISION.md) (TASK-031).

**The result.** The separate reviewer accepted on its second reading, and the comparison is ready for the
measured pilot ([DECISION.md](DECISION.md)). No measured attempt has started. The next unmet gate is the
owner's selection of the pilot as a task of its own.

**Where things stand before the separate review.** The comparison is prepared, tried on practice cases and
frozen. The frozen comparison is C284-FREEZE-2, in [FREEZE.json](FREEZE.json), built from `7cdcff4d`. The
admission record is C284-ADMISSION-2, in [ADMISSION.json](ADMISSION.json). The comparison covers:

- two unfamiliar assemblies, a workbench and a lamp post;
- ten practice cases and ten reserved scored variants;
- two routes: OntoKin's `ontokin.author/0.2`, and direct Blender/Python with a prepared design file and
  parts library;
- one runner, one scorer and an analysis;
- a decision rule, which the owner adopted.

**No measured attempt has started.** No scored variant has reached a model. Whether the comparison is ready
for the measured pilot is the decision's call, after the separate reviewer's check (TASK-030).

## What was prepared and tried

- **Selection** ([SELECTION.md](SELECTION.md), [FAMILIARITY.md](FAMILIARITY.md)). The workbench and the lamp
  post, neither of which the project had used before. The selection was committed before any part of
  either was prepared ([evidence/ORDER.json](evidence/ORDER.json)).
- **Tasks** ([MANIFEST.json](MANIFEST.json)). Five kinds on each assembly: construction, local edit,
  dependent change, replacement of a sibling and recovery. Each kind has one practice case and one scored
  variant per assembly. Every statement and declaration is fixed by SHA-256, and the manifest's scored
  hashes have not changed since `6f47e257`.
- **Both routes** ([ROUTE-PREPARATION.md](ROUTE-PREPARATION.md),
  [REFERENCE-COMPARISON.md](REFERENCE-COMPARISON.md), [REUSE.md](REUSE.md)). Equivalent parts, dimensions
  and reference information, set side by side. Every starting state was measured by a check that depends
  on neither route's builder ([evidence/START-STATES.json](evidence/START-STATES.json)), and the routes'
  files hold no worked solution ([evidence/WORKED-SOLUTIONS.json](evidence/WORKED-SOLUTIONS.json)).
- **The runner and its boundary** ([PROTOCOL.md](PROTOCOL.md), [RECEIVED.md](RECEIVED.md),
  [evidence/BOUNDARY.json](evidence/BOUNDARY.json)). A tested access boundary on both routes. The runner
  records what a thread receives, including the client's additions, which the scope cannot set.
- **The scorer** ([evidence/SCORER-TESTS.json](evidence/SCORER-TESTS.json)). Four verdicts, judged apart
  from effort. Its named tests ran on separate practice examples of both routes before the first practice
  attempt. The scorer has not changed since, so there are no earlier verdicts to keep (REQ-014).
- **References and limits** ([evidence/REFERENCES.json](evidence/REFERENCES.json),
  [MEASURES.md](MEASURES.md)). A scripted reference solves every task on both routes within the unchanged
  limits. Two figures were measured again at the candidate: the car's largest request (98,870 operations
  against C283's 98,868) and the cabin's triangles (193,140).
- **Practice attempts** ([ATTEMPTS.md](ATTEMPTS.md), [ACCOUNT.md](ACCOUNT.md)). The model ran 20 attempts:
  every practice case on both routes, `claude-opus-5-5` at effort `medium` through Claude Code 2.1.332.
  All 20 ended as `model_ended`, and the scorer judged all 20 successful. They are practice: they set the
  pilot's budgets ([WORKLOAD.md](WORKLOAD.md), [PILOT-PLAN.json](PILOT-PLAN.json)) and measure nothing.
  The separate reviewer then ran two of its four (R01 and R02, [evidence/review/REVIEW.md](evidence/review/REVIEW.md)).
  Eight of the 30 authorized attempts remain, and none is planned.
- **The decision rule and the analysis** ([DECISION-RULE.md](DECISION-RULE.md),
  [ANALYSIS-SPEC.md](ANALYSIS-SPEC.md)). The owner adopted the complete rule at 04:30:18Z, as written at
  `c50fddd6`, and kept the construction's tool-call limit at 50
  ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)). The analysis produces every table of its specification on
  the practice attempts, and under the label `practice` it states no judgement
  ([evidence/ANALYSIS-PRACTICE.json](evidence/ANALYSIS-PRACTICE.json)).
- **The freeze and the admission.** C284-FREEZE-1 was replaced by C284-FREEZE-2 after repair R006 (see
  "Repairs"), before any measured attempt and before the reviewer's check. The freeze check is clean, and
  on a changed copy it names every change ([evidence/FREEZE-CHECK.json](evidence/FREEZE-CHECK.json)). The
  admission record is valid, and a tampered copy is rejected
  ([evidence/ADMISSION-CHECK.json](evidence/ADMISSION-CHECK.json)).

## Effort (REQ-017)

From [EFFORT.md](EFFORT.md), through entry E036 (02:03:11Z to 05:30:05Z on 2026-12-06 UTC). The figures are
minutes of the session's wall clock. No worker ran beside the Director. Two entries overlap other work:
E003 overlaps the baseline run by four minutes, and E035's drafting ran while the routine driver did.

| Route | Reusable tooling | Preparation of one object | Maintenance of one object | Effort of an attempt | Review, records, administration | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OntoKin | 0.0 | 7.0 | 0.0 | 0.0 | 0.0 | 7.0 |
| Blender/Python | 4.6 | 3.4 | 0.0 | 0.0 | 0.0 | 8.0 |
| Shared | 95.0 | 8.4 | 0.0 | 13.0 | 66.6 | 183.0 |
| All | 99.6 | 18.8 | 0.0 | 13.0 | 66.6 | 198.0 |

Each total here rounds the sum of the unrounded entries. EFFORT.md adds the entries as rounded, so its totals
can differ by a few tenths of a minute (for example 94.8 against 95.0).

**What each assembly's preparation took on each route.** The record mostly does not split preparation by
assembly. The routes' entries prepared both assemblies together:

- **OntoKin route:** E011, 6.1 minutes, both prepared projects and their starting states; E014, 0.9 minutes,
  the lamp post only (repair R001).
- **Blender/Python route:** E012, 3.0 minutes, both assemblies' part functions; E015, 0.4 minutes, both
  assemblies' editable designs.
- **Shared:** E007 (the specifications, 5.5 minutes), E008 (the tasks, 1.7 minutes) and E023 (the reference
  comparison, 1.2 minutes) serve both assemblies on both routes alike.

So the only per-assembly figure is the lamp post's 0.9 minutes on the OntoKin route. No other split by
assembly is supported, and none is made.

The scope's work is almost entirely shared: the runner, the boundary, the scorer, the references, the
measures and the records serve both routes alike. No cost is divided over future tasks, and no ratio is
drawn between the routes' times: their few minutes each come from entries too few and too mixed to
support one.

## Repairs (REQ-018)

From [REPAIRS.md](REPAIRS.md). Seven repairs, none in the product: nothing under `ontokin/` changed
([evidence/PRESERVATION.json](evidence/PRESERVATION.json)).

| Assembly | Route | Repairs of the prepared object | Others |
| --- | --- | ---: | --- |
| Workbench | OntoKin | 0 | none |
| Workbench | Blender/Python | 0 | none |
| Lamp post | OntoKin | 1 (R001: the divisions of the revolved solids' straight segments, a setting of the prepared project) | none |
| Lamp post | Blender/Python | 0 | none |
| Both | OntoKin | none | R002: a fault of this scope's projects script, on its first run |
| Both | Blender/Python | none | R003: the route check's record guard, on its first run; R004: a guard of the route's server, before its first run; R005: the parts library left untracked by a repository-wide ignore rule |
| Both | shared | none | R006: the analysis stated the rule's judgements under the label `practice`; R007: the reservation record's reading of the session record |

**Beside C282 and C283's seven.** Those scopes needed seven repairs of their prepared objects: five for the
car and two for the instrument enclosure (C283 DECISION.md). This scope's two new assemblies needed one
across both routes: R001, on the lamp post's OntoKin project. It was made before the freeze and shown by
its check (T2 in ROUTE-PREPARATION.md).

**D283's two signs.** C283's decision named two things that would make its third outcome the right reading of a
later result: "the next objects needing new surface repairs of their own before they pass", and "the decisive
checks needing further correction after their use".

- **New surface repairs of the next objects before they pass: shown once, on a small scale.** R001 is such a
  repair. The lamp post's OntoKin project needed more divisions of its solids of revolution before it passed T2,
  the deviation bound (6.24 mm against the unchanged 1.0 mm). It is the same kind as two of the seven that D283
  counts: the cabin's divisions and the enclosure's 13 by 13 divisions. It concerned one of the two new objects,
  on one route, and it was a setting of the prepared project made with the existing product before the freeze.
  The workbench needed none on either route, and the Blender/Python route none. This report records the sign;
  whether one such repair carries weight is for the decision record. The separate reviewer found this reading
  (finding F1); an earlier text of this report said the sign was not shown.
- **The decisive checks needing further correction after their use: not shown in a judged verdict, with
  corrections of the scope's own scripts on record.** No verdict of the scorer changed: the scorer is unchanged since its tests, and the account
  recomputed every practice verdict to the same result. But four of the scope's own scripts needed
  correction before their results were used:
  - the projects script and the route check, each on its first run (R002, R003);
  - the analysis's wording under the label `practice` (R006);
  - the pattern by which the reservation record reads the session record, which while it was being
    written counted text that only named a program as a run of it. It is corrected in `records/closing.py`
    and changed no result (R007).

  The freeze's own check found the untracked parts library (R005). Each fault was found by a check of this
  scope and corrected before the freeze it concerns, or, for R006, before the second freeze. The separate
  reviewer judged this reading supported ([evidence/review/REVIEW.md](evidence/review/REVIEW.md), section 7).

## Phases beside their estimates (REQ-033)

The box is four working days, where a working day is a calendar day in America/Denver
(`docs/workflow/tasks/C284/task.json`, `time_tallies`). The work so far fell on one: 2026-12-05. The
minutes below are the effort entries assigned to each phase by the task they name. Estimates are from the
same record.

| Phase | Estimate | Recorded | |
| --- | ---: | ---: | --- |
| PHASE-001 opening and records | 90 min | 14.3 min | within |
| PHASE-002 design of the comparison | 90 min | 8.3 min | within |
| PHASE-003 specifications, tasks, manifest | 120 min | 9.5 min | within |
| PHASE-004 both routes prepared | 300 min | 27.0 min | within |
| PHASE-005 runner and scorer | 300 min | 32.4 min | within |
| PHASE-006 references and limits | 120 min | 24.7 min | within |
| PHASE-007 practice attempts and workload | 240 min | 18.2 min | within |
| PHASE-008 rule, analysis, freeze, admission | 120 min | 10.5 min | within |
| PHASE-009 records, checks, review, decision | 300 min | 53.1 min so far | within; the review and the decision remain |
| PHASE-010 integration and closing | 60 min | not started | |

No phase exceeded its estimate, so there was nothing to report to the owner under REQ-033. The recorded
minutes do not include the runs that worked unattended: the 41-minute routine driver, the 20 practice
attempts and the reference and measures runs. Their times are in [evidence/NOTICES.json](evidence/NOTICES.json).

## Checks (REQ-030)

From [evidence/CHECKS.json](evidence/CHECKS.json).

- **The routine driver** (`tools/check_local.py`, core profile) ran at `af00d6ce`, whose `ontokin`,
  `tools`, `tests` and `examples` equal the final candidate's. Every step but the unit suite passed. The
  unit suite ran 5,421 tests: two failed and three were skipped, and all five are main's own. Main's
  recorded run shows the same failure of `test_force_contract` and the same three skips, with their
  reasons. `test_workflow_memory…test_real_catalogs_navigate_the_mem_005_chain` passed in main's recorded
  run but fails at main's head 6baa9228 with the same assertion. It reads the project's memory catalog,
  which C283's learning closeout changed after that run. Nothing new or worse.
- **The scope's own tests** ran with nothing skipped: the scorer's (20), the runner's (24), the boundary's
  (3) and the analysis's (12).
- **The other checks** are the documentation verifier, the workflow check, and the freeze and admission
  checks.

The record holds each check's command, revision, result and log.

Every long or visible run was announced first, except one. C283's regeneration at the base (N000) started
without its notice; the miss was found and reported at 02:38Z.

## Practice is practice (REQ-020, REQ-032)

Every practice attempt is presented as practice. The search of the scope's records for a statement that
one route performs better, costs less or is more reliable than the other
([evidence/CLAIM-SEARCH.json](evidence/CLAIM-SEARCH.json)) found one such statement, and it was repaired
(R006). The practice analysis had written `Blender/Python more efficient`, a cheaper route, and the outcome
that the rule would read. Under the label `practice` it now states none of these.

Every remaining hit is judged to be no such statement. Most are the rule's own conditional wording, how a
measured result would be judged. One is DECISION-RULE.md section 10, the adopted text, which uses the
practice figures to plan the pilot's precision. It says "The practice is no measurement", and the reviewer
reads it as a separate item. The practice figures in WORKLOAD.md set budgets and limits only.

## Limits of what was prepared and tried (REQ-032)

- **Scope of the comparison.** Two assemblies, ten scored variants, two routes, one model at one effort,
  one client, one host (the owner's Mac).
- **Attempts.** Twenty practice attempts, one on each practice case and route; no measured attempt.
- **Workflows, not languages.** The two routes deliver through different exporters (OntoKin's GLB exporter
  and Blender 5.2.5's glTF exporter). A difference would belong to the complete workflows, not to the
  authoring language alone.
- **What the scope cannot set or observe.** The client's additions to a thread, its thinking settings,
  sampling, and the service's serving and internal retries ([RECEIVED.md](RECEIVED.md)).
- **What was not assessed.** No OpenUSD-native route was assessed. No destination, exact geometry or
  release is claimed.
- **No claim about the routes.** These records claim no advantage of either route and no result on
  efficiency. The pilot itself can support only what DECISION-RULE.md sections 11 and 13 allow. With 30
  attempts per route it cannot show success non-inferiority at 5 points (section 10).
- **The OntoKin route's help names the car.** Its `parametric` and `materials` topics, unchanged since C283
  and frozen with the served hash, give examples from the car (`wheel_tire.tire.outer_radius`, the car's
  paint) that do not exist in these projects. REFERENCE-COMPARISON.md does not say so. The separate reviewer
  found it (F7); it is text, not a code path.
- **The provenance of three records.** `evidence/BOUNDARY.json` (recorded at `5fd2219b`, with uncommitted
  files) and `evidence/REFERENCES.json` (at `ba6c52de`) were recorded before the frozen runner (`0b18aabc`).
  `evidence/ANALYSIS-PRACTICE.json` names `af00d6ce` as its code revision, though the code that wrote it was
  committed later, in `7cdcff4d`. The records are kept as they were. The separate reviewer's runs at the
  candidate reproduce all three (F6): the boundary held in each of its 161 cases (the recorded 173 include a
  target that its run did not have), the 20 practice references gave identical GLBs, and the analysis was equal
  in every field but its code revision.
- **Deferred work.** Nothing that RH7 defers was started.

## In proportion (REQ-033)

The scope built what one small pilot needs and nothing general: no benchmarking framework, no third route,
no second model, and no renewed review of earlier scopes.

The comparison's own tools serve these two assemblies and their tasks:

- the runner;
- the scorer;
- the measures;
- the records' scripts in `checks/` and `records/`.

## What remains

- TASK-032: integration under the lease.
- TASK-033: the closing records.

Then the owner's selection of the measured pilot, which DECISION.md proposes.
