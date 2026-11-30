# Following a thread and reporting how the model used each route

This procedure serves REQ-027 and REQ-028. The local agent takes no part in a thread: it reads the
thread's record while the thread runs and afterwards, and it reports from that record alone.

## Following a running attempt

```sh
.venv/bin/python docs/engineering/localized-repair-c274/runner/monitor.py ATTEMPT_DIR
.venv/bin/python docs/engineering/localized-repair-c274/runner/monitor.py ATTEMPT_DIR --once
```

`ATTEMPT_DIR` is an attempt's directory under the run's output, outside every checkout. The
monitor opens `attempt.jsonl` read-only and prints one line for each entry as it is written: each
model call with the tools it requested, each tool call with its arguments and the start of its
result, each candidate's decision, and the end. Without `--once` it keeps following until the
attempt's chain-head entry is written.

The monitor has no means to act. It imports none of the runner's tools, provider, adapter or store,
and its only file handle is opened read-only; a test shows a write through it failing. Nothing the
local agent does while following a thread reaches the thread: the thread receives only what the
runner composed and the results of its own tool calls (trial contract, section 2).

## Rules during a run

- Nothing seen during a run changes the task sheet, the packs, the tool definitions, the limits or
  the runner for the remaining attempts of that run. Each of them is frozen by its digest: the
  launch command checks them against the admission record once, in its preflight before the first
  attempt, and the composer checks the inputs against `INPUTS.json` before every attempt.
- A defect seen during a run is handled by the scoring specification's rule for an invalid or
  corrupt evaluator result. The affected comparison is quarantined, all attempts are kept, and the
  analysis is labelled invalid until a separately versioned correction exists. No score is edited
  by hand, and no attempt is rerun to repair it.
- An attempt that the monitor shows as stalled is left to the runner's limits. The local agent
  does not stop, resume or retry it. An interrupted run is closed by
  `runner/qualify_trial.py reconcile --out RUN`, or continued by `runner/qualify_trial.py continue`
  with the run's own admission record and provider, which reconciles it first (trial contract,
  section 11); never by hand.

## The account of use

```sh
.venv/bin/python docs/engineering/localized-repair-c274/runner/account.py ATTEMPT_DIR
.venv/bin/python docs/engineering/localized-repair-c274/runner/account.py ATTEMPT_DIR --json
```

From the record alone the account lists, in order, each function that the thread called, with its
arguments, the start of what came back, each diagnostic (the service's codes and messages on the
OntoKin route, the build's refusal line on the Blender route, and the runner's own errors), the
submission's decision and what the thread did next. It also lists the offered functions that the
thread never used. The form is the same on both routes, schema `ontokin.c274.usage-account/1`, so
the use of OntoKin's functions can be set beside the use of the Blender route's.

The account holds recorded facts only. A statement about why the model acted is the local agent's
reading. It goes into the account's `readings`, marked as such, and never into the facts.

In this scope the account has been produced only for test runs of the fake provider (tests of the
runner, never attempts) and for the toy task; the published ones are in
[evidence/accounts/](evidence/accounts/README.md). No account of a frozen case with a real model
exists before the admitted run.
