# C274 report: the C253 agent trial, prepared and admitted

This report serves TASK-047 (REQ-037, REQ-041, REQ-043, REQ-044). It states what this scope built,
what its checks showed, what it could not show, every failed and superseded run, and the time each
phase took against its estimate. **No model has worked on any case.** Nothing here shows how a
model performs on either route, an advantage of either, an effect of OntoKin's syntax apart from
its whole workflow, or readiness beyond this family, this host and the pinned model. Runs with the
fake provider are tests of the runner and of the checks, never attempts or results.

## What the scope built

| Piece | Where | State |
| --- | --- | --- |
| Trial contract, version 6 | [TRIAL-CONTRACT.md](TRIAL-CONTRACT.md) | Tools, limits, provider interface, permitted feedback, attempt record (appendix A), judgment, reconciliation, boundary and the Blender build's confinement; versions 1 to 6 each with its reason |
| Execution contract | [EXECUTION-CONTRACT.md](EXECUTION-CONTRACT.md), [EXECUTION-FACTS.md](EXECUTION-FACTS.md) | The owner's choice: `claude-opus-5-5` through Claude Code on the owner's subscription, effort `medium`; no API key |
| Inputs, version 2 | `inputs/` | The neutral task sheet, two reference packs, their comparison, the tool definitions; version 2 states the token limit in force |
| Runner | `runner/` | Provider interface, fake provider, Claude Code adapter and tool bridge, composer, workspace, both routes' tools, the confined Blender build, record, limits, collector, reconciliation, monitor, account, controls, launch command with `reconcile` and `continue`; 40 focused tests |
| Checking path, version 2 | `checks/` ([CHECKS-CONTRACT.md](checks/CHECKS-CONTRACT.md)) | Record checks, refusal predicate, outcome judgment, usage and limits, boundary and parity controls; 79 focused tests; built by the checking worker |
| Workload and the plan | [WORKLOAD.md](WORKLOAD.md), [PLAN-DECISION.md](PLAN-DECISION.md), [RUN-PLAN-AMENDMENT-1.json](RUN-PLAN-AMENDMENT-1.json) | The frozen 32,000-token limit does not fit the shortest OntoKin thread on this method; the owner amended it to 128,000 for both routes |
| Controls | [CONTROLS.md](CONTROLS.md), `evidence/controls/` | 54 runner controls, 6 parity, 6 boundary, the access boundary with code written by a thread: all passed at `baca68bb`, with one finding (B-O3) |
| Schedule test | `evidence/schedule-run/` (with [FEEDBACK-SCAN.json](evidence/schedule-run/FEEDBACK-SCAN.json)) | The launch command ran the 36 attempts with the fake provider in RP's order, one configuration, every attempt judged as its scripted author makes it |
| Accounts of use | [evidence/accounts/](evidence/accounts/README.md) | The toy task's account and four accounts of fake-provider attempts, two per route |
| Admission | [TRIAL-ADMISSION.json](TRIAL-ADMISSION.json) | Admitted for the two-route qualification on this family and this host, subject to the independent review; admission starts no attempt |
| Remaining requirements | [REMAINING-REQUIREMENTS.md](REMAINING-REQUIREMENTS.md) | Every entry of C273's list with its state after this scope |
| Checks | `evidence/CHECKS.json` | The routine driver failed only by main's known baseline; every focused check passed |

The real-model calls of this scope were the toy task (two calls) and eight neutral counting calls,
all on the owner's subscription with the owner's authorization. None of them asked a model to act on
V1, V2 or N1 or on the keyed-rack design; the counting calls carried the composed system text, the
packs, a starting design and representative tool responses with a neutral message that asked only
for the reply OK.

## Limits that go with the frozen plan and the method

- One public, previously used assembly family with three cases. No advantage claim is eligible
  (RP's population), and no population interval is computed.
- Seven sampled times. The two routes use different exporters, so a difference would be a result
  of the complete workflows, not of a syntax.
- A deterministic balanced order; order effects are a limitation.
- The chosen method cannot set sampling (temperature, top_p, seed), returns no serving
  fingerprint, and adds to every thread two system lines, an environment message and, on the
  subscription, the account's email address. Isolation from the account identity is not
  established. What the client sends is established by the capture on a local recorder, and
  isolation holds only as far as that capture shows; retries and errors inside the client are
  visible only as far as its stream reports them.
- The frozen literal form is scored: a correct change written in another form fails (D09, O6).
- On the OntoKin route the time tolerance of 1e-6 s is not observable apart, because the reader
  samples the delivery at the requested times (B-O3).
- How much a model will think and write on the real task was not measured; the output limit of
  8,000 tokens is neither shown to fit nor shown not to fit.
- The limits are checked after each call, and the call that exhausts one is consumed whole: the
  run's upper bound is 19,958,400 counted tokens, not 36 times the limit (trial contract version 5,
  section 4).
- First-submission success means different things on the two routes: the Blender thread can build
  before submitting, and OntoKin's accepted edit response repeats in every later call's input.
- E3's derivation check re-derives OntoKin patches; `module_changes`, which the OntoKin tool
  admits, are recorded but not re-derived (review 1, N8).

## Defects found and results judged again

| Defect | Found by | Results it affected | Judged again |
| --- | --- | --- | --- |
| The runner's records did not match the forms the checks require (tools identity, elapsed time, exchange digests, repairs, an incident's usage, a not-executed call's reason, the reconciled candidate, stale parent, a control plan's path) | The first two complete control runs | Control runs at `690f02f5` and `7a7e5003` (quarantined controls) | Each control again after its fix, then every control at `639f4858` and `1154af1f` |
| The checks refused a model response cut off at the wall limit (reading 12) | Controls L5 and I2 | `rerun13-b4c5053d` | `rerun6-586ea81e` |
| The checks refused a call cut off by an interruption; the runner wrote no elapsed time and no first submission for an interrupted attempt (reading 13; trial contract version 4, section 11) | Control I4 | `rerun6-586ea81e` | `rerunI4-639f4858` |
| The launch command read a revision that its bindings do not carry | The first schedule run | `schedule/run-639f4858` (stopped after the preflight) | `run-ff0d88ef` |
| **Shared check:** the checks read the amendment as a whole plan (reading 14) | The schedule run at `ff0d88ef` | All 36 attempts of `schedule/run-ff0d88ef`, quarantined; no control, because the controls run under the frozen plan | The checking worker judged two of its attempts again (V1 valid final success, N1 success by the script unit validator); the schedule was run again at `ade58e69` and `1154af1f`; the new control L1b runs under the plan in force |
| The Blender tools named accepted revisions after the case (`V1-accepted-0002`) in what the thread reads | The requirements audit's draft | Every Blender attempt with an accepted submission before `0106fe20`: controls and schedule runs, all fake-provider tests | The feedback scan now searches every request and tool response for the case labels: no hit at `1154af1f` |
| The task sheet stated the frozen 32,000-token limit | The requirements audit's draft | Every composition before `0106fe20` | Inputs version 2; the received-information check and every run at `1154af1f` use it |
| Accepted states between the first pass and the final one were neither rebuilt nor judged (REQ-003; reading 15) | The requirements audit's draft | No outcome: those states are reported, not scored | Controls O2 and O3 at `0106fe20` and `1154af1f` |

No tolerance, endpoint, expected value or historical expectation was changed, and no control's
expectation was changed to pass. The requirements audit's other findings were records to correct;
[REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md) gives each one's disposition.

## The independent review

Review 1 ([evidence/review-1/REVIEW.md](evidence/review-1/REVIEW.md)) inspected `a98d3cf5` with a
fresh context and found the candidate not ready: E3, E5 and E7 established, E1, E4 and E6 partly,
E2 and E8 not, with six mandatory findings and eleven notes. The Director's response
([evidence/review-1/RESPONSE.md](evidence/review-1/RESPONSE.md)) names each fix:

- **M1**, the most serious: the Blender route's `build` and `submit` ran Python that the thread
  wrote with access to the host. The reviewer's probe read V1's answer file and the evaluator
  through a `build` response, and the feedback scan, which reads only what comes back, did not
  see it. Every Blender build of a trial now runs under a macOS sandbox profile (trial contract
  version 5, section 12), confined builds are byte-identical to unconfined ones, and the access
  boundary tests code written by the thread through `build` and `submit`.
- **M2** a relative output directory crashed the preflight; **M3** the client's start and first
  call were bounded at 3,600 s, not by the wall limit; **M4** one call could take 128,000 output
  tokens, and the stated upper bound was no bound; **M5** the interpreter was not bound; **M6** an
  interrupted run had no command to reconcile or continue it. Each is fixed, with its test.

The fixes changed the runner, so the controls, the schedule test and C273's package ran again at
`664c470f` (CONTROLS.md, `evidence/`). That run found one more consequence of M1: the stalled-build
control's stand-in executable could no longer run inside the confinement, so its stall now comes
before the confined command.

Review 2 ([evidence/review-2/REVIEW.md](evidence/review-2/REVIEW.md)) of `5dd94bb1` found M1 to M5
resolved and M6 partly. It found one new mandatory finding, M7: an interruption during an attempt's
setup left an empty record that `reconcile` and `continue` could not handle. Its notes added that
the confinement still let the thread's code start other programs and ask the services that open
applications or URLs (N12). Both are fixed (trial contract version 6), with the notes N13 and N14
([evidence/review-2/RESPONSE.md](evidence/review-2/RESPONSE.md)), and everything ran again at
`baca68bb`. Review 3 confirms the fixes.

## Failed and superseded runs

All lie under `../OntoKin-local/c274/`, outside every checkout.

| Run | What happened | Replaced by |
| --- | --- | --- |
| `toy-task-failed-1-not-logged-in` | The client found no login in the minimal environment; no model call was made | `toy-task` (run 2, after `USER` and `LOGNAME` were added) |
| `controls/run-690f02f5`, `run-7a7e5003`, `rerun13-b4c5053d`, `rerun6-586ea81e` | Quarantined or failed controls, each traced as above | `controls/rerunI4-639f4858`, then `final-639f4858` |
| `final-639f4858` | Passed in full | `final-1154af1f`, after the audit's fixes and two new controls on each route |
| `final-ade58e69` | Stopped during the controls when the audit's findings changed the runner | `final-1154af1f` |
| `final-1154af1f`, `schedule/run-1154af1f`, `c273-package/1154af1f` | Passed in full, before review 1 | `final-664c470f`, `schedule/run-664c470f`, `c273-package/664c470f` |
| `final-8b2e2448`, `schedule/run-8b2e2448` | Stopped at their start: review 1's notes changed the runner | `final-2e1321df` |
| `schedule/stopped-wrong-relative-path-2e1321df` | A relative `--out` written for the clone's top was given from a worktree and resolved beside the worktrees; stopped and moved beside the other runs | `schedule/run-2e1321df` |
| `final-2e1321df`, `schedule/run-2e1321df`, `schedule/scan-2e1321df` | `bl-L6` failed under the new confinement; the feedback scan crashed on the code probe's decoy record in the run's preflight directory | `final-664c470f`, `schedule/run-664c470f` |
| `final-664c470f/tests-runner.log` | Two tests lost to the setup tool's lock, held by the parallel schedule test's rebuild preparation | `final-664c470f/tests-runner-alone.log` (39 passed) |
| `final-664c470f`, `schedule/run-664c470f`, `c273-package/664c470f` | Passed, before review 2's fixes | `final-baca68bb`, `schedule/run-baca68bb`, `c273-package/baca68bb` |
| `controls/L1b-ade58e69`, `controls/O14-570ec0d6`, `controls/accepted-states-0106fe20` | Development runs of the new controls and records for the checking worker; passed | `final-1154af1f` |
| `schedule/run-639f4858` | Stopped after the preflight | `run-ff0d88ef` |
| `schedule/run-ff0d88ef` | All 36 quarantined by the shared check's defect | `run-ade58e69` |
| `schedule/run-ade58e69` | All 36 judged as expected, before the audit's fixes | `run-1154af1f`, the current run |
| `c273-package/c9f5fc54` | Passed | `c273-package/1154af1f`, at the code-final revision |
| `received-7a7e5003` and `received-dev-*`, `received-dev2-*` | The first received-information check, which compared first requests only, and two development runs of its extension | `final-1154af1f/received` |
| `final-checks/driver-ade58e69` | Its documents step failed on two links to files written later | The documentation verifier at the candidate (`evidence/CHECKS.json`) |

## Setup effort

[SETUP-EFFORT.md](SETUP-EFFORT.md) lists each piece with its route or the word shared, its working
time from observed timestamps and its model usage where the application reports one. Cumulative
model usage of the Director's own work is unavailable; each worker's is entered as the application
reported it. The toy task (2,071 input and 86 output tokens) and the counting calls (about 66,500
input and 32 output tokens) are setup, apart from any per-attempt cost. No figure in money applies,
and no cost is divided over assumed future tasks.

## Phases against their estimates

The estimates are DEC-015's. Phases ran side by side, so a phase's time is the interval of its own
work; waiting for the owner is included where the estimate says so.

| Phase | Estimate | Time taken (UTC, observed) | Within |
| --- | --- | --- | --- |
| PHASE-001 Selection, starting state, task record | about 20 min | 16:45 to 16:59, about 14 min | yes |
| PHASE-002 Trial contract, reuse record, responsibilities | 30 to 45 min | 16:59 to 17:13, about 14 min | yes |
| PHASE-003 Execution contract and the owner's choice | 20 to 30 min and the decision | 16:59 to 17:40, about 41 min with the owner's choice | yes, with the decision |
| PHASE-004 to PHASE-006 Inputs, runner, checks, side by side | 60 to 90 min | 17:13 to 18:14, about 61 min | yes |
| PHASE-007 Integration and the executed controls | 45 to 60 min | 18:14 to 19:56 for the first complete passing set, about 100 min; the final set at the candidate 20:29 to 20:58 | **no**: more than half again of its upper figure |
| PHASE-008 Provider, workload, the decision on the plan | 30 to 45 min and the decision | 17:48 to 19:04, about 40 min of its own work, interleaved | yes |
| PHASE-009 Launch command, admission, lists | about 30 min | 18:52 to 20:58, interleaved; about 40 min of its own work with three schedule runs | slightly over |
| PHASE-010 Checks, report, review | 75 to 100 min | 19:57 to 21:45 for the checks, the audit and review 1; 21:46 to 23:15 for review 1's fixes and the runs again; review 2 follows | **no**: about three hours, reported to the owner at 21:52 with the reason and the options |
| PHASE-011 Integration and closing | 20 to 30 min | not started | — |

PHASE-007 exceeded its estimate because the control runs kept finding places where the runner's
records did not match what the checks require, and each fix needed its controls run again. The
Director reported it to the owner at about 19:40Z, with the reason and the options (continue with
the final control run, or stop after it and report), and continued. The requirements audit's
findings then added about 20 minutes of fixes and a further complete run. Review 1's six mandatory
findings then needed about 90 minutes of fixes and three more complete runs; the Director reported
it to the owner at about 21:52Z, with options (fix all and re-review; fix all but M1 and narrow the
claim; stop), and continued with the first. The scope had used about 6 h 30 min at 23:15Z, within
the estimate of five and a half to seven and a half hours before review 2 and closing, which will
take it beyond the upper figure.

## What stays open

The run of the 36 attempts, with its own selection and the owner's authorization of the measured
run and its ceiling; acceptance rules that admit different correct implementations; a clean,
unseen multi-assembly corpus and a prospective precision justification for any advantage study;
the OpenUSD-native assessment, now that OpenUSD tools exist on the owner's Mac; and the owner's
pending decision whether an efficiency benefit at comparable success can justify further
investment, due before the later study's results ([REMAINING-REQUIREMENTS.md](REMAINING-REQUIREMENTS.md)).
