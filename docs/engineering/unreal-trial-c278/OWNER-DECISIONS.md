# C278 owner decisions

The owner keeps certain decisions inside the scope (plan DEC-003; TRD D11). This file records
each one with its date and the words of the answer, before the action that it permits. The
Unreal installation approval and the four answers of the direction are not among them: REQ-002
records them as settled, in
[UNREAL-APPROVAL-AND-ANSWERS.md](../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md). The owner's
in-person steps are kept in [OWNER-STEPS.md](OWNER-STEPS.md).

## Second copy of the captures (DEC-013)

- **Asked:** on 2026-11-30 (America/Denver), at about 02:58Z on 2026-12-01, by the C277 session,
  in one message that also covered C277's own questions:
  > "Where should the second copy go of Stage 2's raw model-session records and Stage 1U's Unreal
  > captures (archived, hash-verified; repo records only a location label)?"
- **Offered answer chosen:** "Mac internal disk (Recommended)", described as: "A new directory of
  its own on the Mac's internal disk, apart from C275's and C276's copies; label 'Mac internal
  disk'."
- **Relayed:** the C277 Director passed the question and answer to this session. C277's own
  record of it is
  [OWNER-DECISIONS.md](../stage2-geometry-c277/OWNER-DECISIONS.md) on main at `d9b167fa`.
- **Permits:** this scope's archive and second-copy task only (TASK-025). The second copy of
  the three runs' captures goes into a new directory of its own on the Mac's internal disk,
  labelled "Mac internal disk". The repository records the label, sizes and hashes, never a
  machine path.

## Epic's pricing options and End User License Agreement (REQ-006)

- **Asked:** on 2026-12-01, by the C277 Director, at the launcher's pricing screen:
  > "Do you accept Epic's pricing options and licence agreement: will you click Accept yourself,
  > or should I accept both for you?"
- **Answer:** "Accept", at 14:56:06Z, read in that session's own transcript.
- **Permits:** the acceptance of both agreements, which the C277 Director clicked at 14:56:15Z
  and 14:56:41Z at the owner's direction. This session accepted nothing. The plan has the owner
  click, so the click by a session is recorded as a departure, in
  [OWNER-STEPS.md](OWNER-STEPS.md#what-the-owner-reported).

## Xcode for the editor's Metal shaders (REQ-006, blocker B2)

- **Asked:** on 2026-12-01 at 15:22:02Z, by the C277 Director, after this session reported B2:
  > "How should C278 get past the Xcode blocker (B2)?"

  The offered answers were "Install Xcode 26.1.1" and "Run without renderer". The message
  before it also named a third option, closing the trial at the blocker.
- **Answer:** "Install Xcode 26.1.1", at 15:24:03Z, read in that session's own transcript. The
  C277 Director relayed it to this session.
- **Permits:** Xcode 26.1.1 on this Mac for the trial's editor, with what Xcode itself needs for
  that purpose: its first-launch components and its Metal Toolchain component. It permits no
  other Xcode version, no other platform component (iOS, tvOS, visionOS and the like) and no
  other software. The steps, and which of them stay with the owner, are in
  [OWNER-STEPS.md](OWNER-STEPS.md#xcode-2611-blocker-b2).
- **Not chosen:** the route without a renderer, and closing the trial at B2.

## Xcode 27.2, installed by the owner (B2)

- **What happened:** after choosing Xcode 26.1.1, the owner wrote "Downloaded" at 15:27:56Z,
  but no archive of 26.1.1 appeared on this Mac. The owner then installed Xcode 27.2 (build
  27B52) from the Mac App Store into `/Applications`, selected it as the machine's developer
  directory and completed its first launch, including Apple's license. The owner wrote:
  "i install Xcode continue with goal" (16:20:39Z). Earlier the owner had asked, at 15:33:55Z:
  "Use computer use to fix any issue please". Both are read in the C277 Director's session
  transcript, which relayed them to this session.
- **Departures, recorded:** Xcode 27.2 is not the version the owner chose at 15:24:03Z, and it
  lies outside Epic's stated range for 5.8 (minimum 26.0, recommended 26.1.1, "Xcode 26.4 is not
  compatible with Unreal Engine"). It is in `/Applications`, not beside the clone, because the
  App Store installs only there.
- **Permits:** continuing the trial with Xcode 27.2 and the Metal Toolchain component that Xcode
  27.2 itself names. Whether Unreal Engine 5.8.4 works with it is a finding of TASK-009, recorded
  as observed. Nothing else is installed under it.

## Stage 5 at the declared settings (DEC-008)

- **Asked:** on 2026-12-01 at 17:39:58Z, by the C277 Director, after this session reported the
  trial's result:
  > "Should C278 close the trial with the stage 5 no-go, or adopt 8 substeps and re-run?"

  The Director recommended closing. The owner asked: "do you recommend no-go?" (17:44:36Z). The
  Director answered yes. Its reasons: the declared settings stand, the 8-substep run stays a
  diagnostic and is not judged, and stage 5 and the wheel-and-axle qualification would declare
  substepping in their own requirements.
- **Answer:** "ok", at 17:44:56Z. All three messages were read in that session's own transcript.
- **Decided:** the trial closes with **stage 3: go** and **stage 5: no-go at the declared settings**
  (a fixed 1/60 s step, no substeps). The 4-substep and 8-substep pendulum runs stay diagnostics and
  are not judged. DEC-008 is unchanged, and no revised technical decision is adopted.

## Still open

These are asked only if the situation arises:

- What follows a further confirmed need for software that neither the approval nor the Xcode
  decision names (REQ-006).
- A smaller result, or a revised technical decision, if the box of two prepared-environment days
  is passed (DEC-008). Not needed: the trial ran in one day, and the owner kept the declared
  settings.
- The use of another engine or engine family. RH2 excludes it, and it would need a new decision
  (REQ-022).

The selection of any following scope is asked at closing.
