# C285 decision record

TASK-023; REQ-021, REQ-023 (on a miss), DEC-020. Written after the separate review
([evidence/review/REVIEW.md](evidence/review/REVIEW.md)) and the answers to it
([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)).

## The review

REVIEW_SUMMARY

## The requirements

[REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md) gives a verdict and a record for each of the 116 acceptance lines of
the 26 requirements; its check ([records/audit.py](records/audit.py) `--check`) reports no line without a verdict and
no named record that does not exist. AUDIT_COUNTS

**One line is not met: REQ-011 line 6.** While the attempts ran, the directing session read records and wrote three
new scripts and the reviewer's brief, untracked until the run had ended, and a shell script for the computations
after the run outside the checkout. That is more than following the run and
keeping records, though it ran no check, build, test, worker or model work and changed no tracked file. And the notice
of the start did not tell the owner that other heavy sessions on the same subscription compete with the run. Every
attempt record names the same revision with no tracked change; the effect on the figures, if any, is on wall time,
which is a secondary measure. The report states it among its limits. No other requirement depends on it.

## The outcome

**Outcome 5 of DECISION-RULE.md section 11: "An efficiency difference of 30 % or more, quality not resolved", with
the Blender/Python route the cheaper.** In the rule's words: "the result justifies a larger study. The pilot cannot
show that the cheaper route is non-inferior (section 10), so it reports the efficiency difference as conditional on
that unresolved quality, never as "30 % less effort at non-inferior success". The larger study is sized to settle Q1:
at least 73 attempts per route, more if the pilot saw failures."

The figures: median paired ratio of counted tokens, OntoKin over Blender/Python, 8.20 (bootstrap interval 7.39 to
23.00, 29 pairs, ten scored variants); success 30 of 30 on Blender/Python and 29 of 30 on OntoKin; no guardrail on
either route. The report ([REPORT.md](REPORT.md)) and the outcome record ([OUTCOME.md](OUTCOME.md)) give the rest
with the limits.

## The follow-up: a proposal for the owner

The row of [FOLLOW-UPS.md](FOLLOW-UPS.md) that applies is **row 1, outcome 5 with the Blender/Python route
cheaper**, which the owner adopted as written before the run (D3): "The repair scope below, then a second
measurement. Skip the 73-per-route study: it would settle non-inferiority of success, which does not change what to
do about a gap this large." The record states that this differs from the rule, which says that the result justifies
a larger study of at least 73 attempts per route.

**Proposed next scope (awaiting the owner's direction):** the repair of the OntoKin authoring interface as a
versioned successor of `ontokin.author/0.2`, following LR's sketch, then a second measurement under a new freeze and
a new admission with fresh reserved tasks. The pilot's own records point at where the repair would look first,
without deciding it:

- OntoKin's calls mostly read: 382 of its 475 calls, against 86 of Blender/Python's 158.
- Its context at the last request is about four times Blender/Python's at the median.
- 33 of its 54 errors were `result_too_large`.
- The construction cost the most: a median of 896,548.5 counted tokens against 20,329.5. The scope's one failure was
  a construction that reached the tool-call limit.

This proposal follows the adopted row and does not depart from it. Nothing of it started in this scope.

## The scored variants are spent

The ten scored variants (WB-S1 to WB-S5, LP-S1 to LP-S5) reached the model in the 60 measured attempts and are
spent. A later measurement needs fresh reserved tasks under a new freeze and a new admission; C284's freeze
(C284-FREEZE-2) and admission (C284-ADMISSION-2) cannot serve it.
