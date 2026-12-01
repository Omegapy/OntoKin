# C277 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's DEC-003 keeps these with the owner; each answer is recorded
here before the action that it permits. The Unreal installation approval and the four answers of
the direction are not among them: REQ-002 records them as settled, in
[UNREAL-APPROVAL-AND-ANSWERS.md](../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md).

## The one message of TASK-005 (2026-11-30 America/Denver; answered at about 02:58Z on 2026-12-01)

The session put three questions to the owner in one message, after the startup report and the
declaration commit. The message also gave the context below, and it named the decisions that can
arise later and stay with the owner: a revision of the requirements document after an exit
decision, Manifold if a closed-solid Boolean need is demonstrated, and what follows a missed box.
The owner chose an offered answer for each question.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Model, client, settings and authorization (REQ-024, DEC-013) | `claude-opus-5-5` at effort `medium` via Claude Code 2.1.332 on the owner's subscription, as in C276; at most 8 sessions, each capped at 900 s and 40 tool calls; the scope's MCP adapter as the only tool source and the committed instructions as the only input. The context stated the four planned sessions (one at the checkpoint on the prepared specimens; at completion, a material change with a preview and a second edit, an invalid request and a stale revision, and a construction followed by an edit); that CLAUDE.md and auto-memory are disabled and each session runs in a temporary directory outside the repository; and that the client still adds its own system lines, the account's email address among them, as in C274 to C276. | "Approve as proposed (Recommended)" | The model sessions of TASK-028 and TASK-042, within the ceiling of eight sessions |
| Visual-verification profile in this scope's worktree (DEC-015) | `npm ci` of the committed lock in `../OntoKin-worktrees/c277/tools`, about 54 MB; Playwright's browser only if the shared cache lacks the pinned build; Node 22 from the Homebrew keg `node@22` for the Khronos and Three.js checks. The context stated that the profile is ready in the main checkout with Node 22.23.5 from that keg, that Node v26.13.1 is first on PATH, and that the matching Chromium build appears to be in the shared Playwright cache already. | "Approve (Recommended)" | The preparation of the profile in the worktree and the web checks of the exporter |
| Second copy of the raw session records (DEC-019) | Asked together with stage 1U's captures: "A new directory of its own on the Mac's internal disk, apart from C275's and C276's copies; label 'Mac internal disk'." | "Mac internal disk (Recommended)" | The archive and its second copy (TASK-043); the same answer was relayed to scope C278 for its captures |

## Still open

- A revision of the requirements document after the exit decision (REQ-004): asked only if the
  exit decision changes a requirement.
- Manifold (REQ-032, DEC-007): asked only if a specimen demonstrably needs a closed-solid Boolean.
- What follows a missed box (DEC-016): asked only if the checkpoint's box is passed.
- The selection of stage 3 or of any other scope: at closing.
