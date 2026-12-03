# C280 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they arise. The plan's DEC-003 keeps these with the owner. The four decisions of the
direction, the model configuration with its cumulative ceiling, and the place of the second copy of
the raw session records are not among them: the requirements document settles them (its D04 to
D06), REQ-002 keeps the four settled, and
[the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md#the-four-decisions-req-002)
carry them. The visual-verification profile in this scope's worktrees is covered by the approval of
the plan's DEC-016.

## Settled configuration carried from C279 (REQ-023, TRD D05)

The owner's authorization of 2026-12-01
([C279's record](../stage3-first-shell-c279/OWNER-DECISIONS.md)): `claude-opus-5-5` at effort
`medium` through headless Claude Code 2.1.332 on the owner's subscription, with the scope's MCP
adapter as the only tool source. Eight sessions in all for the first shell; C279 used three, so at
most five remain for this scope. The construction session is capped at 1,800 seconds and 80 tool
calls, each other session at 900 seconds and 40 tool calls. The ledger is cumulative.

Observed on 2026-12-02 at about 18:05Z (TASK-005): `claude --version` printed
`2.1.332 (Claude Code)`, the authorized version. The launch configuration as observed before the
first launch is recorded in MODEL-SESSIONS.md.

Second copy of the raw session records (TRD D06): a new directory of its own on the Mac's internal
disk, label "Mac internal disk", as the owner chose for C279.

## The one message of TASK-005 (2026-12-02 America/Denver)

The session told the owner in one message, after the startup report and the declaration commit:
the configuration and the remaining allowance above, as settled; that the Unreal 5.8.4 editor will
be started once for the corrected shell's import, with notice beforehand, its window on the
owner's screen for about a minute and a half; that the routine driver runs once with `--full` for
about half an hour; and that the visual-verification profile is prepared in the scope's check
worktree as DEC-016 covers. It asked nothing about the four decisions, the model configuration or
the second copy. It named the decisions that can arise later and stay with the owner.

## Asked only if they arise

- a client or configuration that differs from the authorized setup (REQ-023);
- an extension of the box (REQ-003);
- a change of a ceiling or of a budget limit (REQ-027);
- a wider geometry implementation after a reported missing capability, and Manifold (REQ-036);
- what follows a failed gate or an exhausted box (REQ-035);
- a mandatory review finding closed by decision (REQ-034);
- a revision of the requirements document.

The selection of what follows the first-shell decision, and the plan tracker's retirement
invocation (DEC-004), are asked at closing.

## At closing (2026-12-03 America/Denver)

After the closing commit `e39afe4a`, the session asked the owner three questions in one message, on
2026-12-03 at about 06:40 America/Denver. The answers, as given:

| Question | Answer |
| --- | --- |
| Retire the plan tracker PLAN-20261202-A349EE38 now (DEC-004)? | "Retire it (Recommended)". The tracker was retired through the plan skill: revision 3 (`22da3233…cafc51`) became revision 4, status `retired`, and it still validates. It was committed with this record, records only |
| What follows the failed gate (REQ-035)? | "Arch correction (Recommended)": a new scope with its own requirements, which ties the arch's first and last sections to the tire radius and `arch_minimum_clearance`, checks B2 at every crown clearance from 20 mm up, and then uses the two remaining model sessions. The scope is selected; its requirements document is not written yet |
| How is REQ-008's unmet line closed (the base revision's GLB checker does not refuse a 0.4 sidecar)? | "Accept as recorded": closed as a known limit. Two of the three base readers refuse 0.4, and COMPATIBILITY.md records the GLB checker's gap |

None of these changes a row, a tolerance, a verdict or the gate's result. REQ-014, REQ-019 and
REQ-029 stay not met with the failed gate.
