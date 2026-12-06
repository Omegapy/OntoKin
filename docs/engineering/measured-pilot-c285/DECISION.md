# C285 decision record

TASK-023; REQ-021, REQ-023 (on a miss), DEC-020. Written after the separate review
([evidence/review/REVIEW.md](evidence/review/REVIEW.md)) and the answers to it
([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)).

## The review

**The review accepts.** A separate reviewer, a subagent with fresh context in a worktree and an environment of its
own, read the candidate `cc16ae1c` once, starting at 22:56:14Z after the last measured attempt had ended. It started
no model attempt. It scored all 62 attempt directories again with the frozen scorer and found no difference from
the recorded verdicts. It ran the frozen analysis again and obtained the committed output, except for the code
revision that the output names. It confirmed that the 60 slots are in the ledger once and in order, the second
copies and the archive, the reservation record, the account and the freeze check after the last attempt. Section
12 lists no attempt, and T8 names no variant that failed on every attempt of a route. Its reading of M01, the one
unsuccessful attempt, is that it is the model's own work, cut off by the tool-call limit.

It accepted on condition that two mandatory findings were corrected, and neither changes a verdict, a pair, an
interval or the outcome. F1: M01's output tokens, and so its counted tokens and the totals, are lower bounds,
because M01 has no result event. F2: the manifest named the contamination search's first, overwritten record. Both
were corrected ([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)), with the six advisory findings. The
reviewer read the corrections again at `55b1cff1` and accepted
([evidence/review/REREAD.md](evidence/review/REREAD.md)). Its two new advisory findings were answered.

## The requirements

[REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md) gives a verdict and a record for each of the 116 acceptance lines of
the 26 requirements; its check ([records/audit.py](records/audit.py) `--check`) reports no line without a verdict and
no named record that does not exist. When this record was written, 102 lines were
met, 7 met with a note, 3 not met, and 4 pending. The 4 pending lines are those of the integration and the closing
(REQ-021 line 3, REQ-025 lines 1 to 3), which the closing records settle. The checks of the final candidate are in
[evidence/CHECKS.json](evidence/CHECKS.json). Their result is main's known baseline and nothing new: the same two
failing tests, three skips, and one link of the requirements document.

**Three lines are not met.**

**REQ-011 line 6.** While the attempts ran, the directing session read records and wrote three
new scripts and the reviewer's brief, untracked until the run had ended, and a shell script for the computations
after the run outside the checkout. That is more than following the run and
keeping records, though it ran no check, build, test, worker or model work and changed no tracked file. And the notice
of the start did not tell the owner that other heavy sessions on the same subscription compete with the run. Every
attempt record names the same revision with no tracked change; the effect on the figures, if any, is on wall time,
which is a secondary measure. The report states it among its limits.

**REQ-017 line 4.** A usage figure that the client did not report is to enter no sum, median or ratio as a number.
The client wrote no result event for M01, so its final output count was never reported, and the runner's sum of
its messages' usage, a lower bound, entered the totals and the frozen analysis's output. The review found it (F1).
The records now mark M01's output and counted tokens as lower bounds. M01 is in no pair, so no ratio and no
condition of the outcome includes it.

**REQ-024 line 4.** The owner is to be told before a long or visible run, in a message of its own, what runs and
for how long. The separate review, about 14 minutes, started with no such message. The measured run's notice and
the checks' notice are recorded ([evidence/NOTICES.json](evidence/NOTICES.json),
[evidence/CHECKS.json](evidence/CHECKS.json)).

None of the three changes a verdict, a success count, a pair, an interval or the outcome, and no other requirement
depends on them.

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
