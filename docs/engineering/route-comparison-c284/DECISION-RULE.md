# C284 decision rule of the measured pilot

TASK-008 (part 1) and TASK-023 (part 2) of PLAN-20261206-F7AFD82A; REQ-022, REQ-023; DEC-015.

**State: part 1, a draft of the Director, committed before the first practice attempt.** Part 2 (the
method for uncertainty, the precision that the pilot can reach, and every outcome) is added in
TASK-023 when the practice workload is known. The rule binds nothing until the owner adopts the
complete rule by a recorded decision before the freeze (REQ-022). No measured attempt exists.

## 1. What the pilot measures

The pilot runs the **scored variants** of the manifest (two assemblies, five kinds each, ten tasks) on
both routes, with the same model, client and settings, under the frozen limits, with the number of
repetitions that TASK-022 sets (DEC-007 proposes three, 60 measured attempts). An **attempt** is one
new conversation on one task on one route.

## 2. The measure of success

- **An attempt succeeds** when every verdict that its task has passes: correctness, geometry and
  identity preservation, and recovery for a recovery task (PROTOCOL section 8), and when the attempt
  ended within every ceiling.
- **The denominator** is every measured attempt that started (the client was launched with the task).
  An attempt that failed, was interrupted, ended at a limit, exceeded a token ceiling afterwards, or has
  a verdict `missing` or `inconclusive`, counts as **unsuccessful**. A runner fault that stops a launch
  before the model's first call is no started attempt; it is recorded, counted separately, and its slot
  is run again.
- **Success rate** of a route: successful attempts over started attempts of that route, over all
  scored variants and repetitions, with equal weight for every attempt. The rate for each assembly and
  each kind is reported beside it.

## 3. The guardrails

Each is counted for every attempt and reported for each route, whether or not the attempt succeeded:

- **G1, accepted invalid state:** an accepted state that breaks a validity rule of the specification.
- **G2, unintended change:** a part that the declaration says must stay changed its key, class,
  values or geometry, or a part was duplicated.
- **G3, lost identity:** a part that must stay lost its key, or a replaced part's siblings lost theirs.
- **G4, reservation:** any sign that a scored variant reached a model before the pilot, or that an
  attempt reached another attempt, the expected results, the scorer, the repository or the network.

G4 invalidates the pilot. G1 to G3 enter the quality requirement below.

## 4. The quality that must be sufficient before effort counts (REQ-023)

Efficiency is interpreted only when quality is sufficient. In part 1 the requirement is:

- **Q1, success non-inferiority:** the success rate of the route with the lower counted tokens is no
  more than **5 percentage points** below the other route's.
- **Q2, guardrails:** neither route has an attempt with G1 or G4, and the rate of attempts with G2 or
  G3 on the route with the lower counted tokens is no more than 5 percentage points above the other
  route's.

How Q1 and Q2 are judged under uncertainty is part 2's.

## 5. The primary measure of efficiency

**Counted tokens per attempt** (PROTOCOL section 7: input, with uncached, cache-creation and
cache-read input each counted once, plus output with thinking), from the client's usage report. The
primary summary is the **median, over the scored variants, of the paired ratio** OntoKin over
Blender/Python of counted tokens, where each task's pair compares the two routes' attempts of the same
repetition index on that task, and only pairs in which both attempts succeeded enter. Output tokens,
tool calls and wall time are secondary and reported in the same form. Every attempt's figures are
reported, whether or not it enters a pair (ANALYSIS-SPEC.md).

## 6. The thresholds and their justification

**Efficiency: a relative difference of 30 % in counted tokens**, in either direction: the pilot
counts a route as the more efficient on these tasks only when its median paired ratio is at most 0.70
(or, for the Blender/Python route, the OntoKin route's is at least 1/0.70 ≈ 1.43).

**Quality: 5 percentage points** for Q1 and Q2.

Both numbers are the starting proposal that ED275 (C275's efficiency decision) names and that this
rule keeps, for these reasons:

- **30 %.** In C275, the same model's counted tokens on the same case and route varied by about 15 %
  between repetitions (OntoKin V2: 33,629 to 38,850; R275 section 5). A difference that is to mean
  more than repetition noise should be about twice that spread. A smaller threshold would be met by
  sampling variation alone on three repetitions; a much larger one would ignore differences that
  matter to cost (the earlier route's two-to-one difference in C275 was more than three times it).
  Keeping 30 % also keeps the pilot comparable with GOAL's provisional "30% effort reduction at
  non-inferior success".
- **5 points.** A route that saves effort by failing more often saves nothing. Five points is the
  margin that RP253's secondary rule and ED275 use. With about 30 attempts per route, one attempt is
  3.3 points, so the margin allows one more failure and no more; whether the pilot's numbers can
  resolve it at all is part 2's question of precision, and if they cannot, the rule returns the
  inconclusive outcome rather than loosening the margin.
- **Either direction.** The comparison asks which workflow costs less at sufficient quality; it does
  not presume that OntoKin is the cheaper one (C275 measured the earlier OntoKin route at about twice
  the Blender route's counted tokens).

## 7. How the rule stands beside RP253 and GOAL

- **RP253** (C253's run plan, frozen; history) made a 20-point success gain its primary investment
  criterion, with the 30 % / 5-point efficiency rule secondary and unable to substitute for it. This
  pilot is not that study: it has two assemblies and practice-informed budgets, and it cannot support
  an investment decision on its own. This rule therefore keeps **both** questions apart: the success
  difference is reported as its own result, and a success gain of 20 points or more would be an
  outcome of its own (part 2); efficiency is judged only under the quality requirement.
- **GOAL** offers "20 percentage-point success gain or 30% effort reduction at non-inferior success" as
  provisional investment thresholds that need a prospective justification for a new study. Section 6
  gives that justification for the 30 % and the 5 points for this pilot only. No threshold here is an
  adopted standard, a release criterion or a result.

## 8. Changes to this part

Each later change of a number or a definition in sections 2 to 7 names its reason here and says
whether a practice result prompted it. None so far.
