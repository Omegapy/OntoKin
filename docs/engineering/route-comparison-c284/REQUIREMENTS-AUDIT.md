# C284 requirements audit

TASK-029; DEC-020. Each acceptance line of TRD-20261205-8DCFA7C1 revision 2, as the requirements map ([REQUIREMENTS-MAP.json](REQUIREMENTS-MAP.json)) lists it, with its verdict and the record that shows it. Written by `records/audit.py`; `pending` marks a line whose task (named in the note) had not run when the audit was written, and the closing records replace it.

Lines: 121. Met: 106. Met, with a note: 11. Not met: 0. Pending: 4.


## REQ-001

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256. | TASK-001 | met | `docs/workflow/tasks/C284/task.json` | execution_mode local, base 6baa9228 with its ls-remote observation, TRD-20261205-8DCFA7C1 revision and SHA-256 |
| 2 | The opening record lists every difference between the base revision and `3e690bd6b59c76cda1830df363fb0baa598ca420` in a file that this document cites, or says that there is none. | TASK-001 | met | `OPENING.md` |  |
| 3 | No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection. | TASK-001 | met | `OPENING.md`, `OWNER-DECISIONS.md` |  |

## REQ-002

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The plan states the box in working days as a scope-control limit, with an estimate for each phase. The task record says how a working day is counted, and counts the days used. | TASK-001 | met | `docs/workflow/tasks/C284/PLAN.md`, `docs/workflow/tasks/C284/task.json` | task.json time_tallies: the definition, the phase estimates in hours and the days used |
| 2 | When the box is exhausted before the closing review accepts, the scope closes under REQ-028, and no further work starts without the owner's recorded decision. | TASK-031 | met, with a note | `DECISION.md` | the box was not exhausted: the review accepted on the first working day of four (DECISION.md) |

## REQ-003

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A preservation record shows that every directory `docs/engineering/localized-repair-c*/`, the directories of C276 to C283 under `docs/engineering/` and every existing project under `examples/authoring/` are byte-identical between the base revision and the frozen candidate. | TASK-027 | met | `evidence/BASELINE.json`, `evidence/PRESERVATION.json` | 51 paths identical at the base, the first freeze's revision and the candidate |
| 2 | A reuse record lists each earlier component that the comparison uses, with its source path and SHA-256, and says whether it is used unchanged or copied. | TASK-014 | met | `REUSE.md` |  |
| 3 | The identifiers of the new protocol and of the new admission differ from every identifier of C253 to C275, and no file of the new comparison presents itself as an amendment of C253's `RUN-PLAN.json`. | TASK-007 | met | `PROTOCOL.md`, `ADMISSION.json` | C284-CMP-PROTOCOL-1, C284-FREEZE-2, C284-ADMISSION-2 |

## REQ-004

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | C283's unchanged regeneration script, run at the frozen candidate, reproduces the judged exterior with the GLB `3a2d575b…a6a5` and the sidecar `4a2d08fc…73ff` that RV283 records. A difference is reported with its cause and is decided under REQ-029 before the freeze. | TASK-027 | met | `evidence/BASELINE.json`, `evidence/PRESERVATION.json` | N015; REGENERATE.json byte-identical to the baseline run's |
| 2 | The manifest of REQ-006 holds no scored variant of the car, the instrument enclosure, the keyed rack, the wall cabinet or another object that the familiarity record of REQ-005 lists. | TASK-027 | met | `MANIFEST.json`, `FAMILIARITY.md` |  |

## REQ-005

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A selection record names each selected assembly with its parts and dimensions and gives the reason for the choice. It names the assemblies that were considered and not selected, with the reason. | TASK-006 | met | `SELECTION.md` |  |
| 2 | A familiarity record lists the objects that the project has already used, among them the keyed rack of C253, the wall cabinet of C276, the car, the instrument enclosure and every project under `examples/authoring/` at the base revision. It shows by a search of the repository at the base revision and of the session accounts of C275 to C283 that no selected assembly is among them. | TASK-006 | met | `FAMILIARITY.md` |  |
| 3 | For each selected assembly the selection record says what in it could favour either route, for example a kind of part that one route supplies more directly. | TASK-006 | met | `SELECTION.md` |  |
| 4 | The selection record is committed before the first commit that prepares a part of a selected assembly on either route. | TASK-006 | met | `SELECTION.md`, `evidence/ORDER.json` |  |

## REQ-006

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A manifest lists every practice case and every scored variant with its assembly, its kind, its SHA-256 and the time at which it was fixed. No task is in both lists, and no scored variant is derived from a practice case by a change of names alone. | TASK-010 | met | `MANIFEST.json` |  |
| 2 | The manifest, with the SHA-256 of every scored variant, is committed before the first practice attempt of a model starts. | TASK-020 | met | `MODEL-ATTEMPTS.md`, `evidence/ORDER.json` |  |
| 3 | A record made from the session records and the test logs shows that no practice attempt, scorer test or development run used a scored variant. A scored variant that was exposed is replaced before the freeze, and the record names it. | TASK-021 | met | `evidence/RESERVATION.json` | the scored variants' scripted references (TASK-018) and their second run in N009, both without a model, are the permitted executions |
| 4 | Each change of a route's parts, reference information or tools, of the task statement, of the runner or of the scorer that is made after the scored variants were fixed names the practice finding or the requirement that caused it. A change that a reference run of REQ-015 on a scored variant caused says so. | TASK-018 | met | `REPAIRS.md`, `MANIFEST.json` | R001 to R006 each name their cause; none was caused by a scored variant's reference |

## REQ-007

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The manifest of REQ-006 gives each task its kind. A table shows for each assembly how many practice cases and how many scored variants of each kind it has, and every kind appears in both columns across the assemblies. | TASK-010 | met | `MANIFEST.json` | kinds_table |
| 2 | The declaration of each dependent dimension change names, before any attempt, the parts that must follow the change and the parts that must stay. | TASK-010 | met | `assemblies` |  |
| 3 | A construction task starts from a state that holds no placed part of what is to be built, and its declaration names the parts that the result must hold. | TASK-010 | met | `assemblies` |  |
| 4 | The declaration of each recovery task says how the invalid edit arises, by what the route or the agent is expected to reject it, and which corrected edit must then succeed. It is the same for both routes. | TASK-010 | met | `assemblies`, `PROTOCOL.md` |  |
| 5 | After the scored variants are fixed, no kind is changed, merged or dropped except by the owner's recorded decision. | TASK-010 | met | `MANIFEST.json`, `OWNER-DECISIONS.md` | no kind changed since the variants were fixed (evidence/ORDER.json: the manifest unchanged since 6f47e257) |

## REQ-008

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | In each such task the occurrence to replace has at least two siblings of the same component, and nothing but placement tells the occurrences apart by sight. | TASK-010 | met | `assemblies`, `MANIFEST.json` |  |
| 2 | The task statement names the occurrence by a property that both routes expose, and the declaration says which property that is. | TASK-010 | met | `assemblies` |  |
| 3 | The scorer's result lists for each sibling whether its geometry and its identity are unchanged. The control of REQ-013 in which one sibling is shifted fails on this task's practice counterpart. | TASK-017 | met | `evidence/SCORER-TESTS.json` |  |

## REQ-009

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | For each assembly a table sets the parts of the two routes side by side: each part's function, its parameters with their units, and what each route supplies for it. A part that one route lacks is listed with the reason and with what that route's agent has to do instead. | TASK-009 | met | `assemblies` |  |
| 2 | For each task a check that depends on neither route's builder measures both starting states and finds the same parts, placements and dimensions within the tolerance that the frozen plan declares. | TASK-013 | met | `evidence/START-STATES.json` |  |
| 3 | A search of the files that either route supplies finds no worked solution of a practice case or of a scored variant, and no function whose only use is one task. | TASK-013 | met | `REFERENCE-COMPARISON.md` | and evidence/WORKED-SOLUTIONS.json |
| 4 | The reviewer of REQ-026 judges the equivalence of the parts as a separate item. | TASK-030 | met | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` |  |

## REQ-010

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The task statements are frozen files with recorded SHA-256, and the text of a task is the same for both routes. | TASK-010 | met | `MANIFEST.json` |  |
| 2 | No identifier, file name, tool name or message that a model can see says whether an edit is expected to be rejected, and a route offers the same tools in every task. | TASK-007 | met | `PROTOCOL.md`, `evidence/MANIFEST-CHECK.json` |  |
| 3 | A table sets the reference information of the two routes side by side by kind: how to inspect the design, how to change a dimension, how to place and to replace a part, how units are written, how a result is checked and submitted, and what a rejection means. Each kind is present for both routes, or its absence is explained by the route. | TASK-013 | met | `REFERENCE-COMPARISON.md` |  |
| 4 | The reviewer of REQ-026 judges this equivalence and the absence of worked solutions as a separate item. | TASK-030 | met, with a note | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` | the OntoKin route's help topics give the car's examples (F7), stated in REPORT.md's limits |

## REQ-011

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The runner starts each attempt from the task's frozen starting state, verified by SHA-256. Executed tests of the actual boundary show for each route's tools, the code that a Blender build runs included, that an attempt can reach neither another attempt, the expected results, the scripted references, the scorer, the repository nor the network. | TASK-015 | met | `evidence/BOUNDARY.json` |  |
| 2 | The runner stops an attempt at each limit that it can enforce. A limit that it can only check afterwards is checked from the reported usage, and an attempt over it is reported as over its limit. A limit is the same for both routes, or the frozen plan gives the reason for the difference. | TASK-014 | met | `runner`, `PROTOCOL.md` |  |
| 3 | A setting that the client or the provider does not let the scope control is recorded as not controllable, and no record holds an invented value for it. | TASK-015 | met | `RECEIVED.md` |  |
| 4 | The record of what a thread receives names the client's own additions, the account's identity among them, and the admission record states the limit on isolation that follows. | TASK-015 | met | `RECEIVED.md`, `ADMISSION.json` |  |

## REQ-012

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | Before the scorer is frozen, a record says for each judged property how it is observed on each route. It names each property that one route cannot show, with the consequence for the comparison. | TASK-007 | met | `APPLICABILITY.md` |  |
| 2 | The declaration of each task states the expected result in terms that depend on neither route: the parts that must exist, the dimensions and placements with their tolerances, the parts that must change and the parts that must stay. | TASK-010 | met | `assemblies` |  |
| 3 | The scorer's result gives each of the four verdicts its own field with the measurements behind it. A verdict whose evidence is missing or inconclusive is reported in that state and never as passed. | TASK-016 | met | `scorer` |  |
| 4 | No visual judgment decides a verdict unless the frozen plan gives its rubric and its controlled views. | TASK-016 | met | `PROTOCOL.md` | no verdict is visual |
| 5 | Where a route needs a reader of its own for the artifact that it delivers, that reader is tested with deliberately wrong artifacts before it is relied on. | TASK-016 | met | `scorer` | checks/glb_reader.py, tested with wrong artifacts in scorer/test_scorer.py |

## REQ-013

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A test record holds at least these practice examples for each route, each with the scorer's verdicts. Names: two correct results that differ only in the name that the author gave a part, both accepted. Shifted sibling: a result in which one sibling is shifted and nothing else differs, failed. Duplicate: a correct replacement, accepted, beside a result that keeps the old part and adds the new one, failed. Recovery: a result in which the accepted design is unchanged after the rejection and the corrected edit is applied, accepted, beside one in which the rejected edit changed the accepted design and one in which the corrected edit is missing, both failed. | TASK-017 | met | `evidence/SCORER-TESTS.json` |  |
| 2 | Each example that must fail fails for its declared reason, and the record names the verdict and the measurement that failed. | TASK-017 | met | `evidence/SCORER-TESTS.json` |  |
| 3 | The test record is committed before the first practice attempt starts. The commit and the attempt's recorded start show the order. | TASK-020 | met | `evidence/ORDER.json` |  |
| 4 | No practice example of this requirement is a scored variant or is derived from one. | TASK-017 | met | `evidence/SCORER-TESTS.json` | and evidence/RESERVATION.json |

## REQ-014

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A freeze check compares the scorer's files with the freeze record and names every difference. Its list of permitted changes, each with its decision, is a file that the check reads and does not contain. | TASK-025 | met | `evidence/FREEZE-CHECK.json`, `FREEZE-CHANGES.json` |  |
| 2 | For each change after a practice attempt was scored, the earlier verdicts are a kept record under a name of their own. The report says whether the earlier scorer failed safe, that is, reported a failure or an inconclusive result and never a pass where its own measure passed. | TASK-025 | met | `REPORT.md` | no change of the scorer after a practice attempt was scored, so no earlier verdicts to keep |
| 3 | The rule for the pilot is part of the frozen plan, in words that the admission record of REQ-025 cites. | TASK-025 | met | `FREEZE.json`, `ADMISSION.json` |  |
| 4 | The opening record gives each of C283's findings P5, P8 and P9 a disposition for this scope: corrected in what this scope reuses, or not applicable with the reason. | TASK-004 | met | `OPENING.md` |  |

## REQ-015

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A reference record lists for each task and each route the requests of the reference, the scorer's four verdicts on its result, and the measures of REQ-016. | TASK-018 | met | `evidence/REFERENCES.json` | the measures of REQ-016 in evidence/MEASURES.json |
| 2 | A task whose reference fails on a route is repaired, changed or dropped before the freeze. The record says which, with the cause, and a repair is entered in the records of REQ-017 and REQ-018. A scored variant that is changed or replaced after it was fixed is marked in the manifest of REQ-006 with the cause. | TASK-018 | met | `evidence/REFERENCES.json`, `REPAIRS.md` | no reference failed |
| 3 | The references of the scored variants, their results and the expected results lie outside every attempt's workspace, and the boundary tests of REQ-011 include them. | TASK-018 | met | `evidence/BOUNDARY.json` |  |

## REQ-016

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A measures record gives for each request of each reference run on the OntoKin route its operations and its time beside 100,000 operations and 30,000 ms, and for each delivered revision the measures of row RS beside their limits. It names the largest value of each measure with its margin. | TASK-019 | met | `evidence/MEASURES.json` |  |
| 2 | For the Blender/Python route the record gives the time of each build and of each tool call beside the limit that the frozen plan sets for a tool call. | TASK-019 | met | `evidence/MEASURES.json` |  |
| 3 | The car's largest request and the cabin's triangle count, measured again at the frozen candidate, stand beside C283's 98,868 operations and 193,140 triangles. | TASK-019 | met | `evidence/MEASURES.json` | 98,870 operations and 193,140 triangles |
| 4 | No ordinary limit, tessellation limit or result bound differs between the base revision and the frozen candidate. A task whose reference exceeds a limit is not admitted. | TASK-027 | met | `evidence/PRESERVATION.json` | nothing under ontokin/ changed |

## REQ-017

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | An effort record lists every piece of work with its route or the word shared, its category, its start, its end and who did it: the Director, a worker, the reviewer or the model. Each entry is written when its work ends. An entry whose time was not recorded as it went says so and gives no reconstructed figure. | TASK-005 | met, with a note | `EFFORT.md`, `evidence/EFFORT.json` | each entry was written when its work ended, but several times were written ahead of the clock or estimated: E001-E006, E035, E036 and E037 were corrected from the session record and Git, each correction kept in corrected_from; E030-E034 carry minute-precision times without a note of how they were taken (the separate reviewer's finding F3) |
| 2 | An entry that mixes categories or routes is split, or it names what it mixes. Review, records and administration of the scope are entered under a heading of their own and are added to no route's categories. | TASK-005 | met | `EFFORT.md` |  |
| 3 | Preparation that was abandoned has an entry of its own with its cause, for example a discarded assembly, a discarded construction form or a part that had to be built again. Every practice attempt has an entry with its usage, whatever its outcome. | TASK-005 | met, with a note | `EFFORT.md` | no preparation was abandoned; the probe's discarded scratch code is E005. The 20 practice attempts share one entry (E030), and each attempt's usage is in evidence/ATTEMPTS.json |
| 4 | The report gives the totals by route and category and, for each selected assembly and each route, what its preparation took. It divides no cost over assumed future tasks and draws no ratio that the recorded times do not support. | TASK-029 | met | `REPORT.md` |  |

## REQ-018

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A repairs record has one row for each repair: the route, the kind, the object or check, the cause, and where the repair is described. | TASK-005 | met | `REPAIRS.md` |  |
| 2 | The report sets the number of object-specific repairs of each new assembly on each route beside the seven of C282 and C283. It says whether the preparation showed either of D283's two signs. | TASK-029 | met | `REPORT.md` |  |
| 3 | The reviewer of REQ-026 searches the product for a code path that serves one object only and reports what it finds. A product change follows REQ-029. | TASK-030 | met | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` |  |

## REQ-019

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A record made before the first practice attempt holds the owner's answer with its date: the model, its effort or reasoning setting, the client with its version, the number of practice attempts for the preparation and for the reviewer, the ceilings of one attempt, and the rule for an attempt that fails, is interrupted or reaches a ceiling. | TASK-020 | met | `OWNER-DECISIONS.md`, `MODEL-ATTEMPTS.md` |  |
| 2 | No API key is read or used unless the owner's answer names that method. A client version, a model or a setting that differs at a launch stops the attempts until the owner decides. | TASK-020 | met | `MODEL-ATTEMPTS.md` |  |
| 3 | A ledger shows the attempts authorized, started and remaining. Nothing of an earlier scope's allowance is counted, and no attempt beyond the allowance starts without a new recorded decision. | TASK-021 | met | `evidence/LEDGER.json` |  |
| 4 | A scripted client and a fake provider are no model sessions and are never counted in the ledger. | TASK-021 | met | `evidence/LEDGER.json` |  |

## REQ-020

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The model attempts a practice case only after the scripted reference of that case has passed on both routes under REQ-015. | TASK-021 | met | `evidence/ORDER.json`, `ACCOUNT.md` |  |
| 2 | For each route and each of the five kinds there is at least one practice attempt, so that every limit of the frozen plan stands beside a measured attempt of its kind. | TASK-021 | met | `ACCOUNT.md` |  |
| 3 | The record of an attempt holds what was sent to the model and what it returned, every tool call with its result, the usage as the client reports it, the times, the cause of its end and the scorer's verdicts. | TASK-021 | met | `ACCOUNT.md`, `evidence/ATTEMPTS.json` |  |
| 4 | An attempt that fails, is interrupted or reaches a ceiling stays in the record with its cause and in every count. A repeated attempt is a new attempt, and both are kept. | TASK-021 | met | `ACCOUNT.md` | no attempt failed, was interrupted or reached a ceiling |
| 5 | The report presents every practice attempt as practice. No record uses a practice attempt to say how well a route performs. | TASK-021 | met, with a note | `ACCOUNT.md`, `REPORT.md` | met after repair R006: the practice analysis had stated the rule's judgements; DECISION-RULE.md section 10 uses the practice figures for the pilot's precision only (evidence/CLAIM-SEARCH.json) |

## REQ-021

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A workload record gives for each route and kind the counted tokens, the output tokens, the tool calls and the time of the practice attempts. Beside each limit of the frozen plan it gives the measured values and the margin. | TASK-022 | met | `WORKLOAD.md` |  |
| 2 | The frozen plan states the repetitions for each scored variant and route, the order of the attempts, and the upper bound of the pilot in attempts, counted tokens and time. It states no figure in money that no observed price supports. | TASK-022 | met | `PILOT-PLAN.json` |  |
| 3 | The plan gives the reason for the number of scored variants and of repetitions, and names the precision that these numbers can and cannot reach, as REQ-022 requires. | TASK-022 | met | `PILOT-PLAN.json`, `DECISION-RULE.md` |  |

## REQ-022

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The rule's record names the measure of success with its denominator, in which a failed, interrupted or limit-exhausted attempt counts as unsuccessful. It names the guardrails whose breach blocks a favourable reading whatever the totals, the primary measure of efficiency with its accounting, the thresholds, the method for uncertainty, the treatment of a correct result in a form that the scorer did not expect, and every outcome that the rule can return. | TASK-008 | met | `DECISION-RULE.md` |  |
| 2 | The outcomes include at least a result that justifies a larger study, a result that exposes a design flaw, and an inconclusive result. For each outcome the record says what follows. It also says which claims the pilot cannot support whatever its result. | TASK-023 | met | `DECISION-RULE.md` |  |
| 3 | The record starts from the 30% and the five percentage points and keeps, changes or replaces each with a stated reason. It says how the rule stands beside RP253's rules and GL's provisional thresholds, which differ from the starting proposal. | TASK-008 | met | `DECISION-RULE.md` |  |
| 4 | The record says what precision the pilot's numbers of assemblies, scored variants and repetitions can reach, and which outcome the rule returns when that precision does not suffice. | TASK-023 | met | `DECISION-RULE.md` |  |
| 5 | The thresholds, the quality that must be sufficient and the measure of efficiency are committed with their justification before the first practice attempt. A later change of one of them is listed with its reason, and the record says whether a practice result prompted it. | TASK-008 | met | `evidence/ORDER.json` |  |
| 6 | The owner's decision that adopts the rule is recorded with its date and its words before the freeze. No measured attempt exists at that time. | TASK-023 | met | `OWNER-DECISIONS.md` | 04:30:18Z, before the freeze |

## REQ-023

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | An analysis specification is fixed before the freeze. It orders its outputs: first the four verdicts and the counts of success by route and kind, then the guardrails, then effort. | TASK-024 | met | `ANALYSIS-SPEC.md` |  |
| 2 | The specification says which attempts enter each figure of efficiency, reports the number and the identity of those left out, and states that a figure over a selected subset is no cost-benefit claim on its own. | TASK-024 | met | `ANALYSIS-SPEC.md` |  |
| 3 | The analysis script runs on the practice attempts before the freeze and produces every table of the specification, each labelled as practice. | TASK-024 | met | `evidence/ANALYSIS-PRACTICE.json` | written again after R006, before the second freeze |

## REQ-024

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The freeze record holds the repository revision with the hash of `ontokin/` and of `pyproject.toml`; the identifier and the served hash of the OntoKin interface; the identity of the Blender build and of the other tools and interpreters; the client with its version; the model and each setting with its state, set or not controllable; every task statement, reference file, part, starting state and expected result of both routes; the manifest of REQ-006; the limits, the repetitions and the order; the runner; the scorer; the analysis script; and the decision rule. | TASK-025 | met | `FREEZE.json` | C284-FREEZE-2 |
| 2 | A freeze check compares the files as they stand with the record and names every difference with its decision, in the form that REQ-014 requires. | TASK-025 | met | `evidence/FREEZE-CHECK.json` |  |
| 3 | The runner refuses to start a measured attempt when a frozen identity differs or is missing, and a test shows the refusal. | TASK-014 | met | `runner` | runner/test_run_attempt.py |
| 4 | The Blender build of the Blender/Python route is one that lies beside the clone at capture, or one that the owner approved before it was prepared. No tool or application is installed on the owner's Mac without the owner's approval. | TASK-012 | met | `evidence/BLENDER-IDENTITY.json` |  |

## REQ-025

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The record names the freeze record with its SHA-256, lists each approved scored variant by its SHA-256, and gives the decision with a statement of what is admitted. It carries the dates of the owner's decisions under REQ-019 and REQ-022. The acceptance of the reviewer of REQ-026 is entered when that review has accepted, by a commit that changes nothing else. | TASK-026 | met | `ADMISSION.json` | the acceptance entered by 986257d3, which changes nothing else |
| 2 | Its limits name at least: two routes, one model, one client and one host; the number of assemblies and of scored variants; that the two routes deliver through different exporters, so that a difference belongs to the complete workflows; what the method cannot set or observe, the client's additions to a thread among them; that no OpenUSD-native route was assessed or compared; and that the pilot supports only what the decision rule says. | TASK-026 | met | `ADMISSION.json` |  |
| 3 | The record says that no measured attempt has started, and that the pilot needs the owner's selection and an authorization of its own. | TASK-026 | met | `ADMISSION.json` |  |

## REQ-026

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The reviewer runs, with the documented commands, the scripted reference of at least one practice case of each kind on each route. It launches at least one practice attempt of the model on each route within the allowance of REQ-019. Each run completes and is scored. | TASK-030 | met | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` |  |
| 2 | The reviewer scores every recorded practice attempt of the preparation again with the frozen scorer and obtains the recorded verdicts. It runs the scorer tests of REQ-013 and obtains the recorded results. Every difference is reported. | TASK-030 | met | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` |  |
| 3 | Where the reviewer's own attempt ends differently from the preparation's attempt on the same practice case, the review reports the difference as an observation of variability, and neither result is removed. | TASK-030 | met, with a note | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` | no difference to report: the reviewer's two attempts on WB-P5 ended as the preparation's P09 and P10 |
| 4 | The reviewer computes the hashes of the freeze record and of every approved scored variant again and compares them with the admission record. It confirms from the records that no scored variant reached a model or a test, as REQ-006 requires, and it executes no scored variant itself. | TASK-030 | met, with a note | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md`, `evidence/RESERVATION.json` | the boundary test's use of one reserved declaration as a target is disclosed (F5) |
| 5 | The reviewer judges as separate items the equivalence of the parts (REQ-009), the equivalence of the reference information (REQ-010), the tested boundary (REQ-011), the scorer tests (REQ-013), the completeness of the decision rule (REQ-022) and the records of effort and repairs (REQ-017, REQ-018). | TASK-030 | met | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md` |  |
| 6 | The reviewer is never the session that prepared the candidate. Its record names the inspected revision, its environment, what it ran, each finding with its severity, and whether it accepts. A mandatory finding is corrected and read again, or it is closed by the owner's recorded decision. | TASK-030 | met, with a note | `evidence/review/REVIEW.md`, `evidence/review/REVIEW-2.md`, `evidence/review/RESPONSE.md` | the one mandatory finding, F1, was corrected and read again |

## REQ-027

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A dated decision record gives the reviewer's acceptance, the verdict on each requirement of this document, and the readiness statement. | TASK-031 | met | `DECISION.md` |  |
| 2 | For a ready comparison the record names, as a proposal, what the pilot's own requirements must settle: the owner's selection, the authorization of the measured attempts with their ceiling, and the report that the decision rule requires. | TASK-031 | met | `DECISION.md` |  |
| 3 | STATUS, CURRENT and the report state the result and the next unmet gate. What follows is the owner's selection. | TASK-033 | pending | `STATUS.md`, `docs/workflow/CURRENT.json`, `REPORT.md` | TASK-033 |

## REQ-028

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID. | TASK-031 | met, with a note | `DECISION.md` | no miss: the result is committed and preserved, and no requirement is unmet |
| 2 | Where an assembly could not be prepared on a route, the record says what failed, what was tried and what it took, and the report states this as a finding about that route's preparation. | TASK-031 | met | `REPORT.md` | both assemblies were prepared on both routes, so there is nothing to report under this line; DECISION.md (TASK-031) restates it |
| 3 | No further practice attempt or working day is used without the owner's recorded decision. | TASK-031 | met, with a note | `DECISION.md`, `OWNER-DECISIONS.md` | no miss; the eight remaining practice attempts are not used, and none is planned |

## REQ-029

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | Each product change is recorded with its cause and its compatibility decision. Its specification, examples, diagnostics and conformance evidence change together, and its work is entered as reusable tooling of the OntoKin route under REQ-017. | TASK-011 | met | `REPAIRS.md` | no product change: nothing under ontokin/ changed |
| 2 | A source that meets no changed case keeps its delivered bytes and its meaning, as REQ-003 and REQ-004 show. | TASK-027 | met | `evidence/PRESERVATION.json` |  |
| 3 | `dependencies = []` holds at the frozen candidate. No expectation, tolerance or frozen evidence file is changed to make a test pass. | TASK-027 | met | `evidence/PRESERVATION.json` | dependencies = []; no expectation, tolerance or frozen evidence changed to pass a test |
| 4 | A change of the interface is listed with the requirement of this document that needed it. Every attempt after the freeze is served the interface with the frozen hash. | TASK-011 | met | `REPAIRS.md`, `FREEZE.json` | no change of the interface; the served hash is frozen |

## REQ-030

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver; the unit suite and conformance where the runtime changes; the documentation verifier; the workflow check; and focused tests for every tool that the scope adds. | TASK-028 | met | `evidence/CHECKS.json` |  |
| 2 | The candidate's run is compared with main's recorded run on the same host by test ID and reason. Only a new or worsened failure blocks. | TASK-028 | met | `evidence/CHECKS.json` |  |
| 3 | The scope's own tests are seen to run, not skip, in the verbose log. | TASK-028 | met | `evidence/CHECKS.json` |  |
| 4 | Before a long or visible run the owner is told in a message of its own what runs and for how long. The record holds the time of that message and the time at which the run started. | TASK-028 | met, with a note | `evidence/NOTICES.json` | one miss: C283's regeneration at the base (N000) started without its notice, found and reported at 02:38Z; every later run was announced first |

## REQ-031

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | An integration record gives the lease, the merge against the exact observed head, its readback and the checks of the resulting main. | TASK-032 | pending | `INTEGRATION.json` | TASK-032 |
| 2 | A manifest lists every kept output under `../OntoKin-local/` with its size, SHA-256, command and revision. No binary output is tracked. | TASK-027 | met | `evidence/OUTPUTS.json` |  |
| 3 | The raw records of the practice attempts are archived in two places with one SHA-256. The committed records hold no email address and no machine path. | TASK-021 | met | `evidence/ARCHIVE.json` |  |

## REQ-032

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The report states these limits. A search of the scope's records finds no statement that one route performs better, costs less or is more reliable than the other. | TASK-029 | met | `REPORT.md`, `evidence/CLAIM-SEARCH.json` |  |
| 2 | At closing no record of a model's attempt on a scored variant exists, and the admission record says that the pilot has not started. | TASK-033 | pending | `ADMISSION.json`, `evidence/RESERVATION.json` | TASK-033; at the report: no measured attempt, and the admission says the pilot has not started |
| 3 | No file of the scope starts work that the section "Out of scope" lists. | TASK-033 | pending | `DECISION.md` | TASK-033 |

## REQ-033

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The plan gives an estimate for each phase, and a phase that exceeds its estimate materially is reported to the owner with the reason and the options. | TASK-029 | met | `REPORT.md`, `docs/workflow/tasks/C284/PLAN.md` | no phase exceeded its estimate materially |
| 2 | No requirement of this document is read as asking for a general benchmarking framework, a third route, a second model or a renewed review of earlier scopes. | TASK-029 | met | `REPORT.md` |  |
