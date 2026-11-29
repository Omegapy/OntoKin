# What a trial with actual agents still requires

This record serves TASK-029 (REQ-022). It lists what remains before actual agents can be run
through both routes, each with its state after C273, its evidence or missing piece, its source,
and whether it blocks a **qualification run** of the frozen run plan on this one family or only a
later **advantage study**. It is derived from the files at revision `3c59e828` (the package run that
the [admission record](ADMISSION.json) cites; review 1 superseded the run at `2533f581`): C253's
[RUN-PLAN.json](../localized-repair-c253/RUN-PLAN.json) (`executionAdmission.blockingRequirements`
and the null fields of `model` and `routeInputs`), the readiness table of
[C272's report](../localized-repair-c272/REPORT.md#readiness), and REQ-022's list in
[TRD-20261128-8B357632](../../../TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md).
Its sources are byte-identical at `9e329f0b`, the revision that review 2 accepted.
Nothing below is described as done on the strength of C273's scripted runs: those runs admit two
routes for the scripted qualification on this family and this host, and no more.

## The run plan's blocking requirements

| # | Requirement (RUN-PLAN) | State after C273 | Evidence or missing piece | Blocks |
| --- | --- | --- | --- | --- |
| B1 | Qualified offline oracle with positive, boundary and adversarial controls | partly met | Positive and adversarial controls run end to end on both routes in every package run ([CONTROLS.md](CONTROLS.md)); boundary controls exist at record level in C255 only; the independent review of C273's extension and scoring step (REQ-027) is recorded in [evidence/review-1/](evidence/review-1/REVIEW.md) | qualification run |
| B2 | Qualified native artifact readers and minimal trial runner | partly met | A reader for each route is qualified on this family (C256 with C272's observers; C273's `checks/glb_reader.py` with its corruption controls); the shared staging, revision and promotion rule and the exchange record exist (`harness/staging.py`); **no model-facing trial runner with enforced budgets exists** | qualification run |
| B3 | Exact model snapshot, settings and usage semantics | unmet | Every null field of the run plan's `model` section stays null (below) | qualification run |
| B4 | Qualified Blender starting seed and complete runtime dependency bindings | met for this family and this host | The route manifest binds both starting entries, the endpoints, the candidate and the route source by SHA-256; [BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json) identifies Blender 4.3.2's executable, bundle and exporter; [ADMISSION.json](ADMISSION.json) admits the route. Another host needs its own identity record | — (another host: qualification run) |
| B5 | Frozen exact route roster, equivalent task and reference-pack bindings, starting-state checks | partly met | Starting-state checks pass on both routes (each start delivery passes the shared checks); two routes are admitted for the scripted qualification in ADMISSION.json, but the run plan's `qualifiedRoutes` stays empty; **no neutral task sheet and no reference pack exists** | qualification run |
| B6 | For any advantage study: a clean unseen multi-assembly corpus and a prospective precision justification | unmet | The keyed-rack family is one public, previously used family | advantage study only |

## The null fields of the run plan

| Field | State after C273 | Evidence or missing piece | Blocks |
| --- | --- | --- | --- |
| `model.provider`, `model.immutableSnapshotId`, `model.servingFingerprint`, `model.reasoningSetting`, `model.seed` | unmet | No model snapshot is selected or verified; `pinStatus` stays `BLOCKED` | qualification run |
| `routeInputs.neutralTaskSheetSha256` | unmet | No neutral task sheet; contract section 1 states the requested meaning in the task's words and can serve as its basis | qualification run |
| `routeInputs.syntaxReferencePackSha256.ontokin`, `.blender_python` | unmet | No route reference pack exists for either route | qualification run |
| `routeInputs.equivalentStartingSourceSha256.blender_python` | met beside the plan | Filled in ADMISSION.json from this package's run; the run plan is not edited | — |
| `routeInputs.toolsAndDependencyClosure.ontokin`, `.blender_python` | met beside the plan | Filled in ADMISSION.json | — |
| `routeInputs.artifactReaderIdentity.ontokin`, `.blender_python` | met beside the plan | Filled in ADMISSION.json | — |
| The `openusd_native` fields | unmet | The OpenUSD-native route is unavailable and unqualified (below) | gate A1; not a two-route qualification run |

## What else a trial needs (REQ-022)

| # | Requirement | State after C273 | Evidence or missing piece | Blocks |
| --- | --- | --- | --- | --- |
| T1 | A model-facing trial runner with enforced budgets | unmet | The run plan freezes the budgets; nothing enforces them yet. The harness's common rule is the one a runner would use | qualification run |
| T2 | The neutral task sheet | unmet | As `neutralTaskSheetSha256` above | qualification run |
| T3 | Matched reference packs of both routes with their hashes | unmet | As `syntaxReferencePackSha256` above; neither pack may hold a worked solution | qualification run |
| T4 | The exact model snapshot with its settings and usage semantics | unmet | As the `model` fields above; token efficiency stays unscorable unless usage is measured completely | qualification run |
| T5 | The fixed context of each route: the task description and starting design; the syntax and tool instructions; the memory records or other reference material the agent may use; the repository and tool versions; the limits on time, tool calls and model usage | partly met | Met: each route's starting design is bound by SHA-256 ([EXPOSURE-MANIFEST.json](EXPOSURE-MANIFEST.json) lists what a workspace may hold); the repository revision and tool versions of the scripted qualification are recorded. Unmet: the task description, the syntax and tool instructions, the permitted memory records or reference material (the deferred M3 fixed context), the frozen versions for a trial, and the enforcement of the run plan's limits | qualification run |
| T6 | A check of the information that trial agents actually receive | unmet | In this application a fresh-context subagent also receives the owner's private memory index and the project's instruction files (memory record `memory-subagent-private-memory`; both C273 workers reported receiving them). Isolation is therefore not established; a trial must verify what its agents receive or narrow its claim | qualification run |
| T7 | The decision to use the frozen run plan or to amend it before any result | unmet | The owner's decision; any change to budgets, order or endpoints needs a versioned protocol amendment before outcomes | qualification run |
| T8 | The OpenUSD-native assessment | unmet | No OpenUSD command or package on this host (C253); the assessment stays a dependency of gate A1 | gate A1 |
| T9 | Timeout and infrastructure-incident handling | unmet end to end | Not executed on either route; C255's inert accounting control covers the denominators only ([CONTROLS.md](CONTROLS.md)) | qualification run |
| T10 | End-to-end boundary controls (inclusive tolerances, just-outside values) | partly met | C255's record-level boundary tests only, on both routes | qualification run |
| T11 | End-to-end controls of the OntoKin route for a changed global or shared default and a missing dependency pin | partly met | Covered at record level in C255; the Blender route has them end to end (E03a, E03b) | qualification run, for parity |
| T12 | A clean unseen multi-assembly corpus | unmet | As B6 | advantage study only |
| T13 | A record form for an author's own refusal of N1 | unmet | The extension credits only `script_unit_validator`, and the harness has no record form for an author's own refusal. In a trial, an agent that refuses N1 itself, a mechanism SCORING admits, would fail with `N1_ROUTE_REJECTION` (review 1, O6). The contract's next version would add that record form and its predicate | qualification run |

## Limits

The states above hold for revision `3c59e828` on the owner's Mac (macOS 26.6.2 arm64, CPython
3.12.13, Blender 4.3.2). The two admitted routes say nothing about which route an agent uses better;
the later stages of the recommendation (unfamiliar editing and creation tasks, and the choice of the
next improvement from observed failures) are outside C273 and need their own selection.
