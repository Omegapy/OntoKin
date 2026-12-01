# C277 independent review 0, round 2: re-review of the changed parts

The same reviewer as [REVIEW.md](REVIEW.md) (one subagent of the Claude desktop application,
model `claude-opus-5-5` as the environment names it, no agent identifier shown), continuing the
same session. The only new input is the coordinator's re-review request. It names commit
`5bfb182f` and its response record, and states the same limits as before. The context is
otherwise as REVIEW.md states, the owner's private memory index included. This record does not
merge.

- **Inspected commit:** `5bfb182ffe27e64403d7794ea0799fbdbe9edf41` on `work/c277-stage2-geometry`
  (parent `1b6d7ae6`), fetched from origin and checked out detached in my worktree for the runs.
  I then returned to `work/c277-review`, where this file sits on top of `812f1b36`. Review time:
  2026-12-01, about 02:57Z to 03:10Z.
- **Read:** `git diff 1b6d7ae6 5bfb182f` in full for the approval record, the check script,
  SESSION.md, RESPONSE.md and the new OWNER-DECISIONS.md. For task.json I read every changed
  field. ASSIGNMENT.md is identical to the copy I read in the Director's worktree. The committed
  REVIEW.md is identical to mine at `812f1b36` (empty `git diff`). For the M1 facts I also read
  C278's commits `cbc29979`, `bbb4edc9` and `9aba16f4`, using `--stat` and two lines of its
  SESSION.md.
- **Runs:** scratch copies in the session's scratchpad directory, outside every checkout. No
  push, merge, download, model call or other agent. No write in the repository except this file.

## Verdict per finding

| Finding | Verdict | Evidence |
| --- | --- | --- |
| M1 (stage 1U TRD said to be committed) | **Resolved** | The sentence now reads "TRD-20261130-E9091DAD (stage 1U), which scope C278 commits with its own task record", which claims no current state. It is also true now: C278's declaration commit `cbc29979` (19:51:19 −0700) holds the stage 1U TRD with SHA-256 `aedbac11979e…ff88`, and `work/c278-unreal-trial` is on the remote at `bbb4edc9` |
| M2 (coverage narrower than stage 1U REQ-006) | **Resolved** | The paragraph now covers Unreal Engine 5.8.4, or a stable 5.8.x patch pinned under RH2's rule, "together with the components of its installation and the installer or launcher that Epic's distribution requires for it; none of these is asked for again". Other software, such as Xcode, is a technical blocker, and in-person steps stay the owner's. This matches stage 1U REQ-005 (lines 2 and 4) and REQ-006 (lines 2 and 3), and no part of the approved installation goes back to the owner |
| O1 (check skipped renamed tables and wrapped spans) | **Resolved as reported** | My two passing controls of round 1 now fail with exit 1: a renamed header with a changed row reports "row of an unlisted table", and a typographic opening quote reports a typographic quote and an odd quote count. Gaps remain: see N1 |
| O2 ("It satisfies REQ-002") | **Resolved** | Now "It is the record that REQ-002 of both approved requirements documents requires" |
| O3 (ledger lagged) | **Resolved** | TASK-001 to TASK-006 are `done` with evidence and TASK-007 is `in_progress`. `checks` lists four entries, review 0 recorded as `failed`. `next_action` names TASK-007. `shared_contracts` now says C278's task record "is to state the same when that scope writes it" |
| O4 (RH2's decisions after base) | **Resolved** | `decisions_after_base` now opens with RH2: the installation approval as RH2 reports it, and the four answers with who decided each, citing the record |
| O5 (GOAL's wording) | **Resolved** | `sources.goal_wording` and SESSION.md now state it, citing C276's OWNER-DECISIONS ("Approve as drafted") and RH2 section 7 |

## Requirements re-checked at `5bfb182f`

- **Quotations (stage 2 and 1U REQ-002 lines 2 and 3).** My own comparison script (REVIEW.md
  appendix, unchanged) gives the same result on the changed record: 13 paired spans, 12 in
  "Captured user intent" and 1 in DECISION.md. The block quote is exact, and the header and all
  four rows of the answers table and all eight rows of the design targets are exact and complete.
  Only line numbers moved, because the coverage paragraph grew by two lines.
- **Line 4 (nothing awaiting the owner).** The record now says "none of these is asked for
  again". No other sentence presents the approval or an answer as awaiting the owner. The new
  OWNER-DECISIONS.md says the approval and the four answers "are not among" the decisions asked,
  and its "Still open" list names none of them. STATUS and CURRENT are unchanged and not yet due.
- **Line 1 and the protected paths.** `DECISION.md` still differs from base only by the blank
  line and the link. `git diff --stat 95892ba5 5bfb182f -- ontokin tools tests examples
  pyproject.toml STATUS.md docs/workflow/CURRENT.json` is empty. The TRD is still
  `f6c0b5a4…7dc9`.
- **Line 5 (one record, the other scope takes it from main).** C278 holds no second record: its
  head tree has no `UNREAL-APPROVAL-AND-ANSWERS.md`, and its declaration commit lists only its
  TRD and task files. Its SESSION.md says "the download waits for" the record. Integration on its
  own, and the record reaching main before C277's first product change and before C278's
  download, are still due at TASK-007.
- **REQ-001 (stage 2).** The changes add the scope issue (#298) and the GOAL statement and alter
  no earlier verdict. Line 2 (the startup report) remains not verifiable by me.

## Checks run at `5bfb182f`

| Check | Outcome |
| --- | --- |
| `.venv/bin/python -I -B docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py` | "checked 28 quotations; 0 not found; 0 problems", exit 0 |
| The same script with a changed copy as its argument | unchanged copy: exit 0. Changed block quote: exit 1. Changed answers row: exit 1. Renamed answers header plus changed row: exit 1. Typographic opening quote: exit 1. Block quote cut after "for OntoKin": **exit 0**. Last sentence of row 2's boundary dropped: **exit 0**. Row 3 of the answers deleted: **exit 0**. Ground-clearance row deleted: **exit 0**. A quotation inserted in a "Who decided what" cell: **exit 0** |
| `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | `"status": "passed"`, `"failures": []`, 1,614 documents, 7,092 local links; exit 0 |
| `.venv/bin/python tools/chat_workflow.py check` | "Workflow structure passed (21 tasks)", exit 0 |
| Both again on `work/c277-review` with this file added (base `1b6d7ae6`, so without `5bfb182f`'s files) | verifier `"status": "passed"`, `"failures": []`, 1,612 documents, 7,089 local links; workflow check passed (21 tasks) |

## New findings

**N1 (optional).** The revised check still has gaps. Block quotes and table rows are matched as
substrings of the section rather than as whole lines, and nothing checks that RH2's tables are
reproduced complete. Cells of the record's own table are not scanned for quotations. So a cut
approval sentence, a row missing a boundary sentence, an omitted row, or a quotation added to
"Who decided what" would all pass. Five controls above show it. The committed record is exact
and complete by my own comparison, so this concerns only later edits. To close the gaps, compare
block quotes and rows with whole lines of the section, require every row of a quoted RH2 table,
and scan own-table cells for straight quotes.

**N2 (optional).** task.json's check entry and RESPONSE.md cite "four controls" on scratch
copies, but no log or changed input of those runs is kept (PROTOCOL section 5, durable evidence).
I reran equivalent controls myself, so this does not block. A short log beside the check would
let a later reader repeat them.

No new mandatory finding.

## Overall

**Accept** the opening records at `5bfb182f` for integration as a documentation-only change. M1
and M2 are resolved, and O1 to O5 are taken. The remaining lines are due at TASK-007 and stay
unverified until then. Stage 2 REQ-002 line 5 requires the record to be on main before C277's
first product change, and stage 1U REQ-002 line 5 before C278's download. Both TRDs also require
STATUS and CURRENT to carry no sentence presenting the approval or an answer as awaiting the
owner. The integrator should read these back after the merge.

## What I could not check

- The owner's words behind OWNER-DECISIONS.md: the three TASK-005 answers and their time (about
  02:58Z). They are in the Director's conversation, which I did not receive.
- The "four controls" that RESPONSE.md reports, beyond rerunning equivalents myself (N2).
- C278's records beyond the facts used for M1 and line 5. They are another scope's, outside this
  review.
- Everything listed in REVIEW.md under "What I could not check" still applies: the startup
  report, RH2's original text, the plan trackers, and the integration-time lines.
