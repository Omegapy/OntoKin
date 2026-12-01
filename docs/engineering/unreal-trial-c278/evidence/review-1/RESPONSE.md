# C278 review 1: the Director's response

Written on 2026-12-01 by the C278 Director's Claude Code session. It answers [REVIEW.md](REVIEW.md),
which is copied here unchanged from the review worktree (SHA-256 `0b7949d1…`).

## Launch receipt

- **Worker:** a general-purpose subagent, started with the Agent tool by this session at about
  18:23Z. It inherited this session's model, and no settings were supplied.
- **Brief:** [ASSIGNMENT.md](ASSIGNMENT.md), the candidate's full hash, the locations of the run
  outputs and the second copy, and the limits: no editor, and one file written.
- **Workplace:** the review worktree `../OntoKin-worktrees/c278-review`, on `work/c278-review` at
  `7cf09b9e`.
- **Run:** the worker ended at about 18:40Z, after 115 tool calls. It wrote only `REVIEW.md` there,
  uncommitted, and `git status` showed nothing else.
- **Scratch file:** the worker reports that it wrote one file list into this session's scratch
  folder and removed it at once. Nothing of it reached the candidate.
- **Context:** the review states the context it actually received, including the owner's private
  memory index.

## Disposition of the findings

### Mandatory

| Finding | Disposition | Where |
| --- | --- | --- |
| **M1.** The five results departed from TRD D10 | **Fixed.** `results_evidence.py` now tabulates the results as D10 defines them. Physical reconstruction is the setup: the proxy, the engine's report at W_0 of mass, inertia, damping and gravity against the declaration (new `setup_check` per run), and the pendulum's constraint frames. Capture is the timeline plus the motion check. In all three runs the pendulum's reconstruction now passes and its capture fails. RUNS.json and RESULT.json were regenerated, and RESULTS.md, REPORT.md, task.json (TASK-022) and the audit rows for REQ-015 line 2, REQ-021 line 2 and REQ-022 line 3 were corrected. The stage 5 no-go is unchanged | RUNS.json `meaning`, `rows[].setup_check`, `classification_note`; RESULT.json; RESULTS.md "Classification" |
| **M2.** REPLAY.json had no `failed_runs` | **Fixed.** `results_evidence.py` now writes `failed_runs`: the run `replay-falling-box-final-1`, its times, exit code and script hash, the error (`get_sequence_player` not exposed) and the rerun `replay-falling-box-final-1b`. The reason for the rerun is exact: commit `d3c7d4a6` changed only how the script obtains the player. The audit rows that cite the field now say that it was added after review 1 | REPLAY.json `failed_runs` |
| **M3.** The project state of the judged runs was recorded wrongly | **Fixed.** This session checked the finding itself. The listing below covers the project files outside its Saved, Intermediate and cache folders, and each run's log was searched for the update prompt. Confirmed: `trial-1/C278Trial.uproject` was written at 17:05:31Z, inside `pendulum-run-3`. It is in the engine's format (tabs, no final newline), and its JSON content equals the current writer's descriptor. That run's log holds no line about the write, so the cause is recorded as unknown. ENGINE-SIDE-EFFECTS.json now holds `project_states`: as written at 16:27:41Z, after the first start at 16:27:59Z and 16:28:01Z, and rewritten at 17:05:31Z. It also says which runs ran on each state. RESULTS.md "Engine findings", RERUN.md "The project", REPORT.md and the audit (rows for REQ-007 line 5 and REQ-018 line 1; Departures, 12) were corrected | ENGINE-SIDE-EFFECTS.json `project_out_of_date`; RERUN.md |
| **M4.** The rerun from a fresh checkout had not been executed | **Fixed by executing it.** RERUN.md was followed from a clean detached worktree of `7cf09b9e` on 2026-12-01 from 18:41:39Z to 18:42:46Z. It delivered new inputs (reproduced), wrote a new project with the current writer, and ran each simulated case once. Both runs exited with 0, logged neither the update prompt nor a Chaos ensure, and started no crash reporter; no editor of the owner's was open. Both captures' tracks equal the judged runs' exactly, and the pendulum's failing check reproduces to the last digit. These runs are not judged. TASK-025 and the audit row for REQ-024 line 4 now cite the record | FRESH-RERUN.json; RERUN.md "What a rerun reproduces" |

### Optional

| Finding | Disposition |
| --- | --- |
| O1 | **Taken:** RESULTS.md now gives 21 of 25 reports, and the period difference as 0.92 %. On the render, this session viewed `calibration-front-lit-pass-1.png` again: the column's right face and the arm's end are black, and so is the rig's front face. The review named only the column, so IMPORT.json now names all three |
| O2 | **Taken:** RESULTS.md marks the engine's stepping as the cause of the loss as an inference. The solver defaults were left in place and not varied |
| O3 | **Taken:** RESULTS.md, RESULT.json, RERUN.md, BOUNDARY.md and REPORT.md now say that the range 26.0 to 26.3 is derived from Epic's statements (minimum 26.0, recommended 26.1.1, 26.4 not compatible). BLOCKERS.md and OWNER-DECISIONS.md are dated records and keep their wording |
| O4 | **Taken in part:** BOUNDARY.md, RESULTS.md and REPORT.md now say that each proxy was fitted to its visual mesh, and that a proxy differing from the mesh was not tested. The script still does not compare the proxy's centre: changing it would need new runs |
| O5 | **Taken:** RESULTS.md now says the crate does not move after its last key at 1.033 s. It also explains that the field `max_speed_last_0.5_s_m_per_s` covers the 0.5 s before that key. The field keeps its name, because the case evidence is not regenerated |
| O6 | **Taken:** RERUN.md now says what the identity check covers without `--lookup`. The review's own node-index check found no exchange |
| O7 | **Taken:** CAPTURE-ROUTE.md, BOUNDARY.md, RESULTS.md and REPLAY.json `route` say that collision stays on in the simulation world's copies during a replay |
| O8 | **Taken:** `verify_outputs.py` now reports a missing copy for every file of the runs named in the manifest's new `second_copy.runs`. A control with one copy removed reported exactly that file |
| O9 | **Taken as a note:** RERUN.md now says that the control gravity is given on the command line, and that it equals the declaration's control gravity (-4.905 m/s²) |
| O10 | **Taken:** RESULTS.md says that the pairing of imports 5 and 6 with the runs is nominal, and when and from which commit they ran |
| O11 | **Taken:** BOUNDARY.md now states the label rule as observed: only '.' occurred |
| O12 | **Deferred to TASK-031**, as the review suggests: the final sizes of the project folder and the cache are recorded with the branch and worktree disposition |

## What changed besides the findings

- **Missing merge:** this session found that the task record's list of main merges lacked the merge
  of main `8b489fc2` at `fe91e1e3`. It is now added.
- **New evidence:** the fresh-checkout rerun's 34 output files are listed in OUTPUTS.json.
  - The run folders `runs/rerun-falling-box-1` and `runs/rerun-pendulum-1`.
  - The inputs `inputs/rerun-1`.
  - The project listing `logs/rerun-1`.

## Re-review

The review asks for a second look at the changed records. The same reviewer is asked to re-review
the commit that carries this response, in the same review worktree. Its result goes into
`REVIEW-2.md`.

## Round 2

[REVIEW-2.md](REVIEW-2.md) is the same reviewer's second pass, on `6ef82958`. It is copied here
unchanged (SHA-256 `3da8d5c9…`).

- **Request:** this session asked for the round with SendMessage, which resumed the same
  subagent.
- **Verdict:** accepted for integration. M1 to M4 are closed, each checked against the run outputs
  on disk.
- **Optional N1, taken:**
  - the audit's row on statements not observed in the build quotes the derived range correctly;
  - task.json gives the period difference as 0.92 %, and says that collision stays on in the
    simulation world during replays;
  - TASK-028 carries the counts after review 1 and its round 2.

  The docstring of `render_case.py` stays as the render runs used it, because changing it would
  change the script hash that their `run.json` records. CAPTURE-ROUTE.md describes the collision
  state during a sequence-driven replay, and the renders drive their parts in the same way.
- **Optional N2, taken:** RESULTS.md "Outcome" now names "the capture route test".
