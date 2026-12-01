# C279 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's DEC-003 keeps these with the owner, and each answer is recorded
here before the action that it permits. The four decisions of the direction and the Unreal
installation are not among them: REQ-002 keeps them settled, and
[the task's requirements](../../workflow/tasks/C279/REQUIREMENTS.md#the-four-decisions-req-002)
carry them.

## The one message of TASK-005 (2026-12-01 America/Denver; answered at about 21:26Z)

The session put three questions to the owner in one message, after the startup report and the
declaration commit `e050caa0`. The message gave the context below. It also said that the Unreal
5.8.4 editor will be started once in step 4 for the shell's import and that its window appears on
the owner's screen for about a minute and a half, with notice beforehand. It named the decisions
that can arise later and stay with the owner: a split of the repair, Manifold, a revision of the
requirements document, a change of a ceiling, and what follows a failed gate or an exhausted box.
It asked nothing about the four decisions or the Unreal installation. The owner chose the offered
answer for each question.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Model, client, settings and authorization (REQ-023, DEC-013) | `claude-opus-5-5` at effort `medium` through Claude Code 2.1.332, run headless on the owner's subscription (the owner's cost), as in C277. A ceiling of 8 sessions in all: the construction session capped at 1,800 s and 80 tool calls, each other session at 900 s and 40 tool calls. The scope's MCP adapter is the only tool source and the committed instructions the only input. The context stated the three planned sessions: construction with a correction from the preview; the two declared edits, each with a preview; and the invalid and stale-revision refusals. It said CLAUDE.md and auto-memory are disabled and each session runs in an empty directory outside the repository. It said what a session can see besides the interface: the system text, its instructions, the adapter's tools and results with preview images, and the lines that the client adds itself, among them the account's email address, so isolation from the account identity is not established. A session cannot read files or run programs. | "Approve as proposed (Recommended)" | The model sessions of PHASE-008, within the ceiling of eight |
| Visual-verification profile in the scope's worktrees (DEC-015) | `npm ci` of the committed lock, about 54 MB. Playwright's browser only if the shared cache lacks the pinned build. Node 22 from Homebrew's `node@22`. The context stated that the profile is ready in the main checkout with Node 22.23.5 from that keg, that Node v26 comes first on PATH, and that the headless-shell builds appear to be in the shared Playwright cache already. | "Approve (Recommended)" | The preparation of the profile in the scope's worktrees, the Khronos and Three.js checks, and the driver's `--full` run |
| Second copy of the raw session records (DEC-018) | "A new directory of its own on the Mac's internal disk, apart from C275 to C278's copies; label 'Mac internal disk'." | "Mac internal disk (Recommended)" | The archive's second copy (PHASE-008) |

## Still open

These are asked only if they arise:

- what the shell sessions do when the repair is split out (REQ-008);
- Manifold on a demonstrated closed-solid Boolean need (REQ-015);
- a revision of the requirements document;
- a change of a ceiling or of a budget limit (REQ-035);
- what follows a failed gate or an exhausted box (REQ-034);
- a mandatory review finding closed by decision.

The selection of what follows the first-shell decision is asked at closing.
