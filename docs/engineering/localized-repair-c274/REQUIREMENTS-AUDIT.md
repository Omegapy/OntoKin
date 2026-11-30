# C274 requirements audit

This audit serves TASK-048. It checks the 162 acceptance lines of TRD-20261129-85AE43D2,
revision 4 (`TRDs/trd_c253-agent-trial-preparation-and-admission_2026-11-29.md`, SHA-256
`f153bad4…0bf2`), and every changed file. The audited revision is
`6839228ca8bd2ffc61a350a7dbb229a0792e08af` on `work/c274-agent-trial-preparation`. The base is
`a538296090391531f891ecb0c75dbcb2c0deccbd`. It replaces the draft audit of `ff0d88ef` and gives each
of that draft's 25 findings a disposition (section 6). It is the Director's audit, made by a helper
of the Director's session. It is not the independent review (REQ-033).

How it was done:

- Read-only Git (`rev-parse`, `diff`, `log`, `show`, `ls-tree`, `ls-files`, `merge-base`) and file
  reads. The worktree stayed clean (`git status --porcelain` empty).
- No test, control, package or check was run for this audit. It reads the committed evidence and
  the code. A few results were cross-checked in the kept run directories beside the clone
  (`../OntoKin-local/c274/`); each such check is named.
- **Code identity.** `git diff --name-only 1154af1f HEAD` lists only records and evidence, nothing
  under `runner/`, `checks/` or `inputs/`. The code-final revision `1154af1f` is therefore the
  candidate's code. I recomputed the launch command's code digest at HEAD (`git ls-files -s` over
  `qualify_trial.CODE`): `edfd0e71…f19`. TRIAL-ADMISSION.json binds the same value.

Paths without a directory are relative to `docs/engineering/localized-repair-c274/`. `C274/` means
`docs/workflow/tasks/C274/`.

State: `met`, `unmet`, or `pending`. `pending` is used only for what still follows: the independent
review (`evidence/review-1/REVIEW.md`), the integration into main, and the closing records (STATUS,
CURRENT, issue 292, the tracker readback, the memory closeout).

## 1. Preserved paths

The checks compare `git rev-parse BASE:PATH` with `git rev-parse HEAD:PATH`, and run
`git diff --stat BASE HEAD -- PATHS`, at `6839228c`.

| File | Blob at base and at HEAD | Same |
| --- | --- | --- |
| `docs/engineering/localized-repair-c253/PROTOCOL.md` | `fc2fbc81` | yes |
| `docs/engineering/localized-repair-c253/SCORING.md` | `09208998` | yes |
| `docs/engineering/localized-repair-c253/RUN-PLAN.json` | `e8d79ed3` | yes |
| `docs/engineering/localized-repair-c253/corpus.json` | `0e3f004f` | yes |
| `docs/engineering/localized-repair-c255/oracle.py` | `1039e5e1` (SHA-256 `b7275bd4…`) | yes |
| `docs/engineering/localized-repair-c255/CONTRACT.md` | `32bb2833` (SHA-256 `e561b4bd…`) | yes |
| `docs/engineering/localized-repair-c273/ADMISSION.json` | `83e40141` (SHA-256 `7de73c7f…`) | yes |
| `docs/engineering/localized-repair-c273/REMAINING-TRIAL-REQUIREMENTS.md` | `243ce131` | yes |
| `docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json` | `0e03ee1d` | yes |

| Directory | Files at base / HEAD | Tree, equal at base and HEAD |
| --- | --- | --- |
| C253, `docs/engineering/localized-repair-c253/` | 11 / 11 | `486f0945` |
| C255, `docs/engineering/localized-repair-c255/` | 64 / 64 | `e30fffa7` |
| C210 proof, `docs/engineering/semantic-export-c210/` (with `evidence/proof/`, the OntoKin starting files) | 107 / 107 | `910c625f` |
| Keyed-rack fixture, `docs/language-design/construction-v0.1/01-keyed-rack/` | 5 / 5 | `b912ebf4` |
| C272 `evidence/` | 226 / 226 | `d20a93ac` |
| C273 `evidence/` | 108 / 108 | `17e7264c` |
| All of C272 | 251 / 251 | `6958d0a9` |
| All of C273 | 186 / 186 | `f663dce0` |

- `git diff --name-only BASE HEAD` over these directories, together with `ontokin tests tools
  examples pyproject.toml STATUS.md GOAL.md AGENTS.md .agents docs/workflow/memory.json
  docs/workflow/knowledge.json`, prints nothing.
- `git show HEAD:docs/engineering/localized-repair-c253/RUN-PLAN.json | shasum -a 256` gives
  `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b`, the required value.
- C273's `ADMISSION.json` and `REMAINING-TRIAL-REQUIREMENTS.md` are unchanged.

## 2. Changed and new files

`git diff --name-status BASE HEAD` lists 118 paths: 116 added, 2 modified (`README.md`,
`docs/workflow/CURRENT.json`). The 17 paths added since the draft are marked "(new)".

| Path | Status | Requirement |
| --- | --- | --- |
| `README.md` | M | None of the TRD. Changed on the owner's direction (C274/task.json `owner_decisions`; C274/PLAN.md deviations): justified, documentation only |
| `TRDs/trd_c253-agent-trial-preparation-and-admission_2026-11-29.md` | A | The requirements source (D17); REQ-001 |
| `docs/workflow/CURRENT.json` | M | REQ-001, REQ-040 |
| `C274/task.json` | A | REQ-001, REQ-004, REQ-007, REQ-014, REQ-030, REQ-035, REQ-040 |
| `C274/PLAN.md`, `C274/REQUIREMENTS.md` | A | REQ-001, REQ-044 |
| `C274/SESSION.md` | A | REQ-001, REQ-038 |
| `C274/WORKER-INPUTS.md`, `WORKER-CHECKS.md`, `WORKER-REVIEW.md` | A | REQ-033 |
| `EXECUTION-CONTRACT.md`, `EXECUTION-FACTS.md` | A | REQ-004 to REQ-008, REQ-012, REQ-016, REQ-018 |
| `MONITORING.md` | A | REQ-027, REQ-028 |
| `OPENUSD-INVENTORY.json` | A | REQ-036 |
| `PLAN-DECISION.md`, `RUN-PLAN-AMENDMENT-1.json` | A | REQ-006, REQ-014 |
| `PRICED-PROPOSAL.md` | A | REQ-007 |
| `README.md` (scope) | A | REQ-031 |
| `REMAINING-REQUIREMENTS.md` | A | REQ-034, REQ-036 |
| `REUSE.md` | A | REQ-002, REQ-003 |
| `SETUP-EFFORT.md` | A | REQ-037 |
| `START-STATE.json` | A | REQ-001 |
| `TRIAL-CONTRACT.md` | A | REQ-002, REQ-012, REQ-015, REQ-016, REQ-018 to REQ-022 |
| `WORKLOAD.md` | A | REQ-013 |
| `CONTROLS.md` (new) | A | REQ-011, REQ-015, REQ-016, REQ-020, REQ-022 to REQ-026 |
| `REPORT.md` (new) | A | REQ-023, REQ-037, REQ-041, REQ-043, REQ-044 |
| `TRIAL-ADMISSION.json` (new) | A | REQ-032; REQ-004, REQ-009, REQ-010, REQ-018, REQ-042 |
| `evidence/execution-facts/FACT-SHEET.md` | A | REQ-004, REQ-006 |
| `evidence/received-information/RECEIVED.json` | A | REQ-011, REQ-012 |
| `evidence/toy-task/TOY-TASK.json` | A | REQ-007, REQ-013, REQ-016, REQ-030 |
| `evidence/workload/COUNTS.json`, `TIMING.json`, `TOOL-DURATIONS.json` | A | REQ-013 |
| `evidence/CHECKS.json` (new) | A | REQ-039 |
| `evidence/accounts/ontokin-V1.md`, `ontokin-N1.md`, `blender_python-V1.md`, `blender_python-N1.md`, `toy-task.md` (new) | A | REQ-028 |
| `evidence/c273-package/PACKAGE-RUN.json`, `summarize.py` (new) | A | REQ-002 (the package rerun and its publisher) |
| `evidence/controls/RUNNER-CONTROLS.json` (new) | A | REQ-015 to REQ-024 |
| `evidence/controls/PARITY-THROUGH-RUNNER.json` (new) | A | REQ-026 |
| `evidence/controls/ACCESS-BOUNDARY.json` (new) | A | REQ-009, REQ-011, REQ-012 |
| `evidence/schedule-run/SCHEDULE-RUN.json`, `summarize.py` (new) | A | REQ-005, REQ-031 (the schedule test and its publisher) |
| `inputs/TASK-SHEET.md`, `inputs/INPUTS.json` | A | REQ-008, REQ-009, REQ-010, REQ-018 |
| `inputs/PACK-COMPARISON.md`, `inputs/packs/ontokin/1-workflow.md`, `2-language.md`, `inputs/packs/blender-python/1-workflow.md`, `2-components.md` | A | REQ-010 |
| `inputs/tools/ontokin.json`, `inputs/tools/blender-python.json` | A | REQ-018 |
| `runner/provider.py`, `fake_provider.py`, `scripts.py` | A | REQ-029, REQ-030 |
| `runner/adapter.py`, `mcp_bridge.py` | A | REQ-004, REQ-005, REQ-008, REQ-018, REQ-029 |
| `runner/common.py`, `composer.py` | A | REQ-008, REQ-009, REQ-015 |
| `runner/workspace.py` | A | REQ-011, REQ-018 |
| `runner/tools_common.py`, `tools_ontokin.py`, `ontokin_call.py`, `tools_blender.py` | A | REQ-003, REQ-009, REQ-015, REQ-017, REQ-018 |
| `runner/attempt.py`, `limits.py`, `usage.py`, `record.py` | A | REQ-008, REQ-015, REQ-016, REQ-017, REQ-019 |
| `runner/finalize.py`, `reconcile.py` | A | REQ-003, REQ-020 |
| `runner/monitor.py`, `account.py` | A | REQ-027, REQ-028 |
| `runner/access_boundary.py`, `received.py`, `recorder.py`, `standin.py` | A | REQ-009, REQ-011, REQ-012 |
| `runner/toy_task.py`, `count_tokens.py`, `workload.py` | A | REQ-013, REQ-030 |
| `runner/controls.py`, `parity_through_runner.py`, `controls_table.py` | A | REQ-015, REQ-017, REQ-020 to REQ-026 |
| `runner/qualify_trial.py`, `admission.py` | A | REQ-007, REQ-031, REQ-032 |
| `runner/test_runner.py`, `test_routes.py`, `test_reconcile.py`, `test_adapter.py`, `test_launch.py` (new) | A | REQ-039 and the requirements of the code they test |
| `checks/CHECKS-CONTRACT.md` | A | REQ-002, REQ-003, REQ-016, REQ-019, REQ-021 to REQ-026 |
| `checks/attempt_record.py`, `usage_check.py`, `refusal.py`, `outcomes.py` | A | REQ-005, REQ-015 to REQ-017, REQ-019 to REQ-024, REQ-031 |
| `checks/ontokin_judgment.py`, `python_route_trial.py`, `reuse.py` | A | REQ-002, REQ-003, REQ-019, REQ-023 |
| `checks/boundary_controls.py`, `checks/results/boundary-controls.json` | A | REQ-025 |
| `checks/ontokin_parity_controls.py`, `parity_service.py`, `checks/results/ontokin-parity-controls.json` | A | REQ-026 |
| `checks/constructed.py`, `scenarios.py`, `deliveries.py`, `scripted_runs.py`, `testsupport.py` | A | REQ-023, REQ-025, REQ-026, REQ-039 (test records from the actual scripted deliveries) |
| `checks/test_attempt_record.py`, `test_boundary_controls.py`, `test_imports.py`, `test_ontokin_parity_controls.py`, `test_outcomes.py`, `test_python_route_trial.py`, `test_refusal.py`, `test_usage_check.py` | A | REQ-039 and the requirements of the code they test |

Count: 10 paths outside the scope's directory; 17 records at its top; 19 under `evidence/`; 9 under
`inputs/`; 37 under `runner/`; 26 under `checks/`. That makes 118. Nothing is changed under
`ontokin/`, `examples/`, `docs/language-design/` or `docs/engineering/OK-*`. One file serves no TRD
requirement, the root `README.md`, and it is justified.

## 3. The real-model calls of the scope

The draft's check still holds at `6839228c`. `TOY-TASK.json` and `COUNTS.json` are unchanged since
`ff0d88ef`.

- **The toy task.** Run 1 made no model call. Run 2 made two calls. Its system text, message and
  only tool (`add`) hold nothing of the trial or the keyed-rack family.
- **The eight counting calls** (four per route) each ended after one response of 4 output tokens.
  No tool call was made. They used 66,552 input tokens and 32 output tokens in all. Each call carried
  the route's composed system text (working rules and pack) and tools. Its message was a neutral one
  ("Do not act on it and call no tool. Reply with the single word OK."), sometimes followed by V1's
  starting design or one representative tool response. No case request was sent.
- **So none asked a model to act on V1, V2, N1 or the design.** But the model did see keyed-rack
  material. REPORT.md now says the same.
- **No new real-model call exists since the draft.** The received-information check at `1154af1f`
  points the client at the local recorder, with a scripted reply (RECEIVED.json `method.provider`
  "local recorder (capture)"). Its subscription part reuses the toy run's kept bodies.

## 4. Requirement by requirement

### REQ-001

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | No task record, branch or worktree before the owner's selection | met | START-STATE.json `selection`, `scope_names_before_creation`; first commit `8fc98603` after the 16:45Z instruction |
| 2 | The startup report before the first change names branch, heads, changes, untracked work, worktrees, work branches, lease | met | START-STATE.json `remote`, `clone_before`, `worktree`. The conversation itself was not seen |
| 3 | The task record names mode `local`, `a5382960`, and the later decisions | met | C274/task.json `execution_mode`, `sources.recommendation_base`, `sources.decisions_after_base` |

### REQ-002

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Frozen files and C272/C273 evidence keep their bytes; RUN-PLAN SHA-256 `f0338df8…` | met | Section 1 |
| 2 | Changes to data contract, extension or record format: new version, old records readable, separate review item | pending | Versions and reasons: TRIAL-CONTRACT.md table (versions 1 to 4), checks/CHECKS-CONTRACT.md table (version 1 with readings 12 to 14, version 2). Old records readable: checks/test_python_route_trial.py, two tests, passed at `1154af1f` (evidence/CHECKS.json, 79 checks tests). The separate review item is still to come |
| 3 | C273's scripted package passes again at the final revision, both routes, every case and control | met | evidence/c273-package/PACKAGE-RUN.json: `passed` true, all routes and cases true, 2,462 leaves, 14 differing, `unexpectedDifferences` 0, at `1154af1f` (= the candidate's code; C273 is unchanged anyway) |
| 4 | No tolerance, endpoint or expectation changed; no caller's tolerance | met | Section 1; checks/boundary_controls.py `_control` uses C255's unchanged checks; CONTROLS.md "No tolerance was changed" |

### REQ-003

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | A reuse record names each component's path, qualified revision, and unchanged use or versioned addition | met | REUSE.md (corrected at `9dd2067a`: the preflight is `runner/qualify_trial.py`; the controls are named file by file) |
| 2 | Every candidate staged and decided by C273's rule; every accepted candidate's delivery read and judged | met | Staging as before (runner/tools_blender.py `submit`, runner/tools_ontokin.py `edit`). runner/finalize.py delivers and rebuilds every accepted state (`0106fe20`); checks/outcomes.py `accepted_states` judges every other accepted state, reported but not scored (`89264335`, checks version 2; TRIAL-CONTRACT.md v4 section 10). The kept control run `final-1154af1f` judged four further accepted states in each route's O3 |
| 3 | Each accepted delivery rebuilt in a new empty workspace; part of the judgment | met | runner/finalize.py `_rebuild` for the final state and every other accepted state; judged in checks/ontokin_judgment.py, checks/python_route_trial.py and `acceptedStates.rebuildPassed` |

### REQ-004

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | S1 to S6 with evidence, date and place | met | EXECUTION-CONTRACT.md; EXECUTION-FACTS.md; FACT-SHEET.md |
| 2 | API and client compared; the owner's dated choice | met | EXECUTION-FACTS.md "S1 to S6 by method"; EXECUTION-CONTRACT.md decisions |
| 3 | Unobservable items named with the narrower claim; the admission record repeats them | met | TRIAL-ADMISSION.json `limits` now has the exact bytes inside the client, retries and errors inside it, the client's additions with the email, sampling, fingerprint, `max_tokens` and B-O3 |
| 4 | The first provider-specific commit is later than the recorded choice | met | `09006be4` before `a66004b3`; `305ea100`'s runner files hold no provider-specific code |

### REQ-005

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Provider, snapshot ID, reasoning, sampling, tool schema | met | EXECUTION-CONTRACT.md command and S1 to S3, and its new "The tool definitions" table with both SHA-256 (`9dd2067a`) |
| 2 | One configuration by one SHA-256 for every attempt of both routes, shown in the records | met | evidence/schedule-run/SCHEDULE-RUN.json: `oneConfiguration` true, one SHA-256 over 36 attempts of both routes (fake provider). TRIAL-ADMISSION.json binds the `cli` configuration (`7f451e8b…`), compared in the preflight. The measured run is the next scope |
| 3 | Each response's identity and fingerprint recorded; a differing identity shown and flagged | met | runner/attempt.py `on_response`; checks/usage_check.py `model_identity` sets the judgment flag `modelIdentityMismatch` |

### REQ-006

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Supported or not, with evidence, for the five settings | met | EXECUTION-CONTRACT.md S1 to S3; FACT-SHEET.md summary table |
| 2 | No record holds a value the provider did not accept; an empty field says why | met | TRIAL-ADMISSION.json `nullReasons`; the `maxOutputTokens` semantics are now a named limit in TRIAL-ADMISSION.json `limits` |
| 3 | No document says temperature zero makes executions identical | met | Search 2 |
| 4 | Unsupported setting in a versioned amendment, reviewed and dated before the first measured attempt | pending | RUN-PLAN-AMENDMENT-1.json dated 2026-11-29, `review.state` "pending" until the independent review |

### REQ-007

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Dated authorization, method and ceiling in the contract; no real call without it | met | EXECUTION-CONTRACT.md decisions table, now with the counting calls (TASK-039) and the rule naming the toy task and the eight counting calls (`9dd2067a`) |
| 2 | 1,152,000 counted tokens, dated rates, setup apart | met | PRICED-PROPOSAL.md (unchanged) |
| 3 | The launch command refuses without authorization or above the ceiling | met | runner/qualify_trial.py `ceiling_problems` (date, method `cli`, `ceiling.countedTokens` ≥ 36 × the plan in force's limit) inside `preflight` with `--provider cli` (`570ec0d6`); runner/test_launch.py `Ceiling` (five tests), passed among the 31 runner tests (evidence/CHECKS.json) |
| 4 | No "small", no money before provider and rates | met | Search 3 |

### REQ-008

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The runner starts each thread; no local agent or subagent | met | runner/adapter.py `run` (one `claude -p` child per attempt) |
| 2 | Own conversation and new workspace; nothing of another attempt | met | runner/attempt.py, runner/workspace.py; `test_requests_hold_only_the_composition_and_tool_results_and_threads_share_nothing` passed (evidence/CHECKS.json) |
| 3 | Composition from four frozen sources bound by SHA-256 | met | runner/composer.py; inputs/INPUTS.json version 2; I recomputed the sheet (`1c627107…`), both packs and both tool digests |
| 4 | Nothing but protocol messages and tool results | met | runner/attempt.py; RECEIVED.json `laterRequests`: each later request adds the recorded tool results and no other block, in six captures and the toy run |

### REQ-009

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | One frozen sheet with its SHA-256 as `neutralTaskSheetSha256`; same text on both routes | met | TRIAL-ADMISSION.json `routeInputs.neutralTaskSheetSha256` `1c627107…` = `shasum -a 256 inputs/TASK-SHEET.md` |
| 2 | Names occurrence and value with unit; no line, patch, output or response hint | met | inputs/TASK-SHEET.md request sections; the only change in version 2 is the token limit (diff checked) |
| 3 | Nothing a thread sees holds V1, V2, N1, valid, invalid or an outcome mark | met | runner/tools_blender.py `_neutral` (`0106fe20`). runner/access_boundary.py `scan` searches every request and tool response for the labels. ACCESS-BOUNDARY.json: no hit in 161 responses and 193 requests; the schedule test: no hit in 141 and 161 (kept log `schedule/scan-1154af1f.log`). My own scan of the 108 tool results in `schedule/run-1154af1f` found no label. The service's native "valid"/"invalid" words are permitted feedback (TRIAL-CONTRACT.md v4 section 7) |
| 4 | The reviewer confirms on the file and a first request of each case | pending | `evidence/review-1/REVIEW.md` |

### REQ-010

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Each pack one SHA-256, given in the admission record | met | TRIAL-ADMISSION.json `syntaxReferencePackSha256` (`38f6231c…`, `a91b3d50…`), equal to INPUTS.json |
| 2 | No case edit, no example on this length, no endpoint or copied answer | met | Packs unchanged since the draft; grep as in the draft |
| 3 | A side-by-side table by kind of information | met | inputs/PACK-COMPARISON.md |
| 4 | No memory feature or record in a pack | met | Search 5 |
| 5 | The reviewer judges equivalence and absence of solutions | pending | `evidence/review-1/REVIEW.md` |

### REQ-011

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The workspace holds the manifest's files, verified, nothing forbidden | met | runner/composer.py `starting_files`; runner/attempt.py listing check |
| 2 | Executed boundary tests through each path tool; each refused and recorded | met | evidence/controls/ACCESS-BOUNDARY.json: `passed` true, 33 requests, all refused |
| 3 | With a client, its built-ins and settings shown unavailable or the limit recorded | met | runner/adapter.py `argv` (`--tools ""`, `--strict-mcp-config`, `--restricted`); RECEIVED.json: only the five bridged tools, no instruction or memory markers, later requests without additions |
| 4 | Boundary tests in the scope's checks and in the launch preflight | met | evidence/CHECKS.json row "access boundary and feedback scan"; SCHEDULE-RUN.json `preflight` "access boundary" passed |

### REQ-012

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The record holds each request as sent and each response as received, or their exact bytes by digest | unmet | Unchanged by design: the record holds what the runner gave the client and what it emitted; the client's own bytes stay inside it. Now named as a limit in TRIAL-ADMISSION.json `limits` and REPORT.md. It stays unmet as written |
| 2 | A check shows whether anything not composed reaches the model; method and result recorded | met | RECEIVED.json: first and later requests of six captures and of the toy run (`570ec0d6`, run at `1154af1f`) |
| 3 | Unremovable additions captured and frozen, or the admission record says isolation is not established | met | Additions in RECEIVED.json. The client is pinned by `clientSha256` in TRIAL-ADMISSION.json's configuration. The record states that isolation from the account identity is not established. Note: TRIAL-ADMISSION.json does not cite RECEIVED.json (finding 29) |
| 4 | A permitted-feedback list; tests show no response carries excluded content | met | TRIAL-CONTRACT.md v4 section 7; ACCESS-BOUNDARY.json `feedbackScan` (64 markers, labels, host paths): no hit |

### REQ-013

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Per route and case: first request, responses, a cumulative sequence, each counted | unmet | WORKLOAD.md now says the counts are of V1's composition, and V2 and N1 are estimated (`9dd2067a`). This is recorded as a limit, but not counted per case (finding 12) |
| 2 | Output and reasoning reporting; no completion on a frozen case | met | WORKLOAD.md; TOY-TASK.json; section 3 |
| 3 | Measured wall time of every exposed operation, repeated | met | TIMING.json, TOOL-DURATIONS.json |
| 4 | Each figure beside its limit, with fit and margin | met | WORKLOAD.md tables |
| 5 | Byte estimates labelled; not the basis of admission | met | COUNTS.json labels; counted input alone exceeds 32,000 |

### REQ-014

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The owner's dated decision with its workload | met | PLAN-DECISION.md |
| 2 | Limits kept without a concrete problem | met | WORKLOAD.md's measured excess |
| 3 | The amendment beside RP: old, new, reason, one policy, reviewed, dated first | pending | RUN-PLAN-AMENDMENT-1.json; the independent review is still to come. The sheet now states 128,000 (inputs version 2) |
| 4 | No other change; none after an outcome | met | Section 1; no measured attempt exists |

### REQ-015

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | For each limit a fake-provider test drives an attempt to it | met | evidence/controls/RUNNER-CONTROLS.json: L1 to L7 on both routes passed, with L1b under the plan in force (stopped above 128,000); CONTROLS.md |
| 2 | A tool call ends at the per-call limit on both routes; never 600 s | met | `bl-L6-stalled-build-30s` (limit 30) and `on-L6-stalled-service` (a 0.05-s control plan) passed; `test_a_stalled_build_is_ended_at_the_admitted_limit_not_at_600_s` passed |
| 3 | Every requested call counts; time from dispatch; setup and preflight apart | met | runner/attempt.py; SCHEDULE-RUN.json `preflightDetail.seconds` |
| 4 | OntoKin ceilings in force | met | ontokin/agent_protocol.py `MAX_BUDGETS`; the `edit` tool has no `budgets` field |
| 5 | Limits only from the admitted plan; the record names it | met | runner/limits.py; schedule attempts name RP and the amendment with their SHA-256 (SCHEDULE-RUN.json `attempts[].plan`) |

### REQ-016

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Usage fields mapped to the rule; differences stated | met | EXECUTION-CONTRACT.md S4; runner/usage.py |
| 2 | A response without usage: total missing, efficiency unscorable | met | `on-L7`, `bl-L7` passed (row incident after start); runner and checks tests passed |
| 3 | The course with missing usage written and tested | met | TRIAL-CONTRACT.md section 6; the same controls and tests |
| 4 | The checks recompute the token sum and agree with the counter | met | checks/usage_check.py `usage`; SCHEDULE-RUN.json judgments `agreesWithRunner` true |

### REQ-017

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Candidate bytes derive from the recorded calls and equal the staged bytes | met | checks/attempt_record.py `derivations`; every control and schedule judgment without a derivation fault (no quarantine except O14) |
| 2 | The trial path opens no answers, endpoints, patch or corpus candidates | met | `test_the_trial_path_opens_no_answer_endpoint_patch_or_corpus_candidate` passed (evidence/CHECKS.json) |
| 3 | Wrong edit, right edit, no edit: the candidate follows; nothing repaired | met | O3, O1, O4 passed on both routes (RUNNER-CONTROLS.json) |
| 4 | C273's client is not the trial's author | met | REUSE.md; runner/ never calls `apply_patch` |

### REQ-018

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Frozen definitions with SHA-256 in the execution contract and the admission record | met | EXECUTION-CONTRACT.md "The tool definitions"; TRIAL-ADMISSION.json `toolDefinitionsSha256`; recomputed |
| 2 | A table of kinds of action per route | met | TRIAL-CONTRACT.md 3.1 |
| 3 | Stated maximum size and shortening | met | TRIAL-CONTRACT.md 3.3; runner/workspace.py `bound` |
| 4 | Refusal in every case; own words; no hint | met | Both definition files |
| 5 | The reviewer judges comparability | pending | `evidence/review-1/REVIEW.md` |

### REQ-019

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Schema and version, a written spec the checks enforce; formats not interchangeable | met | `ontokin.c274.attempt-record/1`; TRIAL-CONTRACT.md appendix A; `SCRIPTED_RECORD`; tests passed |
| 2 | Outside the workspace, append-only; a changed or removed entry is detected | met | runner/record.py; chain tests passed (evidence/CHECKS.json) |
| 3 | RP's ID and an opaque ID, model, hashes, plan, tool identities, candidates, one terminal | met | runner/attempt.py; SCHEDULE-RUN.json `attempts[]` (`attemptIdInRecord`, `opaqueId`, `configurationSha256`, `plan`, `inputs`, `terminal`) |
| 4 | First and final apart, submissions, repairs, tool calls, tokens by class, elapsed time | met | `terminal`; SCHEDULE-RUN.json `attempts[].judgment` (`toolCalls`, `repairs`, `elapsedS`, `tokens.byClass`) |

### REQ-020

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Interruptions at four points; one complete accepted revision; reconciliation recorded | met | runner/test_reconcile.py (four tests) passed; I4 on both routes passed |
| 2 | No mixed state, invalid accepted candidate or missing terminal | met | The same tests and the checks' `chain` |
| 3 | Repeated operations recorded with their cause; an unrecorded one fails | met | runner/finalize.py keeps each rebuild run; `REC_CHAIN_STATE`; test_reconcile asserts a second reconciliation repeats nothing. No test aims at an unrecorded repetition by name |
| 4 | A started attempt never removed; a rerun has its own ID | met | runner/attempt.py, runner/qualify_trial.py (new output directory), checks/outcomes.py `summarize` |

### REQ-021

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | An N1 refusal passes only with mass against length and an unchanged state | met | checks/refusal.py `author_refusal_predicate` |
| 2 | Controls fail the predicate in the four cases | met | O9 to O12 passed on both routes |
| 3 | The rule written, frozen, the same on both routes, the one exercised | met | TRIAL-CONTRACT.md section 10; `ontokin.c274.refusal-rule/1` |
| 4 | A refusal on a valid case is an abstention | met | O5 passed on both routes (row abstention) |
| 5 | A new version and a separate review item; C255 not edited | pending | C255 unchanged (section 1); the separate review item is still to come |

### REQ-022

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Each route accepts its mechanisms; each presented where it can occur | met | O7 (`compiler`, `script_unit_validator`), O8 (`author_refusal`, both), O13 (`harness`, both) passed |
| 2 | Harness alone: state kept, recorded `harness`, no pass | met | O13 on both routes |
| 3 | The route's mechanism when it refused a submission; the agent's when it declined first | met | O7 and O8; checks/test_refusal.py passed |
| 4 | The result tables give the mechanism its own field | met | SCHEDULE-RUN.json `summary.primary.mechanisms` (6 `compiler`, 6 `script_unit_validator`) |

### REQ-023

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Fake-provider controls produce each SC row on each route | met | CONTROLS.md lists all ten rows on each route. O14 (`invalid-evaluator-result`, quarantined) was added on both routes (`570ec0d6`) |
| 2 | Three distinct first and final pairs | met | O1, O2, O3 passed on both routes |
| 3 | Another textual form recorded; the report states the frozen literal form | met | O6 on both routes; P-D09; REPORT.md "Limits" |
| 4 | Scores fixed under opaque IDs before the join; masking partial | met | checks/outcomes.py `summarize`; SCHEDULE-RUN.json `summary.lockedBeforeJoin`, `masking` |
| 5 | An invalid evaluator result quarantines; no hand edit | met | RUNNER-CONTROLS.json `summary.quarantine` lists exactly the two O14 attempts |

### REQ-024

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Stalled tool, delayed provider, token limit, missing usage, interruption after submission, each route | met | L6, I2, L1/L1b, L7, I4 passed on both routes |
| 2 | One terminal outcome of the right class, counted, flagged, state kept | met | RUNNER-CONTROLS.json `found` and `passed` per control |
| 3 | The sensitivity summary beside the primary counts | met | checks/outcomes.py; SCHEDULE-RUN.json `summary.sensitivity` |
| 4 | The controls table covers each fault on each route | met | CONTROLS.md |

### REQ-025

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | For each tolerance, at-limit passes and just-beyond fails, both routes | unmet | B-O3 (OntoKin, time) still passes beyond the limit. It is recorded as a limit in TRIAL-ADMISSION.json `limits`, REMAINING-REQUIREMENTS.md (B1 and T10 partly met), CONTROLS.md and REPORT.md (finding 5) |
| 2 | How each artifact was made; representable values; no tolerance changed | met | checks/results/boundary-controls.json; CONTROLS.md |
| 3 | The controls table lists the boundary controls on both routes | met | CONTROLS.md "Tolerance boundaries end to end" |

### REQ-026

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | A changed default through the service, runner and checks fails with its code | met | evidence/controls/PARITY-THROUGH-RUNNER.json P-A1, P-A2 passed; its `producer` says each variant is one attempt of the integrated runner (see finding 28 on its wording) |
| 2 | A missing pin taken the same way and rejected | met | P-B1 through the runner; P-B2 on the checks' service path, because no tool can create a program (stated in runner/parity_through_runner.py) |
| 3 | The controls table shows both faults end to end | met | CONTROLS.md REQ-026 section |

### REQ-027

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | A read-only way to follow the record, exercised | met | runner/monitor.py; `test_the_monitor_reads_only_and_offers_no_means_to_act` passed |
| 2 | No means to act; a write fails | met | The same test |
| 3 | The run rules: nothing changes mid-run; defects follow SC | met | MONITORING.md (corrected at `9dd2067a`: the preflight checks once; the composer before every attempt) |

### REQ-028

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Calls in order, arguments, returns, diagnostics, next action, unused functions | met | runner/account.py |
| 2 | Facts only; readings marked | met | runner/account.py `readings` |
| 3 | Shown on fake runs of both routes and on the toy task | met | evidence/accounts/: two fake-provider schedule attempts per route and `toy-task.md`; runner/account.py reads the toy record (`570ec0d6`). Note: finding 27 |
| 4 | One form for both routes | met | `ontokin.c274.usage-account/1` |

### REQ-029

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | No second adapter, multi-provider layer, planner or memory backend | met | Search 4 |
| 2 | An audit names each new file with its requirement | met | This audit, section 2 (to be committed as REQUIREMENTS-AUDIT.md); the one file without a TRD requirement is justified |

### REQ-030

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The fake provider shares the interface; it serves every test that needs a model | met | runner/provider.py; runner/controls.py, access_boundary.py, parity_through_runner.py |
| 2 | No request asks a real model to act on V1, V2, N1 or the design | met | Section 3 |
| 3 | The toy task is unrelated, authorized, with its own record | met | runner/toy_task.py; TOY-TASK.json |

### REQ-031

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | README: prerequisites, command, files written, how to read; no step by hand | met | README.md (scope); its `results.json` row now matches the schema 2 fields |
| 2 | A complete fake run: 36 attempts, 24 and 12, RP's order, own IDs, threads and workspaces | met | SCHEDULE-RUN.json: `counts` 36/24/12, `orderMatchesRunPlan` true, `analysis` "valid", no quarantine, all 36 `passed` |
| 3 | Verifies revision, clean tree, model, inputs, tools, plan and boundary; refuses on a difference | met | runner/qualify_trial.py `preflight`, now with a state per check; SCHEDULE-RUN.json `preflight` (each check passed, or not run for the fake method). The refusal path is shown by the code only; no test drives a binding difference |
| 4 | With the real provider: authorization and ceiling; not run in that mode | met | `ceiling_problems` (REQ-007 #3). CHECKS.json `not_run` names the measured run |
| 5 | passed/failed/not_run for each attempt, route, case and check; every class apart; no interval | met | runner/qualify_trial.py `attempt_states`, `route_case_states`, `preflight` checks (`trial-results/2`); SCHEDULE-RUN.json `byRouteAndCase`, `attempts[].state` and `checks`, per-attempt `toolCalls`, `repairs`, `elapsedS`; `populationInterval` null |

### REQ-032

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Provider, snapshot, fingerprint, reasoning, seed with values or reasons; sheet and pack hashes | met | TRIAL-ADMISSION.json `model`, `nullReasons`, `routeInputs` |
| 2 | Sources, tools and closure, measured reader identity, runner revision and tree, plan, roster; OpenUSD null with reason | met | TRIAL-ADMISSION.json `admittedRevision` `f89a352c`, `admittedTree`, `routeInputs.artifactReaderIdentity` (measured file by file, `equalToC273` true), `planInForce`, `routeRoster` |
| 3 | Each blocking requirement met, partly met or unmet with evidence; one decision | met | TRIAL-ADMISSION.json `blockingRequirements` (B1 partly met, B6 unmet, the rest met), `decision` "admitted". See finding 31 |
| 4 | The limits, every unobservable item among them; admission starts no attempt | met | TRIAL-ADMISSION.json `limits` (14 entries, the last "Admission starts no attempt") |
| 5 | RUN-PLAN.json and C273's ADMISSION.json keep their bytes | met | Section 1; TRIAL-ADMISSION.json `beside` |

### REQ-033

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Reviewer, revision, criteria, findings, a verdict for each of E1 to E8 | pending | `evidence/review-1/REVIEW.md`; C274/WORKER-REVIEW.md |
| 2 | Separate items: additions, sheet, packs, interfaces, refusal predicate, amendment | pending | The same |
| 3 | The reviewer runs the fake launch and the controls, or says why not | pending | The same |
| 4 | Mandatory findings resolved and re-reviewed before integration | pending | The same |
| 5 | The reviewer's actual context stated | pending | The same |

### REQ-034

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Each B1 to B6, null field and T1 to T13 with a state and evidence; C273's list unchanged | met | REMAINING-REQUIREMENTS.md: B1 and T10 partly met (`0d12a0d0`). The cited files now exist: CONTROLS.md, evidence/c273-package/, TRIAL-ADMISSION.json |
| 2 | No real-model entry met on fake runs | met | REMAINING-REQUIREMENTS.md opening; T6 and B3 rest on the capture and the toy task |
| 3 | What stays open, named | met | REMAINING-REQUIREMENTS.md last section; REPORT.md "What stays open" |

### REQ-035

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | The mismatch reported with the one invocation | met | C274/task.json `tracker_reports` |
| 2 | After reconciliation the tracker agrees; C273 not rerun | pending | Tracker readback at closing; C273's files are unchanged |

### REQ-036

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | A dated record of each tool, the OS and the commands | met | OPENUSD-INVENTORY.json |
| 2 | T8 states the tools and the open assessment; no frozen file edited | met | REMAINING-REQUIREMENTS.md T8 |
| 3 | Not available, qualified or assessed; two routes; no authoring | met | OPENUSD-INVENTORY.json `nonclaims`; TRIAL-ADMISSION.json `routeRoster` |

### REQ-037

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Each piece by route or shared, observed working time, usage or "unavailable" | met | SETUP-EFFORT.md now covers TASK-026 to TASK-029, TASK-030 to TASK-035, TASK-042 to TASK-047 and the draft audit (`6839228c`). The review and closing are still to be entered |
| 2 | Labour and tokens per pack; the toy and counting calls as setup | met | SETUP-EFFORT.md |
| 3 | No cost divided over assumed tasks | met | SETUP-EFFORT.md "Per route and shared" |

### REQ-038

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Recall recorded; relied-on records rechecked | met | C274/SESSION.md "Recall" |
| 2 | The learning skill's reconciliation at closing | pending | Memory closeout (TASK-052) |
| 3 | No memory record in a sheet, pack, response or request | met | Search 5; RECEIVED.json markers empty |

### REQ-039

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Routine driver at the candidate; focused tests, docs verifier and workflow check pass | unmet | Evidence/CHECKS.json records these:<br>- The driver ran at `ade58e69`. I verified that `git diff ade58e69 HEAD` is empty for `ontokin/`, `tools/`, `tests/`, `examples/` and `pyproject.toml`. It failed only on main's known baseline.<br>- 31 runner and 79 checks tests passed at `1154af1f`.<br>- The verifier passed at "f89a352c and after".<br>But at `6839228c`, REPORT.md links `REQUIREMENTS-AUDIT.md`, which is not in the tree. The verifier follows every local link (`verify_reorganization.py` `check_link`), so it fails at the candidate until this audit is committed and the verifier is run again (finding 26) |
| 2 | Actual protocol cases, failure and retry among them | met | 54 runner controls; CHECKS.json "Agent interface" row |
| 3 | Failures compared with main's run on this host | met | CHECKS.json `classification_against_main`: same failing ID, same skips; `new_or_worsened` empty. `3b723bd4` is an ancestor, and its diff to `ade58e69` is empty for the executed paths (checked) |
| 4 | Commands, executor, interpreter, outcomes, not-run; the owner told the cost first | met | CHECKS.json `focused_checks`, `executor`, `not_run`, `owner_cost_notice` (19:57Z, before the 19:58:11Z start) |

### REQ-040

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | Integration after REQ-033, without force; the resulting main passes | pending | Integration |
| 2 | task.json agrees; CUR and ST updated; branches resolved | pending | Closing records (finding 24) |
| 3 | The closing report | pending | Closing |

### REQ-041

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | No statement of performance, advantage, syntax effect or wider readiness | met | Search 1; REPORT.md opening |
| 2 | Fake runs called tests of the runner, never attempts or results | met | WORKLOAD.md and TOOL-DURATIONS.json corrected (`9dd2067a`). REPORT.md, CONTROLS.md, SCHEDULE-RUN.json and CHECKS.json call each run a test of the runner. Where "attempt" names one slot of a fake run, it follows the TRD's own wording (REQ-017 #2, REQ-027 #1, REQ-031 #2). Note: finding 27 |
| 3 | The report repeats the frozen plan's limits | met | REPORT.md "Limits that go with the frozen plan and the method" |

### REQ-042

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | No real-model attempt record; the admission says the run has not started | met | Section 3; TRIAL-ADMISSION.json `limits` "Admission starts no attempt; no model has worked on any case" |
| 2 | No language rule, contract, exporter or viewer changed; no route or family added | met | Section 2 |

### REQ-043

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | A table of failed and superseded runs | met | REPORT.md "Failed and superseded runs"; CONTROLS.md "Earlier control runs, superseded" |
| 2 | A defect in a shared check names its results; they are judged again | met | REPORT.md "Defects found and results judged again" (the amended-plan reading, the case labels, the accepted states) |

### REQ-044

| # | Acceptance line | State | Evidence |
| --- | --- | --- | --- |
| 1 | An estimate per phase; a material overrun reported | met | REPORT.md "Phases against their estimates": PHASE-007 over, reported to the owner at about 19:40Z with the reason and the options. That report is taken from REPORT.md; the conversation was not seen |
| 2 | No framework, second provider or renewed review | met | Search 4 |

### Totals

| State | Lines |
| --- | ---: |
| met | 141 |
| unmet | 4 |
| pending | 17 |
| **All** | **162** |

- **Unmet:** REQ-012 #1, REQ-013 #1 and REQ-025 #1 are recorded limits of the method or the reader.
  REQ-039 #1 closes once this audit is committed and the documentation verifier runs again.
- **Pending:** REQ-002 #2, REQ-006 #4, REQ-009 #4, REQ-010 #5, REQ-014 #3, REQ-018 #5 and REQ-021 #5
  wait on the review's separate items. REQ-033 #1 to #5 are the review itself. REQ-035 #2,
  REQ-038 #2 and REQ-040 #1 to #3 are integration and closing.

## 5. Searches

The searches ran at `6839228c`, over the 118 changed files, with the same patterns as the draft.
The TRD and `checks/results/*.json` are left out of searches 1 to 3.

1. **Performance, advantage, syntax effect, readiness.**
   - `grep -n -i -E 'perform(s|ed|ance)? (on|better|worse|well)|advantage|outperform|better than|superior|more efficient|less efficient|beats'`
   - `grep -n -i -E "syntax('s)? (effect|advantage|benefit|helps|makes)|effect of (ontokin|the syntax)|effect of ontokin's syntax"`
   - `grep -n -i -E 'readiness|ready to|is ready|generali[sz]|any (model|family|host)|other (models|families|hosts)|production[- ]ready'`

   The new hits are denials or limits: CONTROLS.md lines 156 and 157; REPORT.md lines 6, 7, 34
   and 123; TRIAL-ADMISSION.json lines 436 to 456; evidence/schedule-run/summarize.py line 80 and
   SCHEDULE-RUN.json line 4. The older hits are as in the draft. **No claim found.**
2. **Temperature and identical runs.** `grep -n -i -E 'temperature|identical execution|determinis'`
   over the files changed since the draft. Every hit says sampling cannot be set or concerns the
   balanced order. **No claim.**
3. **Money and "small".**
   - `grep -n -E 'US\$|\$[0-9]|USD|[Dd]ollar|cost_usd|costUsd|CostEstimateUsd'` over the files changed
     since the draft: only "OpenUSD" and "USD Tools".
   - `grep -n -i -E '\b(small|cheap|inexpensive|negligible|modest|trivial)\b' | grep -i -E 'cost|expens|spend|price|money|bill|charge|usage|token'`:
     only C274/task.json line 1426, a verification step.

   **No violation.**
4. **Second provider, planner or memory backend in `runner/`.**
   - `grep -n -E '^class '`
   - `grep -n -i -E 'openai|codex|gemini|requests\.post|urllib|http\.client|import anthropic|ApiProvider|planner|multi[- ]?agent|backend|orchestrat'`

   The classes are as in the draft (`ClaudeCliProvider`, `FakeProvider`, `StandInTools`,
   `Recorder`); the second pattern has no hit. **None.**
5. **Memory in `inputs/`.**
   `grep -rn -i -E 'memory|MEM-[0-9]|recall|knowledge\.json|memory\.json|MEMORY\.md|catalog|lesson'`.
   **No hit.**
6. **Email, names, credentials, host paths.** All 118 files.
   - The email pattern has no hit.
   - `/Users/|/Volumes/|/private/var|/var/folders|claude-501` has no hit.
   - The case-insensitive search for the owner's account and family names hits only root README.md
     line 16, an unchanged copyright line. The pattern is not written here.
   - The credentials pattern has no hit.
   - The new evidence writes host locations as `<host path>` and `<OntoKin-local>` (CHECKS.json,
     SCHEDULE-RUN.json, their publishers).

   **No problem.**
7. **Fake runs called attempts.**
   `grep -n -i -E '(control|fake|fake-provider|test|schedule) attempts?\b|attempts? (of|with) the fake|fake[- ]provider (attempt|result)'`
   over the changed `.md` and `.json` files. Hits:
   - REPORT.md line 21, "ran the 36 attempts with the fake provider", in a row called "Schedule test".
   - C274/task.json lines 1175 and 1239, in the TRD's own wording.

   The draft's two hits are gone.
8. **Case labels in what a thread receives.**
   - Regex `(?<![A-Za-z0-9])(V1|V2|N1)(?![0-9])` over the 108 `tool-result` texts of the kept
     `schedule/run-1154af1f`: no hit.
   - The committed scans (ACCESS-BOUNDARY.json; CHECKS.json for the schedule) report no hit in
     requests or responses.
9. **The token limit stated to the thread.** inputs/TASK-SHEET.md line 20 now says 128,000.
10. **Unresolved local links.** A link check of the changed Markdown files (inline links, resolved
    against each file's directory) finds one: REPORT.md links `REQUIREMENTS-AUDIT.md` (finding 26).

## 6. Findings and their dispositions

### The draft's findings

| # | Finding (draft) | Disposition | What I checked |
| --- | --- | --- | --- |
| 1 | The checks read the amendment as a whole plan and quarantine every attempt | **fixed** in `de1080a3` (merged `a9809620`) | checks/usage_check.py `limits` applies each entry through `_amend` (reading 14). checks/test_usage_check.py tests the actual amendment (128,000 passes, 32,000 refused) and wrong amendments. SCHEDULE-RUN.json at `1154af1f`: no quarantine, `analysis` "valid", 12/12 valid and 6/6 N1 per route. Control L1b under the plan in force passed |
| 2 | Case labels reach the thread on the Blender route | **fixed** in `0106fe20` | runner/tools_blender.py `_neutral` on `submit` and build texts. The scan covers labels in requests and responses (runner/access_boundary.py `scan`). Committed scans show no hit; my own scan of the kept schedule run shows none either. TRIAL-CONTRACT.md v4 section 7 |
| 3 | The task sheet tells threads 32,000 | **fixed** in `0106fe20` | inputs/TASK-SHEET.md line 20 now says 128,000. INPUTS.json version 2 records the old and new SHA-256. TRIAL-ADMISSION.json binds `1c627107…` |
| 4 | No ceiling check | **fixed** in `570ec0d6` | `upper_bound`, `ceiling_problems`; runner/test_launch.py `Ceiling` (five tests) passed; EXECUTION-CONTRACT.md states the rule |
| 5 | The OntoKin time tolerance is not exercised; T10 and B1 said "met" | **recorded as a limit** (`0d12a0d0`, `94e042a7`) | REMAINING-REQUIREMENTS.md: B1 and T10 partly met. TRIAL-ADMISSION.json: B1 partly met, plus a `limits` entry. CONTROLS.md and REPORT.md. REQ-025 #1 stays unmet |
| 6 | Intermediate accepted states are not judged or rebuilt | **fixed** in `0106fe20` (runner) and `89264335` (checks version 2) | runner/finalize.py rebuilds every accepted state; checks/outcomes.py `accepted_states` judges them, reported and not scored; test `test_every_further_accepted_state_is_judged`. In the kept `final-1154af1f`, O3 shows four judged states per route, each rebuild passed |
| 7 | Result tables lacked states and per-attempt measures | **fixed** in `570ec0d6` | `attempt_states`, `route_case_states`, the preflight `checks` (`trial-results/2`); SCHEDULE-RUN.json `byRouteAndCase`, `attempts[].state`; the kept `results.json` has `toolCalls`, `submissions`, `repairs`, `elapsedS` |
| 8 | No toy-task account; account.py failed on the toy record | **fixed** in `570ec0d6`, published in `f89a352c` | runner/account.py lines 38 to 41 handle the toy record; evidence/accounts/toy-task.md |
| 9 | Method limits missing from the admission generator | **fixed** in `570ec0d6`, written in `94e042a7` | TRIAL-ADMISSION.json `limits` has the exact bytes inside the client and the client's retries and errors. REQ-012 #1 stays unmet as a recorded limit |
| 10 | The capture check covered first requests only | **fixed** in `570ec0d6`, run at `1154af1f` | runner/received.py `later_requests`; RECEIVED.json `laterRequests` for the six captures and the toy run, `additions` empty, `toolResultsEqualRecord` true. Remaining: the section "What a thread actually receives" in EXECUTION-CONTRACT.md still describes the first request only |
| 11 | SETUP-EFFORT.md stopped at TASK-041 | **fixed** in `6839228c` | Entries for TASK-026 to TASK-029, TASK-030 to TASK-035, TASK-042 to TASK-047 and the draft audit |
| 12 | The workload is not given per case | **recorded as a limit** in `9dd2067a` | WORKLOAD.md: the counts are of V1's composition; V2 and N1 are estimated. REQ-013 #1 stays unmet |
| 13 | Fake runs called "control attempts" | **fixed** in `9dd2067a` | WORKLOAD.md line 63 and TOOL-DURATIONS.json line 2 say "control runs … tests of the runner" |
| 14 | No fake-provider control for an invalid evaluator result | **fixed** in `570ec0d6` | O14 on both routes passed, quarantined as expected (RUNNER-CONTROLS.json, CONTROLS.md) |
| 15 | Contracts changed without a new version | **fixed** in `12b91ec2`, `89264335` | TRIAL-CONTRACT.md is version 4, with section 11 in its table. CHECKS-CONTRACT.md is version 2, with a version table that dates readings 12 to 14 under version 1 with their reasons |
| 16 | REUSE.md named files that do not exist | **fixed** in `9dd2067a` | REUSE.md rows 37 and 38 |
| 17 | The execution contract lacked the tool definitions' SHA-256 | **fixed** in `9dd2067a` | EXECUTION-CONTRACT.md "The tool definitions" |
| 18 | The counting calls' authorization was not in the execution contract | **fixed** in `9dd2067a` | EXECUTION-CONTRACT.md decisions table and rule. It was entered after the calls; at the time the decision stood in C274/task.json (`c8e22ec8`) |
| 19 | MONITORING.md said "before every attempt" | **fixed** in `9dd2067a` | MONITORING.md lines 28 and 29 |
| 20 | No control at the amended token limit | **fixed** in `ade58e69` | L1b on both routes passed under the plan in force (CONTROLS.md) |
| 21 | admission.py fixed its states, no tree, copied reader identity | **fixed** in `570ec0d6` | `blocking_states` reads the committed evidence; `admittedTree`; `measured_readers`. A remaining weakness is finding 31 |
| 22 | `maxOutputTokens` is the runner's allowance | **recorded as a limit** in `94e042a7` | TRIAL-ADMISSION.json `limits` |
| 23 | "valid"/"invalid" in the service's responses | **recorded** in `12b91ec2` | TRIAL-CONTRACT.md v4 section 7 permits a route's own words about a program. The independent review should confirm (REQ-009 #4) |
| 24 | SESSION.md and CURRENT.json stale | **still open** (closing) | Unchanged since `aa4f6d08`. **C274/task.json is also stale since `aa4f6d08`:** TASK-030 to TASK-048 are not marked done, `checks` is empty, `next_action` names work done hours ago. The acceptance ledger lags its evidence |
| 25 | Root README.md serves no TRD requirement | **justified** | Owner's direction (task.json, PLAN.md); unchanged |

### New findings at `6839228c`

26. **An unresolved link fails the documentation verifier at the candidate.** REPORT.md links
    `REQUIREMENTS-AUDIT.md`, which is not in the tree at `6839228c`.
    `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` follows every local link,
    and `check_link` fails a missing target. CHECKS.json's verifier run ("f89a352c and after",
    committed in `2d9ca22d` and `c889cf52`) came before REPORT.md (`6839228c`). Committing this audit
    resolves the link; the verifier must then run again. REQ-039 #1. I found this by reading; the
    verifier was not run.
27. **The published accounts do not say they come from fake-provider tests.** The four accounts in
    `evidence/accounts/` (two per route) are of schedule-test attempts, for example
    `att-384b276d6579efc0`. Their titles read "Account of att-… (ontokin, V1)" and say nothing about
    the fake provider. No record cites the directory; only the commit message of `f89a352c` names it.
    REQ-041 #2 and REQ-028 #3. Low.
28. **Two evidence files do not name their run's revision.**
    - `evidence/controls/ACCESS-BOUNDARY.json` has no revision field, and `PARITY-THROUGH-RUNNER.json`
      has `runner` null. Only CONTROLS.md and a commit message name `1154af1f`.
    - PARITY-THROUGH-RUNNER.json's per-control `label` ("its record is constructed by the control, not
      an attempt") contradicts its own `producer` ("each variant is one attempt of the integrated
      runner").
    - SCHEDULE-RUN.json does not carry the schedule test's feedback-scan result. It is only in
      CHECKS.json's text and the kept log `schedule/scan-1154af1f.log`.

    Low.
29. **The admission record does not cite the record of the client's additions.** TRIAL-ADMISSION.json
    neither cites nor binds `evidence/received-information/RECEIVED.json`. It names the additions in
    words and pins the client by `clientSha256`. REQ-012 #3. Low.
30. **The inputs still name contract version 2.** inputs/INPUTS.json `contract` and the task sheet's
    maintainers' note name TRIAL-CONTRACT.md version 2 as governing. The contract is version 4, and
    its section 7 changed what a thread may receive. Low.
31. **Two admission states are weakly derived.** runner/admission.py `blocking_states` writes B1 as
    "partly met" whenever every control passes, so the B-O3 limit is written in, not read from the
    boundary results. It writes B3 as "met" when the toy record and the amendment file exist. The
    states are right at this revision, but they would not follow a change in the evidence. Low.

### Still open

- Finding 24: closing records, the task ledger included.
- Finding 26: commit this audit and run the verifier again.
- Findings 27 to 31: low; records and evidence wording.
- The independent review, integration and closing, as listed.

### The Director's dispositions after the final pass

The Director acted on the final pass's findings without changing the runner, the checks or the
inputs, so that the code digest that TRIAL-ADMISSION.json binds stays the one of `1154af1f`:

| Finding | Disposition |
| --- | --- |
| 24 | The task record and the session checkpoint are brought up to PHASE-010 in the commit after this audit; CURRENT, STATUS and the tracker follow at closing (REQ-040) |
| 26 | This audit is committed, and the documentation verifier is run again at that revision; `evidence/CHECKS.json` names the run |
| 27 | `evidence/accounts/README.md` labels the four schedule-test accounts as tests of the runner with the fake provider and the toy task's account as the one real-model thread; REPORT.md and MONITORING.md cite it |
| 28 | CONTROLS.md names `1154af1f` for every control file and explains the parity file's per-control label (the checks' own label, reused by the runner's producer); the schedule test's feedback scan is published as `evidence/schedule-run/FEEDBACK-SCAN.json` |
| 29 | Recorded: the admission cites EXECUTION-CONTRACT.md, whose section "What a thread actually receives" cites RECEIVED.json and names the additions; regenerating the admission to cite it directly would change the runner and its code digest after the controls, for no change of meaning |
| 30 | Recorded: the inputs were frozen under contract version 2, which INPUTS.json states as a fact. Versions 3 and 4 change no rule the inputs depend on, except section 7's rule that no case label reaches a thread, which the sheet, the packs and the tool definitions meet (the feedback scan of every request found none) |
| 31 | Recorded as a limit of `runner/admission.py`: B1's "partly met" carries the B-O3 limit as a fixed note, and B3's "met" rests on the toy record and the amendment existing. The states are right at this revision; a later admission after a change of evidence must be read, not trusted |

## 7. What this audit could not check

- No check, test, control, package, verifier or schedule run was run for it. It relies on the
  committed records of those runs and on read-only looks at kept run directories.
- `claude` was not started; no network was used.
- The owner's words, the startup report and the 19:40Z overrun report are taken from the records.
- The routine driver's own logs were not read; CHECKS.json's account of them was taken, and its
  identity conditions were checked with `git diff`.

## 8. After review 1

Review 1 of `a98d3cf5` found six mandatory defects that this audit had not found (M1 to M6). The
Director's response ([evidence/review-1/RESPONSE.md](evidence/review-1/RESPONSE.md)) fixes each, and
the code-final revision is now `664c470f`. The lines that those findings bear on change as follows;
every other line keeps the state given above, with its evidence now at `664c470f`
([evidence/CHECKS.json](evidence/CHECKS.json), [CONTROLS.md](CONTROLS.md)).

| Requirement | What review 1 found | State after the fix | Evidence |
| --- | --- | --- | --- |
| REQ-011, REQ-012 #4, E2 | The Blender build ran the thread's code with access to the host (M1) | met | The confinement of trial contract version 5, section 12; the code probes in `evidence/controls/ACCESS-BOUNDARY.json`; `runner/test_confinement.py` |
| REQ-031 #1, E8 | A relative output path crashed the preflight (M2) | met | `runner/test_launch.py` `RelativeOutput`; the schedule test ran with a relative path |
| REQ-015, E4 | The `cli` client's start and first call were not bounded by the wall limit (M3); one call's output was not capped (M4) | met | `runner/test_adapter.py`; `evidence/received-information/RECEIVED.json` (`max_tokens` 8,000) |
| REQ-007 #3, REQ-031 #4 | The ceiling was compared with a figure that is no upper bound (M4) | met | `upper_bound()` and `runner/test_launch.py` `Ceiling`; PRICED-PROPOSAL.md |
| REQ-032 #2, E1 | The interpreter was not bound (M5) | met | TRIAL-ADMISSION.json `bindings.interpreter`; the preflight's `bindings: interpreter` |
| REQ-020, E6 | An interrupted run had no command to reconcile or continue it (M6) | met | `qualify_trial.py reconcile` and `continue`; `runner/test_launch.py` `Interrupted` |

This audit missed M1 because it took the access-boundary tests' scope, tools that take a path, as
the boundary; review 1 tested what the thread's own code can do. The lesson is recorded at closing.

## 9. After review 2

Review 2 of `5dd94bb1` found M1 to M5 resolved and one new mandatory finding, M7, under REQ-020 and
E6: an interruption during setup left a record that the new commands could not reconcile. The fix
(`baca68bb`) frees the slot of an attempt that never started and records it as abandoned before
its start; `runner/test_launch.py` shows it. N12 narrowed the confinement under REQ-011: the
Blender build may no longer start another program or ask the services that open applications or
URLs, which a probe tests. REQ-020 and REQ-011 are met at `baca68bb`; every other line keeps its
state, with its evidence now at `baca68bb`.

