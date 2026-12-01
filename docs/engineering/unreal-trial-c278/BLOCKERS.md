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
