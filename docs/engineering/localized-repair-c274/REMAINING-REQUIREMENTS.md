# What a trial with actual agents still requires, after C274

This record serves TASK-045 (REQ-034, REQ-036). It gives every entry of C273's
[list](../localized-repair-c273/REMAINING-TRIAL-REQUIREMENTS.md) its state after this scope. That
list keeps its bytes. It also names what the following scope starts from, and what the later study
still needs. **No entry that asks for a real model's behaviour is described as met on the strength of
fake-provider runs.** Those runs are tests of the runner. The only real-model calls of this scope are
the toy task and the eight neutral counting calls, and neither touched a case.

## The run plan's blocking requirements

Each state is met, partly met or unmet; the evidence column narrows it.

| # | Requirement | State after C274 | Evidence or missing piece |
| --- | --- | --- | --- |
| B1 | Qualified offline oracle with positive, boundary and adversarial controls | partly met | For this family and host. On the OntoKin route the time tolerance of 1e-6 s is not observable apart, because the reader samples the delivery at the requested times (T10). Positive and adversarial controls of C272 and C273 pass again in C273's package at this scope's revision (`evidence/c273-package/`). The end-to-end tolerance boundary controls pass on both routes (`checks/results/boundary-controls.json`). The controls table is [CONTROLS.md](CONTROLS.md) |
| B2 | Qualified native artifact readers and minimal trial runner | met | For this family and host. The readers are unchanged (C256 with C272's observers; C273's reader). The trial runner (`runner/`) enforces every admitted limit and passes its focused tests and the controls with the fake provider. Its adapter is exercised against the local recorder and in the toy task. It has run no measured attempt |
| B3 | Exact model snapshot, settings and usage semantics | met | Beside the plan, under the amendment, with the limits of TRIAL-ADMISSION.json. `claude-opus-5-5` through Claude Code on the owner's subscription, effort `medium` ([EXECUTION-CONTRACT.md](EXECUTION-CONTRACT.md)). Per-call usage is exact (toy task). `temperature` and `topP` are not settable, and `seed` and the serving fingerprint are null with their reasons ([RUN-PLAN-AMENDMENT-1.json](RUN-PLAN-AMENDMENT-1.json)) |
| B4 | Qualified Blender starting seed and complete runtime dependency bindings | met | For this family and host. Unchanged from C273. The executable's SHA-256 is measured again by the launch command's preflight against `BLENDER-DEPENDENCY.json` |
| B5 | Frozen route roster, equivalent task and reference-pack bindings, starting-state checks | met | Beside the plan. [TRIAL-ADMISSION.json](TRIAL-ADMISSION.json): two routes, the task sheet's and both packs' SHA-256, the starting designs. The equivalence of the packs is judged by the independent review |
| B6 | A clean unseen multi-assembly corpus and a prospective precision justification | unmet | Out of scope; blocks an advantage study only |

## The null fields of the run plan

A null field is met when it holds a real value, or when it stays null with the recorded reason
for having none (REQ-006).

| Field | State after C274 | Value or reason | Where |
| --- | --- | --- | --- |
| `model.provider` | met | Anthropic, reached through Claude Code on the owner's subscription | TRIAL-ADMISSION.json |
| `model.immutableSnapshotId` | met | `claude-opus-5-5` (a pinned snapshot ID, as documented) | TRIAL-ADMISSION.json |
| `model.servingFingerprint` | met | null: not returned on this method | TRIAL-ADMISSION.json, the amendment |
| `model.reasoningSetting` | met | effort `medium`, adaptive thinking (cannot be turned off on this model) | TRIAL-ADMISSION.json |
| `model.seed` | met | null: unsupported | TRIAL-ADMISSION.json, the amendment |
| `model.temperature`, `model.topP` (frozen at 0 and 1) | met | not settable on any candidate method; amended to "not settable" | RUN-PLAN-AMENDMENT-1.json |
| `routeInputs.neutralTaskSheetSha256` | met | `1c627107…` (version 2 of the inputs: the sheet states the limit in force) | `inputs/INPUTS.json`, TRIAL-ADMISSION.json |
| `routeInputs.syntaxReferencePackSha256.ontokin`, `.blender_python` | met | `38f6231c…`, `a91b3d50…` | as above |
| `routeInputs.equivalentStartingSourceSha256`, `toolsAndDependencyClosure`, `artifactReaderIdentity` | met | as C273 recorded them beside the plan, measured again | TRIAL-ADMISSION.json |
| The `openusd_native` fields | unmet | null: the route is unavailable and unqualified | TRIAL-ADMISSION.json |

## What else a trial needs (C273's T1 to T13)

| # | Requirement | State after C274 | Evidence or missing piece |
| --- | --- | --- | --- |
| T1 | A model-facing trial runner with enforced budgets | met | `runner/`, its 39 focused tests, the limit controls on both routes under the frozen plan and under the plan in force, the Blender build's confinement (trial contract version 5) |
| T2 | The neutral task sheet | met | `inputs/TASK-SHEET.md`; its neutrality is a separate item of the independent review |
| T3 | Matched reference packs with their hashes | met | `inputs/packs/`, `inputs/PACK-COMPARISON.md`; equivalence judged by the review |
| T4 | The exact model snapshot with settings and usage semantics | met | As B3, with its limits |
| T5 | The fixed context of each route | met | The task sheet, the pack, the tool definitions and the starting design, each bound by SHA-256; no memory record is part of any of them; the limits of the plan in force are enforced |
| T6 | A check of the information that trial agents actually receive | met | With a named limit. [evidence/received-information/](evidence/received-information/RECEIVED.json). Everything the runner composes reaches the model unchanged, with only the trial's tools. The client adds two system lines and an environment message, and in subscription mode **the account's email address**. Isolation from the project's files, memory and other attempts is established as far as the capture shows; isolation from the account identity is not |
| T7 | The decision to use the frozen run plan or to amend it | met | [PLAN-DECISION.md](PLAN-DECISION.md): amended, the token limit 32,000 → 128,000 for both routes |
| T8 | The OpenUSD-native assessment | unmet | The inventory is corrected. The owner's Mac provides seven OpenUSD command-line tools with macOS 26.6.2, Apple USD Tools 0.25.2 ([OPENUSD-INVENTORY.json](OPENUSD-INVENTORY.json)). C253's "no OpenUSD command" came from a Linux host. The assessment stays open, and the roster stays at two routes |
| T9 | Timeout and infrastructure-incident handling | met | End to end. Limit and incident controls on both routes through the runner and the checks (CONTROLS.md) |
| T10 | End-to-end boundary controls | partly met | Every tolerance passes at the limit and fails beyond it on both routes, except one: on the OntoKin route the 1e-6 s time limit never applies to stored times, because the reader samples the delivery at the requested times (`checks/boundary_controls.py`, B-O3). |
| T11 | OntoKin end-to-end controls for a changed default and a missing pin | met | `checks/ontokin_parity_controls.py`, taken through the runner by `runner/parity_through_runner.py`. A missing pin is refused at the acceptance boundary by the grammar (`OKL-E-SYNTAX`) |
| T12 | A clean unseen multi-assembly corpus | unmet | As B6 |
| T13 | A record form for an author's own refusal of N1 | met | `checks/refusal.py` and its controls on both routes; the frozen lexical rule is in `TRIAL-CONTRACT.md` section 10 |

## What stays open beyond this scope

- **The run of the 36 attempts**, the following scope, with its own selection and the owner's
  authorization of the measured run. Its report gives:
  - first-submission and final success apart;
  - every timeout, failure, abstention and exhausted limit;
  - the invalid case apart, with the mechanism of each refusal;
  - actual token usage, tool calls, repairs and elapsed time;
  - the paired outcomes of both routes;
  - setup and maintenance effort apart from per-attempt effort;
  - the local agent's account of how the model used each route.
- **Comparing first-pass success across the routes.** It means different things: the Blender thread
  can build before its first submission, while OntoKin's first edit is its first checked candidate.
  OntoKin's accepted edit response also makes the token limit bind sooner. The following scope's
  report states both beside any comparison (review 1, N4).
- **The wording of the refusal rule.** The frozen lexical rule fails some correct explanations
  ("a unit of weight, not of size"). Widening its terms would be a new version before any result
  (review 1, N5); the owner decides.
- **Acceptance rules that admit different correct implementations.** The qualification scores the
  frozen literal form: a correct change written as `0.750[m]` or `(0.750, "m")` fails (D09, control O6).
- **A clean unseen multi-assembly corpus** and a prospective precision justification, for any
  advantage study.
- **The OpenUSD-native assessment** (gate A1), now that tools exist on the owner's Mac.
- **The owner's pending decision** whether an efficiency benefit at comparable success can justify
  further investment. It is due before the later study's results, and nothing in the run plan's
  decision rules is changed here.
