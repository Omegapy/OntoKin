# C277 independent review 0: the opening records

Reviewer: one subagent of the Claude desktop application, started by the C277 Director as the
assignment describes (agent type `general-purpose` according to that assignment; I cannot see
the type myself), model `claude-opus-5-5` as the environment names it, no agent identifier shown.
Role: Reviewer under `ROLE.md`. I wrote no file of the candidate. This record does not merge.

- **Inspected commit:** `1b6d7ae67d56e9e4bd33e60ed65694aee54a9803` (`work/c277-stage2-geometry`),
  made of `8614922e` (declaration) and `1b6d7ae6` (the approval record) on base main
  `95892ba5da8017b620b0c0cee13e5984041234b7`. I checked it out as `work/c277-review` in
  `../OntoKin-worktrees/c277-review`, with its own `.venv` (Python 3.12.13). Review time:
  2026-12-01, about 02:35Z to 02:55Z.
- **Context I actually received:** a fresh conversation with no history of the Director; the
  Director's prompt, which pointed to the assignment
  `../OntoKin-worktrees/c277/docs/engineering/stage2-geometry-c277/evidence/review-0/ASSIGNMENT.md`
  (an uncommitted file in the Director's worktree; I read it and changed nothing there) and said
  that no conclusion was given to confirm. The application also gave me the project instruction
  files `CLAUDE.md` and `AGENTS.md` of the owner's main checkout, the owner's private memory index
  (three entries; I opened none of the memory files they name, and none bore on this review), a
  `git status` snapshot of the main checkout, and the session's skill list (no skill invoked).
  This review is therefore fresh in conversation history but not free of private memory.
- **Read:** the record `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` in
  full; `git diff 95892ba5 1b6d7ae6` of `DECISION.md` and `docs/README.md`;
  `docs/workflow/tasks/C277/` (REQUIREMENTS.md, PLAN.md and SESSION.md in full; task.json's
  identity, sources, ownership, time box and TASK-001 to TASK-007);
  `docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py`; the stage 2 TRD's
  frontmatter, "Captured user intent", "Context and sources", scopes, REQ-001 to REQ-008 and
  REQ-039; the stage 1U TRD, read-only from the main checkout, lines 1 to 125 and REQ-001 to
  REQ-006. I did not read the two plan trackers, which the assignment does not list as allowed
  reads.
- **Writes:** this file only, on `work/c277-review`. Comparison script and control copies in the
  session's scratchpad directory, outside every checkout (not durable; the script is reproduced
  below). No push, merge, download, installation, model call or other agent.

## Verdicts

| Requirement | Verdict |
| --- | --- |
| Stage 2 REQ-001 | **Met** as far as the repository shows; acceptance line 2 (the startup report) is **not verifiable** by me |
| Stage 2 REQ-002 | **Not yet met.** Lines 1 to 3 are met and the record's part of line 4 is met; M1 and M2 must be resolved; the integration parts of line 5 and the STATUS/CURRENT part of line 4 are not yet due |
| Stage 1U REQ-002 | **Not yet met**, for the same reasons; M2 bears on this document most directly |

### Stage 2 REQ-001

| Acceptance line | Verdict and evidence |
| --- | --- |
| 1. No task record, branch or worktree before the owner's selection; TRD approval is not the selection | **Met** as far as observable. At `95892ba5` no `docs/workflow/tasks/C277` exists and `git grep C277` over `*.md`/`*.json` finds nothing. The main checkout's reflog shows `work/c277-stage2-geometry` "Created from origin/main" at 2026-11-30 19:37:26 −0700 (02:37:26Z), after the owner's instruction that task.json places at about 02:35Z. REQUIREMENTS.md names the "execute:" instruction, not the TRD approval, as the selection (DEC-003). The instruction itself is in the Director's conversation, which I did not see |
| 2. Startup report before the first change, naming the listed items | **Not verifiable.** The report was a reply in the Director's conversation; the repository holds only SESSION.md's statement that TASK-001 was done and its remote observation (`git ls-remote --heads origin`, about 02:36Z) |
| 3. Identifier chosen after reconciliation and unused in tasks, registry, branches, remote | **Met.** Unused at base as above; the registry holds no task list (`task_root` only); the branch was made after the recorded remote observation; today the remote holds only `main` and `work/c277-stage2-geometry` |
| 4. Mode `local`, `95892ba5…` as RH2's base, decisions after it listed | **Met.** task.json `execution_mode: "local"`, `sources.reviewed_base`, `sources.decisions_after_base` (four entries); REQUIREMENTS.md "Base". See O4 |
| 5. GOAL's wording treated as approved; nothing reopened | **Met** as far as the records show: no C277 record reopens it or asks about it. See O5 |

### Stage 2 REQ-002 (the stage 1U lines are the same except where noted)

| Acceptance line | Verdict and evidence |
| --- | --- |
| 1. One new dated file; DECISION.md keeps its text, only a link added | **Met.** One new file headed "Date: **2026-11-30**". `git diff 95892ba5 1b6d7ae6 -- docs/engineering/direction-20261130/DECISION.md` adds one blank separator line and the one link line after the "Who decided what" table, and removes nothing |
| 2. Approval sentence exact; provenance with date; stands on it; nothing further asked | **Met in its wording** (record lines 29 to 38): the block quote equals TRD line 52 byte for byte; the provenance sentence follows the acceptance line ("the requirements capture" for "this capture") and adds that it is RH2's report, not a transcript. M2 qualifies it |
| 3. Four answers with decision and boundary; who decided what; eight design targets as proposals | **Met.** The four rows and the eight rows equal the TRD's (below). The table "Who decided what" gives the owner for the installation and question 1 and the reviewer, at the owner's delegation, for questions 2 to 4, with RH2's sentence on the delegation; line 88 keeps the targets as proposals |
| 4. No sentence of the record, STATUS or CURRENT presents the approval or an answer as awaiting the owner | **Record: met** (I read every sentence; lines 37 to 38 and 61 say the opposite). **STATUS and CURRENT: not yet verifiable**: the integrator writes them later; at the candidate they are unchanged from base and contain no such sentence |
| 5. Shared; first scope writes it, integrated on its own as documentation-only; the other takes it from main; on main before the first product change (1U: before the engine download) | **Partly met, rest not yet due.** C277 started first: its declaration commit is 02:41:07Z, and `work/c278-unreal-trial` was created at 02:46:55Z (reflog), after the candidate, at `95892ba5` with no commit of its own. The candidate changes nothing under `ontokin/`, `tools/`, `tests/`, `examples/`, `pyproject.toml`, `STATUS.md` or `CURRENT.json` (empty `git diff --stat`). Integration on its own and the "before" condition can only be shown at TASK-007 |

## My own quotation comparison

I wrote a separate script (below) that pairs straight double quotes over the whole record as one
character stream, so wrapped spans are kept and an unpaired quote would be reported; compares
each span with the TRD's "Captured user intent" (TRD lines 22 to 138) after collapsing whitespace,
and byte for byte for spans on one line; checks every block quote and table line as an exact
line of that section; and checks the converse, that every row of RH2's two tables in that section
appears in the record.

Result: all quotes paired; 13 spans. Twelve occur in "Captured user intent" (nine byte for byte
on one line; three wrap across a record line break and equal the TRD text once the break is read
as a space). The thirteenth, "This rests on RH's statement; no separate repository record of it
exists.", is introduced as the direction record's and occurs in `DECISION.md` line 25. The block
quote is an exact line of the section. The header and the four rows of the answers table and the
header and the eight rows of the design targets are exact lines of the section, and conversely
all of them appear in the record: nothing is left out. The rows of "Who decided what" are the
record's own words, not quotations. I also read the record's paraphrases (lines 18 to 25, 34 to
38, 42 to 45, 61 to 62, 88 to 89) against the TRD and found none that changes RH2's meaning,
except the coverage sentence of M2.

## Other checks

| Check | Outcome |
| --- | --- |
| `shasum -a 256` of the TRD in the candidate, of its blob in `8614922e`, and of the owner's untracked copy; `cmp` with that copy | all `f6c0b5a47d7a4fa8dc1a8576ff31cb44d64f537b80470c739987e9edb86b7dc9`; identical |
| `shasum -a 256` of the stage 1U TRD (main checkout) | `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`, as the assignment states |
| `git diff --name-only 95892ba5 8614922e` | the TRD and the four files of `docs/workflow/tasks/C277/`; no STATUS, CURRENT, `ontokin/`, `tools/`, `tests/` or `examples/` path |
| `git diff --name-only 8614922e 1b6d7ae6` | the record, DECISION.md, docs/README.md, the check script |
| `.venv/bin/python -I -B docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py` | "checked 28 quotations; 0 not found", exit 0 |
| The same script on scratch copies with one change each | block quote changed: exit 1; a table row changed: exit 1; header of the answers table renamed and row 2 changed: "checked 23 quotations; 0 not found", exit 0; one opening quote made typographic: "checked 26 quotations; 0 not found", exit 0 (see O1) |
| `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | `"status": "passed"`, `"failures": []`, exit 0, both before this file was written (1,610 documents, 7,088 local links) and after (1,611 documents, 7,088 local links) |
| `.venv/bin/python tools/chat_workflow.py check` | "Workflow structure passed (21 tasks)", exit 0 (before and after) |
| `git log --all -- TRDs/trd_stage-1u-…`, `git branch -a`, `git worktree list`, `git ls-remote --heads origin` | no commit on any ref holds the stage 1U TRD; `work/c278-unreal-trial` exists locally since 02:46:55Z with no own commit, and not on the remote |

## Findings

**M1 (mandatory).** Record line 8 describes the stage 1U document as "committed on that scope's
branch". At the candidate, and still at 02:50Z, no commit on any ref holds it, and C278's branch
did not exist when the record was written. The record is meant to reach main before that scope's
records, so main would carry an untrue present-tense statement (stage 2 REQ-039: records describe
results within their limits; AGENTS: expose stale results). Resolve it by rewording (for example
"not yet in the repository; that scope commits it on its own branch"), or show at integration,
by reading back `work/c278-unreal-trial`, that the document is committed there with the
SHA-256 `aedbac11…`.

**M2 (mandatory).** Record lines 42 to 45: "The approval covers Unreal Engine 5.8.4 and the 5.8.x
editor target. It does not cover other software: a need for software that it does not name, such
as Xcode, is a technical blocker that goes to the owner". The stage 1U document, which this record
must also satisfy, says the recorded approval covers "Unreal Engine 5.8.x, the components of its
installation and the installer or launcher that Epic's distribution requires for it; none of these
is asked for again" (its REQ-006, third acceptance line; also REQ-005, second line). Its REQ-005
makes this record the one that C278 cites instead of asking. The approval sentence names no
installer or launcher. By the record's own rule, the launcher that Epic's route requires would be
"software that it does not name" and would go to the owner: the renewed question that RH2 ("Do
not ask Alex again…") and REQ-002 ("nothing further is asked of the owner for it") exclude.
Resolve it by stating the coverage as that line does: Unreal Engine 5.8.4, or a recorded stable
5.8.x patch under RH2's rule, with the components of its installation and the installer or
launcher that Epic's distribution requires. Other software, such as Xcode, is not installed under
the approval, and a need for it is reported as a technical blocker.

**O1 (optional).** The committed check is weaker as a guard than its commit message ("compares
every quotation") suggests. A table is checked only if its header row occurs in the TRD, so
changing a header silently exempts its rows. A span that would contain a line break is skipped
without a report, and a typographic quote can shift the pairing into such a span. The controls
above show both cases passing. The committed record is correct by my own comparison, so this
concerns only later edits. Make the script fail on a span it skips and on any table that is
neither checked nor listed as the record's own.

**O2 (optional).** Line 6, "It satisfies REQ-002 of both approved requirements documents", claims
the result before the integration parts of REQ-002 are met. "It is the record that REQ-002 of
both … requires" would stay true.

**O3 (optional).** The ledger and the checkpoint lag the candidate. task.json shows TASK-001,
TASK-002 and TASK-004 `not_done` and `checks: []`, though SESSION.md records them as complete and
lists the checks run. `next_action` in both still names TASK-006, which `1b6d7ae6` carried out.
`ownership.shared_contracts` says "(both task records state this)", though no C278 task record
exists yet. Update them at the next checkpoint.

**O4 (optional).** `sources.decisions_after_base` lists the owner's approvals and instruction but
not RH2's own decisions, which were made after `95892ba5` (RH2 reviewed it) and on which the
scope relies: the installation approval as RH2 reports it and the reaffirmed answers 2 to 4. They
reach the ledger only through the TRD entry. Naming them, or the record, would make the line
self-contained.

**O5 (optional).** No C277 record states that the reconciliation treated GOAL's wording as
approved. One sentence in SESSION.md or REQUIREMENTS.md would make REQ-001 line 5 checkable from
the repository rather than only by the absence of any reopening.

## What I could not check, and why

- The owner's words: the "execute:" instruction, the approvals of the TRDs and plans, and the
  startup report (REQ-001 line 2). They are in the Director's conversation, which I did not
  receive. I did not read session transcripts, which the assignment does not list as allowed
  reads.
- RH2 itself. It is not a repository file, so my comparison establishes agreement with the
  approved TRD's reproduction of RH2, not with RH2's original text.
- The plan trackers PLAN-20261201-1DEE3381 and PLAN-20261201-74587994 and the decisions the task
  record cites from them (DEC-003, DEC-018, DEC-006). They are not allowed reads under the
  assignment.
- The parts of REQ-002 that fall due later: integration on its own, the record on main before
  the first product change (1U: before the download), and the final STATUS and CURRENT.
- The remote state at the moment the identifier was chosen. I observed it only now, and the
  earlier observation rests on the task record.

## Appendix: the comparison script as run

Run as `.venv/bin/python -I myquotes.py RECORD TRD DECISION` from the worktree root.

```python
import sys, re
rec_path, trd_path, dec_path = sys.argv[1:4]
rec = open(rec_path, encoding="utf-8").read()
trd = open(trd_path, encoding="utf-8").read()
dec = open(dec_path, encoding="utf-8").read()
lines = trd.split("\n")
s = lines.index("## Captured user intent")
e = next(i for i in range(s+1, len(lines)) if lines[i].startswith("## "))
cui = "\n".join(lines[s:e])
print("CUI section lines", s+1, "to", e)
norm = lambda t: re.sub(r"\s+", " ", t).strip()
cui_n = norm(cui)
spans = []
state = None; buf = []; line = 1
for ch in rec:
    if ch == "\n": line += 1
    if ch == '"':
        if state is None:
            state = line; buf = []
        else:
            spans.append((state, "".join(buf))); state = None
        continue
    if state is not None: buf.append(ch)
print("unterminated quote" if state is not None else "all quotes paired", len(spans), "spans")
for ln, sp in spans:
    sp_n = norm(sp)
    where = "CUI" if sp_n in cui_n else ("DECISION" if sp_n in norm(dec) else ("TRD-elsewhere" if sp_n in norm(trd) else "MISSING"))
    exact = (sp in cui) if "\n" not in sp else "(wrapped)"
    print(f"L{ln:3d} [{where}] exact_in_CUI={exact}: {sp_n[:90]}")
for i, l in enumerate(rec.split("\n"), 1):
    if l.startswith(">"):
        body = l[1:].lstrip(" ")
        print(f"BLOCK L{i}: exact line in CUI = {l in cui.split(chr(10))}; body substring = {body in cui}")
for i, l in enumerate(rec.split("\n"), 1):
    if l.startswith("|"):
        print(f"ROW L{i}: in CUI exact = {l in cui.split(chr(10))}: {l[:70]}")
rec_lines = set(rec.split("\n"))
for i in range(s, e):
    l = lines[i]
    if l.startswith("|") and ("Question" in l or "Yes" in l or "mm" in l or "Parameter" in l or "**" in l or "Nominal" in l or " --- " in l):
        print(f"TRD L{i+1} present in record: {l in rec_lines}: {l[:60]}")
```

The last loop's filter picks the rows of RH2's two tables in the section (TRD lines 62 to 67 and
71 to 80); all were reported present. It also matched the two-column separator of the specimen
table (TRD line 101), reported present only because the design-targets table has the same
separator; the record does not quote the specimen table and does not need to.
