# C284 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's TASK-002 puts the first of them in one message after the startup
report, and each answer is recorded here and committed before the action that it permits.

## Selection for execution (REQ-001, DEC-003)

On 2026-12-05 (America/Denver), at 02:03:11Z on 2026-12-06 (the session record; an earlier version said about 02:00Z), the owner instructed: "execute
Implementation_Plans/Plan_runnable-comparison-with-direct-blender-python-on-unfamiliar_2026-12-06_F7AFD82A/PLAN.md",
the ready plan at revision 3. That instruction is the selection. The approvals of the requirements
document and of the plan ("I approve", both on 2026-12-05) were not.

## The one message of TASK-002 (2026-12-05 America/Denver; answered at 02:08:11Z on 2026-12-06, by the session record)

The session put three questions to the owner in one message, after the startup report and before
any change. The owner chose the offered first answer for each.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Model, settings, client, allowance and ceilings (REQ-019, DEC-014) | "C284 practice attempts (DEC-014): authorize claude-opus-5-5 at effort medium through headless Claude Code 2.1.332 on your subscription (your cost), each route's tools as the only tool source, no API key, with 30 practice attempts (20 planned = each of 10 practice cases once per route; 4 for the closing reviewer; 6 contingency, used only when an attempt fails, is interrupted or hits a ceiling, or after a runner/route repair, every attempt kept). Ceilings, same on both routes: construction 900 s / 50 calls / 25k output / 1.6M cache-read tokens; other kinds 600 s / 30 calls / 15k output / 1.0M cache-read. Nothing of an earlier scope's allowance counted." | "Authorize (Recommended)" | The practice attempts of PHASE-007 and the reviewer's attempts of TASK-030 under exactly that configuration, allowance and those ceilings, on practice cases only, each only after the manifest, the scorer's test record and the first part of the decision rule are committed and the case's scripted reference has passed on both routes |
| Second copy of the raw records (REQ-031) | "Where should the second copy of C284's raw practice-attempt records go (the first is ../OntoKin-local/c284/)?" Offered: "A new directory of its own on the Mac's internal disk, apart from earlier scopes' copies, as in C283." | "Mac internal disk (Recommended)" | The archive's second copy (TASK-021) |
| Long and visible runs (REQ-030) | "C284 long and visible runs: the C283 regeneration at the base revision (a few minutes, headless); headless Blender 5.2.5 builds and previews; about 20 practice attempts of up to 10–15 min each (1–3 h in all, headless); one check_local.py run on the final candidate (~40 min with --full; --full and npm ci of the ~54 MB visual lock only if the exporter/viewer/rendering path changes); and the reviewer's runs. May these go ahead, each long one announced in a message of its own just before it starts?" | "Approve with notices (Recommended)" | Those runs, each long or visible one announced in a message of its own just before it starts, with the notice's time recorded |

## The decision rule and the construction's tool-call limit (2026-12-05 America/Denver; answered at about 04:30Z on 2026-12-06)

After the 20 practice attempts, the workload and the complete decision rule (`DECISION-RULE.md`, committed
`c50fddd6`), and before the freeze, with no measured attempt, the session put two questions to the owner in one
message. The owner chose the offered first answer for each. The time is the session's clock when the answers
arrived (04:30:18Z).

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| The complete decision rule (REQ-022, DEC-015) | "C284 decision rule (DEC-015): do you adopt the complete rule, DECISION-RULE.md at c50fddd6, for the measured pilot? Part 2 states that 60 measured attempts (30 per route) cannot show success non-inferiority at 5 points, whatever the results: even 30/30 on both routes gives an interval of −11.4 to +11.4 points, and showing it would need at least 73 attempts per route without a failure. The best efficiency outcome the pilot can reach is therefore 'justifies a larger study', with quality left unresolved; the 5-point margin is not loosened. For context, the 20 practice attempts all succeeded, and the OntoKin route used about 9.5 times the Blender/Python route's counted tokens (practice only, not a measurement)." Offered: "Adopt as written (Recommended)" and "Not yet: revise first". | "Adopt as written (Recommended)" | The rule at `c50fddd6` binds the pilot and is frozen with the comparison (TASK-025); it changes only by a later decision of the owner, recorded here, before a measured attempt exists |
| The tool-call limit of a measured construction attempt | "C284 pilot limits: the construction's tool-call limit is the only one the practice brought near its ceiling. The OntoKin WB-P1 attempt used 36 of 50 calls (72 %); the lamp post's construction used 21, and Blender/Python used 6. Every other limit stayed at or below 55 %. What should a measured construction attempt's tool-call limit be, the same on both routes?" Offered: "Keep 50 (Recommended)" and "Raise to 60". | "Keep 50 (Recommended)" | `PILOT-PLAN.json`'s limits as they stand: 50 tool calls for a construction, the same on both routes, frozen in TASK-025 |

## Still open

- Only if they arise: a client, model, effort or configuration that differs from the authorized one
  at a launch; a change of a kind of task after the scored variants are fixed; a change of a limit,
  a ceiling or a budget; a tool that is not yet on the owner's Mac; a review finding closed by
  decision; what follows a miss.
