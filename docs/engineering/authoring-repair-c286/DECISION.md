# C286 decision record

TASK-023; REQ-013, REQ-015, REQ-001. Written after the separate review
([evidence/review/REVIEW.md](evidence/review/REVIEW.md)) and the answers to it
([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)).

**Every figure here is an engineering measurement on development cases that the interface was tuned on.** The ten
spent variants of C284 were run before by C285. No figure states an advantage of either route or an outcome of
C284's frozen rule.

## The review

**The review accepts.** A separate reviewer read the candidate once. It was a subagent with fresh context, in a
detached worktree and an environment of its own, at `1e2e711e`: the measured candidate `39f57ea6` with its records.
It took no part in the implementation or the measurement and started no model attempt. It did five things:

- It read the specification's sections D1 to D12 against the code and the tests, and ran the interface's focused
  tests, the documents check, the documentation verifier, the workflow check and the tests of the scope's tools.
- It computed the before-and-after table and the exit measure again from the raw records, in two ways: with the
  scope's own scripts and with code of its own. Every figure and verdict agrees. Two fields differ: `measurement`,
  which the commands did not give, and the first round's `ledger_counts`, written when the ledger held 44 attempts.
- It scored all 76 attempts again with C284's frozen scorer, with no difference from the recorded verdicts or the
  ledger.
- It confirmed the integrity of the measurement: the second copies, both archives and the ledger's copy.
- It confirmed that nothing under `ontokin/`, `tests/`, `tools/`, `examples/` or `pyproject.toml` changed after
  the measured candidate.

It accepted on condition that two mandatory findings were corrected:

- **F1:** no executed protocol case called `components` through the adapter.
- **F2:** some passages gave figures of the measurement without the statement that they are an engineering
  measurement on development cases.

Both were corrected in `d93b9638`, with three of the five advisory findings
([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)). The reviewer read again only what F1 and F2 changed,
closed both and accepted ([evidence/review/REREAD.md](evidence/review/REREAD.md)). Its two new advisory findings
were answered before the integration:

- **F8:** the links and the workflow check needed the records that were written after its reading.
- **F9:** the final candidate's protocol-case record is committed as
  [evidence/PROTOCOL-CASES-FINAL.json](evidence/PROTOCOL-CASES-FINAL.json).

**The final candidate is `d93b9638`.** Against the measured candidate it adds two test files under `tests/` and
changes records only. The `ontokin/authoring` tree stays `8063d6fc`, so under DEC-013 the second after-measurement
stays the measurement of the exit measure. Under DEC-015 the routine driver and the other required checks ran
again on `d93b9638` ([evidence/CHECKS.json](evidence/CHECKS.json)). The checks of the measured candidate are kept
in [evidence/CHECKS-MEASURED.json](evidence/CHECKS-MEASURED.json).

## The requirements

[REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md) gives a verdict and a record for each of the 59 acceptance lines of
the 15 requirements. Its check ([records/audit.py](records/audit.py) `--check`) reports no line without a verdict and
no named record that does not exist. When this record was written:

| Verdict | Lines |
| --- | ---: |
| met | 50 |
| met, with a note | 6 |
| not met | 1 |
| pending | 2 |

The 2 pending lines are REQ-015 lines 3 and 4: the integration and the closing, which the closing records settle.

The notes say what a verdict rests on:

- **REQ-002 line 2:** one rule of D1, that a next step names only listed operations (`1341aed3`), was written
  about 36 minutes after the code that applied it (`081e4b07`). The specification states this (the review's F4).
- **REQ-003 line 4:** the routes are shown by their unchanged tests in the routine driver's unit suite.
- **REQ-012 line 2:** there were two after-measurements, the first of which became a development measurement.
- **REQ-013 line 4:** the first miss and the revision within the box.
- **REQ-014 line 2:** `components` gained its executed cases after the review.
- **REQ-001 line 4:** its condition did not arise.

**One line is not met: REQ-014 line 6.** It asks two things: that the candidate's run is compared with main's
recorded run by test ID and reason, and that before a long or visible run the owner is told in a message of its own
what runs and for how long.

- **The comparison holds.** No new or worsened failure.
- **One test errs intermittently** (`test_authoring_refusals.RefusalTests.test_a_timeout_is_unknown_until_reconciled`,
  the review's F7). It errs in the cleanup of its temporary directory, at main as at the candidate. It is recorded
  as main's intermittent known failure.
- **The notices hold for these runs:** each routine-driver run with the checks beside it, each round of model
  attempts and the review.
- **They do not hold for four runs.** The session record shows them announced only after they had started, in
  messages that went on with other work:
  - the focused subset at the implementation checkpoints `a47b1a68`, `5f1cc404` and `7ecd03ab`, about 20 to 25
    minutes each;
  - one run of the unit suite at 05:32Z.

No figure, check or verdict depends on this line, and no other requirement depends on it.

## The exit measure

**The exit measure is met on every kind of task.** It was fixed in advance by the requirements document (REQ-013) and
the plan (DEC-013). It is read from the second after-measurement, B01 to B30. That measurement ran on the candidate
that went to review: `39f57ea6`, with `ontokin/authoring` tree `8063d6fc`, interface `ontokin.author/0.3` and code
identity `sha256:310720c0…3da7`.
- **What was run:** the ten spent variants, three attempts each, on the OntoKin route only.
- **Model and client:** `claude-opus-5-5` at effort `medium`, through the kept client 2.1.332, with C285's limits of an attempt.
- **Result:** 30 of 30 attempts succeeded by C284's frozen scorer. All 30 were ended by the model, so no attempt was unsuccessful and none needs naming.

| Kind | OntoKin median, after (counted tokens) | Blender/Python median, C285 | Ratio | At most 2 | Limit | Success |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| construction | 25,822.5 | 20,329.5 | 1.2702 | yes | 40,659 | 6/6 |
| local edit | 15,999 | 10,263.5 | 1.5588 | yes | 20,527 | 6/6 |
| dependent change | 16,317 | 13,061 | 1.2493 | yes | 26,122 | 6/6 |
| replacement | 25,187 | 19,003 | 1.3254 | yes | 38,006 | 6/6 |
| recovery | 23,766 | 14,825.5 | 1.6030 | yes | 29,651 | 6/6 |

Each OntoKin median is taken over the six started attempts of its kind, and no attempt is left out. Every figure was
reported by the client, so none is a lower bound. The factor of 2 is the one fixed in advance. The record is
[evidence/EXIT-MEASURE.json](evidence/EXIT-MEASURE.json), and the full table before and after is in
[BEFORE-AND-AFTER.md](BEFORE-AND-AFTER.md).

**What met means here, and what it does not.** On every kind, the OntoKin median is still above C285's
Blender/Python median, by a factor of 1.25 to 1.60. The measure asks for at most twice, not for parity. Under 0.2, in
C285, the median of all 30 OntoKin attempts was 127,266 counted tokens. Under 0.3 it is 22,494.5, on the same cases
with the same model, client and limits. That difference is between the two interfaces, not between the routes.

**The first after-measurement missed, and the design was revised.** The first round, A01 to A30 on `edc05a91`, missed
on construction: a median of 46,402 against the limit of 40,659, a ratio of 2.2825. The breakdown named two causes:

- reads of help after `components`;
- a read after the accepted `instantiate`.

The design was revised within the box and the authorized ceiling. The specification's section D12 came first
(`e0a8da8d`), then the code (`de223570`). Under DEC-013 the first round is a development measurement
([evidence/EXIT-MEASURE-FIRST.json](evidence/EXIT-MEASURE-FIRST.json)). The factor, the cases and the attempts did
not change.

**What stays as observed.** In B19 (LP-S4, a replacement), the model sent the part's path where `replace` takes its
name. The refusal cost one request, and B19 counted 33,424 tokens. It is not repaired: under DEC-013, a change of
`ontokin/authoring/` after the measurement would make it a development measurement.

The ledger holds 76 attempts. Of the ceiling of 12,000,000, they used 1,840,974 counted tokens:

| Set | Attempts | Status |
| --- | --- | --- |
| Development | D01 to D16 | development figures |
| First after-measurement | A01 to A30 | a development measurement |
| Second after-measurement | B01 to B30 | the measurement of the exit measure |

Four development attempts and six further launches stay unused. No baseline attempt was run again, and no attempt
of the Blender/Python route was started.

## What stays open

Four items are recorded and not repaired in this scope:

- **Two help topics lag the specification** (the review's F5). The topic `design` does not name the `path` that
  D12 gave each derived value. The topic `construction` writes the binding form as `"<object>.<parameter>"` in ASCII
  angle brackets, so it is not replaced with the open project's example. Both are in
  `ontokin/authoring/registry.py`. A change there after the measurement would make the second after-measurement a
  development measurement (DEC-013), so it belongs to a later change of the interface.
- **B19's refusal.** The model sent a part's path where `replace` takes its name. The interface refused it, naming
  the pattern, and the next request was accepted. It is recorded as observed in
  [BEFORE-AND-AFTER.md](BEFORE-AND-AFTER.md), and not repaired for the same reason.
- **Main's intermittent test error** (F7). `test_authoring_refusals.RefusalTests.test_a_timeout_is_unknown_until_reconciled`
  sometimes errs in the cleanup of its temporary directory after every assertion has passed. The review counted it
  in 1 of 81 runs at main and 4 of 92 at the candidate. The test, its support module and the service are main's.
  It is recorded as main's intermittent known failure, and a fix is separate work.
- **REQ-014 line 6 is not met in full.** The owner was told in a message of its own before each routine-driver run,
  each round of model attempts and the review. The focused-subset runs at the implementation checkpoints, about 20
  to 25 minutes each, and one run of the unit suite were announced only after they had started. No figure, check or
  verdict depends on it.

## The proposal: a second measurement as a later scope

The exit measure is met, so under REQ-013 this record **proposes the second measurement of the comparison as a later
scope of its own**. **It selects nothing.** The choice, its requirements and its authorization are the owner's.

That scope would need:

- a new freeze and a new admission. C284's freeze (C284-FREEZE-2) and admission cannot serve it: the ten scored
  variants reached the model in C285 and in this scope and are spent;
- fresh assemblies with fresh reserved tasks, which no model has seen and on which the interface was not tuned.

It would carry RR's three points:

1. **A larger assembly.** The present assemblies are small enough that reading the whole file is the cheapest
   method. Tasks at this size cannot show whether scoped reading helps at scale.
2. **A smaller model as a second arm.** Success of 29 and 30 of 30 in C285 cannot separate the routes.
3. **A second look at the larger study.** At the repaired cost, the study of at least 73 attempts per route that C285
   skipped may be affordable. If the gap closes, non-inferiority of success begins to matter, so the decision to skip
   that study deserves a second look then.

It would also carry RR's caution: "on small tasks the best this repair can do is parity". GOAL holds that a mature
comparison without a useful advantage leads to a documented scope reduction. The second measurement should therefore
include tasks where OntoKin's design could plausibly win or lose.

## Options for the owner

- **Select the second measurement** as described above. It would start with its own requirements document, a new
  freeze and a new admission.
- **Select other work** and keep this proposal for later. `ontokin.author/0.3` stays the interface on main, and
  nothing here starts by itself.

No further working day or model attempt of this scope is used.
