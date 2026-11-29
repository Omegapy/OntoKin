# C274: the C253 agent trial, prepared and admitted

This directory makes the frozen C253 comparison runnable by one pinned model on both admitted routes,
OntoKin and direct Blender/Python. It also admits the comparison for execution, without running it.
One documented command launches the 36 attempts of the plan in force. No measured attempt has been
started: running the 36 is the following scope.

The project trains no AI model. The trial tests how well an existing model, `claude-opus-5-5`, uses
each route's tools.

## What is here

| Place | Holds |
| --- | --- |
| [TRIAL-CONTRACT.md](TRIAL-CONTRACT.md) | The trial contract (version 4): tools, limits, provider interface, permitted feedback, attempt record (appendix A), judgment, reconciliation, boundary |
| [EXECUTION-CONTRACT.md](EXECUTION-CONTRACT.md), [EXECUTION-FACTS.md](EXECUTION-FACTS.md) | The owner's choice of method and model, and the facts it rests on, with what a thread actually receives |
| [WORKLOAD.md](WORKLOAD.md), [PRICED-PROPOSAL.md](PRICED-PROPOSAL.md), [PLAN-DECISION.md](PLAN-DECISION.md), [RUN-PLAN-AMENDMENT-1.json](RUN-PLAN-AMENDMENT-1.json) | The measured workload, what a run consumes, the owner's decision and the amendment beside the unchanged run plan |
| `inputs/` | The neutral task sheet, the two reference packs, their comparison, the tool definitions and `INPUTS.json` |
| `runner/` | The runner: provider interface, fake provider, Claude Code adapter and tool bridge, composer, workspace, both routes' tools, attempt record, limits, collector, reconciliation, monitor, account, controls and the launch command |
| `checks/` | The checking path of a trial attempt and the open controls ([CHECKS-CONTRACT.md](checks/CHECKS-CONTRACT.md)) |
| [MONITORING.md](MONITORING.md) | How the local agent follows a thread read-only and reports how the model used each route |
| [REUSE.md](REUSE.md) | What is reused from C272 and C273, unchanged |
| `evidence/` | Published evidence of this scope |

## Prerequisites

- The owner's Mac (macOS 26.6.2 arm64) with this checkout's own `.venv` (`python-verification` ready;
  [setup guide](../../development/LOCAL-SETUP.md)).
- Blender 4.3.2 at `../OntoKin-local/tools/blender-4.3.2-macos-arm64/` beside the clone, as C273 records it.
- For a measured run, the installed `claude` client signed in with the owner's subscription
  (`claude auth status` shows `loggedIn: true`). No API key is used.
- macOS's `/usr/bin/sandbox-exec`, which confines every Blender build (`runner/blender.sb`; trial contract version 5, section 12).
- A clean tree at the admitted revision, and output directories outside every checkout (a relative path is resolved from the checkout's top).

## The command

```sh
.venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py schedule
.venv/bin/python docs/engineering/localized-repair-c274/runner/qualify_trial.py run \
    --admission docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json --provider cli --out ../OntoKin-local/c274/measured/NEW_RUN
```

`schedule` prints the 36 attempts in RP's frozen order (24 valid, 12 invalid) without running them.
`run` first verifies, against the admission record:

- the revision and a clean tree;
- the model configuration;
- the task sheet, the packs, the tool definitions and every starting design;
- the tool and dependency identities, the Blender build's confinement and the interpreter;
- the plan in force and the access boundary, including code written by a thread and run by the Blender build.

It refuses to start on any difference or missing value. With `--provider cli` it also requires the
decision `admitted` and a recorded authorization of the measured run whose ceiling in counted tokens
is at least the run's upper bound, 19,958,400 under the plan in force (trial contract version 5,
section 4). It then runs the attempts one
after another, each in a new thread and a new workspace, with no step by hand between attempts. It
judges every attempt with the checks under opaque identifiers before joining route labels. A run
with `--provider fake` is a test of the command, never a measured run; its `--admission` may be a
draft written by `qualify_trial.py draft-admission`.

If a run is interrupted, its `run-state.json` names every slot's state. Close it with
`qualify_trial.py reconcile --out RUN`: the cut-off attempt is reconciled and kept in its denominator,
every attempt that ran is judged, and the rest is marked `not_run`. Or continue it with
`qualify_trial.py continue --admission FILE --provider PROVIDER --out RUN`, which verifies everything
again, reconciles, and runs only the slots that never started. Neither command runs an attempt
again; a rerun is the owner's decision under the run plan.

## What a run writes

Everything goes under the output directory, outside every checkout:

| Path | Holds |
| --- | --- |
| `preflight.json` | Every binding measured before the first attempt, the differences found, the access-boundary result |
| `attempts/OPAQUE/attempt.jsonl`, `bytes/` | Each attempt's hash-chained record and its exact bytes (trial contract, appendix A) |
| `attempts/OPAQUE/judgment.json` | The checks' judgment of the attempt, under its opaque identifier |
| `labels.json` | The opaque identifiers' route, case and repetition, joined only in the summary |
| `results.json` | The result tables: each attempt's terminal cause, the outcome rows, final and first-submission success, N1 in its own denominator with the mechanism as its own field, tokens, tool calls, repairs and elapsed time, the paired table of both routes, the sensitivity summary; no population interval |

Read one attempt while it runs or afterwards with `runner/monitor.py ATTEMPT_DIR` and
`runner/account.py ATTEMPT_DIR` ([MONITORING.md](MONITORING.md)).

## Limits

The trial is admitted for this one public, previously used family, on this host, with
`claude-opus-5-5` reached through Claude Code on the owner's subscription. The admission record
names what the method cannot observe or control. That includes the client's own additions to every
thread, the account's email address among them. Sampling settings cannot be set. No serving
fingerprint is returned. No model has worked on any case: nothing here shows how a model performs on
either route, or any advantage of either.
