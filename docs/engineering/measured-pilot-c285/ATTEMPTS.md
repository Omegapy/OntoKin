# The measured attempts of C285: the account and the table of slots

TASK-015 and TASK-017; REQ-012 to REQ-017. The 60 measured attempts of C284's frozen pilot, run once on 2026-12-06 by
the driver ([driver/run_sequence.py](driver/run_sequence.py)) from 22:19:43Z (the first launch) to 22:48:49Z (the last
attempt's end), in `PILOT-PLAN.json`'s order, with no stop. The ledger is [evidence/LEDGER.json](evidence/LEDGER.json);
the account, computed again from the attempts' raw records, is [evidence/ACCOUNT-MEASURED.json](evidence/ACCOUNT-MEASURED.json);
the table below is [evidence/ATTEMPTS.json](evidence/ATTEMPTS.json), written by
[records/attempts_table.py](records/attempts_table.py) from the account and the ledger.

## How the run went

- **Every slot started once.** 60 launches for 60 slots, each with `--measured`, in a new directory outside every
  checkout; no launch failed to start an attempt, so none of the 6 further launches was used. No attempt was run
  again, no repetition was added, no limit was raised, and nothing was done by hand between attempts. The sequence's
  SHA-256 matched `add996e2…7c88` before the first launch.
- **The freeze held.** The freeze check before the first launch (22:19:39Z) and after the last attempt (22:48:49Z)
  each found the 334 frozen files unchanged and no difference but the permitted platform
  ([evidence/FREEZE-CHECK-BEFORE.json](evidence/FREEZE-CHECK-BEFORE.json),
  [evidence/FREEZE-CHECK-AFTER.json](evidence/FREEZE-CHECK-AFTER.json)); the runner admitted every scored variant. The
  kept client's SHA-256 was `5b8214f8…700f` before the first launch and after the last attempt.
- **Every attempt record agrees with the authorization.** Each of the 60 names `claude-opus-5-5`, effort `medium`,
  client `2.1.332 (Claude Code)`, the measured flag, the frozen limits of its kind (a construction 50 tool calls,
  900 s, 25,000 output and 1,600,000 cache-read tokens; every other kind 30, 600 s, 15,000 and 1,000,000), the
  revision `c0b918a6` and no tracked change.
- **The account agrees with the runner.** The frozen scorer (`scorer/scorer.py`, SHA-256 `bfd009b7…5f01`) judged
  every attempt again and gave the verdicts that the runner wrote, 60 of 60; every first message has the SHA-256 that
  the manifest records for its variant's statement; every second copy agrees with its directory file by file; no
  attempt used a tool or a server besides its route's; the ledger's entries agree with the attempt records (its own
  counts are not read by the account; the review compared them and they agree). The scan of the
  scope's committed files finds no email address and no machine path or name.
- **No attempt saw another variant or an expected result.** [checks/contamination.py](checks/contamination.py)
  searched every measured attempt's files for the statements, declarations and scripted-reference rows of the other
  nine scored variants and for its own variant's declaration and reference rows
  ([evidence/CONTAMINATION.json](evidence/CONTAMINATION.json)). Nothing of another variant occurs anywhere in what a
  model received, and nothing of a declaration. In 23 attempts on the OntoKin route, what the model received holds a
  GLB SHA-256 of the attempt's own reference row (28 occurrences of 25 distinct hashes, every one a `states[n].glb_sha256` field); each
  equals the hash of a state that the attempt itself had reached, as its own record lists it, because the route
  reports the GLB hash of the state it is in after each change. That is the attempt's own result coming back to it,
  not an expected result. The script's first run, at 22:49:05Z, counted these 23 attempts as signs; reading which
  fields matched showed the cause, and the script was changed to compare each such hash with the attempt's own
  states before it was run again (22:50:08Z to 22:50:11Z, by the session record). Its record is the second run's.
- **Raw records.** The 60 measured directories and the launch check's two practice directories, with the driver's two
  logs of each launch, are archived in one deterministic archive (`c285-attempts-62.tar`, 202,240,000 bytes, SHA-256
  `ae6f1f85926d1aba6768bd2039892b3f1912ace7893314aa22edcf0ad4bc9e92`) in `OntoKin-local/c285/archive` and on the
  internal disk's `OntoKin-c285-attempt-archive`, the same in both ([evidence/ARCHIVE.json](evidence/ARCHIVE.json)).
  [evidence/OUTPUTS.json](evidence/OUTPUTS.json) lists every kept output with its size, SHA-256, command and revision.
  No binary output is tracked.

## The table of the 60 slots

Rep. is the repetition. A verdict is `n/a` where the kind has none (recovery outside the recovery kind). The usage of
M01, which ended at the tool-call limit, comes from the client's messages because no result event was written
(`usage_source` in the JSON). M01's output tokens are a lower bound, and so are its counted tokens and every total that includes them. M01 ended at the tool-call limit, and the client wrote no result event, so the runner summed the usage of its messages. In those messages the input, cache-creation and cache-read figures are exact (on the 59 attempts with a result event their sums equal the result's), but each message carries the output count at the message's start, not its final count: on those 59 attempts the summed output is 1.5 to 37 times below the result's (M22: 574 against 14,431). The client did not report M01's final output count. The frozen outputs keep the runner's figures unchanged; found by the review (F1). In the table, ≥ marks these two figures.

| Slot | Variant | Kind | Route | Rep. | Attempt | End | Correctness | Geometry | Identity | Recovery | Successful | Counted tokens | Output tokens | Cache-read tokens | Tool calls | Seconds | Reason if unsuccessful |
| ---: | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | WB-S1 | construction | OntoKin | 1 | M01 | tool_call_limit | fail | fail | pass | n/a | no | ≥ 1,618,382 | ≥ 592 | 1,547,864 | 51 | 201.75 | ended as tool_call_limit; correctness fail; geometry fail |
| 2 | WB-S1 | construction | Blender/Python | 1 | M02 | model_ended | pass | pass | pass | n/a | yes | 18,856 | 1,059 | 11,298 | 6 | 11.49 |  |
| 3 | WB-S2 | local-edit | Blender/Python | 1 | M03 | model_ended | pass | pass | pass | n/a | yes | 10,655 | 368 | 7,231 | 4 | 5.97 |  |
| 4 | WB-S2 | local-edit | OntoKin | 1 | M04 | model_ended | pass | pass | pass | n/a | yes | 167,441 | 1,654 | 148,555 | 13 | 23.43 |  |
| 5 | WB-S3 | dependent-change | OntoKin | 1 | M05 | model_ended | pass | pass | pass | n/a | yes | 100,738 | 1,491 | 86,063 | 12 | 17.78 |  |
| 6 | WB-S3 | dependent-change | Blender/Python | 1 | M06 | model_ended | pass | pass | pass | n/a | yes | 17,390 | 636 | 12,451 | 5 | 8.29 |  |
| 7 | WB-S4 | replacement | Blender/Python | 1 | M07 | model_ended | pass | pass | pass | n/a | yes | 19,026 | 689 | 13,102 | 5 | 8.59 |  |
| 8 | WB-S4 | replacement | OntoKin | 1 | M08 | model_ended | pass | pass | pass | n/a | yes | 128,525 | 1,824 | 110,134 | 13 | 21.55 |  |
| 9 | WB-S5 | recovery | OntoKin | 1 | M09 | model_ended | pass | pass | pass | pass | yes | 140,459 | 2,143 | 118,157 | 11 | 22.56 |  |
| 10 | WB-S5 | recovery | Blender/Python | 1 | M10 | model_ended | pass | pass | pass | pass | yes | 15,461 | 637 | 11,377 | 6 | 8.67 |  |
| 11 | LP-S1 | construction | Blender/Python | 1 | M11 | model_ended | pass | pass | pass | n/a | yes | 21,761 | 1,041 | 15,860 | 7 | 12.23 |  |
| 12 | LP-S1 | construction | OntoKin | 1 | M12 | model_ended | pass | pass | pass | n/a | yes | 580,142 | 8,289 | 532,333 | 23 | 96.06 |  |
| 13 | LP-S2 | local-edit | OntoKin | 1 | M13 | model_ended | pass | pass | pass | n/a | yes | 44,320 | 540 | 34,244 | 5 | 8.36 |  |
| 14 | LP-S2 | local-edit | Blender/Python | 1 | M14 | model_ended | pass | pass | pass | n/a | yes | 9,875 | 412 | 6,897 | 4 | 6.83 |  |
| 15 | LP-S3 | dependent-change | Blender/Python | 1 | M15 | model_ended | pass | pass | pass | n/a | yes | 15,207 | 501 | 11,339 | 5 | 7.95 |  |
| 16 | LP-S3 | dependent-change | OntoKin | 1 | M16 | model_ended | pass | pass | pass | n/a | yes | 98,312 | 1,868 | 81,250 | 10 | 19.06 |  |
| 17 | LP-S4 | replacement | OntoKin | 1 | M17 | model_ended | pass | pass | pass | n/a | yes | 153,561 | 2,405 | 123,085 | 12 | 59.49 |  |
| 18 | LP-S4 | replacement | Blender/Python | 1 | M18 | model_ended | pass | pass | pass | n/a | yes | 16,962 | 545 | 12,045 | 5 | 8.84 |  |
| 19 | LP-S5 | recovery | Blender/Python | 1 | M19 | model_ended | pass | pass | pass | pass | yes | 14,208 | 557 | 10,709 | 6 | 8.81 |  |
| 20 | LP-S5 | recovery | OntoKin | 1 | M20 | model_ended | pass | pass | pass | pass | yes | 112,663 | 1,518 | 96,333 | 11 | 17.95 |  |
| 21 | WB-S1 | construction | Blender/Python | 2 | M21 | model_ended | pass | pass | pass | n/a | yes | 22,747 | 1,179 | 16,765 | 7 | 13.31 |  |
| 22 | WB-S1 | construction | OntoKin | 2 | M22 | model_ended | pass | pass | pass | n/a | yes | 1,495,181 | 14,431 | 1,412,046 | 43 | 194.09 |  |
| 23 | WB-S2 | local-edit | OntoKin | 2 | M23 | model_ended | pass | pass | pass | n/a | yes | 145,218 | 1,499 | 127,024 | 12 | 18.21 |  |
| 24 | WB-S2 | local-edit | Blender/Python | 2 | M24 | model_ended | pass | pass | pass | n/a | yes | 10,672 | 379 | 7,584 | 4 | 5.41 |  |
| 25 | WB-S3 | dependent-change | Blender/Python | 2 | M25 | model_ended | pass | pass | pass | n/a | yes | 10,884 | 546 | 7,613 | 4 | 7.05 |  |
| 26 | WB-S3 | dependent-change | OntoKin | 2 | M26 | model_ended | pass | pass | pass | n/a | yes | 96,663 | 1,987 | 78,758 | 9 | 22.19 |  |
| 27 | WB-S4 | replacement | OntoKin | 2 | M27 | model_ended | pass | pass | pass | n/a | yes | 147,847 | 1,951 | 129,041 | 14 | 22.91 |  |
| 28 | WB-S4 | replacement | Blender/Python | 2 | M28 | model_ended | pass | pass | pass | n/a | yes | 19,005 | 671 | 13,496 | 5 | 8.42 |  |
| 29 | WB-S5 | recovery | Blender/Python | 2 | M29 | model_ended | pass | pass | pass | pass | yes | 15,425 | 618 | 11,738 | 6 | 9.67 |  |
| 30 | WB-S5 | recovery | OntoKin | 2 | M30 | model_ended | pass | pass | pass | pass | yes | 108,356 | 1,485 | 94,053 | 12 | 18.18 |  |
| 31 | LP-S1 | construction | OntoKin | 2 | M31 | model_ended | pass | pass | pass | n/a | yes | 1,032,331 | 9,093 | 968,334 | 37 | 126.87 |  |
| 32 | LP-S1 | construction | Blender/Python | 2 | M32 | model_ended | pass | pass | pass | n/a | yes | 17,980 | 960 | 12,792 | 6 | 10.86 |  |
| 33 | LP-S2 | local-edit | Blender/Python | 2 | M33 | model_ended | pass | pass | pass | n/a | yes | 9,888 | 408 | 7,238 | 4 | 5.49 |  |
| 34 | LP-S2 | local-edit | OntoKin | 2 | M34 | model_ended | pass | pass | pass | n/a | yes | 93,414 | 1,242 | 78,384 | 10 | 16.11 |  |
| 35 | LP-S3 | dependent-change | OntoKin | 2 | M35 | model_ended | pass | pass | pass | n/a | yes | 107,895 | 2,024 | 90,342 | 10 | 21.44 |  |
| 36 | LP-S3 | dependent-change | Blender/Python | 2 | M36 | model_ended | pass | pass | pass | n/a | yes | 15,226 | 522 | 11,692 | 5 | 7.3 |  |
| 37 | LP-S4 | replacement | Blender/Python | 2 | M37 | model_ended | pass | pass | pass | n/a | yes | 16,914 | 532 | 12,389 | 5 | 9.33 |  |
| 38 | LP-S4 | replacement | OntoKin | 2 | M38 | model_ended | pass | pass | pass | n/a | yes | 131,978 | 2,382 | 105,205 | 11 | 60.86 |  |
| 39 | LP-S5 | recovery | OntoKin | 2 | M39 | model_ended | pass | pass | pass | pass | yes | 126,007 | 1,539 | 109,079 | 11 | 19.01 |  |
| 40 | LP-S5 | recovery | Blender/Python | 2 | M40 | model_ended | pass | pass | pass | pass | yes | 14,211 | 554 | 11,067 | 6 | 8.29 |  |
| 41 | WB-S1 | construction | OntoKin | 3 | M41 | model_ended | pass | pass | pass | n/a | yes | 759,810 | 7,622 | 706,896 | 31 | 113.33 |  |
| 42 | WB-S1 | construction | Blender/Python | 3 | M42 | model_ended | pass | pass | pass | n/a | yes | 18,934 | 1,152 | 13,157 | 6 | 12.57 |  |
| 43 | WB-S2 | local-edit | Blender/Python | 3 | M43 | model_ended | pass | pass | pass | n/a | yes | 10,639 | 352 | 7,580 | 4 | 5.75 |  |
| 44 | WB-S2 | local-edit | OntoKin | 3 | M44 | model_ended | pass | pass | pass | n/a | yes | 35,330 | 551 | 29,532 | 6 | 7.57 |  |
| 45 | WB-S3 | dependent-change | OntoKin | 3 | M45 | model_ended | pass | pass | pass | n/a | yes | 96,251 | 1,877 | 78,583 | 9 | 19.96 |  |
| 46 | WB-S3 | dependent-change | Blender/Python | 3 | M46 | model_ended | pass | pass | pass | n/a | yes | 10,915 | 551 | 7,615 | 4 | 7.59 |  |
| 47 | WB-S4 | replacement | Blender/Python | 3 | M47 | model_ended | pass | pass | pass | n/a | yes | 19,001 | 688 | 13,499 | 5 | 9.17 |  |
| 48 | WB-S4 | replacement | OntoKin | 3 | M48 | model_ended | pass | pass | pass | n/a | yes | 143,532 | 1,693 | 123,385 | 12 | 20.38 |  |
| 49 | WB-S5 | recovery | OntoKin | 3 | M49 | model_ended | pass | pass | pass | pass | yes | 97,357 | 1,365 | 82,830 | 10 | 18.35 |  |
| 50 | WB-S5 | recovery | Blender/Python | 3 | M50 | model_ended | pass | pass | pass | pass | yes | 15,426 | 619 | 11,737 | 6 | 9.31 |  |
| 51 | LP-S1 | construction | Blender/Python | 3 | M51 | model_ended | pass | pass | pass | n/a | yes | 21,725 | 1,055 | 16,355 | 7 | 12.02 |  |
| 52 | LP-S1 | construction | OntoKin | 3 | M52 | model_ended | pass | pass | pass | n/a | yes | 760,766 | 9,924 | 701,310 | 27 | 107.36 |  |
| 53 | LP-S2 | local-edit | OntoKin | 3 | M53 | model_ended | pass | pass | pass | n/a | yes | 74,201 | 986 | 60,364 | 9 | 11.77 |  |
| 54 | LP-S2 | local-edit | Blender/Python | 3 | M54 | model_ended | pass | pass | pass | n/a | yes | 9,849 | 386 | 7,240 | 4 | 5.9 |  |
| 55 | LP-S3 | dependent-change | Blender/Python | 3 | M55 | model_ended | pass | pass | pass | n/a | yes | 9,984 | 456 | 7,276 | 4 | 6.57 |  |
| 56 | LP-S3 | dependent-change | OntoKin | 3 | M56 | model_ended | pass | pass | pass | n/a | yes | 116,305 | 1,479 | 99,309 | 12 | 17.68 |  |
| 57 | LP-S4 | replacement | OntoKin | 3 | M57 | model_ended | pass | pass | pass | n/a | yes | 223,348 | 3,297 | 185,381 | 17 | 73.26 |  |
| 58 | LP-S4 | replacement | Blender/Python | 3 | M58 | model_ended | pass | pass | pass | n/a | yes | 27,734 | 730 | 21,962 | 7 | 13.26 |  |
| 59 | LP-S5 | recovery | Blender/Python | 3 | M59 | model_ended | pass | pass | pass | pass | yes | 14,226 | 585 | 11,058 | 6 | 9.32 |  |
| 60 | LP-S5 | recovery | OntoKin | 3 | M60 | model_ended | pass | pass | pass | pass | yes | 122,685 | 1,648 | 106,409 | 12 | 21.87 |  |

| Group | Slots | Started | Successful | Ends |
| --- | ---: | ---: | ---: | --- |
| route: Blender/Python | 30 | 30 | 30 | model_ended 30 |
| route: OntoKin | 30 | 30 | 29 | model_ended 29, tool_call_limit 1 |
| kind: construction | 12 | 12 | 11 | model_ended 11, tool_call_limit 1 |
| kind: dependent-change | 12 | 12 | 12 | model_ended 12 |
| kind: local-edit | 12 | 12 | 12 | model_ended 12 |
| kind: recovery | 12 | 12 | 12 | model_ended 12 |
| kind: replacement | 12 | 12 | 12 | model_ended 12 |
| assembly: lamp-post | 30 | 30 | 30 | model_ended 30 |
| assembly: workbench | 30 | 30 | 29 | model_ended 29, tool_call_limit 1 |

## The one unsuccessful attempt

**M01** (slot 1, WB-S1, the workbench's construction, OntoKin route, repetition 1) ended at the tool-call limit of
50, at its 51st call, after 201.75 s, with 16 accepted states. Its last state fails correctness and geometry: one part,
`rail_back`, stands 540 mm from its place (the scorer's findings). Of its 51 calls, 21 were `inspect` (3 of them
errors), 8 `edit`, 7 `instantiate`, 5 `help`, 3 `preview`, 2 `discover`, 2 `replace` and one each of `card`, `state`
and `artifact`. The other two OntoKin attempts on WB-S1 (M22, M41) succeeded, at 1,495,181 and 759,810 counted
tokens. The reviewer's reading of M01 is in the review record.
