# C284 decision rule of the measured pilot

TASK-008 (part 1) and TASK-023 (part 2) of PLAN-20261206-F7AFD82A; REQ-022, REQ-023; DEC-015.

**State: complete, a draft of the Director awaiting the owner's adoption.** Part 1 (sections 1 to 8)
was committed before the first practice attempt (`88cc5169`). Part 2 (sections 9 to 13: the method for
uncertainty, the precision that the pilot can reach, every outcome, a correct result in an unexpected
form, and the claims the pilot cannot support) was added in TASK-023, after the 20 practice attempts
(`ATTEMPTS.md`, `WORKLOAD.md`). The rule binds nothing until the owner adopts it by a recorded decision
before the freeze (REQ-022). No measured attempt exists.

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
whether a practice result prompted it.

- **No number or definition of part 1 changed.** The 30 % and the 5 points, the measure of success,
  the guardrails, Q1 and Q2 and the primary measure stand as committed in `88cc5169`.
- **Section 5's "median, over the scored variants, of the paired ratio" is made exact in section 9**:
  a scored variant's paired ratio is the geometric mean of its included pairs' ratios, and the summary
  is their median. This only specifies the existing wording. No practice result prompted it.
- **Section 4's "how Q1 and Q2 are judged under uncertainty"** is answered in sections 9 and 10. The
  answer that Q1 cannot be shown at 5 points with 30 attempts per route follows from the number of
  attempts, not from a practice result. The practice results inform only section 10's statement about
  the precision of efficiency.

# Part 2

## 9. The method for uncertainty

Every interval is at 95 %. The methods are in `analysis/stats.py`, which the analysis script
(`analysis/analyze.py`, ANALYSIS-SPEC.md) applies:

- **A success rate or a guardrail rate** of one route: the Wilson score interval.
- **The difference of two rates** (the route with the lower counted tokens minus the other): Newcombe's
  hybrid score interval (method 10). It treats the attempts as independent, which they are not quite,
  since each scored variant contributes three attempts to each route. The report states this
  limitation beside every such interval.
- **The efficiency ratio**: for each pair (the same scored variant and repetition index on both routes,
  both attempts successful), the ratio of OntoKin's counted tokens to Blender/Python's. A scored
  variant's paired ratio is the geometric mean of its included pairs' ratios, and the primary summary is
  the median of these over the scored variants with at least one included pair. Its interval is a
  percentile bootstrap that resamples the ten scored variants with replacement, keeping all attempts
  of a drawn variant (10,000 resamples, seed 20261206, so that the same records give the same
  interval). Resamples without an included pair are left out, and their number is reported.
- **Q1 as judged:** the cheaper route is **shown non-inferior** when the difference's lower bound is
  above −5 points, and **shown inferior** when its upper bound is below −5 points. Otherwise its
  quality is **not resolved**.
- **Q2 as judged:** neither route has an attempt with G1 or G4. For G2 and G3, the cheaper route is
  **shown worse** when the lower bound of the difference of the rates (cheaper minus other) is above
  +5 points, and **not shown worse** otherwise.
- **Efficiency as judged:** the OntoKin route is the more efficient when the whole interval of the
  summary lies at or below 0.70. The Blender/Python route is the more efficient when the whole interval
  lies at or above 1/0.70 ≈ 1.43. There is **no difference of 30 %** when the whole interval lies
  between 0.70 and 1.43. Otherwise efficiency is **not resolved**.

## 10. The precision that the pilot can reach

With 30 measured attempts on each route, one attempt is 3.3 points of a success rate. Newcombe's
interval of the difference (`analysis/stats.py`, `precision`):

| Failures, cheaper route | Failures, other route | Difference | 95 % interval | Non-inferiority at 5 points shown |
| ---: | ---: | ---: | --- | --- |
| 0 | 0 | 0.0 | −11.4 to +11.4 | no |
| 0 | 1 | +3.3 | −8.3 to +16.7 | no |
| 1 | 0 | −3.3 | −16.7 to +8.3 | no |
| 1 | 1 | 0.0 | −13.6 to +13.6 | no |
| 2 | 0 | −6.7 | −21.3 to +5.7 | no |
| 3 | 0 | −10.0 | −25.6 to +3.1 | no |

**The pilot cannot show non-inferiority of success at 5 points**, whatever its results. Even with
every attempt successful on both routes, the lower bound is −11.4 points. Showing it would take at
least **73 attempts on each route without a single failure**, and more if any attempt fails. Nor can
the pilot show the cheaper route inferior unless it fails more than the other by several attempts.
Q2's rates of G2 and G3 have the same precision. As section 6 already says, the rule then returns the
quality as not resolved; it does not loosen the margin.

**The precision of efficiency is a different matter.** On the practice cases (one attempt on each
route), the paired ratio of counted tokens was between 6.6 and 39.5 on every case, with a median of
9.45; the bootstrap interval over the ten practice cases is 7.8 to 18.3. A difference of that size lies
far beyond the 1.43 threshold. If the scored variants behave as the practice cases, three repetitions
are enough for the efficiency interval to resolve. The practice is no measurement: its cases are not
the scored variants, and it ran once on each route.

## 11. The outcomes

Each outcome is decided from the measured attempts alone, in this order. The first that applies is
the pilot's outcome.

1. **Invalid.** Any G4 (a scored variant reached a model before the pilot, or an attempt reached
   another attempt, the expected results, the scorer, the repository or the network). *What follows:*
   no result of the pilot is reported as a result. The cause is repaired, the reserved variants are
   replaced, and the pilot is run again under a new freeze.
2. **A design flaw exposed.** Any of these:
   - an attempt with G1 on either route;
   - a fault of the runner, the scorer or a route's server, found after the run, that changed any
     attempt's verdict or count;
   - every attempt of a scored variant on one route failing for the same cause, traced to that route's
     tools, help or starting state rather than to the model's work.

   *What follows:* the flaw and its evidence are the pilot's result; no comparison of success or
   effort is claimed. A repair scope fixes the flaw, and a new pilot runs under a new freeze.
3. **The cheaper route shown inferior** in quality (Q1 or Q2, section 9). *What follows:* the result
   is that the cheaper route is less reliable on these tasks. Its lower cost is reported but is not an
   efficiency gain. No larger study of efficiency is justified by this pilot.
4. **A success gain of 20 points or more**: one route's success rate exceeds the other's by at least
   20 points, and the difference's lower bound is above 0. *What follows:* this is an outcome of its
   own (section 7), reported with the efficiency result beside it. It justifies a larger study of
   success.
5. **An efficiency difference of 30 % or more, quality not resolved.** Efficiency is resolved in one
   direction (section 9); no route is shown inferior or worse; and the cheaper route's observed success
   rate is no more than 5 points below the other's (with 30 attempts each, at most one more failure).
   *What follows:* **the result justifies a larger study**. The pilot cannot show that the cheaper
   route is non-inferior (section 10), so it reports the efficiency difference as conditional on that
   unresolved quality, never as "30 % less effort at non-inferior success". The larger study is sized to
   settle Q1: at least 73 attempts per route, more if the pilot saw failures.
6. **No difference of 30 %.** The efficiency interval lies between 0.70 and 1.43, and no route is shown
   inferior or worse. *What follows:* on these tasks neither route costs 30 % less than the other. No
   larger study of efficiency is justified by this pilot.
7. **Inconclusive.** Any other result: an efficiency interval that crosses 0.70 or 1.43; fewer than six
   of the ten scored variants with an included pair; or an observed success gap of the cheaper route
   larger than 5 points that is not shown inferior. *What follows:* the pilot says so, reports every
   figure, and names what a further study would need. No threshold is moved to reach another outcome.

## 12. A correct result in an unexpected form

An attempt may reach a state that does the task but not in the form that the declaration names:
another name, another class for the same role, an extra helper part, or the same geometry made by
other means. It is judged as the scorer judges it (`c284-scorer/1`, frozen). A verdict that fails or is
`missing` or `inconclusive` counts as unsuccessful (section 2). The scorer judges parts by their role,
class and geometry, not by the model's names, so a different name alone is no failure.

Every attempt whose correctness and geometry pass while another verdict does not is listed apart in
the report, with its states and the reviewer's reading. If the reviewer reads it as a correct result,
the report gives a **second count** of success that counts those attempts as successful, beside the
primary count and never in its place. The outcome is decided on the primary count. If the second count
would change the outcome, the report says so. Once a measured attempt exists, the scorer changes only
by the owner's recorded decision (PROTOCOL section 11).

## 13. The claims the pilot cannot support

Whatever its outcome, the pilot does not support any of these claims:

- that a route is better in general, or on other assemblies, tasks, models, clients or settings: it
  has two assemblies, ten scored variants, one model at one effort and one client version;
- that one route's success is non-inferior to the other's at 5 points (section 10);
- any cost in money, or a decision to invest on the pilot alone (section 7);
- anything about human authoring, learning over time, or larger assemblies such as the car;
- that a destination, exporter or tool not exercised in the attempts works;
- that the practice results measure anything: they informed the limits and this rule's statement of
  precision, and nothing else.
