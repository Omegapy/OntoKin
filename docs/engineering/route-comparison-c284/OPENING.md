# C284 opening record

TASK-001 and TASK-004 of PLAN-20261206-F7AFD82A; REQ-001, REQ-003, REQ-004 and REQ-014.

## Selection and order

- The owner's instruction to execute the ready plan came at 02:03:11Z on 2026-12-06 (the session record; an earlier version said about 02:00Z) (2026-12-05
  in America/Denver). Before it, no task record, branch, worktree, issue or pull request of C284
  existed: `docs/workflow/tasks/` held no C284, `docs/engineering/` named no C284, and neither the
  clone nor the remote had a branch naming it (startup report of the session; `git ls-remote --heads
  origin` showed main only).
- The opening commit `6baa9228` on main (parent `3e690bd6`) carries the approved TRD, the ready plan
  tracker, both indexes and the task record, and names the scope in STATUS and CURRENT; it acquired
  and released the lease and was pushed without force. The scope issue is
  [#318](https://github.com/Omegapy/OntoKin/issues/318). The work branch `work/c284-route-comparison`
  was created from the opening commit in `../OntoKin-worktrees/c284-route-comparison`, with its own
  `.venv` (doctor: core and python-verification ready).
- The owner's decisions of TASK-002 were recorded in `OWNER-DECISIONS.md` (commit `9e498cd6`) before
  the first action that they permit, the regeneration run below.

## The base revision and the cited files

The base revision is `3e690bd6b59c76cda1830df363fb0baa598ca420`, observed with `git ls-remote --heads
origin` at about 02:03Z on 2026-12-06 as the only remote head. It is the revision that the
requirements document names, so **no file that the requirements document cites differs** between the
base revision and `3e690bd6`. Between the base and the work branch's first commit only the opening
records changed; `git diff --stat 3e690bd6 9e498cd6 -- ontokin examples pyproject.toml GOAL.md
docs/engineering/stage3-geometry-repair-c283` is empty.

## Preservation baseline

`evidence/BASELINE.json`, written by `checks/preservation.py baseline 3e690bd6`, holds for each of the
51 preserved paths of the plan the number of files and a SHA-256 over the sorted file digests, read
from Git's objects at the base revision. Two runs gave the same digest of the whole list
(`90a7c67c…1d16`), and `compare` against the worktree's head named no difference.

C283's unchanged `regenerate.py`, run at the base revision (the worktree, whose product and C283
directory equal the base), reproduced the three prepared projects and the judged exterior byte for
byte: GLB `3a2d575b…a6a5`, sidecar `4a2d08fc…73ff`, and the judged views' bindings
(`../OntoKin-local/c284/baseline/regenerate-1/REGENERATE.json`; 02:13:49Z to 02:15:05Z, announced in
a message of its own). The car's two narrow margins as C283 recorded them, 98,868 operations against
100,000 and the cabin's 193,140 triangles against 200,000, stand in the baseline and are measured again
at the frozen candidate (TASK-019).

## C283's review findings P5, P8 and P9 (REQ-014)

C283's decision sends three advisory findings to this scope's preparation. Each is given a disposition
for this scope:

| Finding | What it says | Disposition for C284 |
| --- | --- | --- |
| P5 | C283's matrix entry `control/CB` reads CB's control at a readiness configuration and not at the judged revision. | **Not applicable**: C284 reuses neither C283's coverage matrix nor its check CB. The lesson is applied: each control of C284's scorer is run on the artifact that it judges (the scorer's named tests run on the practice examples themselves, TASK-017), and no verdict of C284 is read from another configuration's record. C283's files keep their bytes. |
| P8 | C283's freeze check takes each permitted change from a table inside the script that it checks. | **Corrected in what this scope builds**: C284's freeze check reads its permitted changes, each with its decision, from `FREEZE-CHANGES.json`, a file of its own that the check does not contain and that the freeze record hashes (TASK-025, REQ-014). C283's freeze check is not reused. |
| P9 | A wildcard entry of C283's matrix takes the worst state of its matches, so a row that passed where it applies reads "not applicable". | **Not applicable**: C284 has no coverage matrix with wildcard entries. Its scorer gives each attempt four verdicts of its own, and the analysis reports every attempt by its identity, never as the worst of a group (TASK-024). C283's files keep their bytes. |
