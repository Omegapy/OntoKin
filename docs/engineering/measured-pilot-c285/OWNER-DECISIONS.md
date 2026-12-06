# The owner's decisions of C285

TASK-011; REQ-005, REQ-007, REQ-008, REQ-013. The three questions were asked in one message, in the session, through the client's question dialog. Each is reproduced word for word below, with its options and the owner's answer. The times are those of the session record (UTC); the date is 2026-12-06 in America/Denver (11:48:57 and 11:54:09 local time).

- Asked: 2026-12-06T18:48:57Z
- Answered: 2026-12-06T18:54:09Z

The permission is dated after the requalification record ([REQUALIFICATION.md](REQUALIFICATION.md), commit `b92bc5e3` at 18:31Z). The approval of the requirements document was not the authorization (REQ-007); D2 is.

## D1. The platform (REQ-005)

Question, as asked:

> C285 platform permission (REQ-005). On practice material only, this Mac (now Darwin 27.2.0 arm64; frozen value Darwin 25.6.0 arm64) reproduced every result C284 recorded. The freeze check names the platform as the only difference. One frozen test fails, on any host: C284's analysis practice test expects 20 non-measured rows in C284's frozen ledger, which has held 22 since C284's closing review added R01 and R02. With the ledger as it was at 47eb65db, the same test passes 12 of 12 here. The failure is in C284's frozen records, not the host, and it does not touch the analysis this scope runs on its own ledger. Do you permit the platform as the one changed identity, to be entered in C284's FREEZE-CHANGES.json?

Options, as offered:

- **Permit the platform (Recommended)**: Enter Darwin 27.2.0 arm64 as permitted in FREEZE-CHANGES.json, with this decision. The frozen-test failure stays reported as it is and is not repaired in this scope.
- **Do not permit**: No measured attempt starts. The scope closes under REQ-023, with the requalification as its result and the frozen-test failure as the blocker.

The owner's answer: **Permit the platform (Recommended)**

## D2. The authorization of the measured attempts (REQ-007)

Question, as asked:

> C285 authorization (REQ-007). This covers 60 measured attempts of PILOT-PLAN.json's sequence on your subscription: claude-opus-5-5 at effort medium, the kept client 2.1.332 (SHA-256 5b8214f8…700f), and the frozen limits of a measured attempt. For a construction those are 50 tool calls, 900 s, 25,000 output tokens and 1,600,000 cache-read tokens; for the other kinds, 30 calls, 600 s, 15,000 and 1,000,000. It also covers up to 6 further launches for slots whose launch started no attempt (66 launches at most), and up to 4 practice attempts for the launch check (LP-P2 on OntoKin, WB-P2 on Blender/Python). The sequence stops at client_error, at runner_error, at a refused launch or at an interruption of the host. It resumes only by your recorded decision, and no started attempt is run again. The upper bound, which is the largest authorized exposure, is 74,104,740 counted tokens and about 11 hours. The estimate from practice is 7,949,313 counted tokens and about 29 minutes. Both are estimates, and input is not capped. Neither is a prediction, a price or a guarantee that your allowance covers the run. Do you authorize this?

Options, as offered:

- **Authorize as stated (Recommended)**: Recorded with its date and words before the launch check. The run itself still waits for a fresh usage window and your agreement to a start notice (TASK-014).
- **Do not authorize now**: No launch check and no measured attempt runs. The scope records the decision and closes, or waits for a later decision within today's box.

The owner's answer: **Authorize as stated (Recommended)**

## D3. The adoption of FOLLOW-UPS.md (REQ-008)

Question, as asked:

> C285 follow-ups (REQ-008). FOLLOW-UPS.md (commit 035b2c3e) records, for each outcome of the frozen rule, the rule's own words and LR's proposed follow-up. It differs from the rule in two places. For outcome 5 with Blender/Python cheaper, the rule says the result justifies a larger study (at least 73 attempts per route), and LR proposes the interface repair and a second measurement instead. For outcome 6, the rule says no larger study of efficiency is justified, and LR's row says the larger study is worth running if the analysis holds. Adopting the record changes no word of the rule and starts no follow-up in this scope. Do you adopt it?

Options, as offered:

- **Adopt as written**: All six rows as LR proposes them, including the repair and second measurement in place of the larger study after outcome 5 with Blender/Python cheaper.
- **Adopt; follow the rule**: Adopt, but rows 1 and 2 take the rule's follow-up: a larger study after outcome 5 with Blender/Python cheaper, and none after outcome 6.
- **Do not adopt**: No record is adopted. REQ-008 is then unmet, and no measured attempt starts.

The owner's answer: **Adopt as written**
## What the decisions put on record

- **D1** permits one changed identity, the platform, now `Darwin 27.2.0 arm64` (frozen `Darwin 25.6.0 arm64`). It is
  entered as the one entry of C284's `FREEZE-CHANGES.json`, with this decision. C284-FREEZE-2 and C284-ADMISSION-2
  stay as they are. The frozen analysis test's failure (REQUALIFICATION.md, Q4 and Q5) stays reported as it is and is
  not repaired in this scope.
- **D2** authorizes, on the owner's subscription:
  - the 60 measured attempts of `PILOT-PLAN.json`'s sequence, in its order (sequence SHA-256
    `add996e2dad777c3ddafcea6eed89ad1d5c675107a8a8e21dcd2d7765dcc7c88`);
  - the model `claude-opus-5-5` at effort `medium`;
  - the kept client 2.1.332 (SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`,
    [evidence/CLIENT.json](evidence/CLIENT.json));
  - the frozen limits of a measured attempt: a construction 50 tool calls, 900 s, 25,000 output tokens and
    1,600,000 cache-read tokens; every other kind 30 tool calls, 600 s, 15,000 and 1,000,000;
  - 6 further launches for slots whose launch started no attempt, so 66 measured launches at most;
  - 4 practice attempts at most for the launch check, on LP-P2 (OntoKin) and WB-P2 (Blender/Python);
  - the rule for a stopped sequence (REQ-013): it stops at `client_error`, at `runner_error`, at a refused launch and
    at an interruption of the host, resumes only by the owner's recorded decision at the first slot that has not
    started, and runs no started attempt again.

  The plan's upper bound, 74,104,740 counted tokens and about 11 hours (39,708 s), is the largest authorized
  exposure. Its estimate from the practice is 7,949,313 counted tokens and about 29 minutes (1,743 s). Both are
  estimates; input is not capped; neither is a prediction, a price or a guarantee that the subscription's allowance
  covers the run. No figure in money is stated. No API key is read or used, and nothing is billed per token. The run
  still waits for a fresh usage window, the launch check and the owner's agreement to a notice of the start (TASK-013,
  TASK-014).
- **D3** adopts [FOLLOW-UPS.md](FOLLOW-UPS.md) as written: every row as LR proposes it, including the two rows that
  differ from the rule (outcome 5 with the Blender/Python route cheaper, and outcome 6). No row was changed. The rule's
  words stand unchanged, and no follow-up starts in this scope.
