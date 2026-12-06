# C284 decision: the comparison is ready for the measured pilot

The one decision record of C284 (TASK-031; REQ-027, with REQ-002, REQ-028 and REQ-032). It was written on 2026-12-05
(America/Denver) by the scope's Director, a Claude Code session (`claude-opus-5-5`). It rests on:

- the report ([REPORT.md](REPORT.md));
- the requirements audit ([REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md));
- the required checks ([evidence/CHECKS.json](evidence/CHECKS.json));
- the freeze and the admission ([FREEZE.json](FREEZE.json), [ADMISSION.json](ADMISSION.json));
- the separate closing review ([evidence/review/](evidence/review/)).

## The decision

**The comparison of OntoKin's `ontokin.author/0.2` with direct Blender/Python on the workbench and the lamp post is
ready for the measured pilot.** The separate reviewer ran both routes on practice cases, reproduced the scores,
and verified which versions and held-out tasks are approved for measurement, and it accepts. No requirement is
unmet. The lines still open belong to integration and closing (TASK-032, TASK-033).

The review's path to acceptance:

- the first reading ([evidence/review/REVIEW.md](evidence/review/REVIEW.md), `1d3c342e`, on `cfcd0d1c`)
  reproduced every run and record it reran, and found F1 to F8, one of them mandatory (F1: the report's reading of
  D283's first sign);
- the Director's answer ([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md), `439dc0d5`) corrected F1 to F7
  in the records and left F8, and section 10's sentence of F4, to this record;
- the second reading ([evidence/review/REVIEW-2.md](evidence/review/REVIEW-2.md), `3a28176c`, on `439dc0d5`) closed
  F1 to F7, accepted that F8 is recorded here, found nothing new, and accepts (REVIEW-2-RESULTS.json: `accepts`
  true, no mandatory finding open);
- the acceptance was entered in ADMISSION.json by `986257d3`, a commit that changes nothing else.

**What is approved for measurement** is what C284-ADMISSION-2 states, and nothing else:

- the freeze C284-FREEZE-2 (SHA-256 `352a2542…6fe9`);
- the ten held-out tasks WB-S1 to WB-S5 and LP-S1 to LP-S5, each by the SHA-256 of its statement and its
  declaration;
- three repetitions of each on each route: 60 measured attempts under [PILOT-PLAN.json](PILOT-PLAN.json);
- `claude-opus-5-5` at effort `medium` through Claude Code 2.1.332, the same limits on both routes;
- the decision rule as the owner adopted it at `c50fddd6`.

Admission starts and authorizes no attempt. No measured attempt has started.

## The working days and the box

The box is four working days (DEC-005). A working day is a calendar day in America/Denver on which the scope's
session works. At this record the scope has used one, 2026-12-05. The closing records count the days at the
end. The box was not exhausted, so REQ-028's closing on a miss does not apply. The eight practice attempts left of
the thirty authorized are not used, and none is planned.

## The verdict on each requirement

From [REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md), which gives each acceptance line with its record. "With a
note" marks a line met with a qualification stated in the audit.

| Requirement | Verdict | Lines |
| --- | --- | --- |
| REQ-001 Work starts in local mode under scope records of its own, after the owner's selection | met | 3 |
| REQ-002 One bounded scope with a box fixed before the work starts, and no measured attempt in it | met (1 with a note) | 2 |
| REQ-003 The earlier comparison and stage 3 keep their bytes, and the new comparison has an identity of its own | met | 3 |
| REQ-004 The car stays a regression example and is no scored task | met | 2 |
| REQ-005 At least two unfamiliar assemblies are selected against recorded criteria | met | 4 |
| REQ-006 Each assembly's scored variants are reserved, apart from its practice cases | met | 4 |
| REQ-007 The tasks cover five kinds, among the practice cases and among the scored variants | met | 5 |
| REQ-008 One task replaces one of several identical-looking parts, and its siblings are judged | met | 3 |
| REQ-009 Both routes receive equivalent reusable parts and dimensions | met | 4 |
| REQ-010 Both routes receive the same task statement and equivalent reference information | met (1 with a note) | 4 |
| REQ-011 One model with one configuration serves both routes, in fresh attempts with tested limits | met | 4 |
| REQ-012 One scorer judges both routes by the same expectations, with four verdicts apart from effort | met | 5 |
| REQ-013 The scorer passes its named tests on separate practice examples before any model attempt | met | 4 |
| REQ-014 A change of the scorer after its use is recorded, and once measured results exist it is the owner's decision | met | 4 |
| REQ-015 A scripted reference shows every task to be solvable on both routes | met | 3 |
| REQ-016 The existing resource limits are checked during preparation and stay unchanged | met | 4 |
| REQ-017 The work before the agent starts is counted, by route and by category | met (2 with a note) | 4 |
| REQ-018 Every repair for one object or check is listed for both routes | met | 3 |
| REQ-019 No model session starts without the owner's authorization of the model, the client and a practice allowance | met | 4 |
| REQ-020 The model attempts practice cases on both routes through the comparison's own runner | met (1 with a note) | 5 |
| REQ-021 The pilot's budgets and repetitions are set from the measured practice attempts and are comparable on both routes | met | 3 |
| REQ-022 The decision rule is justified, adopted by the owner and frozen before any measured result exists | met | 6 |
| REQ-023 Quality is judged before token savings are interpreted | met | 3 |
| REQ-024 The comparison is frozen by hash in one record | met | 4 |
| REQ-025 A new admission record states exactly which versions and held-out tasks are approved for measurement | met | 3 |
| REQ-026 A separate reviewer runs both routes on practice cases, reproduces the scores and verifies what is approved | met (3 with a note) | 6 |
| REQ-027 The scope ends with one readiness statement and a proposal for the pilot | met in every line but 1 pending on TASK-033 (integration and closing) | 3 |
| REQ-028 A miss closes the scope with the achieved result and the specific blocker | met (2 with a note) | 3 |
| REQ-029 GOAL's invariants hold, product changes are general and versioned, and the core stays dependency-free | met | 4 |
| REQ-030 The required checks run, main's known failures are classified and not repaired, and long runs are announced | met (1 with a note) | 4 |
| REQ-031 Reviewed work is integrated under the lease, with outputs and raw records outside Git | met in every line but 1 pending on TASK-032 (integration and closing) | 3 |
| REQ-032 Results are described within their limits, and deferred work does not start | met in every line but 2 pending on TASK-033 (integration and closing) | 3 |
| REQ-033 The effort stays in proportion | met | 2 |

## Three readings that the review left to this record

**D283's first sign (F1).** REPORT.md records that the first of D283's signs showed once, on a small scale. The lamp
post's OntoKin project needed more divisions of its solids of revolution before it passed its deviation bound
(R001), the same kind of repair as two of the seven of C282 and C283. This record gives it this weight:

- it is one repair, on one of the two new objects, on one route;
- it is a setting of the prepared project, made with the existing product, before the freeze;
- no other object or route needed one, and no prepared object changed after the scored variants' references ran.

It does not make D283's third outcome the right reading of this preparation, and it does not block readiness: the
requirements ask that the repairs be counted and stated, not that there be none. It is a reason to watch the
lamp post's OntoKin route in the pilot and the repairs of the next objects.

**DECISION-RULE.md section 10 (F4).** The sentence that the practice ratio of counted tokens "lies far beyond the
1.43 threshold" is read as precision planning only. It supports the choice of three repetitions. It is no
judgement of either route, no estimate of the pilot's result and no part of any outcome. The practice is no
measurement, as the section itself says, and the practice analysis states no judgement (R006). The adopted text
is frozen and stays as it is.

**DECISION-RULE.md section 11 (F8).** Outcome 7 lists "fewer than six of the ten scored variants with an included
pair". Read in the stated order, where the first outcome that applies is the pilot's, outcomes 5 and 6 would come
before that clause. The rule means, and `analysis/analyze.py` applies (`MIN_VARIANTS_WITH_PAIR = 6`), that at
least six variants with an included pair are a condition of outcomes 5 and 6. With fewer, the result is
inconclusive. This is the reading of the adopted rule. The header's words "awaiting the owner's adoption" are part
of the adopted, byte-identical text and do not change its adoption (OWNER-DECISIONS.md, 04:30:18Z).

## The proposal for the measured pilot

The measured pilot is the following task, and its own requirements must settle the following. This is a proposal:
the choice and its requirements are the owner's.

1. **The owner's selection** of the pilot as a task, by its own instruction, with its own scope records.
2. **The authorization of the measured attempts with their ceiling**: the 60 attempts of PILOT-PLAN.json on the
   owner's subscription, with the model, client and effort as admitted, the limits of a measured attempt, and a
   ceiling on the number of attempts, including any repeat after an attempt that ends outside the model
   (`runner_error` or `client_error`). PILOT-PLAN.json's upper bound is 74,104,740 counted tokens and about 11 hours
   of attempts; its estimate from the practice is about 7.9 million tokens and half an hour. Both are estimates,
   not results.
3. **The report that the decision rule requires**: the outcome of section 11 with its tables from the frozen
   analysis under the label `measured`, the precision that section 10 states, and only the claims that section 13
   allows. The pilot cannot show non-inferiority of success at 5 points with 30 attempts on each route (section 10).
4. **What the freeze requires**: the runner with `--measured` checks every identity against FREEZE.json, and a
   change to anything frozen needs a new freeze and admission before any measured attempt.

The review's advisory notes for the pilot are proposed too. Its access-boundary test should use a planted mark in a
path like a reserved one rather than a reserved declaration (F5). The report should state that the OntoKin help
gives the car's examples (F7).

## Limits

What was prepared and tried:

- two unfamiliar assemblies;
- two routes;
- one model at one effort through one client, on one host;
- 22 practice attempts (20 of the preparation and 2 of the reviewer).

The records claim no advantage of either route, no result on efficiency, no destination support, no exact geometry
and no release. No file of the scope starts work that the requirements document lists as out of scope:

- no measured attempt;
- no third route or second model;
- no animation;
- no car detailing or physics;
- no change to an ordinary limit or a tolerance;
- no change to the product.

REPORT.md, "Limits", gives the rest.
