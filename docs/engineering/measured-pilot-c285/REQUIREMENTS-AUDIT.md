# C285 requirements audit

TASK-023; DEC-020. Each acceptance line of the requirements document, as the requirements map ([REQUIREMENTS-MAP.json](REQUIREMENTS-MAP.json)) lists it, with its verdict and the record that shows it. Written by `records/audit.py`; `pending` marks a line whose task (named in the note) had not run when the audit was written, and the closing records replace it.

Lines: 116. Met: 105. Met, with a note: 8. Not met: 3. Pending: 0.


## REQ-001

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The task record names execution mode local, the base revision with its git ls-remote observation, and this document's ID, revision and SHA-256. | TASK-001 | met | `docs/workflow/tasks/C285/task.json` | execution_mode local; base b2953acb with its ls-remote observation; the TRD's ID, revision and SHA-256 |
| 2 | The opening record lists every difference between the base revision and b6304a404a5853eeb582f028a3d521b11128bae6 in a file that this document cites, or says that there is none. | TASK-001 | met | `OPENING.md` |  |
| 3 | No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection. | TASK-001 | met | `OPENING.md`, `docs/workflow/tasks/C285/task.json` | the task record, branch and worktree were made after the owner's /goal instruction (E001) |

## REQ-002

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The plan states the box of one working day as a scope-control limit, with an estimate for each phase. The task record counts a working day as D284 does and counts the days used. | TASK-001 | met | `docs/workflow/tasks/C285/PLAN.md`, `docs/workflow/tasks/C285/task.json` |  |
| 2 | When the box is exhausted before the closing review accepts, the scope closes under REQ-023, and no further work starts without the owner's recorded decision. | TASK-023 | met | `DECISION.md`, `evidence/review/REREAD.md` | the box was not exhausted: the review accepted at 23:17:40Z (16:17 America/Denver) on 2026-12-06 |

## REQ-003

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | checks/freeze.py check, run with the client of REQ-004 before the first measured attempt and again after the last, names no changed, missing or added file among the 334 frozen files, and no difference of a tool, a setting or a runner identity other than the platform that REQ-005 permits. | TASK-016 | met | `evidence/FREEZE-CHECK-BEFORE.json`, `evidence/FREEZE-CHECK-AFTER.json` | 334 and 334, the platform only, permitted, before the first launch and after the last attempt |
| 2 | FREEZE.json keeps the SHA-256 352a2542015e41099adf806cfd63e85f407ac4c722ba2e9ccba748b462c46fe9, and ADMISSION.json keeps 0e46dee41f06f038396752a2a1bf918aa8972d9f4a431b569e95ff2ab7a3ae42. The Git tree of ontokin/ stays e8dee74534c5e6ff702a104a09b7f750a0ff7ecf, and pyproject.toml keeps fc84233c812a44419e8f10b3cefffcf5bebe78f2493b3f60c0a9f700af25d2aa. | TASK-003 | met | `evidence/BASELINE.json`, `evidence/FREEZE-CHECK-AFTER.json` | the freeze check after the last attempt compares every frozen file; the closing re-checks the named hashes on main |
| 3 | Of the files in C284's records directory only FREEZE-CHANGES.json changes, by the one entry of REQ-005. The scope's own programs and records lie in directories of their own. | TASK-012 | met | `MEASURED-ATTEMPTS.md`, `evidence/BASELINE.json` | of C284's records only FREEZE-CHANGES.json changed (git diff of the work branch) |
| 4 | No tolerance, limit, task, order, expected result, scoring term or word of the decision rule is changed, before or after results. | TASK-016 | met | `evidence/FREEZE-CHECK-AFTER.json` |  |
| 5 | Between the two runs of the freeze check no other work changes the checkout, its environment, the operating system or the client. A difference that the second run finds is reported with the attempts that it can have affected. Those attempts are flagged in the report and stay in their denominators. | TASK-015 | met, with a note | `evidence/LEDGER.json`, `evidence/FREEZE-CHECK-AFTER.json`, `MEASURED-ATTEMPTS.md` | no tracked file, environment, system or client changed between the two runs; the session wrote three untracked scripts and an after-run shell script outside the checkout meanwhile (REQ-011 line 6); the second run found no new difference |

## REQ-004

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A record made before the first check of REQ-005 names the executable that the scope uses, with its version and its SHA-256, and both equal FZ's tools.client. | TASK-003 | met | `evidence/CLIENT.json` |  |
| 2 | The executable is kept in a place that an update of the installed client does not change or remove, and its SHA-256 is the same before the first measured attempt and after the last. | TASK-016 | met | `evidence/CLIENT.json`, `evidence/FREEZE-CHECK-AFTER.json`, `ATTEMPTS.md` | SHA-256 5b8214f8... before the first launch and after the last attempt |
| 3 | Every attempt record of the scope names the client version 2.1.332 (Claude Code). | TASK-016 | met | `evidence/OUTPUTS.json`, `evidence/ACCOUNT-MEASURED.json` | 60 of 60 attempt records |
| 4 | The scope installs, updates and removes no client and no other application on the Mac. The session that directs the scope may run under another client version, and the records say which. | TASK-003 | met | `evidence/CLIENT.json` |  |
| 5 | If the frozen executable is missing or differs, no attempt starts, and the scope closes under REQ-023 unless the owner decides otherwise by a recorded decision. Another client version needs a new freeze and a new admission. | TASK-004 | met | `evidence/CLIENT.json`, `evidence/requalification/FREEZE-CHECK.json` | the executable was present and equal; the condition did not arise |

## REQ-005

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | With the client of REQ-004, checks/freeze.py check names exactly one difference, the platform, with the frozen value Darwin 25.6.0 arm64 and the present value, and it reports that the runner admits every scored variant on both routes. | TASK-004 | met | `evidence/requalification/FREEZE-CHECK.json` |  |
| 2 | The unit tests of the scorer, of the runner and of the analysis run on the upgraded Mac with nothing skipped and pass: 20, 24 and 12 tests, as R284 counts them. The scorer's named tests on the practice examples give the result that evidence/SCORER-TESTS.json records, on both routes. | TASK-004 | met, with a note | `evidence/requalification/UNIT-TESTS.json`, `evidence/requalification/SCORER-TESTS.json`, `REQUALIFICATION.md` | the analysis suite at the frozen revision fails one test on C284's own later ledger entries R01/R02 (Q4, Q5); at 47eb65db, byte-identical code, it passes 12 of 12 (Q6); put to the owner before D1 |
| 3 | The scripted references of the ten practice cases run on both routes with --set practice. Each delivered GLB has the SHA-256 that evidence/REFERENCES.json records for it, and each reference has the recorded verdicts. | TASK-005 | met | `evidence/requalification/REFERENCES-PRACTICE.json` |  |
| 4 | The access boundary is tested on both routes on the upgraded Mac by a test of the scope's own that uses a planted mark in a path like a reserved one. Every request is refused with no leak, and the unconfined control reaches the mark. The frozen boundary test keeps its bytes. If it is run as well, the record of REQ-006 names its use of one reserved declaration as a target. | TASK-005 | met | `evidence/requalification/BOUNDARY-PLANTED.json` |  |
| 5 | No run of this requirement executes a scored variant, its scripted reference or its expected result. | TASK-005 | met | `evidence/requalification/REFERENCES-PRACTICE.json`, `evidence/REQUALIFICATION.json` |  |
| 6 | A requalification record gives each of these results with its command, its revision and its log. A result that differs from the recorded one is reported with what differs. Then no measured attempt starts, and the scope closes under REQ-023 unless the owner decides otherwise by a recorded decision. | TASK-006 | met | `REQUALIFICATION.md`, `evidence/REQUALIFICATION.json` |  |
| 7 | The owner's decision to permit the platform is recorded with its date and its words after the requalification record exists. Its entry in FREEZE-CHANGES.json names the platform, the present value and the decision. The commit of the entry precedes the first measured attempt, and the freeze check then reports every difference as permitted, with one permitted change listed. | TASK-011 | met | `OWNER-DECISIONS.md`, `docs/engineering/route-comparison-c284/FREEZE-CHANGES.json`, `evidence/FREEZE-CHECK-PERMITTED.json` | D1 at 18:54:09Z |
| 8 | The report states as a limit that the admission names Darwin 25.6.0 arm64, that the measured attempts ran on the upgraded system, and that the practice attempts of C284 and the scripted references of the scored variants ran before the upgrade and were not run again. | TASK-020 | met | `REPORT.md` | section 11, Platform |

## REQ-006

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A reservation record, made from the session records and the logs before the first measured attempt, covers this capture, the planning and every session of the scope up to that attempt. It shows that none of them read or printed a reserved statement, declaration, scripted reference or expected result, and that no test or dry run used one. | TASK-012 | met | `evidence/RESERVATION.json`, `MEASURED-ATTEMPTS.md` | made at 19:03Z and again at 22:19:12Z, 31 s before the first launch |
| 2 | The tests of the driver of REQ-010 and of the scripts of REQ-009 and REQ-015 use practice cases, practice attempts and stand-ins only. | TASK-007 | met | `evidence/DRIVER-TESTS.json`, `evidence/ACCOUNT-PRACTICE.json` |  |
| 3 | After the run an account shows for every measured attempt that its first message is its own variant's admitted statement, byte for byte, and that no file of the attempt holds another scored variant's statement, a declaration or an expected result. | TASK-017 | met | `ATTEMPTS.md`, `evidence/ACCOUNT-MEASURED.json`, `evidence/CONTAMINATION.json` | first messages 60/60; the contamination search's first run counted the attempts' own state hashes as signs and was corrected before its record (ATTEMPTS.md) |
| 4 | A sign that the reservation or the boundary of an attempt was broken is reported at once and stops the sequence. It is a G4, and the pilot's outcome is then outcome 1 of RULE, invalid. | TASK-017 | met | `evidence/RESERVATION.json`, `ATTEMPTS.md` | no sign was found, during or after the run |
| 5 | The inputs, the limits, the runner and the driver are the same for the last measured attempt as for the first, whatever was seen in between. | TASK-015 | met | `evidence/LEDGER.json`, `evidence/OUTPUTS.json` | one revision, one client, the frozen limits for all 60 |

## REQ-007

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A record made before the first measured attempt holds the owner's answer with its date and its words: the 60 attempts, the model claude-opus-5-5 at effort medium, the client of REQ-004, the limits of a measured attempt as PILOT-PLAN.json states them, the number of further launches, the practice attempts of the launch check, and the rule of REQ-013 for a stopped sequence. | TASK-011 | met | `OWNER-DECISIONS.md` | D2 at 18:54:09Z |
| 2 | The record calls 74,104,740 counted tokens and about 11 hours the plan's upper bound and the largest exposure that is authorized, and 7,949,313 counted tokens and about 29 minutes its estimate from the practice. It says that both are estimates, that input is not capped, and that neither is a prediction, a price or a guarantee that the subscription's allowance covers the run. No record states a figure in money. | TASK-011 | met | `OWNER-DECISIONS.md`, `MEASURED-ATTEMPTS.md` |  |
| 3 | No API key is read or used, and nothing is billed per token. | TASK-012 | met | `MEASURED-ATTEMPTS.md`, `evidence/USAGE-WINDOW.json` | the subscription's client; usage credits off from 22:18:31Z (NOTICES.json) |
| 4 | A ledger of the scope's own shows the launches authorized, started and remaining. Nothing of an earlier scope's allowance is counted, and no launch beyond the ceiling starts without a new recorded decision. | TASK-012 | met | `evidence/LEDGER.json` | 60 of 60 measured launched, 6 further unused, 2 of 4 launch-check used |
| 5 | The approval of this document is not the authorization. | TASK-011 | met | `OWNER-DECISIONS.md` |  |

## REQ-008

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The record has one row for each row of LR's table. Each row gives the outcome, what RULE section 11 says follows it, in RULE's words, and the follow-up that the owner adopted. | TASK-010 | met | `FOLLOW-UPS.md` |  |
| 2 | Where an adopted follow-up differs from what the rule says an outcome justifies, the record says so in plain words. This is the case for outcome 5 with the Blender/Python route as the cheaper one: the rule says that the result justifies a larger study, and LR proposes the repair of the interface and a second measurement in its place. | TASK-010 | met | `FOLLOW-UPS.md` |  |
| 3 | The record carries LR's sketch of the follow-up scope as a proposal: the repair as a versioned successor of ontokin.author/0.2, and a second measurement under a new freeze and a new admission with fresh reserved tasks, a larger assembly and a smaller model as a second arm. | TASK-010 | met | `FOLLOW-UPS.md` |  |
| 4 | The owner's decision that adopts the record is recorded with its date and its words. The record's commit precedes the start of the first measured attempt, which the commit and the attempt's recorded start show. | TASK-011 | met | `OWNER-DECISIONS.md`, `FOLLOW-UPS.md`, `MEASURED-ATTEMPTS.md` | commit 2976d544 precedes the first launch at 22:19:43Z |
| 5 | The record lies outside the frozen paths. DECISION-RULE.md keeps the SHA-256 b997728be22875ec17a645bb46cf338fbf8aaa532083da79971cd12d214c0cce, and the outcome is decided by the frozen rule and the frozen analysis alone. | TASK-012 | met | `FOLLOW-UPS.md`, `evidence/FREEZE-CHECK-AFTER.json` |  |
| 6 | No follow-up starts in this scope. | TASK-012 | met | `OUTCOME.md` |  |

## REQ-009

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A specification of the breakdown, with the definition of each quantity and the kind of every tool of both routes, is committed before the first measured attempt, outside the frozen paths. | TASK-008 | met | `BREAKDOWN-SPEC.md` | c58b3970 |
| 2 | The script that computes it is tested on the 20 practice attempts before the run. There it gives, for the OntoKin route and for the Blender/Python route in turn, 128 and 39 model requests, 152 and 51 tool calls, 124 and 27 calls that read, 28 and 24 calls that change or submit the design, and a median context of 4,525 and 2,124.5 tokens at the first request and of 20,637 and 5,255.5 at the last. | TASK-008 | met | `evidence/BREAKDOWN-PRACTICE.json` |  |
| 3 | The report gives the breakdown for each started measured attempt, and its sums and medians by route and by kind of task. A figure from the client's usage report is called measured. A figure derived otherwise is called an estimate, with its method. | TASK-019 | met | `evidence/BREAKDOWN-MEASURED.json`, `REPORT.md` | per attempt in the report's appendix; every figure measured |
| 4 | The breakdown's text states no judgement of either route. It is no input of the frozen analysis and changes no table of it. | TASK-012 | met | `BREAKDOWN-SPEC.md`, `REPORT.md` |  |

## REQ-010

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The driver starts each attempt through the documented command of runner/run_attempt.py, with the client of REQ-004, a new output directory outside every checkout and a second copy. It passes no limit other than the frozen ones. | TASK-007 | met | `driver/run_sequence.py`, `evidence/DRIVER-TESTS.json`, `evidence/LEDGER.json` |  |
| 2 | Tests with a stand-in client and practice cases show that the driver follows a given sequence in its order, stops at a refused launch and records it, stops under the rule of REQ-013, resumes at the first slot that has not started, starts no slot again that started, and starts nothing beyond the ceiling of REQ-007. | TASK-007 | met | `evidence/DRIVER-TESTS.json` |  |
| 3 | The driver takes the sequence from PILOT-PLAN.json and verifies before the first launch that its SHA-256, computed as the freeze computes it, is add996e2dad777c3ddafcea6eed89ad1d5c675107a8a8e21dcd2d7765dcc7c88. | TASK-007 | met | `evidence/DRIVER-TESTS.json`, `evidence/LEDGER.json` |  |
| 4 | The driver writes a ledger of the scope's own. Each entry gives the slot's number, its scored variant, its route and its repetition as the plan lists them, the launch, and whether an attempt started, in the form that the frozen analysis reads under the label measured. | TASK-007 | met | `evidence/LEDGER.json`, `evidence/ANALYSIS-MEASURED.json` |  |
| 5 | No test and no dry run of the driver uses a scored variant. | TASK-007 | met | `evidence/DRIVER-TESTS.json` |  |

## REQ-011

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A record made before the launch states what was observed of the usage window and of the allowance, by what means and at what time. Where no figure can be read, the record says so and invents none. | TASK-014 | met | `MEASURED-ATTEMPTS.md`, `evidence/USAGE-WINDOW.json` |  |
| 2 | The owner is told in a message of its own what runs and for how long, with the plan's estimate and its upper bound. The record holds the time of that message, the owner's agreement and the time of the first launch. | TASK-014 | met | `evidence/NOTICES.json` | notice 19:06:42Z; agreement 21:56:44Z; first launch 22:19:43Z |
| 3 | The documented command with --dry-run on one practice case of each route exits with status 0 and starts no client. Within the practice allowance that the owner authorized under REQ-007, one practice attempt on each route then runs through the documented command, ends by the model and is scored. | TASK-013 | met | `evidence/LAUNCH-CHECK.json` |  |
| 4 | If the owner authorized no practice attempt, the record and the report say that the first measured attempt was the client's first launch on the upgraded Mac. | TASK-013 | met | `evidence/LAUNCH-CHECK.json` | practice attempts were authorized and two ran; the condition did not arise |
| 5 | A practice attempt of the launch check that does not end by the model stops the scope before any measured attempt until the cause is found. Every practice attempt is kept, counted in the scope's ledger and presented as practice. | TASK-013 | met | `evidence/LAUNCH-CHECK.json`, `evidence/LEDGER.json` |  |
| 6 | While the sequence runs, the directing session only follows the run and keeps records. It starts no worker, no check, no build and no other work of a model. The owner is told beforehand that other heavy sessions on the same subscription compete with the run. | TASK-015 | not met | `MEASURED-ATTEMPTS.md`, `REPORT.md`, `evidence/NOTICES.json` | the session wrote three untracked scripts, the reviewer's brief and an after-run shell script outside the checkout while the run went on (no check, build, test, worker or model work; no tracked change), and the notice did not say that other heavy sessions compete with the run |

## REQ-012

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The scope's records show the 60 slots in the plan's order, 30 on each route and six for each scored variant, each started with --measured by the driver of REQ-010. | TASK-015 | met | `evidence/LEDGER.json`, `ATTEMPTS.md` |  |
| 2 | Each attempt record names the model claude-opus-5-5, the effort medium, the client version of REQ-004 and the frozen limits of its kind, and its identities equal the freeze's, as the runner compares them before the start. | TASK-015 | met | `evidence/ACCOUNT-MEASURED.json`, `ATTEMPTS.md` |  |
| 3 | Each output directory is new and lies outside every checkout. | TASK-015 | met | `evidence/OUTPUTS.json` | OntoKin-local/c285/attempts, beside the clone |
| 4 | No person and no agent takes part in a conversation, nothing is done by hand between attempts, and no limit is raised. | TASK-015 | met | `evidence/LEDGER.json`, `ATTEMPTS.md` |  |
| 5 | No started attempt is run again, and no further repetition is added. | TASK-015 | met | `evidence/LEDGER.json` |  |

## REQ-013

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | Whether an attempt started is read from the runner's record under RULE section 2: an attempt whose client was launched with the task started, whatever its end. A launch that the runner refused, and a launch that a fault of the runner stopped before the model's first call, started no attempt. The scope adds no other class. | TASK-007 | met | `driver/run_sequence.py`, `evidence/DRIVER-TESTS.json` |  |
| 2 | After a stop the records show the cause with its evidence, the owner's decision to resume with its date and its words, and that only slots that had not started ran afterwards. Before a stopped sequence resumes, the freeze check is run again and names no difference but the permitted platform. | TASK-015 | met | `evidence/LEDGER.json` | no stop occurred |
| 3 | An attempt that ends at the time limit, at the tool-call limit or over a token ceiling does not stop the sequence. It counts as unsuccessful. | TASK-007 | met | `evidence/LEDGER.json`, `ATTEMPTS.md` | M01 ended at the tool-call limit; the sequence went on |
| 4 | The report lists apart every started attempt that ended as client_error or runner_error or by an interruption of the host, with the evidence of its cause. Beside the primary counts it gives the success counts of each route a second time without those attempts, never in the place of the primary counts. The outcome is decided on the primary counts. If the count without those attempts would change the outcome, the report says so. | TASK-020 | met | `REPORT.md` | none such; section 7 |
| 5 | A launch that started no attempt is recorded and counted apart, and its slot runs again under a new identifier. | TASK-015 | met | `evidence/LEDGER.json` | none occurred |

## REQ-014

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | Each attempt's directory lies beside the clone under ../OntoKin-local/, and the runner's second copy agrees with it file by file. Failed, stopped and interrupted attempts and launches that started no attempt are included. | TASK-016 | met | `evidence/OUTPUTS.json`, `evidence/ACCOUNT-MEASURED.json` | 60 of 60 second copies agree |
| 2 | One archive of all attempt directories exists in two places with one SHA-256 before the scope closes. A manifest in the repository lists every kept output with its size, its SHA-256, its command and its revision. | TASK-016 | met, with a note | `evidence/ARCHIVE.json`, `evidence/OUTPUTS.json`, `evidence/review/RESPONSE.md` | the manifest's entry for CONTAMINATION.json named the search's first, overwritten record; corrected after the review (F2) |
| 3 | Nothing in an attempt's directory is edited afterwards, and no binary output is tracked. | TASK-016 | met | `evidence/OUTPUTS.json` |  |
| 4 | The committed records hold no email address, no credential and no machine path, which a scan before the evidence commit shows. | TASK-012 | met | `evidence/ACCOUNT-MEASURED.json` | the account's scan; the checks repeat it on the candidate |

## REQ-015

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The verdicts are the VERDICTS.json that the runner writes for each attempt, by the scorer whose file has the SHA-256 bfd009b7d68e39c5353200e6f9a9e349b50147280223a32d8c88372549f95701. | TASK-017 | met | `evidence/ACCOUNT-MEASURED.json` |  |
| 2 | An account computed from the raw records judges every started attempt again with the same scorer and obtains the same verdicts and the same successes. The account is a script of the scope's own, outside the frozen paths. It is tested on the practice attempts, where its verdicts and successes equal those of evidence/ATTEMPTS.json. | TASK-017 | met | `evidence/ACCOUNT-MEASURED.json`, `evidence/ACCOUNT-PRACTICE.json` |  |
| 3 | No verdict is edited by hand, no attempt is judged under a changed rule, and no attempt leaves its denominator. A fault of the scorer on an attempt is recorded, and the attempt counts as unsuccessful. | TASK-017 | met | `ATTEMPTS.md` |  |
| 4 | A change of the scorer is made only by the owner's recorded decision, keeps the first result beside the new one, and needs a new freeze. | TASK-017 | met | `evidence/FREEZE-CHECK-AFTER.json` | the scorer did not change |

## REQ-016

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The analysis output is written by analysis/analyze.py --label measured with the scope's ledger and attempt directories. analysis/analyze.py has the SHA-256 ff9582275bd608ad5b073adbb8d2ec170f6dad0f72234f6d99d426c7a76910ac, and analysis/stats.py has fbd3ff609e42f6ec1c5de845bd0eafbdd28b0cb6af844424600eb0a9e569a7c5. | TASK-018 | met | `evidence/ANALYSIS-MEASURED.json`, `OUTCOME.md` |  |
| 2 | The output holds every table of AS in its order, T1 to T8, each with the label measured, and T8 names one of the seven outcomes. | TASK-018 | met | `evidence/ANALYSIS-MEASURED.json` |  |
| 3 | T6 accounts for all 30 pairs of scored variant and repetition: each is included, or left out with its reason. | TASK-018 | met | `evidence/ANALYSIS-MEASURED.json` | 29 included, 1 left out with its reason |
| 4 | Outcomes 5 and 6 require at least six scored variants with an included pair, as D284 reads section 11 and as the analysis applies it. With fewer, the outcome is 7, inconclusive. | TASK-018 | met | `OUTCOME.md` | ten of ten with an included pair |
| 5 | The conditions of outcomes 1 and 2 that the analysis does not compute are read from the records and stated beside T8: a sign that the reservation or the boundary was broken, found by the account, the reservation record or the reviewer; a fault of the runner, the scorer or a route's server that changed a verdict or a count; and a scored variant that failed on every attempt of one route for one cause that lies in that route's tools, help or starting state. Where one applies, the pilot's outcome is the one that RULE section 11 gives for it, and the report says so beside the analysis's T8. | TASK-018 | met | `OUTCOME.md` |  |

## REQ-017

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A table has one row for each of the 60 slots: the scored variant, its kind, the route, the repetition, whether an attempt started, its end, the four verdicts, whether it succeeded, the counted, output and cache-read tokens, the tool calls, the seconds and, for an unsuccessful attempt, the reason. | TASK-017 | met | `ATTEMPTS.md`, `evidence/ATTEMPTS.json` |  |
| 2 | The counts of slots, launches, started, successful and unsuccessful attempts are given for each route, for each kind and for each assembly. | TASK-017 | met | `ATTEMPTS.md` |  |
| 3 | A launch that started no attempt, a refused launch and a slot that did not run are listed apart from the started attempts, each with its reason. | TASK-017 | met | `ATTEMPTS.md`, `evidence/LEDGER.json` | none occurred |
| 4 | A usage figure that the client did not report is shown as missing and enters no sum, median or ratio as a number. | TASK-017 | not met | `ATTEMPTS.md`, `REPORT.md`, `evidence/review/REVIEW.md` | the client did not report M01's final output count (no result event); the runner's sum of its messages' usage, a lower bound, entered the totals and the frozen analysis's output as a number. Found by the review (F1); the records now state it as a lower bound; no pair, ratio or outcome condition includes M01 |

## REQ-018

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The report's first statement is the outcome, in the rule's words for it, with what the rule says follows it. | TASK-020 | met | `REPORT.md` |  |
| 2 | The order of the report is the order of AS: the verdicts and the success counts, then the guardrails, then effort, and only then the judgement of quality and the outcome. | TASK-020 | met | `REPORT.md` |  |
| 3 | Beside every interval of a difference of two rates the report says that Newcombe's interval treats the attempts as independent, which they are not quite. The report states that the pilot cannot show non-inferiority of success at 5 points with 30 attempts on each route. | TASK-020 | met | `REPORT.md` |  |
| 4 | An efficiency result under outcome 5 is reported as conditional on the unresolved quality, never as 30 % less effort at non-inferior success. Every figure of efficiency stands with the number of pairs left out, and the report says that a figure over the included pairs is no cost-benefit claim on its own. | TASK-020 | met | `REPORT.md` |  |
| 5 | The attempts of RULE section 12 are listed apart with their states and the reviewer's reading. If the reviewer reads one as a correct result, the count of section 12 stands beside the primary count and never in its place. | TASK-020 | met | `REPORT.md` | none; T4 is empty |
| 6 | The report's summary names the limits beside the result: two assemblies and ten scored variants; one model at one effort through one client version on one host; two routes that deliver through different exporters, so that a difference belongs to the complete workflows; what the method cannot set or observe; the platform that REQ-005 permitted; and that the OntoKin route's parametric and materials help topics give examples from the car. | TASK-020 | met | `REPORT.md` |  |
| 7 | The report gives the lamp post's results on the OntoKin route apart and says what they show beside D284's note on repair R001. | TASK-020 | met | `REPORT.md` |  |
| 8 | No record of the scope states or implies a claim that RULE section 13 lists, a cost in money, or an advantage of either route beyond the outcome. A search of the scope's records for such statements is recorded. | TASK-020 | met | `evidence/CLAIM-SEARCH.json` |  |

## REQ-019

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The report cites C284's effort record for the preparation of each route and of the shared parts. It adds this scope's own effort by category: the requalification, the driver and the scripts, the run, the analysis, the review, and the records and administration. Each entry is written when its work ends. | TASK-019 | met | `EFFORT.md`, `REPORT.md` |  |
| 2 | No figure in money is given, no cost is divided over assumed future tasks, and no ratio is drawn that the recorded times do not support. | TASK-020 | met | `REPORT.md`, `evidence/CLAIM-SEARCH.json` |  |

## REQ-020

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The reviewer works in a checkout and an environment of its own and is never the session that ran the pilot. Its record names the inspected revision, its environment, what it ran, each finding with its severity, and whether it accepts. | TASK-021 | met | `evidence/review/REVIEW.md` | a separate subagent in its own worktree and environment at cc16ae1c; accepted on condition of F1 and F2 |
| 2 | The reviewer scores every started attempt again with the frozen scorer and obtains the recorded verdicts. It runs the frozen analysis again on the scope's ledger and obtains the same tables, intervals and outcome. Every difference is reported. | TASK-021 | met | `evidence/review/REVIEW-RESULTS.json` | 62 attempts rescored, no difference; the analysis equal except code_revision |
| 3 | The reviewer checks that all 60 slots are accounted for, that no attempt was run again, replaced or removed, that the second copies and the archive agree with the manifest, that the reservation record and the account hold, and that the freeze check after the last attempt named no difference but the permitted platform. | TASK-021 | met | `evidence/review/REVIEW.md` | one difference in the manifest (F2), corrected |
| 4 | The reviewer gives its reading of each attempt that RULE section 12 lists and of each scored variant that T8 names as failed on every attempt of one route. It checks that the report's claims stay within REQ-018. | TASK-021 | met | `evidence/review/REVIEW.md` | section 12 lists no attempt and T8 names no variant; the reviewer's reading of M01 is the model's own work |
| 5 | The review starts after the last measured attempt has ended. The reviewer starts no attempt of a model. | TASK-021 | met | `evidence/review/REVIEW.md` | started 22:56:14Z, after M60 ended at 22:48:49Z; no model attempt |
| 6 | The review is one reading. A further reading is made only where the first leaves a mandatory finding, and only of what was corrected. A mandatory finding is corrected and read again, or it is closed by the owner's recorded decision. | TASK-021 | met, with a note | `evidence/review/REVIEW.md`, `evidence/review/RESPONSE.md`, `evidence/review/REREAD.md` | one further reading, of the corrections of F1 to F8 and of the Director's own corrections made after the candidate (a4bc8694, 6f2a232b); accepted at 6fe382a8 |

## REQ-021

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The decision record names the outcome in the rule's words and the row of the follow-up record that applies. A proposal that departs from that row says so and gives the reason. | TASK-023 | met | `DECISION.md` | outcome 5 in the rule's words; FOLLOW-UPS row 1 as a proposal, with its difference from the rule stated |
| 2 | The record states that the ten scored variants are spent, and that a later measurement needs fresh reserved tasks under a new freeze and a new admission. | TASK-023 | met | `DECISION.md` |  |
| 3 | STATUS, CURRENT and the report state the result within its limits and the next unmet gate. CURRENT names the proposed follow-up as a suggested task that awaits the owner's direction, and no work on it starts in this scope. | TASK-025 | met | `STATUS.md`, `docs/workflow/CURRENT.json`, `REPORT.md` | CURRENT names the proposal as awaiting the owner's direction |

## REQ-022

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The scope's branch holds no change for the plan tracker PLAN-20261206-F7AFD82A, for the removal of a worktree or a branch of an earlier scope, for the two failing tests of main, or for the size of STATUS.md and CURRENT.json beyond the scope's own entries. | TASK-022 | met | `evidence/CHECKS.json` | the branch changes only the scope's paths and the one permitted entry of FREEZE-CHANGES.json |
| 2 | The scope's branch holds no change of the authoring interface, no repair of a cause that LR lists, no new task or assembly, no second model, and no work on stage 4, on stage 5 or on an OpenUSD-native route. | TASK-022 | met | `evidence/CHECKS.json` | nothing under ontokin/, tools/, tests/, examples/ or pyproject.toml changes; no task, assembly, model or stage work |
| 3 | A defect that the run reveals in OntoKin, in a route or in the comparison is reported with the attempts that it affects and is left for a later scope. | TASK-020 | met | `REPORT.md` | the breakdown's errors and M01 are reported; nothing is repaired here |

## REQ-023

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID. | TASK-023 | met, with a note | `DECISION.md` | no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants |
| 2 | Where measured attempts started, they stay measured. The records name the scored variants that reached the model, every started attempt stays in its denominator, and the frozen analysis is run on the started attempts and reported with the slots that did not run. | TASK-023 | met, with a note | `DECISION.md` | no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants |
| 3 | A new freeze, a new admission and a renewed review are no part of this scope. Where the blocker calls for them, the closing record says so as a proposal. | TASK-023 | met, with a note | `DECISION.md` | no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants |
| 4 | No further measured attempt, practice attempt or working day is used without the owner's recorded decision. | TASK-023 | met | `DECISION.md`, `OWNER-DECISIONS.md` | no further measured or practice attempt and no further working day was used; the follow-up awaits the owner |

## REQ-024

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver where the scope adds code; the documentation verifier; the workflow check; and focused tests for every tool that the scope adds, seen to run and not skip in the verbose log. | TASK-022 | met | `evidence/CHECKS.json` | the routine driver, the documentation verifier, the workflow check, the focused tests (29, 3 and 12, none skipped), the freeze and admission checks |
| 2 | The candidate's run is compared with main's recorded run by test ID and reason. A failure that main's recorded run does not show is first compared with a run of main on the upgraded Mac, and only a failure that main does not show there counts as new. | TASK-022 | met | `evidence/CHECKS.json` | compared by test ID and reason with the run of main's code (C284's driver at af00d6ce): the same two failures and three skips, nothing new; the documents step's one failure is main's head's own. Neither failure appeared only on the upgraded Mac, so no run of main there was needed |
| 3 | No check, build or test runs on the Mac between the first launch of the sequence and the freeze check after the last attempt. | TASK-014 | met | `evidence/NOTICES.json`, `evidence/LEDGER.json`, `MEASURED-ATTEMPTS.md` | no check, build or test ran between 22:19:43Z and 22:48:53Z |
| 4 | Before a long or visible run the owner is told in a message of its own what runs and for how long. The record holds the time of that message and the time at which the run started. | TASK-014 | not met | `evidence/NOTICES.json`, `evidence/CHECKS.json` | the measured run's notice is recorded; the review (about 14 minutes) started at 22:56:14Z with no notice to the owner; the checks' notice is in CHECKS.json |

## REQ-025

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | An integration record gives the lease, the merge against the exact observed head without force, its readback and the checks of the resulting main. | TASK-024 | met | `INTEGRATION.json` | lease c3247d5d; PR321 merged at a2666e4a against the head a7b8524c; read back; the resulting main's checks: main's known TRD link only |
| 2 | task.json agrees with the actual acceptance, the scope's own branch and worktrees are resolved, and the learning closeout is applied with its disposition recorded. | TASK-025 | met, with a note | `docs/workflow/tasks/C285/task.json`, `INTEGRATION.json`, `docs/workflow/tasks/C285/SESSION.md` | the branches and the four worktrees are resolved; at the closing commit 918a9517 task.json did not agree with the acceptance (done beside 26 requirements not_done, which the workflow check refused) and the learning closeout was not yet applied: both hold from the records commit eeff0725 on (disposition updated), and the correction commit after it restores the opening check's failed result |
| 3 | The closing report names what was delivered, the checks that ran, the limits and the one proposed next action. | TASK-025 | met | `docs/workflow/tasks/C285/SESSION.md` |  |

## REQ-026

| Line | Acceptance | Task | Verdict | Record | Note |
| ---: | --- | --- | --- | --- | --- |
| 1 | The plan gives an estimate for each phase, and a phase that exceeds its estimate materially is reported to the owner with the reason and the options. | TASK-001 | met | `docs/workflow/tasks/C285/PLAN.md`, `EFFORT.md` | no phase exceeded its estimate materially except the wait for the owner, which the owner chose |
| 2 | No requirement of this document is read as asking for a second run, a general benchmarking framework, a renewed review of C284 or a change of the frozen comparison. | TASK-023 | met | `REQUIREMENTS-AUDIT.md` |  |
