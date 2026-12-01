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

Nothing yet.
