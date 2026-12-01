# OntoKin development status

[GOAL](GOAL.md), [direction of 2026-11-30](docs/engineering/direction-20261130/DECISION.md), [C252](docs/engineering/review-integration-c252/DECISION.md), [C210](docs/engineering/semantic-export-c210/DECISION.md), [AGENTS](AGENTS.md): semantic-authoring direction, domain dispositions, preservation.

## Current workflow and next action

**C277 is in progress** ([task record](docs/workflow/tasks/C277/task.json), [scope298](https://github.com/Omegapy/OntoKin/issues/298)): stage 2 of the [direction](docs/engineering/direction-20261130/DECISION.md), geometry and basic materials, in local mode on `work/c277-stage2-geometry`.

- **Selected.** On 2026-11-30 the owner instructed the execution of PLAN-20261201-1DEE3381 (stage 2) and PLAN-20261201-74587994 (stage 1U); each scope runs in its own session, worktree and branch, one integrator at a time under the lease.
- **Opening records integrated** ([PR300](https://github.com/Omegapy/OntoKin/pull/300), merged at `d9b167fa`, documentation only): the task record, the approved requirements, and the [Unreal approval record](docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md), shared with C278: the owner's approval of the download and installation of Unreal Engine 5.8.4 as RH2 reports it, which is settled and not asked again, and the four answers reaffirmed. An independent reviewer accepted the records in a second round.
- **The owner's decisions:** the model sessions (`claude-opus-5-5`, at most eight), the visual profile in the worktree and the second copy on the Mac internal disk ([record](docs/engineering/stage2-geometry-c277/OWNER-DECISIONS.md)).
- **Next.** The feasibility checkpoint, boxed at three working days from 2026-11-30: tolerances, the entry boundary and the contract of the representation, then a wheel and tire, a curved panel with an opening and a non-car object, and the exit decision. No geometry exists yet.

**C278 is in progress** in its own session ([scope299](https://github.com/Omegapy/OntoKin/issues/299)): stage 1U, the Unreal Engine 5.8.4 feasibility trial, on `work/c278-unreal-trial`. Its download waits for the approval record on main, which this integration puts there. Its own records, not this file, hold its progress until its integration.

**C276 is complete** ([report](docs/engineering/authoring-loop-c276/REPORT.md), [task record](docs/workflow/tasks/C276/task.json), [integration](docs/engineering/authoring-loop-c276/INTEGRATION.json), [scope296](https://github.com/Omegapy/OntoKin/issues/296)).

- **Direction adopted.** The owner's [direction of 2026-11-30](docs/engineering/direction-20261130/DECISION.md) is on record: capability increments before further formal comparative trials, which are paused until stage 3 passes; GOAL.md carries the new priority in the wording the owner approved. C275's recommendation X3 was taken up as interface engineering here; its formal remeasurement stays deferred.
- **What it built (experimental, integrated development).** The concise interface `ontokin.author/0.1` around `ontokin.agent/0.2` ([entry](docs/user-guide/authoring-interface.md), [specification](docs/engineering/authoring-interface/SPECIFICATION.md)): the routine V1 edit returns 1,493 to 1,495 bytes against 30,400 on the existing route, refusals name the unchanged accepted revision, lost or late answers are reconciled by request identity, artifacts are handles. A production MCP adapter (13 executed protocol cases) and a preview rendered by the pinned Blender 5.2.5 (four labelled views, bound to revision, GLB, camera, renderer and settings; framing kept).
- **What a model did.** In three sessions with `claude-opus-5-5` through Claude Code and no intervention: the loop on the keyed rack with a second edit reasoned from the preview, the invalid and the stale edit refused with nothing changed, and an edit of a second object, a wall cabinet ([account](docs/engineering/authoring-loop-c276/ACCOUNT.md)). One model, one host, two objects: no comparison and no advantage.
- **Process items.** The routine driver resolves the macOS temporary directory itself; the visual-verification profile is ready with Node.js 22; `tools/check_authoring.py` is the focused subset; the old lease narratives moved unchanged to [history](docs/engineering/authoring-loop-c276/history/MAIN-INTEGRATION-LEASE-HISTORY.md).
- **Checks and review.** At `caf2b649` the routine driver failed only by main's known baseline (same test and reason as main's run, same three skips); C272's qualification, the protocol cases, the render checks and the regeneration in a fresh checkout passed ([checks](docs/engineering/authoring-loop-c276/evidence/CHECKS.json)). An independent reviewer found one mandatory finding, fixed, and accepted the candidate on re-review.
- **Known limits.** The existing GLB export of a 100-part assembly passes the 30,000 ms ceiling on this host; the three-quarter view can clip a compact object; the trial admission of C274 no longer matches main.
- **Merged.** [PR297](https://github.com/Omegapy/OntoKin/pull/297) merged at `ed310ef5`, and the resulting main passed its checks. On the owner's instruction the plan tracker PLAN-20261130-50B5C661 was retired through the plan skill and committed records-only (`60a6bb5e`).
- **Not started.** Stages 2 to 5 (geometry and basic materials, the static car exterior, detail and authored motion, bounded engine simulation) and the parallel Unreal feasibility trial (stage 1U), each a separate scope.
- **Next.** The owner's choice of the next stage; each needs its own requirements and selection.

**C275 is complete** ([report](docs/engineering/localized-repair-c275/REPORT.md), [task record](docs/workflow/tasks/C275/task.json), [integration](docs/engineering/localized-repair-c275/INTEGRATION.json), [scope294](https://github.com/Omegapy/OntoKin/issues/294)).

- **What ran.** The frozen C253 comparison, once, with `claude-opus-5-5` at effort `medium` through Claude Code on the owner's subscription, on the OntoKin and direct Blender/Python routes. It ran on 2026-11-30, 13:53Z to 14:08Z, through C274's unchanged launch command.
  - The owner authorized a ceiling of 19,958,400 counted tokens, the maximum authorized exposure, not a forecast.
  - Every preflight check passed. All 36 attempts finished, with no halt, interruption or rerun.
  - The bound identities were measured equal before and after the run.
- **What it showed.** Final success was 12 of 12 on V1 and V2 on each route, every first submission accepted, and 6 of 6 on N1 on each route. Every N1 success was the model's own refusal; three Blender threads met the route's unit check in a build before refusing.
  - The run used 836,358 counted tokens: 541,321 on OntoKin and 295,037 on Blender/Python. The median joint-success ratio is 1.98.
  - On OntoKin, its tool responses with their repetition make about 35% of its tokens and about 77% of the paired difference (estimates by bytes). The largest part on both routes is the first request sent again.
  - No scoring mismatch was found in either direction. No guardrail violation and no evaluator fault occurred.
- **Records.**
  - The owner's efficiency decision and the analysis specification were committed before the launch.
  - The raw records are preserved outside the repository, inventoried, with an archive and a verified copy on the Mac internal disk.
  - The 36 accounts of use are published.
- **Review.** One independent reviewer audited the report against the raw records. Review 1 had four mandatory findings, all labels or wording, all resolved. Review 2 and a confirmation accepted the result.
- **Checks.** The routine driver failed only by main's known baseline, identical to main's run.
- **Limits.** One public, previously used family, three cases, one host and one pinned model.
  - Different exporters on the two routes; the frozen literal form and the lexical refusal rule; no population interval.
  - No advantage of either route, no result on unseen families, no repeatability of sampling.
- **Merged.** [PR295](https://github.com/Omegapy/OntoKin/pull/295) merged at `72a4e629`, and the resulting main passed its checks.
- **Next.** The report recommends **X3**: a focused improvement of OntoKin's Agent interface responses, measured in a separately admitted comparison. The selection is the owner's. On the owner's instruction the plan tracker PLAN-20261130-28EBC13D was retired through the plan skill (revision 4) and committed records-only.

**C274 is complete** ([report](docs/engineering/localized-repair-c274/REPORT.md), [task record](docs/workflow/tasks/C274/task.json), [integration](docs/engineering/localized-repair-c274/INTEGRATION.json), [scope292](https://github.com/Omegapy/OntoKin/issues/292)).

- **What it built.** The frozen C253 comparison can now be run by one pinned model on both routes, and it is admitted for that run, which has not started:
  - a small trial runner ([runner/](docs/engineering/localized-repair-c274/runner/)) that starts each attempt as a new Claude Code thread on the owner's subscription with `claude-opus-5-5` at effort `medium`, offers only the route's tools, enforces every limit of the plan in force, confines every Blender build in a sandbox, and records each attempt in a hash-chained record;
  - a neutral task sheet, two matched reference packs and the tool definitions ([inputs/](docs/engineering/localized-repair-c274/inputs/));
  - its own checking path ([checks/](docs/engineering/localized-repair-c274/checks/)), which judges every attempt from its record with the unchanged C255 checker and the routes' readers;
  - one documented command ([`qualify_trial.py`](docs/engineering/localized-repair-c274/runner/qualify_trial.py)), which can also reconcile or continue an interrupted run, and an [admission record](docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json) beside the unchanged run plan.
- **The owner's decisions.** The subscription method and the model. The run plan is amended beside itself: the token limit goes from 32,000 to 128,000 for both routes, and the sampling settings are marked not settable ([amendment](docs/engineering/localized-repair-c274/RUN-PLAN-AMENDMENT-1.json)).
- **What the checks showed.** At the code-final revision `baca68bb`, with the fake provider:
  - 54 runner controls, the parity, boundary and access-boundary controls (thread-written code included) and the 36-attempt schedule test passed;
  - C273's package passed again, and no case label reaches a thread;
  - the routine driver failed only by main's known baseline;
  - one finding: on the OntoKin route the 1e-6 s time tolerance is not observable apart.
- **Review.** Three rounds of independent review. The first found six defects, among them unconfined code run by the Blender build, which read an answer file in a probe. The second found one more defect. The third found no mandatory finding, with E1 to E8 established.
- **Limits.** No model has worked on any case: nothing shows how a model performs on either route, or an advantage of either. The admission covers one public, previously used family on this host. The client adds lines to every thread, the account's email address among them, so isolation from the account identity is not established.
- **Merged.** [PR293](https://github.com/Omegapy/OntoKin/pull/293) merged at `f0c46dcb`, and the resulting main passed its checks.
- **The owner's decisions at closing.** C273's and this scope's plan trackers retired through the plan skill; the admission's named limits accepted; the reading of REQ-009 confirmed; the refusal rule's frozen terms kept.
- **Next unmet gate.** The run of the 36 attempts as a scope of its own. It needs the owner's authorization of the measured run and its ceiling: at least 19,958,400 counted tokens, the run's upper bound ([remaining requirements](docs/engineering/localized-repair-c274/REMAINING-REQUIREMENTS.md)).

**C273 is complete** ([report](docs/engineering/localized-repair-c273/REPORT.md), [task record](docs/workflow/tasks/C273/task.json), [integration](docs/engineering/localized-repair-c273/INTEGRATION.json), [scope290](https://github.com/Omegapy/OntoKin/issues/290)). Both routes were admitted for the scripted qualification of C253's three cases on one host; [PR291](https://github.com/Omegapy/OntoKin/pull/291) merged at `c5ad5636`.

**MEMORY-M2-20261128 is complete, and with it the first release of development memory** ([report](docs/engineering/development-memory-20261128/m2/REPORT.md), [task record](docs/workflow/tasks/MEMORY-M2-20261128/task.json), [integration](docs/engineering/development-memory-20261128/m2/INTEGRATION.json), [scope287](https://github.com/Omegapy/OntoKin/issues/287)). M2 of PLAN-20261128-C8D6C4DD: `lookup --mode ranked` gives bounded, ranked, offline recall beside the unchanged literal lookup; the session skill records recall at session start; the learning skill reconciles affected records, capabilities and the generated capability summary at closeout; `memory-apply` writes catalogs only against expected digests ([policy](docs/workflow/MEMORY-POLICY.md), revision 3). On the frozen evaluation set ([results](docs/engineering/development-memory-20261128/m2/RETRIEVAL.md)) ranked recall found the primary record in the first five for 12 of 12 core and 6 of 6 held-back questions with no misleading result, against 0 of 12 and 1 of 6 for the literal search; two misses stay open. An independent reviewer accepted the candidate after one round of changes. [PR288](https://github.com/Omegapy/OntoKin/pull/288) merged at `ad7298a05f4a7d5e0dd61ccb9ec580be2f13df47`; the resulting main passed its checks; the branch is deleted and its history retained. The routine driver failed only by main's known baseline test. The owner approved the new wording of one GOAL.md phrase. Development memory only: no language, product, destination, model or comparative claim. Fixed context packets (M3) and a semantic backend (M4) are deferred. No next scope is selected; [CURRENT](docs/workflow/CURRENT.json) awaits owner direction.

**MEMORY-M1-20261128 is complete** ([report](docs/engineering/development-memory-20261128/m1/REPORT.md), [task record](docs/workflow/tasks/MEMORY-M1-20261128/task.json), [integration](docs/engineering/development-memory-20261128/m1/INTEGRATION.json), [scope285](https://github.com/Omegapy/OntoKin/issues/285)). M1 of the development-memory first release (PLAN-20261128-C8D6C4DD): the memory and knowledge catalogs are at schema version 2, every record, field and supersession link kept ([contract](docs/workflow/MEMORY-SCHEMA-MAPPING.md), [policy](docs/workflow/MEMORY-POLICY.md)); source bindings with a computed assessment of support, applicability and retention, the read-only `memory-audit` and the explicit `memory-migrate`; 13 priority entries reviewed and bound; the guide's hinge paragraph corrected within C267's and C268's limits. An independent reviewer accepted the candidate after three rounds of changes. [PR286](https://github.com/Omegapy/OntoKin/pull/286) merged at `1c9fab46b2490882ee9c5e4bf1168ee3a7ce1c9a`; the branch is deleted and its history retained. The routine driver failed only by main's known baseline test. Development memory only: no language, product, destination, model or comparative claim. Next step of the selected first release: M2, ranked recall and maintenance; [CURRENT](docs/workflow/CURRENT.json) names it.

**C272 is complete** ([report](docs/engineering/localized-repair-c272/REPORT.md), [task record](docs/workflow/tasks/C272/task.json), [integration](docs/engineering/localized-repair-c272/INTEGRATION.json), [scope282](https://github.com/Omegapy/OntoKin/issues/282)). On the owner's Mac (macOS 26.6.2 arm64, CPython 3.12.13), one command, [`qualify.py`](docs/engineering/localized-repair-c272/qualify.py), ran the frozen C253 cases V1, V2 and N1 through the existing Agent/0.2 route (construction-0.1 source, GLB/0.2 and the semantic sidecar) with a scripted client and no model. The unchanged C255 checker accepted the actual bytes of all three cases, all 126 poses agreed at seven sampled times, N1 was refused by the service with every accepted byte preserved, each delivered source rebuilt byte-identically in an empty workspace, 24 controls passed, a fresh replay was identical, the GLBs passed Khronos and Three.js validation and one playback was inspected. The semantic values are delivered producer metadata checked against C255's independent expectations and decoded motion (option A, chosen by the owner). One public, previously used family: no unseen test, no advantage, no destination beyond the offline viewer, not full A1, not C260 qualification, not product acceptance. An independent review accepted the candidate after one round of changes. [PR283](https://github.com/Omegapy/OntoKin/pull/283) merged at `30e274790e467123b1f3d782e083eef7b7081644`; the branch is deleted and its history retained. Next unmet gate on the roadmap: the direct Blender/Python route and the other A1 dependencies named in the report. No scope is selected; [CURRENT](docs/workflow/CURRENT.json) awaits owner direction.

**LOCAL-MIGRATION-20261124 is complete, integrated and verified** ([results](docs/engineering/local-migration-20261124/RESULTS.md), [task record](docs/workflow/tasks/LOCAL-MIGRATION-20261124/task.json), [scope277](https://github.com/Omegapy/OntoKin/issues/277), [owner direction](docs/engineering/local-migration-20261124/DECISION.md)). Ordinary development runs in the owner's local clone, with an explicit local execution mode beside the browser mode. [PR278](https://github.com/Omegapy/OntoKin/pull/278) merged the independently reviewed candidate at `8e847c15e41c7e5970581993c465690526cd43d2`; the branch is deleted and its history retained. Profile `python-verification` is ready in the main checkout; `visual-verification` is not prepared. Two parts of requirements were not observed and the owner waived them. Environment readiness is neither task completion nor product qualification.

**C271 is complete** ([decision](docs/engineering/localized-repair-c271/OWNER-DECISION-20261128.md), [close-out](docs/engineering/localized-repair-c271/close-out/CLOSE-OUT.json)). By the owner's decision of 2026-11-28, its documentation-only result, the H22.02 isolated missing source import-digest control (R01/R02), merged into main with [PR279](https://github.com/Omegapy/OntoKin/pull/279) at `417b89b8`. Phases P02 to P38, the readback-qualification work that followed, did not merge. Observed on 2026-11-28 at 04:49Z: the branch `work/c271-missing-import-digest-control` is absent from the remote, and [PR274](https://github.com/Omegapy/OntoKin/pull/274) is closed as an unmerged draft at `71b092326d4b54da87d33c6533bd13c0609cf9df`, which GitHub keeps as `refs/pull/274/head`.

C270's narrow classification correction is **complete, integrated, verified and saved**. [PR272](https://github.com/Omegapy/OntoKin/pull/272) merged the exact independently approved candidate at `4d27756f1c503b430dd85219235778a1f78ef101`. The finite observer now refuses an accessible, explicitly declared `SiteRef` parameter as `UNSUPPORTED_SOURCE_FORM`, preserving genuine malformed/access distinctions and the original failed evidence. Fresh actual-main checks passed **45 frozen assertions, eight distinction methods (16 variants/48 calls), and 282 affected regression methods with 14 corpus bindings**, plus documentation/workflow checks. Independent candidate and main review passed. [Integration](docs/engineering/localized-repair-c270/correction/finalization-20261120/INTEGRATION.json), [main evidence](docs/engineering/localized-repair-c270/correction/finalization-20261120/ACTUAL-MAIN-CHECKS.json), [review](docs/engineering/localized-repair-c270/correction/finalization-20261120/ACTUAL-MAIN-REVIEW.md). The merged branch is automatically absent and its reviewed history is retained in main. The independently verified final ZIP and matching prompts have confirmed saves; [separate receipt](docs/engineering/localized-repair-c270/correction/finalization-20261120/DELIVERY.json). R01-R05 and [scope270](https://github.com/Omegapy/OntoKin/issues/270) are complete. [Closeout](docs/engineering/localized-repair-c270/correction/finalization-20261120/CLOSEOUT.json) records closure and released integration ownership. Stop here; await owner direction in a new main chat. That direction came on November 24, 2026. The historical ancillary broad-driver completion remains **unknown**, not passed. No successful SiteRef support or broader H16/C260/product qualification follows.

C269 complete within its evidence-only coverage audit. [PR269](https://github.com/Omegapy/OntoKin/pull/269) merged at `c3bda080febf6359a6ad364b940d5d68f2741c9d`; its branch is deleted and reviewed history is retained. [Audit](docs/engineering/localized-repair-c269/AUDIT.md): **24 complete and four partial H groups** (H16/H20/H22/H24), **94 complete and five partial material subcases**. Full C260 qualification remains unestablished. Independent audit review and fresh documentation/workflow checks passed. The final package passed **1,768 independent checks** and its ZIP plus matching prompts have confirmed saves; [separate receipt](docs/engineering/localized-repair-c269/DELIVERY.json), [closeout](docs/engineering/localized-repair-c269/CLOSEOUT.json). R01-R06 and [scope268](https://github.com/Omegapy/OntoKin/issues/268) are complete. No observer behavior or existing control/contract/fixture changed; no behavioral rerun. This phase stops here. Proposed H16 control remains a separate next phase.

C268 complete within exact historical endpoint admission under unchanged C260. [PR266](https://github.com/Omegapy/OntoKin/pull/266) merged at `5084dd69312e8da5a49aadd33cf83ba56db7c058`; its source branch is absent and the reviewed history is retained. Actual-main evidence passed **12 groups, 282 methods, 14 bindings**, zero failures/errors/skips on CPython **3.12.14 / Linux**. [Integration](docs/engineering/localized-repair-c268/INTEGRATION.json), [independent recovery audit](docs/engineering/localized-repair-c268/evidence/delivery-60da64efa55b/main-evidence-audit/REPORT.md), [confirmed final handoff and prompts](docs/engineering/localized-repair-c268/DELIVERY.json). [Scope265](https://github.com/Omegapy/OntoKin/issues/265) is closed. The final package passed independent verification; source checks remain attributed to their actual revisions.

C267 complete within finite declaration comparison: [PR261](https://github.com/Omegapy/OntoKin/pull/261), merge `7174e6796b38bac3fa83e6412e0944512d137434`; branch deletion/retained ancestry verified. Recorded integration: **11 groups, 247 methods, 14 bindings**, CPython **3.12.14 / Linux**. Delivery-only phase independently verified exact evidence eligibility, passed fresh documentation/workflow checks and saved verified handoff. [Receipt](docs/engineering/localized-repair-c267/DELIVERY.json), [audit](docs/engineering/localized-repair-c267/evidence/delivery-20261118/EVIDENCE-REVIEW.md), [integration](docs/engineering/localized-repair-c267/INTEGRATION.json).

C266 complete: [PR259](https://github.com/Omegapy/OntoKin/pull/259), merge `395c68be3f4c497fad2a1a41f0fc7c3a68fbc821`; **10 passing main groups, 222 methods, 14 bindings**; branch deleted; [saved delivery](docs/engineering/localized-repair-c266/DELIVERY.json) unchanged. C265/C264/C263 complete within recorded scopes.

Follow the entry of your [execution mode](AGENTS.md#execution-modes), [LOCAL-START](LOCAL-START-HERE.md) or [START](CHATGPT-START-HERE.md), then [CURRENT](docs/workflow/CURRENT.json) and [HANDOFF](docs/workflow/HANDOFF.md). C269 integration, verification and saved delivery are complete. C270 correction is complete, integrated, verified and saved; no C270 task gate remains. C270 ended by awaiting owner direction in a new main chat; the owner then selected the local migration. The original failed H16 control is preserved. No missing control was implemented in C269. Owner-requested startup compression and prior C268 results remain unchanged.

## Product state and remaining gates

Reference package **0.4.0**; released profiles retain named evidence. Experimental integration is not release acceptance.

C255 inert checks, C256 geometry/pose, C257 ownership, C258 explicit-follow readers: bounded; saved handoffs complete. C260 contract delivery complete. C261 reads raw GLB hinge fields/JSON pointers; source/program claims untrusted. [Results](docs/engineering/localized-repair-c261/RESULTS.md)/[integration](docs/engineering/localized-repair-c261/INTEGRATION.md): PR250/`f2c175e22ce5f17f063b6de6d7ea9da7788b9040`; source integration/C262 delivery complete. C265 independently derives finite hinge declarations/ordered site associations from supplied source bytes; byte witnesses/literal numbers certify neither site poses nor full source validity. C266 binds retained source/program/object provenance only. C267 adds finite field/set/ordered-endpoint agreement after that binding. C268 admits only the exact original historical source/GLB bytes before that comparison; this establishes no accepted-revision authority.

Unqualified: complete C260 H groups, site/world behavior, authentic revisions, invalid-edit atomicity qualification, clean rebuilds, native routes, comparative trials. General authoring advantage unestablished. C251 native sampling, C201 native admission, C209 job/0.2 compatibility deferred; C199/C200 schedules closed. Existing geometry/material/source-edit/export profiles supported; GOAL retains all deferred domains/superseded world-engine completion criterion. The [direction of 2026-11-30](docs/engineering/direction-20261130/DECISION.md#goals-deferred-domains) selects four of them in a bounded form for later stages (vehicle exterior, appearance and textures, MCP transport, live-engine behavior); none is implemented by that selection, and the others stay deferred.

## Verification and remaining limits

Local baseline on macOS arm64, CPython 3.12.13, unmodified `6b346b1e4126332fe3c98a4a98f3e0b0e2f63774`: unit suite **FAILED** (4,740 run; 307 distinct tests not passing with the default symlinked temporary directory, one with a resolved one; three skipped); source, agent, construction, surface and impulse steps passed; isolated documents step failed on uncopied instruction files; 16 external cases stay pending. [Record](docs/engineering/local-migration-20261124/BASELINE-CHECKS.json): no expectation changed; the one remaining failure is a last-digit difference in regenerated fixture values, whose platform cause is inferred. Resulting main `8e847c15e41c7e5970581993c465690526cd43d2`: 4,989 tests run, the same 307 or one not passing, no new or worsened failure, documents step passed ([integration](docs/engineering/local-migration-20261124/INTEGRATION.json)).

Historical full regression **FAILED**: **4,239** distinct passing methods; **13 torque-read methods NOT RUN**, unchanged **30,000 ms** setup timeout. [C233 default aggregate](docs/engineering/aggregate-regression-c233/RESULTS.md) passed only recorded inputs; historical failure remains. New/worsened failures block integration.

C244/C251 integrated without GDScript parsing/native execution. C251 current-authority qualification **failed: two stale AGENTS/GOAL bindings**; historical pass does not qualify current main. Strict-normal failure/finite Blender shading loss remain; exact save/reopen persistence does not imply lossless normals. Godot R07, Unreal support, external compatibility/broad destination claims incomplete; numerical checks cannot certify occluded/unresolvable views.

C263 checks cover workflow tools/records/document preservation, not native experiments/product releases. [OK-ENG-006](docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md): fresh checks on the mode's explicitly selected executor, the local environment or, for browser sessions, the assistant workspace; hosted jobs manual-only/default-false; no new paid execution requirement. GOAL invariants mandatory; ordinary execution **100,000 operations / 30,000 ms**.

## Branches and historical handoff

C264 starting inventory: only main/no open PRs; after PR255, `work/c264-required-browser-handoffs` automatically deleted, inventory again main-only. Delivery complete. C263/C234/C261 completed branches absent; C234 scope240 closed. No historical deletion request remains. **Recheck live inventory before cleanup.** C174 archive branch absent; complete historical graph retention unestablished.

[C262 migration](docs/engineering/browser-workflow-c263/MIGRATION.md) retains archive/delivery/source identities. GitHub owns operational state; C264 additionally requires saved session ZIPs of browser sessions. Historical offline restoration still needs original archive contract; no fresh C263 restoration claimed.

## Main integration lease

State: held. Owner: `c278-05a668fb02fb`. Acquired at UTC `2026-12-01T03:39:16Z` by the commit that carries this line, whose only parent is the observed main `209d56bb676fe78d691939b6ca98c25cb2432321`, expiry `2026-12-01T04:09:16Z`, for the merge of [PR301](https://github.com/Omegapy/OntoKin/pull/301), the opening records of C278 (stage 1U, the Unreal Engine 5.8.4 feasibility trial, [scope299](https://github.com/Omegapy/OntoKin/issues/299)), as a documentation-only change, and the records that name the scope.

Previous lease: released. Previous owner: `c277-36f7503bdca7`. Acquired at UTC `2026-12-01T03:05:17Z` by `c2b8864a61838cc0aa854d50768ca5add768e8f4`, whose only parent is the observed main `95892ba5da8017b620b0c0cee13e5984041234b7`, expiry `2026-12-01T03:35:17Z`, for the merge of [PR300](https://github.com/Omegapy/OntoKin/pull/300), the opening records of C277 ([scope298](https://github.com/Omegapy/OntoKin/issues/298)) with the shared Unreal approval record, documentation only; merged at `d9b167fad654cf0a381e4970f193adda1cbaaf97`; GitHub deleted the head branch on merge, and the scope continues on it; released at UTC `2026-12-01T03:06:26Z` by the commit that carries this line, which names the scope in STATUS and CURRENT. No write is unknown.

Previous lease: released. Previous owner: `c276-05ef773d873b`. Acquired at UTC `2026-11-30T23:10:17Z` by `b6f28f911c4a8f1194c8fc70e4519e383b08f100`, whose only parent is the observed main `7f8459ede6707f3cb44d1aab9eb47e6730988440`, expiry `2026-11-30T23:40:17Z`, for the merge of [PR297](https://github.com/Omegapy/OntoKin/pull/297), C276 ([scope296](https://github.com/Omegapy/OntoKin/issues/296), [record](docs/engineering/authoring-loop-c276/INTEGRATION.json)); merged at `ed310ef5c686866319d2a0a821196255758a3f39`, whose resulting-main checks passed; the retired plan tracker committed at `60a6bb5e`; GitHub deleted the head branch on merge, and the local branches and the scope's worktrees were removed; released at UTC `2026-11-30T23:22:06Z` by the closing commit, which carries this line. No write is unknown.

Previous lease: released. Previous owner: `c275-records-retire`. Acquired at UTC `2026-11-30T14:59:45Z` by the commit that carries this line, whose only parent is the observed main `9a6a8bbfa4725db5ee1d90d5e238dfed0e60f261`, for the records-only commit of the retired plan tracker PLAN-20261130-28EBC13D and the regenerated plan and TRD indexes, on the owner's instruction (DEC-004); released by that commit. No write is unknown.

Earlier lease records: [lease history](docs/engineering/authoring-loop-c276/history/MAIN-INTEGRATION-LEASE-HISTORY.md), moved there unchanged by C276.

## Historical status

Read [precompression STATUS](docs/engineering/startup-reading-20261118/before/STATUS.md.txt) when tracing these checkpoints. Earlier results: [STATUS-before-C263.md.txt](docs/engineering/browser-workflow-c263/STATUS-before-C263.md.txt), [byte/hash bindings](docs/engineering/browser-workflow-c263/PRESERVATION.json), linked evidence. Original incoming anchors retained below.

<a id="c200-integrated-finite-qualification-retained"></a>
<a id="c204-ledger-component-integrated-c201-coordinator-pending"></a>
<a id="c205-input-binding-validator-integrated-orchestration-pending"></a>
<a id="c206-transaction-component-integrated-original-cwd-block-resolved-by-c207"></a>
<a id="c207-working-directory-alignment-integrated-readback-remains-pending"></a>
<a id="c208-readback-binding-integrated-executable-job-remains-pending"></a>
<a id="c209-entry-bindings-integrated-job02-result-compatibility-pending"></a>
<a id="c210-current-milestone-semantic-export-and-one-constrained-edit"></a>
<a id="c211-preserved-result-blender-receiving-proof-failedpartial"></a>
<a id="c212-preserved-result-strict-normal-contract-retained"></a>
<a id="c213-preserved-result-finite-codec-loss-characterized"></a>
<a id="c214-preserved-result-exact-source-normal-payload-and-synthetic-loss-report"></a>
<a id="c215-preserved-result-cpu-receiving-observation-adapter-and-proposed-contract"></a>
<a id="c216-preserved-result-native-start-failed-before-product-import"></a>
<a id="c217-preserved-result-namespace-repair-and-native-importcapture-passed"></a>
<a id="c218-preserved-result-saved-scene-reopen-persistence-passed"></a>
<a id="c219-preserved-result-precise-finite-blender-receiving-promise-accepted"></a>
<a id="c220-preserved-result-second-target-plan-execution-held"></a>
<a id="c221-current-result-cpu-authority-binding-passed"></a>
<a id="c222-current-result-cpu-observation-schema-and-exact-correspondence-passed"></a>
<a id="c223-r01-validation-input-and-bytecode-repair-passed-focused-checks"></a>
<a id="c224-r02-aggregate-outcome-recorded-with-complete-accounting"></a>
<a id="c225-r02-preparation-exact-readback-prerequisites-restored"></a>
<a id="c226-r02-complete-aggregate-accounting-torque-export-setup-remains-blocked"></a>
<a id="c227-r02-diagnosis-original-setup-passes-in-isolation-aggregate-remains-blocked"></a>
<a id="c228-r02-complete-aggregate-ledger-replacement-rejection-remains-blocked"></a>
<a id="c229-r02-diagnosis-launcher-path-failure-before-test-execution"></a>
<a id="c230-r02-diagnosis-journal-inode-reuse-observed-ledger-repair-next"></a>
<a id="c231-r02-prerequisite-ledger-identity-repair-checked"></a>
<a id="c232-r02-preparation-stopped-before-aggregate-admission"></a>
<a id="c233-r02-complete-default-aggregate-passed"></a>
<a id="c234-r07-finite-cpu-material-checker-completed"></a>
<a id="c235-r07-finite-cpu-normal-loss-checker-integrated"></a>
<a id="c236-r07-finite-cpu-pose-checker-integrated"></a>
<a id="c237-r07-finite-cpu-semantic-retention-checker-integrated"></a>
<a id="c238-r07-cpu-combined-observation-envelope-admission"></a>
<a id="c239-r07-combined-cpu-component-checks"></a>
<a id="c240-gitguardian-source-identity-false-positive-verified"></a>
<a id="c241-r07-zero-start-native-capturepreflight-contract"></a>
<a id="c243-r07-source-node-mapping-investigated-native-capture-blocked"></a>
<a id="c244-r07-capture-hook-design-adopted-native-implementation-pending"></a>
<a id="c252-review-priorities-adopted-benchmark-protocol-next"></a>
<a id="c253-localized-repair-qualification-protocol"></a>
<a id="c255-amendment-ten-experimental-source-prs-integrated"></a>
<a id="c255-offline-observation-checker-integrated"></a>
<a id="c256-finite-geometry-and-sampled-motion-reader"></a>
<a id="c257-finite-ownership-observation-component"></a>
<a id="c258-finite-explicit-follow-observation-component"></a>
<a id="c260-finite-hinge-declaration-observation-contract"></a>
<a id="c261-bounded-raw-glb-hinge-observation"></a>
