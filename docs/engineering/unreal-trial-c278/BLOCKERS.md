# C278 blockers

REQ-006 and REQ-030. Each blocker is recorded once, with:

- the exact step it stops;
- what that step required;
- what was found;
- the one action that removes it, and who can take that action.

The owner is told of each blocker once, in plain words. While a blocker stands, work that does
not depend on it continues, and the blocker is not probed again in repeated phases. A blocker of
this trial holds back no step of C277. Approval to download and install is never a blocker: the
record [UNREAL-APPROVAL-AND-ANSWERS.md](../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md)
settles it.

## Open

None.

## Removed

### B2: the editor requires Xcode to compile its Metal shaders (reported 2026-12-01 at about 15:25Z, removed at 16:23:40Z)

- **Removed:** at 16:23:40Z. With the owner's Xcode 27.2 and the Metal Toolchain 27B47, which
  this session installed without administrator rights, run `first-start-2` started the editor with
  its Metal renderer (SM6) in 32 seconds, compiled the missing shaders of four default materials
  and ran the probe ([UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json),
  `first_start_with_renderer`). Xcode 27.2 lies outside Epic's stated range; this run shows only
  what it shows. The editor still crashes after it logs "Exiting.", as without a renderer.

- **Step:** TASK-009, the first start of the installed editor, and with it every later step that
  starts the editor with its renderer (PHASE-005 to PHASE-007).
- **What was found** (run `first-start-1`, 15:16:43Z to 15:18:28Z; its log and record are listed
  in [OUTPUTS.json](evidence/OUTPUTS.json)):
  - On macOS 26.6.2 the editor loaded its modules and initialised Chaos physics, then logged
    "No Xcode installed".
  - When it loaded the Metal renderer it showed a message titled "Xcode Not Found": "Unreal
    Engine requires Xcode to compile shaders for Metal. To continue, install Xcode and open it to
    accept the license agreement." It then requested its exit with code 1.
  - The probe did not run. The process still exited with code 0, so `run_editor.py` now
    requires each expected output file as well.
  - The Command Line Tools 26.6 are installed. They do not satisfy the engine's check, and they
    hold no Metal compiler.
- **What it requires:** Xcode. Epic's macOS requirements for 5.8, read at TASK-007, give a
  minimum of 26.0, recommend 26.1.1, and say: "Xcode 26.4 is not compatible with Unreal Engine."
  Xcode is not covered by the approval (REQ-006), so this session installs nothing.
- **What is known about a version** (web search, 2026-12-01 at about 15:20Z; not verified in the
  App Store): third-party trackers list Xcode 27.2 as Apple's current release, which lies
  outside Epic's stated range. A version from 26.0 to 26.3 would then come from Apple's developer
  downloads, which need the owner's Apple Account. Whether such a version starts on macOS 26.6.2
  is not known here.
- **Diagnostic, not a route** (run `diagnostic-nullrhi-1`, 15:19:46Z to 15:22:53Z): the same
  editor with `-nullrhi`, which loads no renderer, started without the Xcode check in 182
  seconds. The probe ran: engine 5.8.4-58902052, embedded Python 3.11.8, and every engine API
  that the trial plans to use is present. After the editor logged "Exiting.", it crashed while
  tearing down its user interface and exited with code 1. The probe's output was complete by
  then. This shows that the editor and its Python work on this host without Xcode. It does not
  show that Simulate In Editor, the hinge constraint or Take Recorder work without a renderer.
- **Decision:** the owner chose option 1, "Install Xcode 26.1.1", at 15:24:03Z
  ([OWNER-DECISIONS.md](OWNER-DECISIONS.md#xcode-for-the-editors-metal-shaders-req-006-blocker-b2)).
  B2 stays open until the editor starts with its renderer. The steps, divided between the owner
  and the session, are in [OWNER-STEPS.md](OWNER-STEPS.md#xcode-2611-blocker-b2). The next one is
  the owner's: download Xcode 26.1.1 from Apple's developer downloads with the owner's Apple
  Account.
- **Then:** no archive of 26.1.1 arrived. The owner installed Xcode 27.2 from the Mac App Store
  instead, selected it and accepted its license, and wrote "i install Xcode continue with goal"
  (16:20:39Z). The trial continues with Xcode 27.2, which lies outside Epic's stated range, and
  records whether 5.8.4 works with it
  ([OWNER-DECISIONS.md](OWNER-DECISIONS.md#xcode-272-installed-by-the-owner-b2)).
- **The options that were put to the owner** (REQ-006, DEC-008):
  1. Install Xcode in a version from 26.0 to 26.3, preferably 26.1.1, open it once and accept
     its license agreement. If Xcode asks to download its Metal toolchain, accept that too. The
     session then repeats TASK-009. Signing in to Apple and accepting Apple's terms are the
     owner's steps.
  2. Allow a revised technical decision: run the trial's editor steps without a renderer, if the
     diagnostic above shows that this works. The fixed-view renders and the visual check of the
     import (TASK-015) would not be produced, which makes the result smaller (DEC-008).
  3. Close the trial at this blocker: the result records the route as not feasible on this
     host without Xcode, with its go/no-go.
- **Meanwhile:** nothing that starts the editor with its renderer proceeds. The records of
  TASK-008 and TASK-009 continue. C277 is not affected.

### B1: the owner's sign-in and Epic's agreements in the launcher (reported 2026-12-01 at about 03:17Z, removed at about 14:57Z)

- **Removed by:** the owner, on 2026-12-01. The owner signed in at about 14:51Z, answered
  "Accept" to Epic's two agreements at 14:56:06Z, and had the C277 Director take the launcher's
  steps with computer use. The installation started at about 14:57Z. The details, the departure
  from the plan's text on who clicks, and the sizes are in
  [OWNER-STEPS.md](OWNER-STEPS.md#what-the-owner-reported).

The blocker as it was reported at about 03:17Z, unchanged:

- **Step:** TASK-008, the download of Unreal Engine 5.8.4 through the Epic Games Launcher.
- **What it requires:**
  - A signed-in Epic Games account. Epic's 5.8 page says: "You must be signed in to download
    Unreal Engine."
  - The acceptance of the Unreal Engine pricing options and of the End User License Agreement:
    "You must accept both agreements in order to download Unreal Engine."
  - The launcher's own window, for the version, the location and the components.
- **What was found:**
  - The launcher 20.3.3 is installed in `/Applications`, verified and started at 03:17Z.
  - No account is signed in, and no engine is installed.
- **The one action that removes it:** the owner takes steps 2 to 7 of
  [OWNER-STEPS.md](OWNER-STEPS.md) in the launcher window: sign in, add 5.8.4, decide on the two
  agreements, choose the location `tools/unreal-engine-5.8.4` beside the clone, select Core
  Components only, note the sizes, and install.
- **Who can take it:** the owner only. The session enters no credentials, creates no account and
  accepts no terms.
- **Not a blocker:** the approval to download and install, which is settled.
- **Meanwhile:** the opening records' integration (TASK-006) and the drafts of the editor scripts
  continue. C277 is not affected.
