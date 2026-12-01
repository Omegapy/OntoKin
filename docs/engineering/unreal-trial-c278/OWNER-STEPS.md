# C278 steps that the owner takes in person

REQ-006, DEC-007, TASK-008. The approval of the download and installation stands on the record
[UNREAL-APPROVAL-AND-ANSWERS.md](../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md) and is not
asked for again. What this file lists are the steps that only the owner can take, because they
need the owner's Epic account or the owner's acceptance of Epic's terms, or because only the
launcher's window allows them. The session enters no credentials, creates no account, accepts no
terms and makes no payment. It reports each step once, as a blocker with the exact action, in
[BLOCKERS.md](BLOCKERS.md), and records here what the owner reports having done.

## The steps

Epic's 5.8 page "Install Unreal Engine", read in
[HOST-INSPECTION.md](HOST-INSPECTION.md), describes them:

1. The session installed the Epic Games Launcher in `/Applications` and started it at
   2026-12-01T03:17Z. If macOS asks for permission, for example to reach the external volume,
   answering is the owner's step.
2. Sign in with the owner's Epic Games account. Epic's page says: "You must be signed in to
   download Unreal Engine."
3. Under Unreal Engine, open Library and click the + next to ENGINE VERSIONS. Choose **5.8.4** in
   the version list on the new tile, and click Install.
4. Read the Unreal Engine pricing options and the End User License Agreement, and decide whether
   to accept them. Epic's page says: "You must accept both agreements in order to download Unreal
   Engine." Accepting them is the owner's decision alone.
5. In "Choose install location", click Browse and choose the folder `unreal-engine-5.8.4` in the
   `tools` folder beside the clone. The session created that folder empty.
6. Click Options. Keep **Core Components**. Untick Starter Content, Templates and Feature Packs,
   Engine Source, Editor symbols for debugging, and every Target Platform. Before applying, note
   the size that the dialog shows for each component and the total; a screenshot of the dialog
   is enough. Then click Apply, and Install.
7. Tell the session when the installation has started. The session follows the download from
   the installed files and needs no further step while it runs.

## What the owner reported

The owner took these steps on 2026-12-01 in the C277 Director's session, which relayed them to
this session at 14:58:23Z. This session then read the owner's words and the clicks in that
session's own transcript, which is kept on the owner's machine and not in the repository. Every
time below is that transcript's timestamp.

- **Step 2, sign-in:** the owner signed in themselves and wrote "I am sign in" (14:51:14Z). No
  session entered a credential.
- **Steps 3 to 6, the launcher's window:** the owner wrote "Can you use computer use and do it"
  (14:52:14Z). The C277 Director then drove the launcher with computer use: it added the 5.8.4
  tile under Library, ENGINE VERSIONS, and clicked Install.
- **Step 4, Epic's two agreements:** the C277 Director stopped at the pricing options and asked
  the owner: "Do you accept Epic's pricing options and licence agreement: will you click Accept
  yourself, or should I accept both for you?" The owner answered "Accept" (14:56:06Z). On that
  answer the C277 Director clicked Accept on the pricing options (14:56:15Z), then ticked "I have
  read and agree" and clicked Accept on the End User License Agreement (14:56:41Z).
  - The decision is the owner's. This plan wrote that the owner would click as well, and the
    click was made by a session at the owner's direction. That is a departure from the plan's
    text and is recorded here. This session (C278) accepted nothing.
  - The C277 Director told the owner that the agreement contains a class-action waiver with a
    time-limited opt-out. Whether to opt out is the owner's matter, outside this scope.
- **Step 5, location:** the Folder field was set to `tools/unreal-engine-5.8.4` beside the
  clone. The launcher adds a folder `UE_5.8` of its own, so the engine is installed in
  `tools/unreal-engine-5.8.4/UE_5.8`.
- **Step 6, components:** the dialog offered no Starter Content row. Templates and Feature Packs
  and Engine Source were ticked by default and were unticked. MetaHuman Creator Core Data, the
  editor symbols and every target platform stayed unticked. Two screenshots of the dialog are kept
  outside the repository, under `../OntoKin-local/c278-owner-steps/`. This session viewed both
  and checked their SHA-256 values against the relayed ones at 14:58:42Z.

  | Item in the dialog | Size shown | Choice |
  | --- | --- | --- |
  | Core Components (required) | 43.721 GB | kept |
  | Templates and Feature Packs | 975.75 MB | unticked |
  | Engine Source | 579.117 MB | unticked |
  | MetaHuman Creator Core Data | 6.177 GB | not ticked |
  | Editor symbols for debugging | 146.882 GB | not ticked |
  | Target platform Android | 10.077 GB | not ticked |
  | Target platform IOS | 4.203 GB | not ticked |
  | Target platform TVOS (requires IOS) | 7.755 GB | not ticked |
  | Target platform VisionOS (requires IOS) | 5.569 GB | not ticked |
  | Totals as first shown | download 16.681 GB, storage 45.275 GB | |
  | Totals after Apply | download 15.867 GB, storage 43.721 GB | Core Components only |

  | Screenshot | SHA-256 |
  | --- | --- |
  | `options-before.jpg`, the dialog as first shown | `7977ec2005eea0bddb5041034d41d3a70c8c320e07cb410efa88a8637770ddbe` |
  | `options-after.jpg`, scrolled to the symbols, the platforms and the totals after Apply | `2a7231ff566c4f3dd3b613f60b9c1550d097b6e29a09e21c89748f25fcbc306c` |

  The second screenshot does not show the two unticked rows. Its storage total equals Core
  Components alone, which shows that they were unticked.
- **Step 7, start:** the installation started at about 14:57Z. At 14:58:42Z, 12 GB of it were in
  the launcher's staging folder `UE_5.8/.egstore`, and the external volume had 2.5 TiB free.
