# C282 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's TASK-002 puts them in one message after the startup report, and
each answer is recorded here before the action that it permits.

## Selection for execution (REQ-001, DEC-003)

On 2026-12-03 (America/Denver), at about 23:55Z, the owner instructed: "execute
Implementation_Plans/Plan_stage-3-complete-static-exterior-and-verified-edits_2026-12-03_80D8687F",
the ready plan at revision 4. That instruction is the selection. The approvals of the requirements
document and of the plan ("I approve", both on 2026-12-03) were not.

## The one message of TASK-002 (2026-12-03 America/Denver; answered at about 23:58Z)

The session put four questions to the owner in one message, after the startup report and before
any change. The owner chose the offered first answer for each.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Model, client, settings, cost, split and ceilings (REQ-023, REQ-024, DEC-010) | "C282 sessions (DEC-010): authorize claude-opus-5-5 at effort medium through headless Claude Code 2.1.332 on your subscription (your cost), with the scope's MCP adapter as the only tool source and at most 6 sessions? Split and ceilings: S1 body panels + preview and S2 glazing, lamps, wheels at 1,800 s / 80 calls / 40k output / 3M cache-read tokens; S3 wheelbase, wheel replacement, paint at 1,200 s / 60 calls; S4 invalid edit and stale revision at 900 s / 40 calls; S5 non-car enclosure at 900 s / 40 calls; S3–S5 at 25k output / 1.6M cache-read tokens." | "Authorize (Recommended)" | The model sessions of PHASE-006 under exactly that configuration, split and those ceilings, after the record of TASK-023 |
| The contingency session (REQ-023, DEC-010) | "Contingency session (the sixth): use it only when a planned session fails, is interrupted or reaches a ceiling, keeping both attempts in the result record?" | "Only on failure (Recommended)" | One retry of a failed, interrupted or capped planned session, never to improve a successful one; both attempts stay in the result record |
| Second copy of the raw session records | "Where should the second copy of the raw session records go?" Offered: "A new directory of its own on the Mac's internal disk, apart from C275 to C281's copies; label 'Mac internal disk'." | "Mac internal disk (Recommended)" | The archive's second copy (TASK-031) |
| Long and visible runs | "Long and visible runs: npm ci of the committed visual lock (~54 MB) in the scope's worktrees, one ~35-minute check_local.py --full run, and one Unreal 5.8.4 editor start (its window appears for about 1.5 minutes). May these go ahead, each announced in a message of its own beforehand?" | "Approve with notices (Recommended)" | The visual-verification profile in the scope's worktrees, the driver's `--full` run (DEC-012) and the Unreal import (TASK-037), each announced in a message of its own just before it starts |

The split is the one the plan proposes (DEC-010), which is RH5's: two sessions for construction
and integration, two for edits and recovery, one for the non-car task, one contingency.

## The ordinary ceiling (DEC-016; asked on 2026-12-03 America/Denver, at 00:45:45Z on 2026-12-04, answered at 00:46:15Z)

TASK-008's first assembled copy did not fit. The session put one question to the owner, with the
measured counts and three choices. The plan requires this before any further work on the components.

| What was asked | Answer | Permits |
| --- | --- | --- |
| "C282 hit DEC-016's stop. The complete exterior has five panels, real window openings with glazing, lamps, closure strips and four wheels. It compiles at 28,178 operations, and a wheelbase edit counts 113,186, against an ordinary ceiling of 100,000. An edit compiles the program about four times. The coarsest version that still has panels, glass, lamps and wheels counts 99,492. That version has three body sections, glass laid on the paint with no openings, and C277's wheels. With lighter wheels of this scope's own it counts 94,045, which is too close to the ceiling to be safe. No limit would change under any choice. How should C282 continue?" Offered: "Narrow repair (Recommended)": a product change in this scope, so that one edit or instantiate request compiles the candidate once and reuses that compilation for validation and the comparison, instead of about four compilations, with no limit or meaning changed, specified before implementation, tested and reviewed (REQ-037), at about half a day of the box; "Coarsest exterior"; "Stop under REQ-036". | "Narrow repair (Recommended)" | The narrow repair of DEC-016 as a product change of this scope, under REQ-037: specification and compatibility decision first, then implementation, tests and review. No limit, ceiling or budget changes. The five-panel exterior with window openings stays the design. |

## Still open

These are asked only if they arise:

- a client version, model or effort that differs from the authorized one at a launch;
- a change of the criteria after the first judged session;
- Manifold on a demonstrated closed-solid Boolean need;
- a change of a limit, a ceiling or a budget, DEC-016's narrow repair included;
- a product change for the closing slot (DEC-007);
- a review finding closed by decision;
- what follows a miss, an exhausted box or an exhausted session ceiling, and what follows a pass.
