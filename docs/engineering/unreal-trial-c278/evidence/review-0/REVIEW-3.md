# C278 review 0, round 3: re-review of the answers to round 2

## Reviewer identity as launched

- **Who.** The same subagent as rounds 1 and 2, under the C278 Director's Claude Code session
  (owner token `c278-05a668fb02fb`). The coordinator's message continued it in the same context.
  My environment reports the model `claude-opus-5-5`. No settings were supplied.
- **Independence.** This round is not fresh: it starts from the context and findings of rounds 1
  and 2. I wrote none of the candidate's files except the review records committed in it.

## Inspected candidate

- **The candidate.** `14d2a98eb7190ef4b137c1ec65acc5efc1c501e0`, parent `64d49d74`, committed at
  03:35:31Z. It is the head of `work/c278-opening` and of `origin/work/c278-opening`.
- **The review worktree** is on `work/c278-review` at that commit, clean except for the ignored
  `.venv/` and `build/`.
- **Main** is still at `209d56bb676fe78d691939b6ca98c25cb2432321`.
- **Unchanged since `64d49d74`:** the shared record, `DECISION.md` and both TRDs.
- **`REVIEW-2.md`** is committed in the candidate.
- **The work branch, for comparison only.** `origin/work/c278-unreal-trial` is at `0ea528d7`, a
  records-only commit to `INTEGRATION.json` on top of `72b78c20`. I read it with `git show`,
  `git ls-tree`, `git diff` and `git archive`.

## Context actually received

- The coordinator's round 3 message. It named the points to check and allowed one new file and a
  reply of about 120 words.
- The context of rounds 1 and 2.

## What I ran

The executor was the review worktree's `.venv/bin/python -B` (CPython 3.12.13) on macOS arm64.

| Command | Outcome |
| --- | --- |
| `checks/verify_req002_record.py` | Exit 0. Counts: 11 in this TRD, 15 in the sibling only, 1 in `DECISION.md`, 1 section name, 0 missing. Control 1 `True`. Control 2 executes 28 alterations and catches 28 |
| `tools/chat_workflow.py check` | Exit 0, 22 tasks |
| `verify_reorganization.py` | Exit 0: status `passed`, `failures: []` |
| `git diff --name-only 209d56bb 14d2a98e` against `ontokin/`, `tools/`, `tests/`, `examples/`, `pyproject.toml`, STATUS and CURRENT | No path |
| `git ls-tree origin/work/c278-unreal-trial … evidence/OUTPUTS.json` | Present: blob `aede3050`, added in `72b78c20` |
| `tools/chat_workflow.py check` on `git archive` exports in a temporary scratch directory, deleted afterwards | Passes at `72b78c20`, at `0ea528d7` and at `14d2a98e` |
| `git diff --stat 95892ba5 209d56bb` over GOAL, ROLE, PROTOCOL, AGENTS, CLAUDE, LOCAL-START-HERE and the registry | No change |
| `git remote -v` (protocol only) | SSH, as `SESSION.md` now says |
| A privacy search of the added lines, and of the work branch's `OUTPUTS.json` | No email address, home-directory path or account name |

## Verdicts

- **REQ-001: accepted on its acceptance lines.**
  - Lines 1 and 3 to 6 are met, as in round 2.
  - Line 2, the startup report, cannot be verified from the repository. There is no finding.
  - Nothing new asks the owner to approve the download or the installation.
- **REQ-002: accepted.**
  - All five acceptance lines are met.
  - The record and its sources are unchanged.
  - All 28 quotations are found. The revised script now searches RH2's heading "Installation
    approval to record" like any quotation, and finds it in this TRD.

## Status of earlier findings

| Finding | Status |
| --- | --- |
| N1: control 2 credits two quotations it never alters | **Closed.** The credit (`continue`) is removed. Only "Captured user intent", the name of the TRD's own section, is set apart, and it is still altered by control 2. The control prints how many alterations it executed. `REQ-002-VERIFICATION.md` and the docstring describe this accurately |
| N2(a): TASK-005 | **Closed.** It is `done` again, which agrees with `SESSION.md` |
| N2(b): TASK-011 | **Closed.** `SESSION.md`, this copy of `task.json` and the work branch's `task.json` all have TASK-011 in progress, and TASK-010, TASK-012 and TASK-013 done on the work branch |
| N2(c): the workflow check | **Closed.** `SESSION.md` now records the failure at `4972db7d` to `b68af773`, its cause, and how it was missed. I confirmed that `OUTPUTS.json` is committed in `72b78c20` and that the check passes on the committed trees of `72b78c20` and `0ea528d7` |
| N2(d): stale lines in `SESSION.md` | **Closed.** The milestone, the context loaded, the tool versions and the delivery state are now current. The claim that the entry files are unchanged up to `209d56bb` holds |
| N3: times later than the commits that carry them | **Closed.** Every time in `SESSION.md` is earlier than both commits that carry it: `72b78c20` at 03:35:04Z and `14d2a98e` at 03:35:31Z. B1's 03:17Z, the TASK-008 tally (03:16Z to 03:18Z) and `owner_wait` are all no later than their records' first commit, at 03:17:54Z |
| P1: PHASE-004's statuses in this copy | **Closed.** Each note gives the work branch's status and commits, and they match its `task.json` |
| P2: TASK-008 started before TASK-006 | **Closed.** A note on TASK-008 records the departure and its basis |
| P3: why the launcher is in `/Applications` | **Closed.** `location_reason` says that the location was chosen, not forced |
| P4: the opening branch's disposition | **Closed.** It is now marked as planned, to be recorded as observed after the merge |
| P5: the contradictory sentence | **Closed.** `SESSION.md` now says what the stray folder held |
| O7 (round 1) | **Closed** together with N1 |

## New findings

### Mandatory

None.

### Optional

- **Q1. An untested claim in `location_reason`.** In `UNREAL-DEPENDENCY.json`, the clause "the
  launcher would also run from another place" is not shown by any recorded check. State it as an
  expectation, or drop it.
- **Q2. "The commit that carries this record" means different commits on the two branches.**
  `SESSION.md` has the same text on both branches. Three of its phrases fit only the work branch's
  commit `72b78c20`:
  - "the commit that carries this record adds OUTPUTS.json";
  - "Its checkpoint follows in the commit that carries this record";
  - "committed on `work/c278-unreal-trial` with this record".

  In this copy, the commit that carries the record is `14d2a98e`, which adds no `OUTPUTS.json`.
  The next checkpoint could name `72b78c20`. Neither point needs another review round.

## Accepted for integration?

**Yes.** The candidate `14d2a98e` is accepted for integration as the documentation-only opening
records (TASK-006):

- REQ-001 and REQ-002 are accepted on their acceptance lines;
- no mandatory finding is open;
- the required checks pass on the candidate;
- the diff against main touches only C278's records and its TRD.

Q1 and Q2 may be taken up later.

## What I could not check

- **The host.** I could not observe the launcher, its signature checks, the hashes, or the folders
  beside the clone. Nor could I check that B1 was reported to the owner at about 03:17Z.
- **The documentation verifier on the work branch.** `SESSION.md` says it "passed at every commit
  of both branches". I ran it only on this candidate.
- **The plan.** The text of DEC-002, DEC-003, DEC-005 and DEC-013, and the plan's entry condition
  for the download, which TASK-008's note cites.
- **GitHub.** The setting `delete_branch_on_merge`, and the live state on GitHub.
- **Round 1's limits still apply:** the startup report, RH2 itself, and the words of the
  selection.
