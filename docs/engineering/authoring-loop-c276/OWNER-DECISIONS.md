# C276 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's DEC-003 and DEC-017 keep these with the owner; each answer
is recorded here before the action that it permits.

## The one message of TASK-005 (2026-11-30, answered at about 19:52Z)

The session put four questions to the owner in one message after the startup report and the
declaration commit. The owner chose an offered answer for each.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Blender download (REQ-020, DEC-010) | The file `blender-5.2.5-macos-arm64.dmg`, 346,321,744 bytes, dated 24 Nov 2026 in the official release listing `https://download.blender.org/release/Blender5.2/`, published SHA-256 `3703b832f5cb04c404a96bcb3da192b20e26a78d619abc46a6ac4578e76fbdf4`; checked against that checksum; Blender.app copied to `../OntoKin-local/tools/blender-5.2.5-macos-arm64/` beside the clone; nothing placed in /Applications, the checkout or the owner's configuration; the 4.3.2 copy untouched. | "Approve download" | TASK-020 |
| Model, client and authorization (REQ-030, DEC-012) | `claude-opus-5-5` at effort `medium`, through Claude Code 2.1.332 on the owner's subscription, as in C274 and C275; at most 6 headless sessions, each with a turn limit and a time limit (3 planned: the rack loop, the two refusals, the second object); the only tools are the C276 adapter and the only input the committed instructions; CLAUDE.md and auto-memory disabled; run in a temporary directory outside the repository; the client still adds its own system lines, the account's email address among them, as in C274. | "Approve as proposed" | TASK-026 to TASK-031, within the ceiling of six sessions |
| Visual profile (REQ-035, DEC-014) | Node.js 22.23.5 is already installed as the Homebrew keg `node@22` (v26.13.1 is first on PATH), so no Node installation is needed. Preparing the profile in the main checkout runs `npm ci` of the committed lock into `tools/node_modules` (esbuild 0.25.10, gltf-validator 2.0.0-dev.3.10, playwright 1.56.1, three 0.180.0) and the download of Playwright's matching Chromium headless shell; neither is tracked. | "Approve both steps" | TASK-036 |
| Second copy of the raw session records (REQ-033, DEC-013) | The Mac's internal disk, in a new directory of its own under the owner's home directory, apart from C275's copy; the repository records only the label "Mac internal disk". | "Mac internal disk" | TASK-034 |

No Node.js installation was asked for, because Node.js 22 is present (DEC-014).

## GOAL.md's wording (TASK-008, TASK-009)

- 2026-11-30, about 20:00Z (draft committed at 19:58Z): the exact changed wording of GOAL.md was shown to the owner in the session
  as a comparison with the base revision `7f8459ed` (draft commit `08797b5e`, marked as awaiting
  approval), with RH's suggested priority wording marked as a proposal.
- 2026-11-30, between 21:10Z and 21:16Z: the owner was asked whether they approve that exact wording (the
  question named the draft's file, its comparison and its parts, and showed the priority
  paragraph) and answered **"Approve as drafted"**. GOAL.md on the branch holds that wording and no
  other; the decision record states the current priority in the same words.

## Still open

- A changed Blender pin: not needed, because the official listing holds 5.2.5.
- A smaller result if the time box is missed (DEC-016): asked only if the box is passed.
- The selection of the next stage: at closing.
