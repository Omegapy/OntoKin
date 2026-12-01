---
schema_version: 2
trd_id: "TRD-20261130-E9091DAD"
title: "Stage 1U: Unreal Engine 5.8.4 feasibility trial"
slug: "stage-1u-unreal-engine-5-8-4-feasibility-trial"
created_at: "2026-11-30T17:28:42-07:00"
updated_at: "2026-11-30T18:15:32-07:00"
status: "trd_done"
revision: 3
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 2 (sha256 1ae09e07...bfcd82) in conversation on 2026-11-30, in answer to the question whether both documents are approved as they stand."
---

# Task Requirement Document: Stage 1U: Unreal Engine 5.8.4 feasibility trial

## Destination

An early, small result exists about Unreal Engine as a receiver of OntoKin's delivery. Unreal Engine 5.8.4 is installed on the owner's Mac under the owner's recorded approval, and a bounded trial shows by actual engine execution whether a GLB with its revision-bound semantic sidecar is imported with correct scale, axes, placement, pivots, part correspondence and materials; whether a falling box and a pendulum can be built from declared collision, physical properties and constraint frames and then simulated; whether the simulated transforms are recorded automatically against stable part identities and can be replayed; and how much three runs of the same case differ. The trial ends with a bounded pass or a precise reproducible blocker, with separate results for import, physical reconstruction, capture, identity and replay, and with a new Unreal editor boundary document that pins the build, the tested mapping, the capture route and the limits. It runs beside stage 2 and holds none of it back.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope, and its approval authorizes no implementation, test execution, payment, Git activity, publication or merge. The download and installation of Unreal Engine 5.8.4 are authorized by the owner's own approval, which this document records as RH2 reports it and does not replace; capturing it installs nothing.

## Captured user intent

U01 — On 2026-11-30 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin: Unreal approval and the next development scope". It gives its date as November 30, 2026 (America/Denver), its audience as "the local OntoKin development agent", the main revision it reviewed as `95892ba5da8017b620b0c0cee13e5984041234b7`, and its status in these words: "independent technical review and decision handoff; repository implementation and Unreal installation were not performed during this review."

This document calls that handoff RH2. It follows RH, the handoff "OntoKin next development recommendations", which the requirements document of C276 (TRD-20261130-430113A4) reproduces. RH2 speaks of its author as "this reviewer", to whom the owner delegated decisions 2 to 4. RH2 is not a file of the repository; it reached this document as the text of the invocation. Its parts that carry requirements for the Unreal trial are therefore reproduced below, or quoted in the requirements, in RH2's words. RH2's reference markers, such as [R10] and [E4], are left out of the quotations.

RH2 covers two scopes. This document carries stage 1U, the Unreal feasibility trial. Stage 2, geometry and basic materials, has its own requirements document, `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md`, captured from the same invocation. That document reproduces RH2's sections on geometry, on the four answers in full and on the local recommendation that RH2 reviews; they are not repeated here.

### RH2's direction and the owner's approval

RH2, section 1:

> **Make Stage 2, geometry and basic materials, the main development scope. Begin the approved Unreal installation and the bounded Stage 1U feasibility trial alongside it when local resources permit. Geometry does not need to wait for Unreal.**

RH2 continues: "Retain the existing goal: an AI model should be able to construct and revise dimensioned objects through OntoKin, inspect rendered results, and deliver checked artifacts. The original compact car exterior remains the substantial demonstration. Blender supplies the primary visual feedback; Unreal supplies the selected general-physics experiment."

Under the heading "Installation approval to record", RH2 says: "Alex explicitly approved the following in the conversation that requested this handoff:"

> Alex approves downloading and installing Unreal Engine 5.8.4 on the local development machine for OntoKin and accepts the Unreal Engine 5.8.x editor target.

"This permission is settled. **Do not ask Alex again for approval to download and install Unreal 5.8.4.** Inspect the actual local environment, select the required installation components, and record the installed build and location. Prefer the existing 5.8.4 pin; if a different stable 5.8.x patch is required, record the reason and the exact new pin within the accepted version family. An account sign-in, insufficient space, or an incompatible toolchain would be a specific technical blocker, not missing installation approval."

"Epic's official announcement confirms that 5.8.4 was released on October 20, 2026. Its availability is therefore supported independently of the repository."

On who decided: "Alex also delegated decisions 2–4 to this reviewer. Their resolved answers appear below. This handoff adds the explicit installation permission and refines the next scope; it does not claim that the installation or any later-stage capability is complete."

### RH2's answer to question 1

RH2, section 2, reaffirms the four answers of the direction record "with the following implementation boundaries rather than returning them as unanswered questions". Its first row governs this trial:

| Question | Decision | Reason and boundary |
| --- | --- | --- |
| 1. Accept the Unreal 5.8.x editor, plain rigid bodies and constraints first, and an early trial with a go/no-go result? | **Yes. Use Unreal 5.8.4 initially. Download and installation are approved.** | Run calibration import, a falling box, a pendulum, and automatic recording of simulated transforms. An unattended editor session is sufficient for the first result. Fully headless operation is a separate capability. Qualify one wheel and axle before simulating the car. |

Rows 2 to 4 concern the car, versioning and geometry. The sibling document reproduces them.

### RH2's changes that bear on the trial

RH2, section 3, lists five changes to the local session's recommendation, which had proposed holding the trial for later. Three bear on this scope:

- Change 1: "**Keep Unreal early.** The adopted roadmap explicitly calls Stage 1U parallel work. Its outcome can expose assumptions about scale, frames, part identity, normals, material mapping, collision proxies, and constraint placement. It is reasonable to keep geometry independent; it is not supported to say that late discovery costs nothing. That is an engineering inference from the receiving boundary, not an observed Unreal failure."
- Change 4: "**Correct the time estimates.** The adopted two-to-three-working-day box applied to the first authoring increment, C276. The Unreal wording is up to two days of trial work in a prepared environment. Neither establishes Stage 2's duration or two days of installation time. Use a new short feasibility box and estimate the rest from its outcome."
- Change 5: "**Coordinate parallel work explicitly.** Separate geometry and Unreal worktrees can reduce interference, but shared metadata, task records, and integration files may overlap. Assign ownership and serialize shared-record updates and integration. Do not assume the two scopes touch no common files."

### RH2 on the trial

RH2, section 5, "Stage 1U: a small early Unreal feasibility result", in full.

Under "Environment preparation": "Inspect the actual host before installation. C276 records macOS 26.6.2 arm64 and CPython 3.12.13; that does not establish current free disk space, memory, Xcode compatibility, or an existing Unreal installation. Use Epic's relevant version requirements and the installer's actual component sizes. Record preparation time separately from trial time."

"Keep the pinned engine, project outputs, caches, and renders outside the source checkout under the existing local storage convention. Reuse the installation later. Installation alone is not a completed feasibility trial."

Under "Trial and acceptance evidence": "Use GLB plus the revision-bound semantic sidecar. The sidecar records object meaning that must be mapped deliberately into the engine; importing geometry does not automatically implement mass, collision, constraints, or motion authority. The existing Unreal boundary is conceptual and has no destination-execution result."

| Step | Required evidence |
| --- | --- |
| Calibration import | Import an asymmetric dimensioned object. Check scale, axes/handedness, world placement, orientation, pivots, part correspondence, source revision, and a small material sample. |
| Falling box | Build the declared simple collision and physical properties, simulate a drop onto a floor, and record timestamped transforms against stable part IDs. |
| Pendulum | Reconstruct the declared anchor and constraint frames, simulate the motion, and measure the declared constraint and motion checks. |
| Recording and replay | Use an automated capture route, retain engine settings and timestamps, and compare replay against the captured motion within declared tolerances. |
| Repeatability | Run the bounded case three times on the same host. Report observed variability and separate pass/fail results for import, physical reconstruction, capture, identity, and replay. |

"Use actual simulated motion. A replay of animation already baked into the GLB would not answer whether the engine can simulate the declared object."

"Choose simple or convex collision proxies independently of the detailed visual mesh. Epic's current collision reference states that an object using `UseComplexAsSimple` cannot itself be simulated; verify the selected configuration in the installed 5.8.4 build. Do not assume a visually detailed tire is an appropriate dynamic collider."

"Use Python for editor setup and orchestration, with an explicitly tested engine-side recording route. Epic's version-pinned 5.8 documentation describes Python as editor-only, not a runtime gameplay language, including in Play in Editor. A Blueprint/C++ or appropriate built-in recording path can supply runtime capture; choose the smallest route that demonstrably works. Keep Unreal's embedded interpreter separate from OntoKin's environment."

"Declare the physics reference conditions and tolerances before running. A falling-body check can compare pre-contact motion with the selected gravity and initial conditions. A pendulum check must use the actual declared mass distribution and inertia; do not compare an extended rigid body with a point-mass formula without justification."

"End with a bounded pass or a precise reproducible blocker. Keep fully headless execution, UEFN, Verse, a newer engine family, and a complete Chaos Vehicles integration outside this trial. Qualify one wheel/axle separately before Stage 5's car simulation."

### RH2's order

RH2, section 6, in the steps that concern this scope:

- Step 1: "**Record this approval and reaffirm the four answers.** Reconcile with current main and the local working tree before assigning task identifiers. C277 is a reasonable next label only if it is still unused."
- Step 3: "**Begin Unreal installation and the small independent trial.** Use a separate worktree/session when resources allow. If machine load requires serialization, complete the short geometry checkpoint, then run the trial; an installation problem should not stop independent geometry work."
- Step 4: "**Obtain the import/boundary result before committing to substantial full-car delivery assumptions in Stage 3.** If a real blocker persists, state the receiver risk explicitly and continue only the independent static work. The physics feasibility result is required before Stage 5."

### RH2 on local execution and closeout

RH2, section 7:

- "Use the existing requirements, planning, ownership, verification, and integration workflow. This review is not itself a generated TRD or an implementation plan. The installation permission and answers 2–4 are already resolved; do not turn them back into permission questions. Apply any remaining workflow requirements to the concrete selected scope."
- "Keep changes focused. Retain established tests and run the checks required for the code actually changed, including source-to-GLB validation, protocol failure/retry cases, and visual inspection where applicable. Classify unchanged baseline failures using the repository's existing policy. Preserve historical failed evidence rather than rewriting it."
- "For each scope, deliver the relevant source/contract changes, reproducible examples, measured resource results, exact tool/build pins, limitations, and the next unmet gate. Include actual model-use evidence for the authoring/geometry scope and actual engine-execution evidence for Stage 1U, with fixed-view images and captured motion as applicable. Integrate completed work and resolve its branch under the existing repository policy. Keep generated binaries and rendered outputs outside the checkout; retain their reproducible instructions and evidence references."
- "One record needs interpretation: the C276 report retains an earlier sentence saying GOAL wording awaits approval. The subsequent OWNER-DECISIONS record confirms approval, and the adopted direction uses that wording. Do not reopen that approval; use the later decision when reconciling current status."

### What the first handoff said about the trial

T276 reproduces RH's conditions for this stage so that this document can cite them. From RH's section 4: "Run this as an independent, small scope alongside the authoring loop when the local environment is ready. Use **Unreal Engine 5.8.4 editor**, ordinary rigid bodies and constraints. Keep UEFN, Verse, the 5.9 preview and a future UE6 adapter outside this scope.", "Record separate pass/fail results for import, reconstructed physics, capture, identity preservation and replay.", "Do not replace the accepted Unreal target with another engine silently, and do not let one unresolved adapter consume repeated feature scopes." and "Before full car simulation, test one wheel assembly."

RH's correction 8 answers the local proposal that simulation readback is undocumented: "Python is an editor automation tool, but editor simulation controls and physics recording APIs exist. Test a concrete capture route; permit a small runtime component if necessary."

RH's table of documents asks for a "New Unreal editor boundary" that is to "Pin 5.8.4, the tested mapping, capture route and limitations. Preserve the old UEFN document as historical context." T276 left it to this scope: "the boundary document itself is written by the Unreal scope."

### RH2's own limits

RH2 ends: "This review examined repository documents and relevant implementation code and checked primary external documentation. It did not run OntoKin tests, inspect the current local Mac, or execute Unreal. Numerical outcomes attributed to C276 are its recorded results. New tolerances, scheduling choices, and acceptance gates above are recommendations."

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `95892ba5da8017b620b0c0cee13e5984041234b7`. That revision equals the remote main at capture, and it is the revision that RH2 reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-30 | That RH2 is the subject of this document |
| RH2 | The handoff, cited by its sections 1 to 7 | The owner's approval, the answer to question 1, the trial's steps, its evidence, its order and its limits |
| RH | The first handoff, "OntoKin next development recommendations", cited as T276 reproduces it | Conditions for the trial that RH2 keeps: RH's section 4, correction 8 and the new Unreal editor boundary |
| G | Live observation at capture, from 23:50Z on 2026-11-30 to 00:30Z on 2026-12-01 (16:50 to 17:30 America/Denver): `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git ls-remote --heads origin`, `sw_vers`, `sysctl`, `df`, `diskutil info`, `xcode-select -p`, `xcodebuild -version`, `pkgutil`, a Spotlight search and listings of `/Applications`, of the usual Epic directories and of the tools directory beside the clone; a reading of the files that RH2 cites | The heads, the clone's state, the host, and what the existing sidecar admits |
| WEB | A web search at capture, and one reading of three of the pages that RH2 cites through a page-fetching tool that returned short quotations. This capture did not read the pages in full | The table "External statements looked up at capture", and no more |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The adopted direction: decision 1, the version pin, stage 1U with its gate, the time boxes and the disposition of live-engine behavior |
| T276 | `TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md`, TRD-20261130-430113A4, revision 2 | RH's conditions for the trial, and that the boundary document belongs to this scope |
| UI | `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md` | The existing conceptual boundary, its mappings as proposals, and its statement that it reports no destination execution |
| SE | `ontokin/semantic_export.py` and `docs/engineering/semantic-export-c210/CONTRACT.md` | The existing semantic sidecar: its identity, its coordinates, what it admits and what it marks as unsupported |
| LANG-001 | `docs/language-design/OK-LANG-001-core-language-specification.md` | What OntoKin source can declare of bodies and collisions |
| BD | `docs/engineering/authoring-loop-c276/evidence/BLENDER-DEPENDENCY.json` | How an external application was recorded before: source, download, installed location, reported version, hash of the executable, host |
| R276 | `docs/engineering/authoring-loop-c276/REPORT.md` | The host that C276 recorded |
| ENG-006 | `docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md` | Local checks and the owner's direction against paid execution |
| ENG-009 | `docs/engineering/OK-ENG-009-development-integration-and-branch-lifecycle.md` | Integrated development and main's known failures |
| AG | `AGENTS.md` | The limits of the agent's authority, the check table, the preservation rules, the rule on evidence by execution, no paid execution |
| GL | `GOAL.md` | The selected domains: live-engine behavior as the Unreal Engine 5.8.4 trial |
| ST | `STATUS.md` | That stage 1U is not started, and that Unreal support is incomplete |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next action awaits the owner |
| LS | `docs/development/LOCAL-SETUP.md` | The environment of the checkout, and worktrees and outputs beside the clone and outside every checkout |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, the local section of `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, parallel work, blockers, verification, independent review, integration and the closing state |

### Terms

- Stage 1U, or the trial: the Unreal feasibility trial of DR's stage table, the scope of this document.
- Unreal Engine editor: the desktop editor application of Unreal Engine 5.8.x. It is not Unreal Editor for Fortnite (UEFN), whose programming language is Verse.
- Pin: the exact version and build of the engine that the trial uses and records.
- Prepared environment: the owner's Mac once the engine is installed and its editor starts. Preparation is everything before that.
- GLB: the binary form of glTF 2.0, OntoKin's delivered geometry. Sidecar: the semantic record that OntoKin delivers beside a GLB and binds to a source revision and to that GLB's hash.
- Declared: a physical value is declared when the revision-bound sidecar, or a committed trial declaration bound to the same revision, states it. A value that someone types into the editor is not declared.
- Collision proxy: the simplified shape that the engine uses for a body's collisions, as distinct from the mesh that is shown.
- Capture: the record of simulated transforms that a run writes. Capture route: the means by which it is written. Replay: playing a capture back in the engine.
- Play In Editor: the editor's mode of running a project inside the editor.
- Unattended editor session: the editor, started by a command, runs a case without a person acting during the run. Headless execution, without the editor's window, is a different capability.
- Stable part ID: the stable identity that OntoKin gives a source part and reports in the sidecar.
- Run: one execution of the bounded case, which is the whole chain of import, falling box, pendulum, capture and replay.
- Blocker: a specific obstacle that stops a step, recorded with the step, what was required and what was found.
- Stage 2: the sibling scope, geometry and basic materials, with its own requirements document.
- The owner's Mac: the macOS 26.6.2 arm64 machine on which C272 to C276 ran and on which this capture made the observations G. RH2 calls it "the local development machine".

### State observed at capture

- The clone's main and the remote main both stand at `95892ba5da8017b620b0c0cee13e5984041234b7`. The clone has one worktree, no stash, no work branch and a clean tree.
- CUR names no active task and no execution mode, and its next action has the status `awaiting_user_direction`. ST lists "the parallel Unreal feasibility trial (stage 1U)" under "Not started" and says elsewhere that Unreal support is incomplete.
- No Unreal Engine and no Epic Games Launcher is on the owner's Mac: `/Applications` holds no application with Epic or Unreal in its name, the directories `/Users/Shared/Epic Games`, `/Users/Shared/UnrealEngine` and the Epic directory under the user's application support do not exist, and a Spotlight search for `UnrealEditor.app` and `Epic Games Launcher.app` found nothing.
- Xcode is not installed. The active developer directory is `/Library/Developer/CommandLineTools`, the command line tools report version 26.6.0, `xcodebuild` answers that it requires Xcode, and no `Xcode.app` was found.
- The host is macOS 26.6.2, build 25G83, on arm64: an Apple M3 Ultra with 28 cores and 96 GiB of memory. The internal disk has about 489 GiB free. The clone lies on an external solid-state volume, formatted APFS, with about 2.5 TiB free.
- Beside the clone, `../OntoKin-local/` holds one directory for each earlier task's outputs and a `tools` directory with `blender-4.3.2-macos-arm64` and `blender-5.2.5-macos-arm64`. BD records how the second was obtained and placed "beside the clone outside every checkout".
- The existing sidecar has the identity `ontokin.semantic-export/0.1` and the profile `construction-primitives/0.1`. It declares right-handed coordinates with +Y up, meters, seconds, radians and kilograms. It admits only construction-0.1 sources whose objects have the geometry kinds box, sphere or empty, no physical body, prescribed motion and disabled collision, and whose joints are hinges. It marks `live_physics` as unsupported: "No destination rigid-body simulation, collision response or live joint constraint is implemented." It preserves hinges as metadata: "Endpoints, axes, initial angles and limits are metadata, not destination constraints." Its validation field says `destination_execution: false` (SE).
- OntoKin's language knows two body models, `no_body()` and `sphere_body(radius,mass)`, and one collision mode: `disabled` "is the only core value". LANG-001 adds: "No box-body model exists in this profile." It lists "Contact/collisions" and "non-spherical dynamic inertia" among what the language does not provide.
- The same sidecar describes the delivered motion as baked: every GLB node is a root with baked world poses, and the motion authority is "OntoKin reference evaluator; destination receives baked playback only" (SE).
- UI says of itself: "This is the C210 conceptual boundary; it does not report destination execution." Its unit reference is pinned to Unreal Engine 5.6 and names centimeters as the default length unit.
- Nothing was downloaded, installed or started at capture: no installer, no engine, no export and no test ran.

### RH2's statements checked at capture

| RH2's statement | Checked against | Result |
| --- | --- | --- |
| RH2 reviewed main `95892ba5` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| An existing 5.8.4 pin, and the 5.8.x editor as the accepted target | DR, decision 1 and "Version pins" | Agrees: "Unreal Engine 5.8.4 for the trial" |
| "The adopted roadmap explicitly calls Stage 1U parallel work" | DR, the stage table | Agrees: "1U. Unreal feasibility, parallel", with the gate "A bounded pass or exact blocker is recorded." |
| The Unreal wording is up to two days of trial work in a prepared environment | DR, "Time boxes" | Agrees: "up to two prepared-environment days for the Unreal trial" |
| C276 records macOS 26.6.2 arm64 and CPython 3.12.13, which does not establish free disk space, memory, Xcode compatibility or an existing Unreal installation | R276; G | Agrees. What G observed of these is listed above; REQ-004 still asks for the inspection at the time of the installation |
| The existing Unreal boundary is conceptual and has no destination-execution result | UI; SE | Agrees |
| The sidecar records object meaning that has to be mapped deliberately; importing geometry implements no mass, collision, constraints or motion authority | SE; UI | Agrees, and more: the existing sidecar cannot state a dynamic body at all (see below) |
| An existing local storage convention keeps tools and outputs outside the source checkout | LS; BD; G | Agrees: LS places "Worktrees and driver output" in "Directories beside the clone, outside every checkout" |

None of RH2's statements was contradicted. Six facts that RH2 does not mention were added:

- Neither OntoKin's language nor its sidecar can state what a falling box needs. The language has no collision mode but `disabled` and no body model for a box, and the sidecar's admission refuses every object that is not without a body, prescribed and collision-disabled. The "declared simple collision and physical properties" of RH2's table therefore cannot come from OntoKin source today, and the trial has to state them itself and say so (REQ-011).
- The existing delivery bakes motion into the GLB. RH2 asks for simulated motion and says that a replay of baked animation answers nothing; the trial has to show which of the two it recorded (REQ-017).
- OntoKin delivers right-handed coordinates with +Y up in meters. The conversion into the engine's own axes, handedness and length unit is exactly what the calibration import has to establish in the installed build (REQ-013).
- Xcode is absent from the owner's Mac, and Epic's requirements page names Xcode versions for the 5.8 line (see the next table). Whether the editor starts on this Mac without Xcode, and on a macOS newer than the versions that the page names, is not established (REQ-004, REQ-006).
- The owner's approval names Unreal Engine 5.8.4 and the 5.8.x editor target. It names no account, no license act and no other software (REQ-006).
- T276 assigns the new Unreal editor boundary document to this scope (REQ-023).

### External statements looked up at capture

| RH2's statement | What was found | Result |
| --- | --- | --- |
| Epic's official announcement confirms that 5.8.4 was released on October 20, 2026 | The forum thread at the address that RH2 cites is titled "5.8.4 Hotfix Released"; its first post is dated October 20, 2026 | Agrees |
| Epic's macOS requirements page has an explicit row for 5.8 | The page's header names the 5.9 documentation, and its version table has a 5.8 row: minimum macOS "Sonoma 14.5", recommended "Latest macOS Sequoia 15", minimum "Xcode 26.0", recommended "Xcode 26.1.1", and the note "Xcode 26.4 is not compatible with Unreal Engine." The Xcode versions stand under "Developing with the Engine"; the page does not say whether the editor runs without Xcode. Its recommended hardware is an Apple Silicon M3 with 32 GB of memory or more; it states no disk space | The row exists. The owner's Mac exceeds the recommended hardware. Its macOS 26.6.2 is newer than the versions that the row names, and it has no Xcode. The page does not settle whether the editor runs there |
| Epic's collision reference says that an object using `UseComplexAsSimple` cannot itself be simulated | Search results report the page as saying that with complex collision used as simple the object cannot be simulated, but can collide with other simulated objects | Agrees, from search results only. RH2 notes that the current page is the 5.9 one and that the behavior has to be verified in the installed build |
| Epic's version-pinned 5.8 documentation describes Python as editor-only, including in Play In Editor | The page says that "the Python environment is only available in the Unreal Editor", "not when your Project is running in the Unreal Engine in any mode, including Play In Editor", and that the plugin embeds Python 3.11.8 | Agrees |

RH2's source on Manifold concerns stage 2; the sibling document records what was looked up for it.

## In scope

- The frame of the work: the owner's selection, the task record in local mode, the one record of the Unreal approval and the reaffirmed answers, and the coordination with stage 2.
- The preparation of the environment: the inspection of the host, the installation of Unreal Engine 5.8.4 under the recorded approval, the handling of blockers, the storage of the engine and its outputs, the separate tallies of preparation and trial time, and the separation of the two interpreters.
- The trial's inputs: GLB files with their revision-bound sidecars, the declaration of every physical value, and the reference conditions and tolerances declared before the runs.
- The five steps of evidence: the calibration import, the falling box, the pendulum, recording and replay, and three repeated runs, with collision proxies chosen apart from the visual mesh, motion that the engine simulates, and stable part identities throughout.
- The result: a bounded pass or a precise reproducible blocker, and the new Unreal editor boundary document.
- Delivery: evidence by engine execution kept outside the checkout, the checks, the independent review, the integration and the closing state, honest limits and visible failures.

Affected at capture, by name: the owner's Mac, for the engine and whatever its installer places; a directory beside the clone for the engine, the trial's project, its caches, captures and renders; new committed files for the trial's source fixtures, declarations, editor scripts, reference calculations, comparison code, result tables and manifests, at places that the plan chooses; a new Unreal editor boundary document under `docs/engineering/`; `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md`, for one added link; a new record for the approval and the reaffirmed answers; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/` if the plan skill is invoked. No change of the product package `ontokin/` is foreseen at capture.

## Out of scope

- Selecting this scope. This document records no selection. The installation approval is not among the things left open: RH2 settles it, and REQ-002 records it.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Stage 2, geometry and basic materials. It is the sibling document's.
- Fully headless execution, UEFN, Verse, the 5.9 line, a future UE6 and any other engine family, and a complete Chaos Vehicles integration. RH2 keeps them all outside this trial.
- The qualification of one wheel and axle in the engine, and the car's settling and rolling. RH2: "Qualify one wheel/axle separately before Stage 5's car simulation."
- A general importer, a general mapping of OntoKin semantics into Unreal, and support of Unreal as a destination. The trial is a feasibility result on bounded cases.
- Xcode and any other software that the owner's approval does not name. A need for it is reported as a blocker (REQ-006).
- Creating an account, accepting license terms in the owner's name, and any payment.
- A language feature or a new version of the semantic sidecar that would let OntoKin source declare a box body, a collision proxy or a dynamic body. The trial reports the need (REQ-011); meeting it is a semantic change with its own decision.
- A change of the meaning of the existing sidecar contract or of any adopted contract, expectation, tolerance or frozen evidence file.
- A formal comparative trial, and claims of an advantage, of destination support, of a release or of product acceptance.
- Repairing main's known baseline failures, hosted CI, and Git LFS or another storage service.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled before a task identifier is assigned, and under its own task record in the existing repository workflow; the selection is no renewed approval of the installation.
- Source: RH2 section 7 — "Use the existing requirements, planning, ownership, verification, and integration workflow." and "Apply any remaining workflow requirements to the concrete selected scope."
- Source: RH2 section 6, step 1 — "Reconcile with current main and the local working tree before assigning task identifiers. C277 is a reasonable next label only if it is still unused."
- Source: DR — "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."; CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: RH2 section 7 — "Do not reopen that approval; use the later decision when reconciling current status."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task identifier is chosen after that reconciliation and is unused at that time in `docs/workflow/tasks/`, in the registry, among the branches and on the remote, and it differs from the identifier of stage 2's task.
- Acceptance: The task record names the execution mode `local`, names `95892ba5da8017b620b0c0cee13e5984041234b7` as the revision that RH2 reviewed, and lists the decisions made after that revision on which it relies.
- Acceptance: Neither at the selection nor later is the owner asked to approve the download or the installation of Unreal Engine again.
- Acceptance: The reconciliation treats GOAL's wording as approved, as the owner-decisions record of C276 states, and reopens nothing because of the earlier sentence in the C276 report.
- Depends on: None.

### REQ-002 — One dated record holds the owner's Unreal approval and the reaffirmed four answers
- Requirement: One dated record in the repository holds the owner's approval of the download and installation of Unreal Engine 5.8.4 with the accepted 5.8.x editor target, in the words that RH2 reports, and reaffirms the four answers of the direction with RH2's implementation boundaries, without rewriting the direction record and without returning any of them as a question.
- Source: RH2 section 6, step 1 — "**Record this approval and reaffirm the four answers.**"
- Source: RH2 section 1 — the approval sentence quoted under "Captured user intent", and "This permission is settled. **Do not ask Alex again for approval to download and install Unreal 5.8.4.**"
- Source: RH2 section 2 — "Reaffirm those answers with the following implementation boundaries rather than returning them as unanswered questions."; RH2 section 7 — "The installation permission and answers 2–4 are already resolved; do not turn them back into permission questions."
- Source: DR, "Who decided what", on question 1 — "This rests on RH's statement; no separate repository record of it exists."; AG — "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Acceptance: The record is one new dated file. `docs/engineering/direction-20261130/DECISION.md` keeps its text, and a link from it to the new record is the only change permitted in it.
- Acceptance: The record quotes the approval sentence exactly as RH2 gives it and names where it comes from, with the date: the owner's statement in the conversation that requested RH2, as RH2 reports it, in a document that the owner supplied to this capture on 2026-11-30. It says that the approval stands on that statement and that nothing further is asked of the owner for it.
- Acceptance: It carries the four answers with the decision and the boundary of RH2's table, which the sibling document reproduces in full, says who decided what (the owner on question 1 and on the installation, the reviewer on questions 2 to 4 at the owner's delegation), and keeps the car's design targets as proposals for an original design.
- Acceptance: No sentence of the record, of STATUS or of CURRENT presents the installation approval or one of the four answers as awaiting the owner.
- Acceptance: The requirement is shared with the requirements document of stage 2, and one record satisfies both. The scope that starts first writes the record and has it integrated into main on its own, as a documentation-only change; the other scope takes it from main and writes no second one. The record is on main before the download of the engine begins.
- Depends on: REQ-001

### REQ-003 — The trial and stage 2 run beside each other without blocking or racing
- Requirement: This scope and stage 2 run as separate scopes that neither wait for each other nor race: each has its own worktree, branch, environment and owned files, one integrator owns the shared records, shared-record updates and integration are serialized, and a problem of the installation stops no geometry work.
- Source: RH2 section 3, change 5 — "Separate geometry and Unreal worktrees can reduce interference, but shared metadata, task records, and integration files may overlap. Assign ownership and serialize shared-record updates and integration. Do not assume the two scopes touch no common files."
- Source: RH2 section 6, step 3 — "Use a separate worktree/session when resources allow. If machine load requires serialization, complete the short geometry checkpoint, then run the trial; an installation problem should not stop independent geometry work."
- Source: RH2 section 3, change 1 — "It is reasonable to keep geometry independent; it is not supported to say that late discovery costs nothing."
- Source: WF, PROTOCOL section 4 — "Independent writers use explicit separate worktrees and branches with owned files." and "One integrator owns shared STATUS, CURRENT, acceptance and integration updates; workers own explicitly assigned paths and return results and commit identities to the integrator."
- Acceptance: While both scopes are open, each works in its own worktree and branch with its own environment, and this scope's task record names the paths it owns, the shared files that only the integrator writes, and the other scope's task.
- Acceptance: No commit of this scope's branch changes a path that the other scope's record names as owned, and the two scopes' changes to STATUS, CURRENT and other shared records reach main one after the other under the lease, never as competing changes.
- Acceptance: A blocker of this trial is recorded here and holds back no step of stage 2. When the machine's load makes the two interfere, stage 2's checkpoint is completed first and the trial runs after it, and the task record says so.
- Acceptance: Once this scope is selected, its work waits for no result of stage 2; only the machine's load, recorded as the line above asks, places the trial after stage 2's checkpoint.
- Acceptance: A contract or file that both scopes could change is assigned to one scope in both task records before either changes it. Changes of the semantic sidecar and of the export belong to stage 2; this trial changes no product contract and takes what it needs from main.
- Depends on: REQ-001

### REQ-004 — The host is inspected before the installation, against Epic's requirements for the version
- Requirement: Before the installation the actual host is inspected for free disk space, memory, operating system, toolchain and an existing Unreal installation, and the findings are compared with Epic's requirements for the 5.8 line and with the sizes of the components that the installer actually shows.
- Source: RH2 section 5 — "Inspect the actual host before installation. C276 records macOS 26.6.2 arm64 and CPython 3.12.13; that does not establish current free disk space, memory, Xcode compatibility, or an existing Unreal installation. Use Epic's relevant version requirements and the installer's actual component sizes."
- Source: RH2 section 1 — "Inspect the actual local environment, select the required installation components, and record the installed build and location."
- Source: G and WEB — at capture the Mac has no Xcode and runs macOS 26.6.2, and the 5.8 row of Epic's page names "Xcode 26.0", "Xcode 26.1.1" and "Latest macOS Sequoia 15".
- Acceptance: A record made before the download states, as observed at that time, the operating system and its build, the processor, the memory, the free space of every volume that the engine, its caches and the project will use, the state of Xcode and of the command line tools, and any existing Unreal Engine or launcher installation.
- Acceptance: The record compares these findings with Epic's requirements for the 5.8 line as read then from Epic's own page, with its address and the date of reading, and with the component sizes that the installer shows. For each requirement it says whether the host meets it, does not meet it, or the page does not say.
- Acceptance: Where the comparison leaves compatibility open, as it does at capture for the Mac's newer macOS and for the absent Xcode, the record says so, and the first start of the installed editor is recorded as the test of it.
- Acceptance: The observations of this capture are not used in place of that inspection.
- Depends on: REQ-001

### REQ-005 — Unreal Engine 5.8.4 is installed under the recorded approval, and its build and location are recorded
- Requirement: Unreal Engine 5.8.4 is downloaded and installed on the owner's Mac under the owner's recorded approval, with the installation components that the trial requires, and the installed build and its location are recorded; the approval is not requested again, and a different pin stays within the stable 5.8.x family.
- Source: RH2 section 1 — the approval sentence, and "**Do not ask Alex again for approval to download and install Unreal 5.8.4.** Inspect the actual local environment, select the required installation components, and record the installed build and location. Prefer the existing 5.8.4 pin; if a different stable 5.8.x patch is required, record the reason and the exact new pin within the accepted version family."
- Source: DR, decision 1 — "Unreal Engine **5.8.4** for the initial trial."; RH section 4, in T276 — "Do not replace the accepted Unreal target with another engine silently".
- Source: BD — the record of an earlier external application: its source, its download, its installed location, the version that it reports and the SHA-256 of its executable.
- Acceptance: No message asks the owner to approve the download or the installation of Unreal Engine 5.8.4 or of a recorded stable 5.8.x patch; the record of REQ-002 is cited instead.
- Acceptance: The engine is obtained from Epic, its publisher, as BD's application was obtained from its publisher's own listing. The installer or launcher that this route requires is part of the approved installation and is recorded with it. The record names the route, each selected component with the size that the installer showed and the reason why the trial requires it, and each offered component that was left out.
- Acceptance: A dependency record gives the version and build that the installed editor itself reports, the installed location, the date of the installation, and the SHA-256 of the editor's main executable.
- Acceptance: The installed version is 5.8.4. Another stable 5.8.x patch is installed only when 5.8.4 cannot be used, and the record then states the reason and the exact new pin. No preview, no 5.9 and no other engine or engine family is installed.
- Acceptance: Every later record of the trial names that pin, and a run whose editor reports a different build is not counted as evidence.
- Depends on: REQ-002, REQ-004

### REQ-006 — A sign-in, missing space or an incompatible toolchain is a specific technical blocker, and the owner's own steps stay the owner's
- Requirement: An account sign-in, insufficient space, an incompatible toolchain or another obstacle to the installation or the trial is recorded and reported as a specific technical blocker, not as missing installation approval, and a step that needs the owner in person is left to the owner.
- Source: RH2 section 1 — "An account sign-in, insufficient space, or an incompatible toolchain would be a specific technical blocker, not missing installation approval."
- Source: AG — the owner's authorization covers "autonomous technical development/stewardship" with "No legal ownership, wider platform authority or outside-project authority."; AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Source: WF, PROTOCOL section 4 — "Record a concrete blocker once, investigate it within the selected scope and continue other useful work; no repeated capability-only phases."; RH2 section 6, step 3 — "an installation problem should not stop independent geometry work."
- Acceptance: The record of a blocker names the exact step, what it required, what was found, the one action that removes it and who can take that action, and the owner is told of it once, in plain words.
- Acceptance: A step that needs the owner in person, such as signing in to an account or accepting license terms, is reported as such a blocker. The session enters no credentials, creates no account and accepts no terms in the owner's name.
- Acceptance: The recorded approval covers Unreal Engine 5.8.x, the components of its installation and the installer or launcher that Epic's distribution requires for it; none of these is asked for again. Other software that the approval does not name, such as Xcode, which is absent at capture, is not installed under it: when the editor or the chosen capture route needs it, that need is reported as the blocker, with the version that Epic's requirements name for the installed build.
- Acceptance: No payment is made and no paid service is enabled.
- Acceptance: While a blocker stands, work that does not depend on it continues, such as the trial's inputs, declarations and reference calculations, and the blocker is not probed again in repeated phases.
- Depends on: REQ-004

### REQ-007 — The engine, the project and their outputs lie outside every checkout, and the installation is reused
- Requirement: The pinned engine, the trial's project, its caches, its captures and its renders are kept outside every source checkout under the existing local storage convention, nothing of them is committed, and the installation is kept for later stages.
- Source: RH2 section 5 — "Keep the pinned engine, project outputs, caches, and renders outside the source checkout under the existing local storage convention. Reuse the installation later."
- Source: RH2 section 7 — "Keep generated binaries and rendered outputs outside the checkout; retain their reproducible instructions and evidence references."
- Source: LS — "Worktrees and driver output" lie in "Directories beside the clone, outside every checkout"; BD — the earlier application was placed "beside the clone outside every checkout".
- Acceptance: The engine, the project, its derived data and caches, its captures and its renders lie in named directories under `../OntoKin-local/` beside the clone, and the record names each location with its size.
- Acceptance: Whatever the installer necessarily places elsewhere on the machine, such as a launcher application and its support files, is listed with its location. A location that departs from the convention because the installer allows no other is recorded with that reason.
- Acceptance: No file of the engine, no binary asset of the project, no cache, no capture and no render is tracked by Git.
- Acceptance: The trial's project can be recreated from committed scripts and inputs by documented steps. An engine asset that can only be made by hand is kept outside the checkout with its hash and with the steps that make it again.
- Acceptance: The installation is left in place when the scope closes, and the closing records say where it is and how its pin is verified.
- Depends on: REQ-005

### REQ-008 — Preparation time is recorded apart from trial time, and the trial is boxed at two prepared-environment days
- Requirement: The time spent on preparing the environment is recorded apart from the time of the trial, the trial is planned against a box of up to two days of work in the prepared environment, and an installed engine is not reported as a completed trial.
- Source: RH2 section 5 — "Record preparation time separately from trial time." and "Installation alone is not a completed feasibility trial."
- Source: RH2 section 3, change 4 — "The Unreal wording is up to two days of trial work in a prepared environment. Neither establishes Stage 2's duration or two days of installation time."
- Source: DR, "Time boxes" — "up to two prepared-environment days for the Unreal trial" and "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Source: RH section 4, in T276 — "do not let one unresolved adapter consume repeated feature scopes."
- Acceptance: The task record keeps two tallies: the preparation, which is the inspection, the download, the installation and the first start of the editor, and the trial work in the prepared environment. No duration of the installation is derived from the box.
- Acceptance: The plan states the box of at most two prepared-environment days and the inspectable result at its end, and both are recorded as scope-control proposals, not as measured durations.
- Acceptance: When the box is passed, the task record holds a named smaller result, such as the import result alone, or a named revised technical decision with its reason; the owner is told in plain words; and the unresolved part is not continued into another scope without the owner's selection.
- Acceptance: No record calls the trial complete or passed on the ground that the engine is installed.
- Depends on: REQ-001

### REQ-009 — Unreal's interpreter and OntoKin's environment stay separate
- Requirement: The Python interpreter that the Unreal editor embeds and OntoKin's own environment stay separate: neither receives the other's packages, and the two sides exchange files only.
- Source: RH2 section 5 — "Keep Unreal's embedded interpreter separate from OntoKin's environment."
- Source: RH section 5, in T276 — "External applications retain separate environments."; LS — the checkout's own `.venv` and its doctor.
- Acceptance: `.venv` keeps its interpreter and its packages, which `tools/doctor_local.py` shows after the installation, and nothing of Unreal is installed into it.
- Acceptance: No OntoKin package is installed into the editor's interpreter. The scripts that run inside the editor use what the engine ships, and they are committed.
- Acceptance: The two sides exchange files only: the GLB, the sidecar, the declarations and the captures, each with a recorded hash.
- Acceptance: The record names the version of the interpreter that the installed editor embeds, as the editor reports it.
- Depends on: REQ-005

### REQ-010 — The trial's objects reach the engine as GLB files with their revision-bound sidecars
- Requirement: The calibration object, the box with its floor and the pendulum reach the engine as GLB files with their revision-bound semantic sidecars, produced by OntoKin's own export from committed source.
- Source: RH2 section 5 — "Use GLB plus the revision-bound semantic sidecar."
- Source: DR, "GOAL's deferred domains", simultaneous backends — "The milestone keeps one transport, glTF 2.0 GLB with a versioned semantic sidecar, judged in Blender first, a web glTF viewer second and Unreal third".
- Source: RH section 6, in T276 — "Destination coordinate conversion and declared material realization are allowed; undeclared geometry changes are not."
- Acceptance: The three objects are committed `.ok` source. Their GLB files and sidecars are produced by the product's export at a named accepted revision and are never edited by hand, and the record lists the source revision and the hashes of each GLB and sidecar.
- Acceptance: Each sidecar's binding names its revision and its GLB's hash, and a check recomputes both before the import.
- Acceptance: The geometry that the engine imports is the delivered GLB. A coordinate conversion and a declared material realization are the only changes on import, both are recorded, and a check compares the imported geometry with the GLB under the declared conversion.
- Depends on: REQ-001

### REQ-011 — Every physical value that the engine uses is declared and bound to the source revision
- Requirement: Every physical property that the engine uses, which is the collision proxy, the mass, the mass distribution and inertia, gravity, the initial conditions and the anchor and constraint frames, is declared in a record bound to the source revision and mapped deliberately into the engine; nothing is inferred from the imported geometry or set by hand without a declaration.
- Source: RH2 section 5 — "The sidecar records object meaning that must be mapped deliberately into the engine; importing geometry does not automatically implement mass, collision, constraints, or motion authority."
- Source: RH2 section 5, the table — "Build the declared simple collision and physical properties" and "Reconstruct the declared anchor and constraint frames"; RH2 section 5 — "A pendulum check must use the actual declared mass distribution and inertia".
- Source: SE — the existing sidecar admits only objects without a physical body, with prescribed motion and disabled collision; UI — "Metadata for a site, mass, connection, or constraint does not establish destination collision or physics behavior".
- Source: LANG-001 — the collision mode `disabled` "is the only core value", and "No box-body model exists in this profile."; AG — "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence."
- Acceptance: For each trial object a declaration lists every physical value that the engine receives, with its unit and its frame. What OntoKin source states today reaches the engine through the revision-bound sidecar: the parts with their identities, placements and frames, the sites, the hinge with its axis, limits and initial angle, gravity and the units.
- Acceptance: What OntoKin source cannot state today, such as an enabled collision, a collision proxy, the mass and inertia of a box or of another body that is no sphere, and that a body is simulated dynamically, which the sidecar's profile does not admit, is stated in a committed trial declaration that names the same source revision and GLB hash.
- Acceptance: This scope adds no language feature and changes no contract of the product package in order to carry such values: `ontokin.semantic-export/0.1` keeps its identifier, its meaning and its bytes.
- Acceptance: The result record lists every value that the trial declaration supplied, as the declarations that OntoKin source and its sidecar would have to carry before the engine work of stage 5. Carrying them is a semantic change with its own versioned decision and scope, and it is reported as a finding, not started here.
- Acceptance: A mapping table records for each declared value the engine setting to which it was mapped and the unit conversion that was applied. The committed script that builds the scene reads the declaration, and a value typed into the editor by hand is not accepted.
- Acceptance: The record says for every value whether OntoKin source declares it through the sidecar or the trial's declaration supplies it, and no value that the trial supplies is presented as source meaning.
- Acceptance: A property that has no declaration and falls to an engine default is either overridden by a declared value or recorded among the engine settings of the run.
- Depends on: REQ-010

### REQ-012 — Reference conditions and tolerances are declared before the runs
- Requirement: The physics reference conditions and the tolerances of the trial are declared before the runs that they judge: for the import, for the falling box's motion before contact, for the pendulum with its actual declared mass distribution and inertia, and for the replay.
- Source: RH2 section 5 — "Declare the physics reference conditions and tolerances before running. A falling-body check can compare pre-contact motion with the selected gravity and initial conditions. A pendulum check must use the actual declared mass distribution and inertia; do not compare an extended rigid body with a point-mass formula without justification."
- Source: RH2 section 5, the table — "compare replay against the captured motion within declared tolerances".
- Acceptance: A committed record made before the first measured run states for each case the reference conditions and the tolerances: for the import the tolerances of scale, placement, orientation and pivots; for the falling box and the pendulum the gravity, the initial conditions, the duration and the checks with their tolerances; for the replay the tolerance between replayed and captured motion.
- Acceptance: The falling box's reference is its motion before contact under the declared gravity and initial conditions. What happens at and after contact is reported as observed and is judged only by checks that the record declares.
- Acceptance: The pendulum's reference is computed from the declared mass distribution and inertia of the actual body about its constraint. A point-mass formula is used only with a written justification of its error for this body.
- Acceptance: No tolerance is changed after a run in order to pass. A changed tolerance is a dated entry with its reason, and the earlier runs are reported under both values.
- Depends on: REQ-011

### REQ-013 — An asymmetric, dimensioned object is imported and checked
- Requirement: An asymmetric dimensioned object is imported into the installed engine, and its scale, axes and handedness, world placement, orientation, pivots, part correspondence, source revision and a small material sample are checked.
- Source: RH2 section 5, the table, "Calibration import" — "Import an asymmetric dimensioned object. Check scale, axes/handedness, world placement, orientation, pivots, part correspondence, source revision, and a small material sample."
- Source: UI — "Declare the source and destination frames, length scale, handedness, and rotation convention; test with an asymmetric object"; SE — the sidecar declares right-handed coordinates with +Y up, in meters.
- Source: RH2 section 3, change 1 — the trial's outcome "can expose assumptions about scale, frames, part identity, normals, material mapping, collision proxies, and constraint placement."; T276, its summary of RH section 4 — the calibration object is imported "with dimensions, axes, handedness, normals, pivots and part correspondence checked".
- Acceptance: The calibration object has known dimensions, is asymmetric along all three axes so that a mirrored or exchanged axis shows, has more than one part, a placement and orientation that are not trivial, pivots away from the parts' centers, and a small sample of materials.
- Acceptance: Measured in the engine after import, each part's dimensions, world position, orientation and pivot agree with the source values under the declared conversion of length unit, axes and handedness, within the tolerances of REQ-012, and a mirrored result fails the check.
- Acceptance: Each source part corresponds to exactly one object in the engine and each imported object to one source part, and the source revision that the sidecar names is recorded with the import.
- Acceptance: The base color, metallic factor and roughness factor of the material sample, as the engine reports them, are compared with the values that the sidecar records for the delivered GLB, and every difference is recorded as a mapping difference.
- Acceptance: The normals of the imported object are compared with the GLB's normals, and the result is recorded with the method of comparison. RH2's table sets no pass or fail for normals, and none is reported.
- Acceptance: The import is made by a committed script in an unattended editor session, and fixed-view images of the imported object are kept.
- Depends on: REQ-005, REQ-010, REQ-012

### REQ-014 — A falling box is built from its declarations, simulated and recorded
- Requirement: A box with its declared simple collision and physical properties is built in the engine, its drop onto a floor is simulated, and its timestamped transforms are recorded against its stable part ID.
- Source: RH2 section 5, the table, "Falling box" — "Build the declared simple collision and physical properties, simulate a drop onto a floor, and record timestamped transforms against stable part IDs."
- Source: RH2 section 5 — "A falling-body check can compare pre-contact motion with the selected gravity and initial conditions."
- Acceptance: A committed script builds the box and the floor from their declarations of REQ-011: the box as a rigid body with the declared mass and the declared simple collision proxy, the floor as declared.
- Acceptance: After the setup the engine's own report of the box's mass, of its collision shape with its dimensions and of gravity agrees with the declarations under the recorded conversion; this is the result for physical reconstruction in this case.
- Acceptance: The engine simulates the drop, and the capture holds the box's transforms with their simulation times against its stable part ID for the whole run.
- Acceptance: The captured motion before contact agrees with the reference of REQ-012 within its tolerance. The time of first contact, any penetration and the state of rest are reported as observed.
- Depends on: REQ-012, REQ-013, REQ-016, REQ-018

### REQ-015 — A pendulum is reconstructed from its declared anchor and constraint frames and measured
- Requirement: A pendulum is reconstructed in the engine from its declared anchor and constraint frames, its motion is simulated, and the declared constraint and motion checks are measured.
- Source: RH2 section 5, the table, "Pendulum" — "Reconstruct the declared anchor and constraint frames, simulate the motion, and measure the declared constraint and motion checks."
- Source: RH2 section 5 — "A pendulum check must use the actual declared mass distribution and inertia; do not compare an extended rigid body with a point-mass formula without justification."
- Source: SE — the sidecar records a hinge with its parent site, its child site, its axis in the parent site, its limits and its initial angle, as "metadata, not destination constraints".
- Acceptance: A committed script builds the anchor, the body and a hinge constraint whose frames in both bodies come from the declared sites and joint, and whose body has the declared mass distribution and inertia.
- Acceptance: After the setup the engine's own report of the constraint's frames and axis agrees with the declared ones under the recorded conversion, within the tolerances of REQ-012; this is the result for physical reconstruction in this case.
- Acceptance: The engine simulates the motion, the capture holds the body's transforms with their simulation times against its stable part ID, and each check that the record of REQ-012 declares for the constraint and for the motion is reported with its measured value and its tolerance.
- Acceptance: The reference for the motion is the one of REQ-012, computed for the actual body.
- Depends on: REQ-012, REQ-013, REQ-016, REQ-018

### REQ-016 — Collision proxies are simple or convex and are chosen apart from the visual mesh
- Requirement: Every simulated body collides through a simple or convex proxy that is chosen independently of the detailed visual mesh, and the selected collision configuration is verified in the installed build.
- Source: RH2 section 5 — "Choose simple or convex collision proxies independently of the detailed visual mesh. Epic's current collision reference states that an object using `UseComplexAsSimple` cannot itself be simulated; verify the selected configuration in the installed 5.8.4 build. Do not assume a visually detailed tire is an appropriate dynamic collider."
- Acceptance: The collider of every simulated body is a declared simple or convex proxy, and the record gives the proxy's shape and dimensions beside those of the visual mesh.
- Acceptance: No simulated body uses its complex collision as its simple collision.
- Acceptance: The selected configuration is verified by an executed case in the installed build, and the record names the collision settings as the editor reports them. What Epic's reference says is not recorded as verified for the installed build without such an observation.
- Acceptance: The trial draws no conclusion about a tire or another detailed shape as a dynamic collider.
- Depends on: REQ-011

### REQ-017 — The recorded motion is simulated by the engine, not replayed from the GLB
- Requirement: The motion that the trial records is actual simulated motion of the engine, and no animation that is baked into a GLB is presented as a simulation result.
- Source: RH2 section 5 — "Use actual simulated motion. A replay of animation already baked into the GLB would not answer whether the engine can simulate the declared object."
- Source: SE — the existing delivery's motion authority is "OntoKin reference evaluator; destination receives baked playback only".
- Acceptance: The GLB files of the falling box and of the pendulum carry no motion that the engine could play back for the simulated bodies, or the record shows that no imported animation was applied to them.
- Acceptance: The record shows that the bodies were simulated by the engine's physics, and a control run with a different declared gravity changes the captured motion as the reference predicts.
- Acceptance: A result of OntoKin's own evaluator is named as a reference where it serves as one, and is never entered as captured motion.
- Depends on: REQ-010

### REQ-018 — Simulated transforms are recorded automatically by a tested engine-side route
- Requirement: The simulated transforms are recorded automatically, without a person acting during a run, by an explicitly tested engine-side route, with Python used for the editor's setup and orchestration only, and with the engine's settings and the timestamps retained.
- Source: RH2 section 5 — "Use Python for editor setup and orchestration, with an explicitly tested engine-side recording route. Epic's version-pinned 5.8 documentation describes Python as editor-only, not a runtime gameplay language, including in Play in Editor. A Blueprint/C++ or appropriate built-in recording path can supply runtime capture; choose the smallest route that demonstrably works."
- Source: RH2 section 5, the table, "Recording and replay" — "Use an automated capture route, retain engine settings and timestamps".
- Source: RH2 section 2, question 1 — "An unattended editor session is sufficient for the first result. Fully headless operation is a separate capability."; RH, correction 8, in T276 — "Test a concrete capture route; permit a small runtime component if necessary."
- Acceptance: One documented command or sequence starts the editor on the trial's project, builds the scene, runs the simulation and writes the capture, and no person acts between its start and the written capture. An unattended editor session satisfies this, and headless execution is not required.
- Acceptance: The setup and the orchestration are committed Python scripts for the editor. The recording during the simulation is done by an engine-side route, which the record names together with the routes that were tried before it and why it is the smallest that worked.
- Acceptance: The capture holds, for each sample, the simulation time and the transform of each tracked part against its stable part ID, and it holds the settings of the run: the build, the physics settings with the time step and gravity, the frame or step rate and the collision settings.
- Acceptance: The route is tested apart from the physics: a control with a known prescribed motion is recorded, and the capture agrees with what was prescribed within a declared tolerance.
- Acceptance: When the smallest working route needs a toolchain that the Mac lacks, that is reported under REQ-006, and the record says which routes were tried without it.
- Depends on: REQ-005

### REQ-019 — The captured motion is replayed and compared
- Requirement: Each captured motion is replayed in the engine and the replay is compared with the capture within the declared tolerances.
- Source: RH2 section 5, the table, "Recording and replay" — "compare replay against the captured motion within declared tolerances."
- Source: RH section 4, in T276 — "Record separate pass/fail results for import, reconstructed physics, capture, identity preservation and replay."
- Acceptance: Each capture of the falling box and of the pendulum is played back in the engine by an automated route that applies the recorded transforms, and the record names the route.
- Acceptance: The replayed transforms are recorded in turn and compared with the captured ones at the recorded times, and the largest difference is reported against the tolerance of REQ-012.
- Acceptance: The replay uses the capture and no new simulation, which the record shows, and its result is reported apart from the result for capture.
- Depends on: REQ-014, REQ-015

### REQ-020 — Stable part identities survive import, simulation, capture and replay
- Requirement: The stable identity of every source part is preserved through import, simulation, capture and replay by an explicit lookup from source to engine, and it never rests on display names or on identifiers that the engine generates alone.
- Source: RH2 section 5, the table — "record timestamped transforms against stable part IDs", "part correspondence" and the separate result for "identity".
- Source: UI — "Preserve an explicit source-to-destination lookup; do not use display names or generated destination IDs as the only source identity".
- Acceptance: At import a lookup from each source part's stable identity in the sidecar to its object in the engine is created and recorded.
- Acceptance: The same identities key the capture and the replay. A check shows for each run that every recorded track belongs to exactly one source part and that every tracked source part has exactly one track.
- Acceptance: A part whose identity is lost, duplicated or exchanged at any step fails the identity result, which is reported apart from the other four.
- Depends on: REQ-013

### REQ-021 — The bounded case runs three times on the same host, with separate results and observed variability
- Requirement: The bounded case is run three times on the same host, the observed variability is reported, and each run has separate pass or fail results for import, physical reconstruction, capture, identity and replay.
- Source: RH2 section 5, the table, "Repeatability" — "Run the bounded case three times on the same host. Report observed variability and separate pass/fail results for import, physical reconstruction, capture, identity, and replay."
- Acceptance: The whole chain of import, falling box, pendulum, capture and replay is run three times on the owner's Mac with the same build, inputs, declarations, settings and scripts, each time from the same starting state.
- Acceptance: A table gives a pass or a fail for each of the five results in each of the three runs, and a failing run stays in the table.
- Acceptance: The variability among the three runs is reported as observed: for each compared quantity the largest difference between runs, and whether the three captures are identical.
- Acceptance: The report makes no statement about determinism or repeatability beyond these three runs on this host.
- Depends on: REQ-019, REQ-020

### REQ-022 — The trial ends with a bounded pass or a precise reproducible blocker
- Requirement: The trial ends with a recorded go or no-go result: a bounded pass, or a precise blocker that can be reproduced; and a persisting blocker is stated as a receiver risk without another engine being substituted silently.
- Source: RH2 section 5 — "End with a bounded pass or a precise reproducible blocker."; DR, stage 1U — "A bounded pass or exact blocker is recorded."
- Source: RH2 section 6, step 4 — "If a real blocker persists, state the receiver risk explicitly and continue only the independent static work. The physics feasibility result is required before Stage 5."
- Source: RH section 4, in T276 — "Do not replace the accepted Unreal target with another engine silently, and do not let one unresolved adapter consume repeated feature scopes."
- Acceptance: The result record states one of two outcomes. A bounded pass names the cases that passed, the build, the host and the limits within which they passed. A blocker names the exact step, the build, the inputs, the message or observation, and the steps that reproduce it.
- Acceptance: The record gives its go or no-go separately for the two later uses: the import and boundary result, on which stage 3's delivery assumptions rest, and the physics, capture and replay result, which stage 5 requires.
- Acceptance: A result counts as passed only when it passed in each of the three runs of REQ-021. The go for stage 3's delivery assumptions needs the import and the identity result; the go for stage 5 needs physical reconstruction, capture and replay as well.
- Acceptance: A partial result is reported as partial: what passed as passed, and the rest as failed, blocked or not run.
- Acceptance: When a blocker persists, the record states in plain words what stage 3 and stage 5 cannot rely on, STATUS carries that risk, and no other engine or engine family is used in its place without the owner's decision.
- Depends on: REQ-001

### REQ-023 — A new Unreal editor boundary document pins the build, the tested mapping, the capture route and the limits
- Requirement: A new boundary document for the Unreal Engine editor records the pinned build, the mapping as it was tested, the capture route and the limitations, and the existing UEFN document is preserved as historical context.
- Source: RH section 10, the table of documents, in T276 — "New Unreal editor boundary" and "Pin 5.8.4, the tested mapping, capture route and limitations. Preserve the old UEFN document as historical context."; T276, D07 — "the boundary document itself is written by the Unreal scope."
- Source: UI — "A later integration must name one installed receiving product and exact build, pin the relevant API surface, and execute the import in that application."
- Source: RH2 section 5 — "The existing Unreal boundary is conceptual and has no destination-execution result."
- Acceptance: One new document states the installed build and its pin, the import route with its settings, the conversion of length unit, axes and handedness, the mapping of parts, pivots, materials, declared physical values and constraints, the capture and replay route, and the limits and known failures.
- Acceptance: Each of its statements refers to the evidence of an executed case or is marked as not tested, and the material mapping differences of REQ-013 are stated there for stage 2's use.
- Acceptance: The document says that it concerns the Unreal Engine 5.8.x editor and neither UEFN nor Verse nor another engine family, and that it reports a feasibility trial and no destination support.
- Acceptance: `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md` keeps its text, and a link to the new document is the only change permitted in it. The documentation verifier passes with the new document linked from the documentation index.
- Depends on: REQ-022

### REQ-024 — The evidence is actual engine execution, kept outside the checkout with committed manifests
- Requirement: The trial's evidence is actual engine execution, with fixed-view images and captured motion, kept outside the checkout under committed manifests and reproducible instructions, with measured resource results and exact pins.
- Source: RH2 section 7 — "Include actual model-use evidence for the authoring/geometry scope and actual engine-execution evidence for Stage 1U, with fixed-view images and captured motion as applicable." and "For each scope, deliver the relevant source/contract changes, reproducible examples, measured resource results, exact tool/build pins, limitations, and the next unmet gate."
- Source: RH2 section 7 — "Keep generated binaries and rendered outputs outside the checkout; retain their reproducible instructions and evidence references."
- Source: AG — "Core runs cover only executed Python/roles; compatibility/external attestations/visual review require execution."; WF, PROTOCOL section 8 — "an ignored directory on one disk is no backup."
- Acceptance: The evidence of each case comes from execution in the installed engine: the capture, the engine's log of the run, the run's settings, and fixed-view images of the imported object and of the simulated scenes. No result rests on documentation, on a schema or on OntoKin's own evaluator alone.
- Acceptance: Captures, logs, images, the project and the delivered inputs lie outside the checkout under REQ-007, and a committed manifest lists each with its size, its SHA-256, its source revision, the build and the command that produced it.
- Acceptance: Committed are the source of the trial's objects, the declarations, the scripts, the reference calculations, the comparison code, the result tables and the manifests.
- Acceptance: Documented steps recreate the project and rerun the case from a fresh checkout with the pinned engine present, and the report says what a rerun reproduces exactly and what only within the observed variability.
- Acceptance: The captures of the three runs exist in a second copy on another disk, and the manifest gives both places and one hash. The report gives the size of the installation and the measured times of the import and of each run.
- Depends on: None.

### REQ-025 — The trial stays within the 5.8.x editor with ordinary rigid bodies and constraints
- Requirement: The trial stays within the Unreal Engine 5.8.x editor with ordinary rigid bodies and constraints; fully headless execution, UEFN, Verse, a newer engine family, a complete Chaos Vehicles integration, the wheel and axle qualification and the car's simulation are not part of it.
- Source: RH2 section 5 — "Keep fully headless execution, UEFN, Verse, a newer engine family, and a complete Chaos Vehicles integration outside this trial. Qualify one wheel/axle separately before Stage 5's car simulation."
- Source: DR, decision 1 — "UEFN, Verse, the 5.9 preview and a future UE6 adapter stay outside."; DR, "GOAL's deferred domains", live-engine behavior — "the Unreal Engine 5.8.4 editor trial (stage 1U) with ordinary rigid bodies and constraints".
- Acceptance: The trial's project uses the engine's ordinary rigid bodies and constraints, uses no vehicle framework, and builds no wheel, no axle and no car.
- Acceptance: No UEFN, Verse, 5.9 or other-family installation or project is made, and no requirement of this document is judged by headless execution.
- Acceptance: The closing records name the qualification of one wheel and axle as a separate step that precedes stage 5's car simulation.
- Depends on: None.

### REQ-026 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: The checks that AGENTS names for what the scope actually changes are run fresh on the owner's prepared environment, established tests are retained, and main's known failures are classified by the baseline rule.
- Source: RH2 section 7 — "Keep changes focused. Retain established tests and run the checks required for the code actually changed, including source-to-GLB validation, protocol failure/retry cases, and visual inspection where applicable. Classify unchanged baseline failures using the repository's existing policy."
- Source: AG — "Select checks for actual scope; documentation-only changes require documentation and applicable workflow checks below." and "A failure, error or skip that main shows too, with the same test ID and reason, is a known baseline: record it and merge. Only a new or worsened failure blocks."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Acceptance: For the documents and records the documentation verifier and `tools/chat_workflow.py check` are run. Where a file of the product package changes at all, the routine driver, the unit suite, the conformance command and a fresh source-to-GLB validation are run as well.
- Acceptance: The code that compares captures with their references has focused tests, among them a control in which a capture altered beyond its tolerance fails.
- Acceptance: Where a required check also fails on main, the branch's run is compared with main's run on the same host by test ID and reason, both results are kept, and only a new or worsened failure blocks.
- Acceptance: Each check's record names the revision, the interpreter, the command, the result and what was not run. No hosted CI is awaited, and a check that would cost far more than the change it checks is reported to the owner before it is run.
- Depends on: None.

### REQ-027 — An independent reviewer accepts the exact candidate and its evidence
- Requirement: An actual separate reviewer inspects the exact candidate and its evidence against this document's requirements, its mandatory findings are resolved, and the affected changes are reviewed again.
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: RH2 section 7 — "Use the existing requirements, planning, ownership, verification, and integration workflow."
- Acceptance: The review record names the reviewer, the inspected commit, the evidence manifest and a verdict for each requirement of this document.
- Acceptance: The reviewer recomputes from the retained captures at least the falling box's comparison before contact and one comparison of a replay with its capture, checks the identities in the three runs' captures, views the fixed-view images, and reads the boundary document against the evidence.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, the changed parts are reviewed again, and a self-review does not close this requirement.
- Depends on: REQ-026

### REQ-028 — The result is integrated, and the scope closes with what later stages can rely on
- Requirement: The reviewed result is integrated into main under the repository's lease and expected-head procedure with its branch resolved, and the scope closes on records that say what stage 3 and stage 5 can rely on and what the next unmet gate is.
- Source: RH2 section 7 — "Integrate completed work and resolve its branch under the existing repository policy."
- Source: RH2 section 6, step 4 — "**Obtain the import/boundary result before committing to substantial full-car delivery assumptions in Stage 3.**" and "The physics feasibility result is required before Stage 5."
- Source: WF, PROTOCOL section 7 — "Integration order: review against current main; resolve dependencies/conflicts; conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks."
- Acceptance: The integration record names the base, the candidate and the merge commit, the lease's acquisition and release, the checks on the resulting main and their results, and the observed disposition of the branch and the worktree.
- Acceptance: STATUS and CURRENT name the trial's result with its limits, say what the import and boundary result gives stage 3 and whether the physics result that stage 5 requires exists, and name the next unmet gate.
- Acceptance: The closing report says for each requirement of this document whether it is met, with its evidence, and names every requirement that is not met.
- Depends on: REQ-027

### REQ-029 — Results are described within their limits
- Requirement: Every record and document of this scope describes the trial's results within their limits and claims no destination support, no general accuracy of the engine's physics, no result for the car and no advantage.
- Source: RH2 section 1 — "it does not claim that the installation or any later-stage capability is complete."
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus." and "Distinguish represented, constructed, evaluated, exported, destination-validated."
- Source: RH2 section 3, change 1 — "That is an engineering inference from the receiving boundary, not an observed Unreal failure."
- Acceptance: The report states its limits in one place: one host, one pinned build, three objects and three runs; an unattended editor session; a feasibility trial with ordinary rigid bodies and one hinge; tolerances that the scope declared.
- Acceptance: No text of the scope says that Unreal is a supported destination, that OntoKin's semantics are executed by the engine in general, that a wheel, an axle or a car was simulated, or that the engine's physics is accurate beyond the declared checks.
- Acceptance: A statement about the engine that was not observed in the installed build is marked as taken from documentation or as an inference.
- Depends on: None.

### REQ-030 — Failures stay visible
- Requirement: Every failed installation attempt, crash, timeout, refusal, interruption and unknown outcome of the scope is kept in its records and reported, and no earlier evidence is changed.
- Source: RH2 section 7 — "Preserve historical failed evidence rather than rewriting it."
- Source: AG — "Expose unsupported behavior, loss, failure, stale results." and "Timeout proves neither termination nor failure."; WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Acceptance: The report lists every failed or interrupted download, installation step, start of the editor, import, simulation, capture and replay with its cause or with the words "cause unknown", and with the engine's log where one exists.
- Acceptance: A failed run is not replaced silently by a later successful one, and a rerun is recorded as a rerun with its reason.
- Acceptance: No historical record, expectation or tolerance of the repository is changed by this scope, apart from the one link that REQ-023 permits and the one that REQ-002 permits.
- Depends on: None.

## Decisions

- D01 — Two documents from one handoff. RH2 names two scopes that run in separate worktrees and sessions: stage 2 as "the main development scope" and this trial as "the small independent trial". DR says that "Stage 1U and stages 2 to 5 each need their own requirements", and T276 says of stage 1U: "It needs its own requirement document." This capture therefore made one document for stage 1U and one for stage 2 from the same invocation. What both scopes need, the record of the approval with the reaffirmed answers and the coordination of parallel work, appears in both with the same meaning (REQ-002, REQ-003).
- D02 — RH2 is a recommendation that the owner supplied. Its statements about the trial are captured as requirements because the owner made RH2 the subject of this document. They are settled by the owner's approval of this document, not by this capture. RH2 says of itself: "New tolerances, scheduling choices, and acceptance gates above are recommendations." Each checkable statement was compared with the repository and the host, and the tables under "Context and sources" give the results. None was contradicted, and six facts that RH2 does not mention were added.
- D03 — The approval is settled; the selection of the scope is a separate act. RH2 reports the owner's approval of the download and installation and asks that it not be requested again. This document records it as given (REQ-002) and has it used without a renewed request (REQ-005). Starting a scope is a different matter: CUR says that the next action awaits the owner's direction, LOCAL-START-HERE tells a session with no selected scope to report the state and ask, and RH2 leaves this to "the existing requirements, planning, ownership, verification, and integration workflow". REQ-001 therefore asks for the owner's selection as for C276, and says that the selection is no renewed approval of the installation.
- D04 — How the approval reached this document, and what it covers. The approval reached this capture as RH2's report of the owner's statement, in a document that the owner supplied as the argument of the invocation; this capture could not read the conversation in which it was given. Its words cover "downloading and installing Unreal Engine 5.8.4 on the local development machine for OntoKin" and the "Unreal Engine 5.8.x editor target". RH2 adds that a different stable 5.8.x patch may be pinned with a recorded reason, so that needs no new approval (REQ-005). The words name no account and no license act, and no software beyond the engine and what its own installation requires, which includes the installer or launcher of Epic's distribution. RH2 classifies "An account sign-in, insufficient space, or an incompatible toolchain" as "a specific technical blocker, not missing installation approval". REQ-006 therefore has such an obstacle reported precisely, leaves a step that needs the owner in person to the owner, and installs no other software, such as Xcode, under this approval. The owner's approval of this document settles this reading.
- D05 — Xcode and the newer macOS are an open compatibility point, not a requirement. At capture the Mac has no Xcode and runs a macOS newer than the versions that Epic's 5.8 row names, and the page does not say whether the editor runs so. This document does not decide that Xcode is needed. REQ-004 has the point examined at the time of the installation, the first start of the editor is its test, and a confirmed need becomes a blocker under REQ-006.
- D06 — The trial supplies the physical values that OntoKin cannot yet declare, and changes no contract to do so. RH2 asks to build "the declared simple collision and physical properties" and to use "the actual declared mass distribution and inertia", and it expects them from the sidecar. OntoKin cannot declare them today: LANG-001 allows `disabled` as the only collision mode and knows no body model for a box, and the existing sidecar admits only objects without a body. Letting source declare them would be a language and contract change, which AG ties to an explicit versioned decision and which a small trial boxed at two prepared-environment days does not carry. REQ-011 therefore takes from the sidecar everything that it states, has the trial state the rest in a committed declaration bound to the same revision, forbids presenting those values as source meaning, and has the result list them as what OntoKin would have to carry before stage 5. The trial still answers RH2's question, whether the engine can build, simulate and record the declared objects. The owner's approval settles this reading.
- D07 — The trial's tolerances are declared by the scope. RH2 gives no numbers for the import, the falling box, the pendulum or the replay; it asks to "Declare the physics reference conditions and tolerances before running." REQ-012 carries that rule, and the values are the scope's, committed before the first measured run. This is no unsettled requirement: RH2 asks that they be declared and says when.
- D08 — The boundary document belongs to this scope. RH's table of documents asks for a new Unreal editor boundary with "the tested mapping, capture route and limitations", and T276 left it to the Unreal scope because a tested mapping exists only after the trial. REQ-023 carries it. The existing document keeps its text.
- D09 — Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome. Examples are the properties of the calibration object that make an error of axes, pivots or correspondence visible (REQ-013), the control with a changed gravity (REQ-017), the test of the recording route with a prescribed motion (REQ-018), the engine's own report of mass, collision shape and constraint frames as the measure of physical reconstruction (REQ-014, REQ-015), the SHA-256 of the editor's executable (REQ-005) and the second copy of the captures (REQ-024).
- D10 — The five results and the cases. RH2 asks for "separate pass/fail results for import, physical reconstruction, capture, identity, and replay". Import is judged by REQ-013, physical reconstruction by the setup checks of REQ-014 and REQ-015 with REQ-016, capture by REQ-018 with the motion checks of REQ-014 and REQ-015, identity by REQ-020 and replay by REQ-019. REQ-021 reports all five for each of three runs.
- D11 — The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); any step that needs the owner in person, such as a sign-in or the acceptance of license terms (REQ-006); what follows a confirmed need for software that the approval does not name (REQ-006); and the use of another engine or engine family, which RH2 excludes and which would need a new decision (REQ-022). This document records none of them. The installation approval is not among them.
- D12 — How RH2's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH2 section 1: the direction; the trial beside stage 2 | REQ-001, REQ-003 |
| RH2 section 1: the approval, the pin, the components, the build and location | REQ-002, REQ-005 |
| RH2 section 1: sign-in, space and toolchain as blockers | REQ-006 |
| RH2 section 2, question 1 | REQ-005, REQ-013 to REQ-015, REQ-018, REQ-025 |
| RH2 section 2, questions 2 to 4 | The sibling document |
| RH2 section 3, change 1; change 4; change 5 | REQ-003, REQ-013; REQ-008; REQ-003 |
| RH2 section 5, environment preparation | REQ-004, REQ-007, REQ-008 |
| RH2 section 5: GLB and sidecar; deliberate mapping | REQ-010; REQ-011 |
| RH2 section 5, the table: calibration import; falling box; pendulum | REQ-013; REQ-014; REQ-015 |
| RH2 section 5, the table: recording and replay; repeatability | REQ-018, REQ-019; REQ-021 with REQ-020 |
| RH2 section 5: simulated motion; collision proxies | REQ-017; REQ-016 |
| RH2 section 5: Python and the recording route; the separate interpreter | REQ-018; REQ-009 |
| RH2 section 5: reference conditions and tolerances | REQ-012 |
| RH2 section 5: the end of the trial; what stays outside | REQ-022; REQ-025 |
| RH2 section 6, step 1; step 3; step 4 | REQ-002, REQ-001; REQ-003, REQ-006; REQ-022, REQ-028 |
| RH2 section 7: the workflow; checks; deliverables and evidence; outputs outside the checkout | REQ-001, REQ-027, REQ-028; REQ-026; REQ-024; REQ-007 |
| RH section 4, correction 8 and the boundary document, as T276 reproduces them | REQ-022, REQ-019; REQ-018; REQ-023 |
| The repository's workflow and policies | REQ-001, REQ-003, REQ-006, REQ-026 to REQ-030 |

- D13 — Left to implementation planning, within the requirements: the task's identifier, its branch and its directories; the names and places of the record of REQ-002, the dependency record, the declarations, the scripts, the reference calculations, the result tables, the manifests and the boundary document; the installation route and the components, within REQ-005; the directories beside the clone; the three trial objects, their dimensions and whether an existing source serves; the form and place of the trial declaration, within REQ-011; the reference conditions, the checks and every tolerance, within REQ-012; the collision proxies; the recording route and the replay route, within REQ-018 and REQ-019; what counts as a working day and how preparation is told apart from trial time; the fixed views; the number of workers and who reviews, provided that REQ-027 is met; and whether the result is integrated in one step or in several. None of these changes what the owner receives or how success is recognized.
- D14 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.
- D15 — What follows the trial needs its own selection. The qualification of one wheel and axle, the car's simulation in stage 5, headless operation and any wider Unreal integration are each selected by the owner and receive their own requirements. A pass here starts none of them.
- D16 — Normals at import are observed, not judged. T276's summary of RH's import checks names normals; RH2's table of required evidence does not, while RH2's change 1 lists normals among the assumptions that the trial can expose. REQ-013 therefore has the imported normals compared and recorded and sets no pass or fail for them.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH2, "the local agent" and "the local OntoKin development agent" are a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RH2's words "the existing requirements, planning, ownership, verification, and integration workflow".
- Accepted: In RH2, "the local development machine", "the current local Mac" and "the same host" are the owner's Mac. Basis: R276 lists one host, the owner's Mac with macOS 26.6.2 on arm64, which is the machine of the observations G.
- Accepted: In RH2, "the existing local storage convention" is the directory `../OntoKin-local/` beside the clone, with external tools under its `tools` directory and each task's outputs in a directory of their own. Basis: LS, BD and the listing G.
- Accepted: In RH2, "the revision-bound semantic sidecar" is the record that OntoKin's export builds under `ontokin.semantic-export/0.1`, or an explicitly versioned successor of it. Basis: SE, and DR's "versioned semantic sidecar".
- Accepted: In RH2, "stable part IDs" are the stable identities that the sidecar reports for each source part. Basis: SE lists each object with its element identity and its path.
- Accepted: In RH2's repeatability row, "the bounded case" is the whole chain of import, falling box, pendulum, capture and replay. Basis: the row asks for separate results for import, physical reconstruction, capture, identity and replay, which only the whole chain yields.
- Accepted: In RH2, "the accepted version family" is Unreal Engine 5.8.x. Basis: the approval sentence accepts "the Unreal Engine 5.8.x editor target".
- Accepted: RH2 and RH come from the same reviewer. Basis: RH2 says that the owner delegated decisions 2 to 4 "to this reviewer", and DR records that the reviewer of RH resolved questions 2 to 4 at the owner's request.
