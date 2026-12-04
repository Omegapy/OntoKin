# C282 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-03 (America/Denver), working day 1; the Director, a Claude Code session (claude-opus-5-5) in the Claude desktop application.
- Task: C282, Stage 3: complete static exterior and verified edits; owner token `c282-46825daaf36d`.
- Execution mode: `local`, from the owner's instruction to execute the ready plan PLAN-20261203-80D8687F; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c282` on `work/c282-static-exterior`, created from the opening commit on main.
- Objective: execute PLAN-20261203-80D8687F up to stage 3's decision, integration and closing.

## Context loaded

- Read-set: AGENTS.md, CLAUDE.md, LOCAL-START-HERE.md, GOAL.md, ROLE.md, the registry, CURRENT.json, PROTOCOL.md and STATUS.md (current workflow and lease) at `69b5bbfd`; the TRD and the plan; C281's opening records, owner decisions and model-session record as templates.
- Recall: pending, at the start of PHASE-002 in the worktree.

## Source

- Base: main `69b5bbfd`; the opening commit on main above it.

## Work

- PHASE-001 done: worktree, environment, scope issue and preservation baseline (`d9bbf92c`, `89b8b982`).
- TASK-007: the interface specification, committed before any interface commit (`a9e06b9e`).
- TASK-008 hit DEC-016's stop: the five-panel exterior's wheelbase edit counted 113,186 operations against 100,000. The owner chose the narrow repair (2026-12-04T00:46:15Z). Its specification `f2b2a00b` came before its implementation `fdd9bed4`. The edit now counts 85,750. An independent review's four findings are resolved.
- TASK-005: EXTERIOR-DESIGN.md is drafted, and the generator and the slot probe are committed (`ff47730e`). The shared panel boundaries measure 0 µm.
- PHASE-003: the worker's branch `work/c282-interface` (head `f7705bd3`) reports 324 tests passing with Blender. It is under independent review, then merge and freeze.
- PHASE-003 merged (`0ad602aa`). The freeze commit is `50c92412`. Its served hash is `sha256:f3172cca…1f86`, and `tools/check_authoring.py` passed all five steps there with the pinned Blender (1,295.6 s).
- PHASE-004 (Director's part): the prepared starting project and its engineering copy (TASK-014), the non-car enclosure (TASK-016), the material subset with its swatch set and tests (TASK-015), and the criteria, exercise declarations and configurations (TASK-018 to TASK-020). The session launcher and its records are TASK-024. A loft opening at a closed profile's seam fails with OKA-E-INTERNAL; that product defect is recorded in NONCAR-TASK.md and not fixed.
- TASK-017's checks, by the worker on `work/c282-checks` (head `fe40b6b2`), were merged at `49a3bc8e`. TASK-022's swatches and interface cases passed (`db4cb0ef`, `bae68e7a`), and so did TASK-023's views (`c710a94e`).
- Readiness run 1 (configurations at `d7baf7ba`) failed all ten configurations, on four construction faults: the cabin's deviation bound, O2 at the nose and tail, and GZ on the side and rear glazing. Its summary is `e0b60510`. The generator was repaired, and no criterion, limit or budget changed (`1d39b6f8`, `e4b506ca`; EXTERIOR-DESIGN.md, "Repairs after the first readiness run"). The largest request now counts 92,693 operations.
- The owner's answer after run 1: "Repair and rerun". The first repair attempt (`1d39b6f8`) failed Blender's import check at 0.18° on every preview. Its runs were stopped. The second (`3cf1c1e4`, `1e6992ee`) added rounding sections at the nose and the tail.
- Readiness run 2 at `1e6992ee` (`0f00f6ab`): every numerical row passed in all ten configurations. SL failed, because the tail lamps' rims reached 1.9 mm behind the car and the preview refitted the judged camera. The tail lamps moved to 30 mm (`f75d52b4`; REPAIR-MEASURES-2.json `cd5175d7`; the largest request counts 95,138 operations).
- Readiness run 3 at `cd5175d7`: the configurations, the controls, the interface cases, the inspections and the views all passed, except SL in one fresh framing, on the face's top edge. The owner decided twice on SL's measure: keep the window inside the face (`ec7a0f91`), then measure over every row of the window (`4f3c450b`). Measured again on the same images, SL passes in every framing and its control fails (`f00d376b`). READINESS.md and MODEL-SESSIONS.md (dry runs at `cd5175d7`, the criteria's hashes) are at `3e6c3600`. The gate passes.
- PHASE-006: the five judged sessions ran at `3eb0f35c`, each after a notice, from 05:59:44Z to 06:19:49Z: 159 tool calls, every one an adapter call, no intervention, every token count within its ceiling. The contingency session was not used. The judged revision is `3dc401e0…cfaa`. ACCOUNT.md and evidence/SESSIONS.json give the account, the ledger and the counts (`sessions/session_counts.py`). The raw records are archived in two places with one SHA-256 (`11fb7189…`). Finding: the pair's `frame_report` gives `width_m`/`height_m` about the shared frame centre, so both halves report the same extents. The interface is frozen, so the finding is recorded and not repaired.
- Working day 2 began on 2026-12-04 (America/Denver). The session ledger used five of six; the contingency session is unused.
- PHASE-007 so far:
  - The exercises, judged from the store: all five pass, and the structural successes are 1, 2 and 4 (EXERCISES.md; evidence/EXERCISES.json at `65673997`). The findings are the successors' names, the replacement's `set` and the stale recovery's path.
  - The judged views (`8140bcbb`; record `b4bb5a31`): every pair shares one framing, fitted on `clearance`. The first run's refit is kept as VIEWS-RUN-1.json.
  - The author's visual assessment (`c7c7e394`).
  - The controls at the judged revision (CONTROLS.json): SL's control fails as declared in the judged framing only.
  - Unreal's import and the web viewer ran on the judged GLB.
  - The judged checks at `1897e85a` are running. Finding: every enclosure delivery fails T2 on the case's independent bound (3.28 mm, and 4.32 mm after the width edit, against 1.0 mm; the observed error is 0.10 mm). Nothing was repaired.
- Next: commit the judged checks, then DESTINATIONS.json and NONCAR.json, then PHASE-008.

## Coordination

- Workers: the Director; one interface worker on `work/c282-interface` (PHASE-003, finished and merged); two read-only reviewers; one checks worker on `work/c282-checks` (TASK-017, PHASE-004 under DEC-017). Both worker branches were merged, and then deleted on the remote: `work/c282-interface` (head `9214df47`, merged at `0ad602aa`) and `work/c282-checks` (head `fe40b6b2`, merged at `49a3bc8e`). The lease is acquired and released by the opening commit.

## Delivery

- Not integrated.

## Closing checkpoint (2026-12-04, America/Denver, working day 2)

- Result: stage 3's gate is not passed and comparison readiness is not reached ([decision](../../../engineering/stage3-static-exterior-c282/DECISION.md)). Exterior completeness (the floor-centre slit's line at the closing ends) and Geometry (SL's control; missing records) fail, and the non-car task fails T2 on the prepared case. The model's part held: five sessions, 159 tool calls, no intervention, all five exercises, three structural successes.
- Review: a fresh-context reviewer in its own worktree rebuilt 28 of 28 revisions and reran the decisive checks; four readings, R1 to R4 mandatory and closed; the fourth accepts.
- Checks: main's known baseline only once the scope's documents fault was fixed ([checks](../../../engineering/stage3-static-exterior-c282/evidence/CHECKS.json)).
- Requirements not met: REQ-004, 005, 008, 009, 012, 021, 024, 026, 027, 029, 031 and 038 ([audit](../../../engineering/stage3-static-exterior-c282/REQUIREMENTS-AUDIT.md)).
- Conduct: the Unreal editor and the `--full` run each started without a notice of their own; later runs were announced.
- Box and ledger: two working days of three (2026-12-03, 2026-12-04); five of six model sessions used.
- Learning closeout: updated, three `memory-c282-*` records; C281's closing-slot question superseded.
- Delivery: [PR315](https://github.com/Omegapy/OntoKin/pull/315) merged at `ed6acf92` under the lease of `9f45474c`, released by the closing commit ([integration](../../../engineering/stage3-static-exterior-c282/INTEGRATION.json)).
- Next: none in this scope; what follows is the owner's selection. DECISION.md proposes a narrow follow-up.
