# C278 review 0: independent review of the opening records

## Reviewer identity as launched

- A fresh subagent launched with the Agent tool by the C278 Director's Claude Code session
  (owner token `c278-05a668fb02fb`). The assignment names the general-purpose type. My own
  environment reports the model `claude-opus-5-5`. No settings were supplied. I cannot see the
  launch receipt or the type field myself.
- Role: independent reviewer under `ROLE.md` and `docs/workflow/PROTOCOL.md` section 5. I wrote
  no file of the candidate. I have no integration authority.

## Inspected candidate

- Candidate commit `6192532c26904e833b543934d0fe07460d705ff7`, the head of `work/c278-opening`. It
  is checked out in the review worktree on `work/c278-review`. I confirmed `HEAD` and a clean tree:
  only the ignored `.venv/` and `build/` were present before this file.
- Parent `11f656d9`, which merges main `209d56bb676fe78d691939b6ca98c25cb2432321` into `bbb4edc9`.
- Base `95892ba5da8017b620b0c0cee13e5984041234b7`.
- Requirements: TRD-20261130-E9091DAD, revision 3. The committed file's SHA-256 is
  `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`, as the records and the
  assignment state.

## Context actually received

- **The Director's launch prompt.** It gave:
  - the path of the assignment;
  - the review worktree, and the SHAs of the candidate, the base and main;
  - the records to review, and the REQ-001 checks to make;
  - the check of the diff's paths and the privacy check;
  - the one permitted write, and a reply of about 200 words.
- **Context the client loaded at start:**
  - the project instructions (`CLAUDE.md`, which imports `AGENTS.md`);
  - the owner's private auto-memory index for this project, which has three one-line entries.
    No verdict here uses it.
  - a `git status` snapshot of the main checkout, and the date.
- **Context I did not have.** I had no conversation history of the Director or of C277's
  session. I could not open the plan tracker: it is untracked in the owner's main checkout, which
  the assignment does not let me read.
- **Read in full or in the parts needed:**
  - the assignment. It lies uncommitted in the opening worktree and is not in the candidate.
  - `ROLE.md`, sections 4, 5 and 7 of `PROTOCOL.md`, and section 4 of OK-ENG-009;
  - these parts of the TRD: "Captured user intent", "Context and sources", REQ-001 to REQ-008,
    "Decisions" and "Assumptions";
  - every C278 record in the diff;
  - the shared record, `DECISION.md` and the diff of `docs/README.md`;
  - the lines of `STATUS.md` and the fields of `CURRENT.json` that concern C277 and C278;
  - `docs/engineering/stage2-geometry-c277/OWNER-DECISIONS.md`;
  - C277's `task.json`, its ownership at `1b6d7ae6` and on main;
  - C276's `OWNER-DECISIONS.md` at the base.

  I did not read `GOAL.md`.

## What I ran

The executor was the review worktree's `.venv/bin/python -B` (CPython 3.12.13) on macOS arm64.
All Git commands were read-only: `rev-parse`, `status`, `log`, `show`, `diff`, `ls-tree`,
`branch -v`, `reflog show`, `merge-base --is-ancestor`, and `hash-object` without `-w`.

| Command | Outcome |
| --- | --- |
| `docs/engineering/unreal-trial-c278/checks/verify_req002_record.py` | Exit 0. 12 quotations found in this TRD, 15 only in the sibling TRD, 1 in `DECISION.md`, 0 missing. Control `True` |
| `tools/chat_workflow.py check` | Exit 0: "Workflow structure passed (22 tasks)" |
| `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | Exit 0: status `passed`, `failures: []` |
| `git diff --stat 209d56bb 6192532c` | 10 files, 2,709 insertions, no deletions |
| My own quotation comparison: a temporary script in a scratch directory outside the repository, not committed | See "Quotation comparison" below |

After these runs, `git status --porcelain --ignored` showed nothing but the ignored `.venv/` and
`build/`.

## Quotation comparison (my own)

**Method.**

- I split the record into paragraphs, and read a line break inside a paragraph as one space,
  as Markdown does.
- I took as quotations:
  - every block quote;
  - every span in straight double quotes;
  - every line of a table whose lines occur in a requirements document.
- Separator rows are not counted. The record's own "Who decided what" table contains no
  quotation, so it is not counted either.
- I searched for each quotation as an exact code-point string, and so byte for byte in UTF-8.
  The places searched were:
  - the section "Captured user intent" of this TRD;
  - the same section of the sibling TRD, `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md`;
  - `DECISION.md`, the one file that the verification names.
- I also searched the record for curly quotation marks. It has none.

**Result.** The record has 28 quotations: 13 quoted spans, 1 block quote, and 14 table lines (2
headers and 12 body rows).

| Where found | Count | Which |
| --- | --- | --- |
| This TRD's "Captured user intent" | 12 | The block quote (the approval sentence), the header and row of question 1, and 9 spans, among them the heading name "Captured user intent" |
| The sibling TRD only | 15 | The rows of questions 2 to 4, the car table (header and 8 rows), and 3 spans |
| `DECISION.md` only | 1 | "This rests on RH's statement; no separate repository record of it exists." |
| Missing | 0 | None |

This agrees with the provided script and with `REQ-002-VERIFICATION.md`.

- **The record's own claim holds.** It says that every quotation after its "Source" section is
  RH2's text as the stage 2 document reproduces it. Each of those quotations does occur in the
  stage 2 TRD's "Captured user intent".
- **The approval sentence matches.** The record's block quote is identical to the approval
  sentence in this TRD's "Captured user intent".
- **Mutation control.** I changed one character in each of the 13 quotations in turn, in memory.
  Each changed quotation was then reported missing.

## Verdicts

### REQ-001: work starts in local mode, after the owner has selected the scope

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of the TRD is not that selection | **Met**, as far as the repository shows | At the base, `docs/workflow/tasks/` and the registry have no C278. The reflog shows `work/c278-unreal-trial` created from `origin/main` at 02:46:55Z on 2026-12-01; the declaration commit followed at 02:51:19Z. C278's `REQUIREMENTS.md` records the selection at 02:35Z, and C277's `REQUIREMENTS.md` corroborates it. `REQUIREMENTS.md` keeps the approval of the TRD, the approval of the plan and the selection apart. See O6 on the C278 label in C277's commit of 02:41Z |
| The startup report, given before the first change, names the branch, local head, remote head (`git ls-remote --heads origin`), tracked changes, untracked work, worktrees, work branches and lease | **Not verifiable** from the repository | `SESSION.md` says that the report was given before the first change, and its "Source" and "Coordination" sections record most of these items. The report itself is not in the repository. No finding |
| The identifier is chosen after that reconciliation, is unused in `docs/workflow/tasks/`, the registry, the branches and the remote, and differs from stage 2's | **Met**, with the note in O6 | There is no C278 directory, registry entry or tracked Markdown or JSON mention at the base. No branch with c278 in its name existed before 02:46:55Z, and C277 observed a single remote head, main, at about 02:36Z. The label is distinct from C277 |
| The task record names execution mode `local`, names `95892ba5…` as the revision RH2 reviewed, and lists the decisions after that revision on which it relies | **Not met yet**: the mode and the revision are met, the list needs M1 | `task.json` has `execution_mode: "local"` and `sources.reviewed_base`, and its `base_observation` says "the revision that RH2 reviewed". `REQUIREMENTS.md` "Base" and `SESSION.md` agree. `sources.decisions_after_base` has six entries, but it cites a superseded version of the REQ-002 record (M1), includes a record from before the base (O1), and omits the relayed answer on the second copy (O2) |
| Neither at the selection nor later is the owner asked to approve the download or the installation again | **Met** | No C278 record asks for it. `REQUIREMENTS.md` says that the instruction does not renew the approval, which "is not asked for again", and its list of the owner's open decisions excludes it. The owner's part in TASK-008 is the in-person steps only (sign-in and agreements, REQ-006) |
| GOAL's wording is treated as approved, as C276's owner-decisions record states, and nothing is reopened | **Met** | `REQUIREMENTS.md` "Base", and the last entry of `decisions_after_base` |

### REQ-002: one dated record holds the owner's Unreal approval and the reaffirmed four answers

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| One new dated file; `DECISION.md` keeps its text, and a link is the only change in it | **Met** | The record is new since the base and is dated "2026-11-30 (America/Denver)". `git diff 95892ba5 HEAD -- DECISION.md` adds exactly two lines, the link and a blank line. `docs/README.md` gains a link sentence, which this line does not forbid |
| It quotes the approval sentence exactly, names its source with the date, says that the approval stands on that statement, and says that nothing further is asked | **Met** | The block quote is byte-identical to this TRD's quotation. The "Provenance" paragraph names the owner's statement in the conversation that requested RH2, as RH2 reports it, in a document that the owner supplied to the requirements capture on 2026-11-30. It says "The approval stands on that statement. Nothing further is asked of the owner for it" |
| It carries the four answers with RH2's decisions and boundaries, says who decided what, and keeps the car's targets as proposals | **Met** | The row of question 1 is identical to this TRD's, and rows 2 to 4 to the sibling's. "Who decided what" names the owner for the installation and for question 1 ("as RH and RH2 report") and the reviewer for questions 2 to 4 ("at the owner's delegation"). This matches REQ-002, U01, RH2's statement that the owner delegated decisions 2 to 4 "to this reviewer", the approval sentence's acceptance of the 5.8.x editor target, and DR's own table. The record also says "These targets stay proposals for an original design" |
| No sentence of the record, of STATUS or of CURRENT presents the approval or an answer as awaiting the owner | **Met** | The record says "None of the four is an open question". On main, STATUS says the approval "is settled and not asked again". Its C278 line says that the download waits for the record on main, not for the owner. CURRENT says the download "waits for the approval record on main, which is there from d9b167fa". The candidate changes neither STATUS nor CURRENT |
| One shared record: the first scope writes it and integrates it on its own as documentation only, the other takes it from main and writes no second, and it is on main before the download | **Met**, as far as the repository shows | C277 wrote the record (`1b6d7ae6`, revised in `5bfb182f`). PR300 merged it at `d9b167fa` (03:05:35Z), together with C277's opening records only, and touched no path under `ontokin/`, `tools/`, `tests/`, `examples/` or `pyproject.toml`. The record's blob is the same on main and at the candidate (`f4e90cb6…`), and its SHA-256, `18fc5a8e…`, matches `REQ-002-VERIFICATION.md`. The candidate adds no second record. TASK-008 is `not_done` and no dependency record exists. I did not inspect the host |

### Other checks in the assignment

- **Paths of the diff against main.** All 10 files lie under the C278 TRD,
  `docs/engineering/unreal-trial-c278/` and `docs/workflow/tasks/C278/`. None is under `ontokin/`,
  `tools/`, `tests/` or `examples/`, and neither `STATUS.md` nor `docs/workflow/CURRENT.json` is
  among them. From the base to the candidate, nothing under `ontokin/`, `tools/`, `tests/`,
  `examples/` or `pyproject.toml` changes either.
- **Privacy.** I searched the added lines for `@`, `/Users/`, `~/`, `/home/`, `/Volumes/`,
  `/private/`, `/var/folders` and for identifying strings. No email address, home-directory path
  or account name appears. The hits were:
  - The owner's first name, inside RH2's quotations in the TRD and in the check script's constant.
    REQ-002 requires these quotations verbatim, and they are already on main in the shared record
    and the sibling TRD.
  - `/Users/Shared/Epic Games` and `/Users/Shared/UnrealEngine`. These are the system's shared
    directory, not a home directory. The per-user directories are written as "the user's Library".
  - The public repository identifier in GitHub URLs.

  Commit metadata is not committed text, and this review does not reproduce it.

## Findings

### Mandatory

- **M1. `task.json` cites a superseded version of the REQ-002 record (REQ-001, line 4).**
  - **What is wrong.** `sources.decisions_after_base` cites the record "at
    1b6d7ae67d56e9e4bd33e60ed65694aee54a9803". That version is blob `2be23aa8`. The record on main
    and in the candidate is blob `f4e90cb6`: it was revised in `5bfb182f` after C277's review and
    has been on main since `d9b167fa`.
  - **Why it matters.** The two versions differ in what the approval covers. The earlier one says
    that the approval covers "Unreal Engine 5.8.4 and the 5.8.x editor target" and "does not cover
    other software". The later one adds a different stable 5.8.x patch, the installation
    components and "the installer or launcher that Epic's distribution requires". The scope's next
    action, TASK-008, downloads the Epic Games Launcher under the later text.
  - **Fix.** Cite the version relied on: blob `f4e90cb6`, SHA-256 `18fc5a8e…`, revised in
    `5bfb182f`, on main since `d9b167fa`. `REQ-002-VERIFICATION.md` already does.
- **M2. No C278 record names the candidate's own branch.**
  - **What is wrong.** `task.json` (`branch`), `PLAN.md`, `SESSION.md` and `INTEGRATION.json`
    name only `work/c278-unreal-trial`. The reflog shows that `work/c278-opening` was created
    from `bbb4edc9` at 03:10:35Z and that main `209d56bb` was merged into it at `11f656d9`. The
    remote holds both C278 branches. Since `bbb4edc9`, both branches change `task.json`,
    `SESSION.md` and `REQUIREMENTS.md`.
  - **Rules.** OK-ENG-009 section 4: "Additional active branches require a recorded owner,
    distinct scope, dependency and reason." PROTOCOL section 7 requires that every reviewable
    pull request record its exact head.
  - **Fix.** Record the following in `INTEGRATION.json` (the entry of the opening records) and in
    the task record:
    - the branch and its owner token;
    - where it starts, `bbb4edc9`, with main merged in at `11f656d9`;
    - the reason: it keeps the opening integration documentation-only while PHASE-004's inputs
      are on `work/c278-unreal-trial` (DEC-005);
    - the reconciliation that `work/c278-unreal-trial` owes main after the merge;
    - the branch's disposition after the merge.
- **M3. `SESSION.md` is stale and contradicts the candidate.** This commit edits the file, but
  it is still the checkpoint of 02:50Z.
  - **What is wrong.**
    - Under "Recovery", its current blocker is that "the record of REQ-002 is not on main yet".
    - Its next action is TASK-007, which is done.
    - It lists the documentation verifier as pending, and its review state as "not reviewed".
    - It names only the worktree and branch of the trial.

    `task.json` `next_action` and `REQ-002-VERIFICATION.md` say otherwise. Once integrated, this
    file is the scope's recovery record on main (PROTOCOL section 4: "Keep task status aligned
    with actual acceptance"; sections 7 and 8).
  - **Fix.** Bring `SESSION.md` up to the candidate's state: the head, the record on main at
    `d9b167fa`, TASK-005 done, the checks run, this review, and the next action TASK-006.
    Alternatively, mark its sections as of 02:50Z and add a dated current section.

### Optional

- **O1.** `decisions_after_base` includes C276's owner-decisions record. Its commits `729591ec`
  and `40df75c6` are ancestors of `95892ba5`, so it is at the base, not after it. Move it, or
  label it as relied on at the base.
- **O2.** C277's `OWNER-DECISIONS.md` is on main and merged into the candidate. It records that
  the question of the second copy was "Asked together with stage 1U's captures", and that "the same
  answer was relayed to scope C278 for its captures". C278's records still treat it as open:
  - `REQUIREMENTS.md` lists the place of the second copy (DEC-013) as still to be asked;
  - `owner_decisions` is empty;
  - `HOST-INSPECTION.json` says "subject to the owner's answer".

  Record the relayed answer in `owner_decisions` with its source, or state why it is still open,
  so that the owner is not asked twice.
- **O3.** `REQ-002-VERIFICATION.md` says that main `209d56bb` was read "at about 03:12Z". That
  main was merged at 03:10:40Z, and the file was committed at 03:10:48Z. The read therefore fell
  between 03:06:36Z, the commit time of `209d56bb`, and 03:10:40Z.
- **O4.** "Base" in `REQUIREMENTS.md` says that "no commit of main exists after it", and
  `base_observation` in `task.json` reads the same way. This was true only at 02:45Z: the
  candidate merges three later commits of main (`c2b8864a`, `d9b167fa`, `209d56bb`). Add "at that
  time", and note the merge.
- **O5.** TASK-005 is done, but its artifacts list only C277's files. This scope's evidence,
  `evidence/REQ-002-VERIFICATION.md` and `checks/verify_req002_record.py`, is not listed there or
  among the evidence of REQ-002.
- **O6.** C277's Director first wrote C278, its branch name and its owned paths in `8614922e` at
  02:41:07Z. That was before this session's reconciliation at about 02:45Z, which then confirmed
  the label unused. Line 3 of REQ-001 is met in substance, but `SESSION.md` says only "confirmed
  unused". Say who proposed the label and where it was confirmed.
- **O7. Weak points of `verify_req002_record.py`.** None of them changes today's result: my
  comparison agrees, and its mutation control catches a change of one character in each
  quotation.
  - The "heading name" branch can never be reached. The extracted section includes its own
    heading line, so "Captured user intent" counts as found in this TRD by matching itself.
  - Extraction sees only straight double quotes, and only tables whose header row occurs verbatim
    in a requirements document.
  - The control checks only that an altered approval sentence is absent from the TRD. It does not
    show that the extractor would report a changed quotation in the record.

## What I could not check

- The words and the time of the owner's selection instruction. They come from the C277
  Director's session record.
- The content and the timing of the startup report (REQ-001, line 2), and whether the session
  started from `LOCAL-START-HERE.md` in the owner's clone.
- RH2 itself. Only the two TRDs reproduce it, so I could check neither how faithfully they do nor
  the date of the owner's statement in the conversation that requested RH2. The record's
  2026-11-30 matches RH2's date and the date on which the owner supplied it.
- The plan tracker of PLAN-20261201-74587994, with DEC-003, DEC-005 and DEC-013, and the approved
  untracked copy of the TRD. Both lie outside my permitted reads. The committed TRD's SHA-256
  equals the stated value.
- That no download has begun on the host, which I did not inspect, and the state on GitHub of
  issue #299 and PR300 beyond the local refs.
- REQ-003 to REQ-030. I read the host inspection only for privacy and consistency, and give it no
  REQ-004 verdict.

## Overall verdict

- **REQ-002: accepted.** All five acceptance lines are met. Every one of the 28 quotations
  occurs byte for byte in a TRD's "Captured user intent" or in `DECISION.md`. The statement of who
  decided what agrees with the TRD and with the direction record.
- **REQ-001: not yet accepted.**
  - Lines 1, 3, 5 and 6 are met.
  - Line 2 cannot be verified from the repository.
  - Line 4 is met for the mode and the revision, but its list of decisions needs M1.
- **The candidate is not accepted as it stands.** Three mandatory fixes remain, M1 to M3. All
  three are small and stay within C278's own records, so a re-review of the changed lines is
  enough.
