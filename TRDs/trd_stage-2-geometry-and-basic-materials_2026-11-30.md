---
schema_version: 2
trd_id: "TRD-20261130-6B197D3A"
title: "Stage 2: geometry and basic materials"
slug: "stage-2-geometry-and-basic-materials"
created_at: "2026-11-30T17:28:37-07:00"
updated_at: "2026-11-30T18:15:32-07:00"
status: "trd_done"
revision: 3
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 2 (sha256 362af20e...5f5077) in conversation on 2026-11-30, in answer to the question whether both documents are approved as they stand."
---

# Task Requirement Document: Stage 2: geometry and basic materials

## Destination

Stage 2 of the direction of 2026-11-30 exists in OntoKin: bounded curved geometry with real openings and three basic materials, at the scale of the compact car, which a model can revise and construct through the concise authoring interface, and whose delivered meshes meet accuracy and validity bounds that were declared beforehand. The work begins with a feasibility checkpoint of two to three working days. That checkpoint ends with three inspectable specimens built from the same reusable geometry operations (a wheel and tire, a curved panel with a real opening, and a small non-car object) and with a recorded decision to keep, narrow or replace the representation. The stage is ready to hand over to the static exterior of stage 3 when the three specimens are reproducible from accepted source, a model constructs or instantiates and revises supported components through documented public tools, the geometry and material checks pass at their declared bounds, previews frame the complete objects, and a representative static assembly of at least 100 visual parts exports within the existing 30,000 ms ceiling. Earlier geometry keeps its meaning, the ordinary ceilings stay, and every historical route answers as it did.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, download, test execution, model session, payment, Git activity, publication or merge. The owner's approval of the Unreal Engine installation, which RH2 reports and REQ-002 records, is untouched by this.

## Captured user intent

U01 — On 2026-11-30 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin: Unreal approval and the next development scope". It gives its date as November 30, 2026 (America/Denver), its audience as "the local OntoKin development agent", the main revision it reviewed as `95892ba5da8017b620b0c0cee13e5984041234b7`, and its status in these words: "independent technical review and decision handoff; repository implementation and Unreal installation were not performed during this review."

This document calls that handoff RH2. It follows RH, the handoff "OntoKin next development recommendations", which the requirements document of C276 (TRD-20261130-430113A4) reproduces. RH2 speaks of its author as "this reviewer", to whom the owner delegated decisions 2 to 4. RH2 is not a file of the repository; it reached this document as the text of the invocation. Its parts that carry requirements for stage 2 are therefore reproduced below, or quoted in the requirements, in RH2's words. RH2's reference markers, such as [R4] and [E2], are left out of the quotations.

RH2 covers two scopes. This document carries stage 2. The Unreal feasibility trial, stage 1U, has its own requirements document, `TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md`, captured from the same invocation; this document summarizes RH2's section 5 and does not turn it into requirements.

### What preceded RH2

The direction record of 2026-11-30 (DR) adopted the owner's change of direction and its seven stages. C276 delivered stages 0 and 1: the concise authoring interface `ontokin.author/0.1`, its adapter and a rendered preview. DR says of the rest: "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."

LR — After C276 closed, at 23:35Z on 2026-11-30, the local session gave the owner a recommendation for the next stage. This document calls it LR; RH2 calls it "the local recommendation" and reviews it. LR recommends "**stage 2 (geometry and basic materials)** next, and holding the Unreal trial (stage 1U) for later." The sentences of LR that RH2 changes are these:

- "Exporting a model of 100 or more parts takes longer than the export time limit. A car will cross that line, and stage 2 is where the geometry representation gets decided."
- "**Its cost is bounded.** The record gives it two to three working days."
- "It needs Unreal Engine 5.8.4 downloaded and installed, which needs your approval, a lot of disk space, and up to two days of environment preparation."
- "Doing it late costs nothing: if Unreal turns out not to work, only stage 5 changes. If you want it done anyway and have the machine time, it can run alongside stage 2 in its own session, because the two don't touch the same files."
- "**The first step** would be a requirements document for stage 2: the wheel and tire, a restricted body panel with an opening, a small example that isn't part of a car, and the two C276 limits above. Then a plan, then execution as task C277, the same way C276 went."

### RH2's direction and the owner's approval

RH2, section 1:

> **Make Stage 2, geometry and basic materials, the main development scope. Begin the approved Unreal installation and the bounded Stage 1U feasibility trial alongside it when local resources permit. Geometry does not need to wait for Unreal.**

RH2 continues: "Retain the existing goal: an AI model should be able to construct and revise dimensioned objects through OntoKin, inspect rendered results, and deliver checked artifacts. The original compact car exterior remains the substantial demonstration. Blender supplies the primary visual feedback; Unreal supplies the selected general-physics experiment."

Under the heading "Installation approval to record", RH2 says: "Alex explicitly approved the following in the conversation that requested this handoff:"

> Alex approves downloading and installing Unreal Engine 5.8.4 on the local development machine for OntoKin and accepts the Unreal Engine 5.8.x editor target.

"This permission is settled. **Do not ask Alex again for approval to download and install Unreal 5.8.4.** Inspect the actual local environment, select the required installation components, and record the installed build and location. Prefer the existing 5.8.4 pin; if a different stable 5.8.x patch is required, record the reason and the exact new pin within the accepted version family. An account sign-in, insufficient space, or an incompatible toolchain would be a specific technical blocker, not missing installation approval."

On who decided: "Alex also delegated decisions 2–4 to this reviewer. Their resolved answers appear below. This handoff adds the explicit installation permission and refines the next scope; it does not claim that the installation or any later-stage capability is complete."

### RH2's answers to the four questions

RH2, section 2: "The exact questions from the earlier local proposal are preserved in the C276 requirements document under “Captured user intent,” in the paragraph labeled LP. They already have adopted answers in the November 30 direction record. Reaffirm those answers with the following implementation boundaries rather than returning them as unanswered questions."

| Question | Decision | Reason and boundary |
| --- | --- | --- |
| 1. Accept the Unreal 5.8.x editor, plain rigid bodies and constraints first, and an early trial with a go/no-go result? | **Yes. Use Unreal 5.8.4 initially. Download and installation are approved.** | Run calibration import, a falling box, a pendulum, and automatic recording of simulated transforms. An unattended editor session is sufficient for the first result. Fully headless operation is a separate capability. Qualify one wheel and axle before simulating the car. |
| 2. An original car to class dimensions? | **Yes: an original compact passenger car, exterior only.** | Include wheels, glazing, lamps, and a simple chassis/physics representation. Defer the interior, engine bay, opening panels, and a complete vehicle simulator. Original proportions avoid making manufacturer-specific reconstruction the acceptance test. |
| 3. One evolving authoring profile, versioned per stage? | **One coherent current authoring experience; stage releases for delivery, compatibility-driven contract versions.** | Do not automatically create another complete source-language, agent-protocol, store, and export family for every feature. Preserve historical meanings and defaults. Introduce a version or explicit migration when compatibility requires it. |
| 4. Native curves, Manifold when first needed, no OpenCASCADE? | **Restricted native curves and surfaces first; optional Manifold for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone.** | Test the required wheel and opening-panel geometry before expanding the implementation. Keep a narrow backend boundary. Native-first does not justify building a general Boolean or trimming kernel. |

RH2 on the car's dimensions: "Keep the compact-car design targets already preserved in the C276 requirements document. They are proposed dimensions for an original design, not measurements of a production vehicle."

| Parameter | Initial design target |
| --- | --- |
| Overall length | 4,300 mm |
| Body width, excluding mirrors | 1,800 mm |
| Overall height | 1,450 mm |
| Wheelbase | 2,600 mm |
| Front and rear track, wheel center to wheel center | 1,550 mm |
| Front and rear overhang | 850 mm each |
| Nominal ground clearance | 140 mm |
| Nominal tire | 205/55 R16; calculated nominal diameter 631.9 mm |

"Encode these as named source parameters with declared dependencies. The nominal tire diameter is `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`; it is not a measured loaded rolling diameter. Stage 2 needs representative components at this scale, not the complete car."

### RH2's five changes to the local recommendation

RH2, section 3, opens: "The local agent is right that geometry is the next main product dependency. A wheel, tire, and curved panel with an opening will test whether the representation is sufficient before the complete exterior depends on it. The non-car example and the preview correction also belong in this scope." It then lists "Five changes":

1. "**Keep Unreal early.** The adopted roadmap explicitly calls Stage 1U parallel work. Its outcome can expose assumptions about scale, frames, part identity, normals, material mapping, collision proxies, and constraint placement. It is reasonable to keep geometry independent; it is not supported to say that late discovery costs nothing. That is an engineering inference from the receiving boundary, not an observed Unreal failure."
2. "**Include the authoring-interface connection.** C276's concise interface reaches only construction-0.1 through Agent/0.2. It replaces authored literal initializers and leaves project creation to a host command. Existing surface and material routes are outside that interface. New geometry must become available through the current model-facing workflow."
3. "**Narrow the export claim.** C276 observed a 32–35 second export failure for one animated 100-part rack on the owner's Mac under the 30,000 ms ceiling. Source evaluation took approximately 0.8 seconds. This is a concrete performance problem, but not a universal “100 or more parts” limit, and it does not establish the eventual car's part count or static-export cost."
4. "**Correct the time estimates.** The adopted two-to-three-working-day box applied to the first authoring increment, C276. The Unreal wording is up to two days of trial work in a prepared environment. Neither establishes Stage 2's duration or two days of installation time. Use a new short feasibility box and estimate the rest from its outcome."
5. "**Coordinate parallel work explicitly.** Separate geometry and Unreal worktrees can reduce interference, but shared metadata, task records, and integration files may overlap. Assign ownership and serialize shared-record updates and integration. Do not assume the two scopes touch no common files."

### RH2 on stage 2

RH2, section 4, is headed "Stage 2: first prove the representation, then complete the capability". It has five parts: 4.1 "First checkpoint: a bounded geometry feasibility increment", 4.2 "Make the geometry usable by a model", 4.3 "Define accuracy, topology, and materials before evaluating the result", 4.4 "Diagnose export cost and fix the relevant scaling problem" and 4.5 "Correct preview framing without losing useful comparisons". Their sentences are quoted in the requirements that carry them. Two passages of section 4.1 frame the whole stage.

On the checkpoint: "Use **two to three working days as a newly proposed scope-control box for the first Stage 2 checkpoint**, not a promise to finish all geometry and materials. It should end with inspectable specimens and a decision about the representation. Estimate the remaining Stage 2 work after this checkpoint." And: "The three specimens should use the same reusable geometry operations:"

| Specimen | What must be demonstrated |
| --- | --- |
| Wheel and tire | Distinct named components; an explicit axle frame; an actual inner opening; editable radius, width, and profile dimensions; a bounded revolved profile. |
| Curved panel with an opening | A restricted window or wheel-arch example with real missing surface geometry and a defined boundary. State whether it is an open surface or a closed thin solid. |
| Non-car object | A small curved enclosure or instrument housing with an opening, built from the same operations and editable through the same tools. |

On its end: "**Exit decision:** continue if the three specimens can be represented, delivered, and edited coherently. Otherwise narrow the admitted geometry or change the implementation/backend before building the exterior. Preserve the working result and state the exact failed requirement if the box expires."

### RH2's order and completion gates

RH2, section 6:

1. "**Record this approval and reaffirm the four answers.** Reconcile with current main and the local working tree before assigning task identifiers. C277 is a reasonable next label only if it is still unused."
2. "**Start Stage 2's feasibility checkpoint as the main task.** Put the wheel/tire, real opening panel, non-car reuse, current-interface access, accuracy method, export diagnosis, and preview correction into its local requirements and plan."
3. "**Begin Unreal installation and the small independent trial.** Use a separate worktree/session when resources allow. If machine load requires serialization, complete the short geometry checkpoint, then run the trial; an installation problem should not stop independent geometry work."
4. "**Obtain the import/boundary result before committing to substantial full-car delivery assumptions in Stage 3.** If a real blocker persists, state the receiver risk explicitly and continue only the independent static work. The physics feasibility result is required before Stage 5."
5. "**Complete Stage 2 against the functional gates below, then build the static exterior.** Reassess the representation if the model cannot make useful edits or if curves, seams, and openings fail the declared quality checks."

The handover condition: "Stage 2 is ready to hand over to Stage 3 when the three specimens are reproducible from accepted source, the model can construct/instantiate and revise supported components through documented public tools, geometry/material checks pass at declared bounds, previews frame the complete objects, and a representative static assembly meets the export gate. Record any remaining animated-export limitation explicitly."

Section 6 ends with conditions for stage 3, which this document does not cover: "At the first body shell, inspect proportions and highlight continuity and ask whether the model can change the proportions through public tools. At the completed static exterior, perform at least two meaningful localized edits that preserve unrelated parts and complete a non-car task. That is the adopted point to reassess formal comparison readiness. Preserve the historical runner and C253–C275 evidence; do not restart the old admitted trial or claim an advantage from these engineering demonstrations."

### RH2 on local execution and closeout

RH2, section 7:

- "Use the existing requirements, planning, ownership, verification, and integration workflow. This review is not itself a generated TRD or an implementation plan. The installation permission and answers 2–4 are already resolved; do not turn them back into permission questions. Apply any remaining workflow requirements to the concrete selected scope."
- "Keep changes focused. Retain established tests and run the checks required for the code actually changed, including source-to-GLB validation, protocol failure/retry cases, and visual inspection where applicable. Classify unchanged baseline failures using the repository's existing policy. Preserve historical failed evidence rather than rewriting it."
- "For each scope, deliver the relevant source/contract changes, reproducible examples, measured resource results, exact tool/build pins, limitations, and the next unmet gate. Include actual model-use evidence for the authoring/geometry scope and actual engine-execution evidence for Stage 1U, with fixed-view images and captured motion as applicable. Integrate completed work and resolve its branch under the existing repository policy. Keep generated binaries and rendered outputs outside the checkout; retain their reproducible instructions and evidence references."
- "One record needs interpretation: the C276 report retains an earlier sentence saying GOAL wording awaits approval. The subsequent OWNER-DECISIONS record confirms approval, and the adopted direction uses that wording. Do not reopen that approval; use the later decision when reconciling current status."

### RH2 on the Unreal trial, outside this document's requirements

RH2's section 5, "Stage 1U: a small early Unreal feasibility result", asks for an inspection of the actual host before installation, for the engine and its outputs to be kept outside the source checkout, and for five steps of evidence in Unreal Engine 5.8.4: a calibration import, a falling box, a pendulum, recording and replay, and three repeated runs. These are the requirements of the sibling document named above, not of this one. Two of its consequences reach stage 2 and are carried here: the two scopes are coordinated and neither waits for the other (REQ-003), and differences in how Unreal maps the three basic materials are disclosed once the trial supplies evidence (REQ-017).

### RH2's own limits

RH2 ends: "This review examined repository documents and relevant implementation code and checked primary external documentation. It did not run OntoKin tests, inspect the current local Mac, or execute Unreal. Numerical outcomes attributed to C276 are its recorded results. New tolerances, scheduling choices, and acceptance gates above are recommendations."

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `95892ba5da8017b620b0c0cee13e5984041234b7`. That revision equals the remote main at capture, and it is the revision that RH2 reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-30 | That RH2 is the subject of this document |
| RH2 | The handoff, cited by its sections 1 to 7 and its parts 4.1 to 4.5 | The direction, the owner's approval, the four answers with their boundaries, the stage's requirements, gates and order |
| RH | The first handoff, "OntoKin next development recommendations", cited as T276 reproduces it | Conditions for stage 2 that RH2 keeps and does not repeat in full: corrections 4 to 7, 9 and 10, and RH's section 5 |
| LR | The recommendation that the local session gave the owner at 23:35Z on 2026-11-30, read at capture from the record of that session on the owner's Mac. It is not a repository file | What RH2 means by "the local recommendation". No requirement rests on LR alone |
| G | Live observation at capture, from 23:50Z on 2026-11-30 to 00:30Z on 2026-12-01 (16:50 to 17:30 America/Denver): `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git branch -a`, `git ls-remote --heads origin`, a reading of the files that RH2 cites, text searches, `sw_vers`, `sysctl`, `df`, the interpreter version and listings of the tools directory beside the clone | The heads, the clone's state, the facts that RH2 states about the code, and the host |
| WEB | A web search at capture for RH2's statement about Manifold. Search results only; no page was opened | The table "External statements looked up at capture", and no more |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The adopted direction: the four decisions, the stages, the time boxes, the dispositions of GOAL's deferred domains and the pause of formal comparison |
| T276 | `TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md`, TRD-20261130-430113A4, revision 2 | LP's four questions; RH's conditions for later stages; the design targets; how C276 asked for the owner's choice of model |
| R276 | `docs/engineering/authoring-loop-c276/REPORT.md` | C276's results and limits: what the interface reaches, the export failure at 100 parts, the clipping, the lenient normal comparison |
| M276 | `docs/engineering/authoring-loop-c276/MEASURES.md` | The 100-part fixture and the measured export times |
| OD | `docs/engineering/authoring-loop-c276/OWNER-DECISIONS.md` | The owner's approval of GOAL's wording, and the bounds of the model authorization of C276 |
| SP | `docs/engineering/authoring-interface/SPECIFICATION.md` | The identity, bounds, operations, handles, render request and known failures of `ontokin.author/0.1` |
| IF | `ontokin/authoring/interface.py` | The service binding, how an edit replaces an authored literal, and project creation as a host command |
| PV | `ontokin/authoring/blender_studio.py`, `preview.py` and `preview_settings.py` | How a preview is framed and how the framing is stored and reused |
| SF | `ontokin/surface.py` | The existing native loft mesh and its material factors |
| SE | `ontokin/semantic_export.py` | What the existing semantic sidecar admits |
| LANG-003 | `docs/language-design/OK-LANG-003-parameterized-exterior-surfaces-and-material-regions.md` | The adopted surface contract: elliptical sections, facets, flat-shaded normals, its statement on approximation |
| ENG-001 | `docs/engineering/OK-ENG-001-core-reference-implementation-and-conformance-plan.md` | The evaluator's numerical tolerances |
| ENG-002 | `docs/engineering/OK-ENG-002-3d-scene-animation-export-and-visual-validation.md` | The export's output tolerances, its statement on sphere tessellation, and the exporter and viewer validation |
| ENG-003 | `docs/engineering/OK-ENG-003-native-surface-glb-export.md` | The surface export's vertex tolerance, and what that delivery does not provide |
| ENG-006 | `docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md` | Local checks and the owner's direction against paid execution |
| ENG-009 | `docs/engineering/OK-ENG-009-development-integration-and-branch-lifecycle.md` | Integrated development, the entry boundary of an experimental capability, the legacy regression cohort and main's known failures |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, the rule on dependencies, no paid execution, proportion |
| GL | `GOAL.md` | The current priority, the selected and deferred domains, the invariants and the ordinary ceilings |
| ST | `STATUS.md` | That C276 is complete, that stage 2 and stage 1U are not started, and the strict-normal failure |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next action awaits the owner |
| LS | `docs/development/LOCAL-SETUP.md` | The profiles, worktrees and driver output beside the clone and outside every checkout |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, the local section of `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, parallel work, verification, independent review, integration, the lease and the closing state |

### Terms

- Stage: one of the seven stages 0, 1, 1U, 2, 3, 4 and 5 of DR. This document covers stage 2.
- Checkpoint: the first part of stage 2, boxed at two to three working days, which ends with the specimens and the exit decision. Completion: the state in which stage 2 is ready to hand over to stage 3.
- Specimen: one of the three objects of RH2's table: the wheel and tire, the curved panel with an opening, and the non-car object.
- Operation: a reusable geometry operation that this scope adds, such as a piecewise cubic profile, a section loft or restricted patch, a revolution, or a mirror or reuse.
- Parametric representation: the curve or surface that new source denotes, as distinct from the triangles that approximate it. Its contract is the specification that states what the source means and how the approximation is bounded.
- Opening: a part of a surface where geometry is absent inside a defined boundary. A region that is only colored differently is no opening.
- Open surface and closed thin solid: the two kinds that a panel may declare. An open surface has free boundary edges and no thickness; a closed thin solid encloses a volume of positive thickness.
- Mesh deviation: the largest distance between the parametric representation and the triangles delivered for it.
- Concise interface: `ontokin.author/0.1`, the experimental authoring interface of C276, with its MCP adapter. MCP is the Model Context Protocol, by which a model's client lists and calls tools.
- Accepted revision: the revision of `.ok` source that the store holds as accepted.
- Construction action: an operation of the public interface by which a client adds or instantiates a reusable component, as distinct from changing a number in a prepared scene.
- Model session: one conversation of an AI model whose client is connected to the adapter. An intervention is anything that a person or another agent adds to a model session after its instructions.
- Animated rack: the fixture `examples/authoring/rack-100` of C276, 100 parts with authored motion, whose GLB export exceeded the ceiling.
- Static assembly: a source fixture without authored motion. A visual part is one part of it that has delivered geometry.
- Ordinary ceilings: the source execution ceilings of 100,000 operations and 30,000 ms.
- Historical routes: the 22 Agent protocols `ontokin.agent/0.1` to `ontokin.agent/0.22` with their source profiles and GLB contracts.
- The Unreal trial: stage 1U, the sibling scope, with its own requirements document.
- Integrator: the one session that owns the shared records STATUS and CURRENT and the integration into main (WF, PROTOCOL section 4).
- The owner's Mac: the macOS 26.6.2 arm64 machine on which C272 to C276 ran and on which this capture made the observations G.

### State observed at capture

- The clone's main and the remote main both stand at `95892ba5da8017b620b0c0cee13e5984041234b7`. The clone has one worktree, no stash, no work branch and a clean tree.
- CUR names no active task and no execution mode. Its next action has the status `awaiting_user_direction`, and its suggested task is "The owner's choice of the next stage of the direction", with the words "Each needs its own requirements and the owner's selection". ST lists stage 2 and stage 1U under "Not started".
- No task directory, no branch and no text with the label C277 exists in the repository's Markdown and JSON files, among the local branches or on the remote.
- The concise interface binds one service, `ontokin.agent/0.2`, and one source profile, construction-0.1. An edit replaces an authored literal and refuses every other parameter as `not_editable`. Creating a project is a host command, `create_project`, and no operation of the interface (IF, SP).
- The semantic sidecar that the concise interface delivers is built by `build_semantic_manifest` under the contract `ontokin.semantic-export/0.1`, profile `construction-primitives/0.1`. Its admission accepts the geometry kinds box, sphere and empty, and refuses any other (SE).
- The existing surface route is a different one: source version 0.3 with profile surface-0.1, served by `ontokin.agent/0.3` and delivered as `ontokin.glb/0.3`. Its lofts join 2 to 64 elliptical sections with 8 to 64 facets, divisible by four, and flat-shaded normals; a material holds a linear color, a metallic factor and a roughness factor (LANG-003, SF). ENG-003 names "smooth surfaces" among what that delivery does not provide.
- `pyproject.toml` declares `dependencies = []`.
- The host is macOS 26.6.2, build 25G83, on arm64: an Apple M3 Ultra with 28 cores and 96 GiB of memory. `.venv/bin/python` reports Python 3.12.13. The tools directory beside the clone holds `blender-4.3.2-macos-arm64` and `blender-5.2.5-macos-arm64`. The clone's volume has about 2.5 TiB free, and the internal disk about 489 GiB.
- Not run at capture: the test suite, the routine driver, the environment doctor, any Agent request, any export, any Blender process and any model call. The readiness of the visual-verification profile, which R276 reports as prepared, was not checked again.

### RH2's statements checked at capture

| RH2's statement | Checked against | Result |
| --- | --- | --- |
| RH2 reviewed main `95892ba5` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| LP's four questions are preserved in the C276 requirements document, and DR holds their adopted answers | T276, "Captured user intent"; DR, "The four decisions" | Agrees |
| The design targets are preserved in the C276 requirements document; the tire's nominal diameter is 631.9 mm | T276, the summary of RH's section 7 | Agrees. 16 × 25.4 + 2 × 205 × 0.55 = 406.4 + 225.5 = 631.9. The targets also satisfy 2,600 + 850 + 850 = 4,300 |
| "The adopted roadmap explicitly calls Stage 1U parallel work" | DR, the stage table | Agrees: "1U. Unreal feasibility, parallel" |
| The concise interface reaches only construction-0.1 through Agent/0.2, replaces authored literal initializers and leaves project creation to a host command; the surface and material routes are outside it | R276; SP; IF | Agrees. R276 lists `ontokin.agent/0.1` and `ontokin.agent/0.3` to `ontokin.agent/0.22` as not reachable |
| C276 observed an export failure of 32 to 35 s for one animated 100-part rack under the 30,000 ms ceiling; evaluation took about 0.8 s | R276; M276 | Agrees: "the existing exporter's time for 100 animated parts exceeds the ordinary 30,000 ms ceiling on this host", "its evaluation (0.8 s)" |
| The box of two to three working days applied to C276; the Unreal wording is up to two prepared-environment days | DR, "Time boxes" | Agrees |
| `surface.py` joins elliptical sections at ordered stations, limits facets to 8 to 64, assigns per-triangle normals and carries base color, metallic and roughness | SF; LANG-003 | Agrees. The facet count must also be divisible by four. RH2 calls this code "a useful starting point" that "does not establish the new curved opening-panel or tire representation" |
| C276 records clipping in the three-quarter view; the scale comes from the bounding diagonal, and stored framing is reused | R276; SP; PV | Agrees: the scale is the diagonal's length times the margin 1.15, one scale for all four views, and the first preview's framing is stored and reused |
| C276's normal comparison is a nearest-normal match at a shared position | R276 | Agrees: "the nearest GLB normal at the same position, which is lenient at box corners" |
| The C276 report still says that GOAL's wording awaits approval; the later owner-decisions record confirms the approval | R276, result 1; OD; DR | Agrees: OD records the answer "Approve as drafted", and DR states the wording as approved |
| The ordinary ceilings are 100,000 operations and 30,000 ms | GL | Agrees |
| C276 records macOS 26.6.2 arm64 and CPython 3.12.13 | R276; G | Agrees, and both still hold at capture |

None of RH2's statements was contradicted. Seven facts that RH2 does not mention were added:

- The sidecar of the concise interface admits only box, sphere and empty geometry. New geometry delivered through that interface therefore needs a sidecar that can describe it, under an explicit version (REQ-019, REQ-033).
- OntoKin has so far made no statement about the distance between a curved surface and its triangles. ENG-002 says of its sphere tessellation that it "does not claim a maximum deviation between the complete triangle surface and the ideal sphere", and LANG-003 that "the specification does not claim exact curved geometry". The 1.0 mm bound is a new kind of statement. LANG-003 gives the analytic form such a bound can take for a round section of radius R with N facets, the sagitta R(1 − cos(π/N)) (REQ-014).
- The existing surface delivery is flat-shaded by decision: LANG-003 "deliberately chooses **flat-shaded triangle normals**". Smooth regions are new (REQ-011, REQ-018).
- Tolerances that already bind the evaluator and the export: ENG-001 gives the evaluator's scalar error as at most max(1e-12, 1e-12 × abs(reference)); ENG-003 limits the surface's local vertex error to 0.00001 m; ENG-002 fixes 0.001 m, 0.001 rad and 0.000001 s for exported position, orientation and time; SP sets the render path's import check to 0.000001 m (REQ-013).
- The owner's authorization of model sessions in C276 was bounded to that scope: "at most 6 headless sessions" (OD). Stage 2 needs its own (REQ-024).
- The label C277 is unused at capture (REQ-001).
- LR could be read at capture, and the sentences that RH2 changes are reproduced above.

### External statements looked up at capture

| RH2's statement | What the search results showed | Result |
| --- | --- | --- |
| Manifold's upstream documentation requires manifold input meshes and describes mesh Boolean operations | The results describe it as a geometry library for creating and operating on manifold triangle meshes, with a mesh Boolean algorithm whose output is guaranteed manifold; Python bindings are published as `manifold3d` | Agrees. No page was opened, and no version was selected |

RH2's other external sources concern the Unreal trial. The sibling document records what was looked up for them.

## In scope

- The frame of the work: the owner's selection, the task record in local mode, the one record of the Unreal approval and the reaffirmed answers, and the coordination with the Unreal trial.
- The checkpoint: its box of two to three working days, the three specimens, the exit decision and the estimate of the remaining work.
- The geometry: a small set of reusable operations, the contract of the new parametric representation, named shared boundaries, smooth regions and sharp edges, real openings, and the preservation of every existing geometry meaning.
- The car's design targets as named source parameters with declared dependencies, and specimens at that scale.
- Accuracy and validity: the tolerances declared beforehand, the mesh deviation bound of 1.0 mm with its method, the validity of meshes by their declared kind, and part identities that do not depend on mesh numbering.
- Basic materials: rubber, basic paint and chrome with the existing opaque factors, their check and a small rendered test set, in Blender first and the web GLB view next.
- The normal check for smooth geometry.
- Model use: the new geometry and materials in the concise interface, a bounded public construction action, a model's revision and construction of supported components, its recovery from refusals, and the owner's choice of the model.
- Export cost: the measurement by phase, the optimization of the measured cause, the static gate at 100 visual parts, the disposition of the animated case, and the limits of any separate tessellation work.
- The preview's framing.
- Delivery: versioning by compatibility, the dependency boundary, outputs outside the checkout, the checks, the independent review, the integration and the handover to stage 3, honest limits and visible failures.

Affected at capture, by name: `ontokin/` as the product package that receives the geometry, and within it `ontokin/authoring/` for the interface, its registry, card and help, and the preview; new files for the contract, the operations, the specimens, the static assembly, the tests and the manifests, at places that the plan chooses; `docs/engineering/authoring-interface/` for the interface's specification; a new record for the approval and the reaffirmed answers; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/` if the plan skill is invoked; a directory beside the clone for generated outputs; and the owner's Mac, for the pinned Blender 5.2.5 and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no choice of model and no authorization of a model session.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Stage 1U, the Unreal trial: the installation of Unreal Engine, the import, the simulation, the recording and the new Unreal editor boundary document. They are the sibling document's. The qualification of one wheel and axle in the engine is later than both.
- Stage 3 to stage 5: the body shell and the complete static exterior, panels in their final number, glass, lamps and their assembly; texture and normal-map detail; authored motion; engine simulation of the wheel and the car. The two reassessments that RH2 places at the first body shell and at the completed static exterior belong to stage 3.
- The complete car. RH2: "Stage 2 needs representative components at this scale, not the complete car."
- The car's interior, its engine bay, opening panels and a complete vehicle simulator, which DR and RH2 defer.
- Clearcoat, tinted-glass behavior, textures and normal maps, unless one proves essential to a selected specimen; then it is recorded as a decision with its reason (REQ-017).
- A general Boolean kernel, a general trimming kernel for arbitrary patches, OpenCASCADE, and Manifold without a demonstrated closed-solid Boolean need.
- A consolidation of the stores, a migration of all historical routes and a rewrite of the 22 routes. RH2: "Whole-store consolidation and migration of all historical routes are not prerequisites."
- A new file format or delivery contract for static scenes. RH2: "static means a source fixture without authored motion; it does not require a new file format or delivery contract."
- A formal comparative trial, a remeasurement of C275, a new admission of the trial runner and a restart of the old admitted trial. DR pauses them until stage 3 passes.
- An assembly size beyond the gate of REQ-027. RH2: "Set any additional assembly size from the actual Stage 3 design rather than claiming unlimited scale."
- Changes to language semantics outside the new, explicitly identified geometry, and any change to an adopted contract, an expectation, a tolerance or a frozen evidence file.
- Repairing main's known baseline failures, hosted CI, Git LFS or another storage service, and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of destination support, of a release or of product acceptance.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled before a task identifier is assigned, and under its own task record in the existing repository workflow.
- Source: RH2 section 7 — "Use the existing requirements, planning, ownership, verification, and integration workflow." and "Apply any remaining workflow requirements to the concrete selected scope."
- Source: RH2 section 6, step 1 — "Reconcile with current main and the local working tree before assigning task identifiers. C277 is a reasonable next label only if it is still unused."
- Source: DR — "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."; CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: RH2 section 7 — "Do not reopen that approval; use the later decision when reconciling current status."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task identifier is chosen after that reconciliation and is unused at that time in `docs/workflow/tasks/`, in the registry, among the branches and on the remote; C277 is used only if it is still unused then.
- Acceptance: The task record names the execution mode `local`, names `95892ba5da8017b620b0c0cee13e5984041234b7` as the revision that RH2 reviewed, and lists the decisions made after that revision on which it relies.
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
- Acceptance: It carries the four answers with the decision and the boundary of RH2's table, says who decided what (the owner on question 1 and on the installation, the reviewer on questions 2 to 4 at the owner's delegation), and keeps the eight design targets as proposals for an original design.
- Acceptance: No sentence of the record, of STATUS or of CURRENT presents the installation approval or one of the four answers as awaiting the owner.
- Acceptance: The requirement is shared with the requirements document of stage 1U, and one record satisfies both. The scope that starts first writes the record and has it integrated into main on its own, as a documentation-only change; the other scope takes it from main and writes no second one. The record is on main before this scope's first change of the product package is integrated.
- Depends on: REQ-001

### REQ-003 — The stage and the Unreal trial run beside each other without blocking or racing
- Requirement: This scope and the Unreal trial run as separate scopes that neither wait for each other nor race: each has its own worktree, branch, environment and owned files, one integrator owns the shared records, and shared-record updates and integration are serialized.
- Source: RH2 section 3, change 5 — "Separate geometry and Unreal worktrees can reduce interference, but shared metadata, task records, and integration files may overlap. Assign ownership and serialize shared-record updates and integration. Do not assume the two scopes touch no common files."
- Source: RH2 section 1 — "Geometry does not need to wait for Unreal."; RH2 section 6, step 3 — "If machine load requires serialization, complete the short geometry checkpoint, then run the trial; an installation problem should not stop independent geometry work."
- Source: WF, PROTOCOL section 4 — "Independent writers use explicit separate worktrees and branches with owned files." and "One integrator owns shared STATUS, CURRENT, acceptance and integration updates; workers own explicitly assigned paths and return results and commit identities to the integrator."
- Acceptance: While both scopes are open, each works in its own worktree and branch with its own environment, and this scope's task record names the paths it owns, the shared files that only the integrator writes, and the other scope's task.
- Acceptance: No commit of this scope's branch changes a path that the other scope's record names as owned, and the two scopes' changes to STATUS, CURRENT and other shared records reach main one after the other under the lease, never as competing changes.
- Acceptance: No requirement of this document waits for a result of the Unreal trial, and a blocker of the trial is recorded in the trial's records and holds back no step here.
- Acceptance: When the machine's load makes the two interfere, the checkpoint of this scope is completed first and the trial runs after it, and the task record says so.
- Acceptance: A contract or file that both scopes could change, such as the semantic sidecar contract `ontokin.semantic-export/0.1`, is assigned to one scope in both task records before either changes it. Changes of the sidecar and of the export belong to this scope; the Unreal trial changes no product contract and takes what it needs from main.
- Depends on: REQ-001

### REQ-004 — The checkpoint is boxed at two to three working days and ends with specimens and an exit decision
- Requirement: The stage begins with a feasibility checkpoint that is planned against a box of two to three working days, ends with the three inspectable specimens and a recorded decision about the representation, and is followed by an estimate of the remaining stage-2 work.
- Source: RH2 part 4.1 — "Use **two to three working days as a newly proposed scope-control box for the first Stage 2 checkpoint**, not a promise to finish all geometry and materials. It should end with inspectable specimens and a decision about the representation. Estimate the remaining Stage 2 work after this checkpoint."
- Source: RH2 part 4.1 — "**Exit decision:** continue if the three specimens can be represented, delivered, and edited coherently. Otherwise narrow the admitted geometry or change the implementation/backend before building the exterior. Preserve the working result and state the exact failed requirement if the box expires."
- Source: DR, stage 2 — "otherwise revise the restricted representation or backend before extending it."; AG — "Never change expectations to pass tests."
- Source: RH2 section 3, change 4 — "Use a new short feasibility box and estimate the rest from its outcome."; DR, "Time boxes" — "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Source: RH2 section 6, step 2 — the checkpoint's content: "the wheel/tire, real opening panel, non-car reuse, current-interface access, accuracy method, export diagnosis, and preview correction"; RH2 section 6, step 5 — "Reassess the representation if the model cannot make useful edits or if curves, seams, and openings fail the declared quality checks."
- Acceptance: The plan states the checkpoint's box in working days and the inspectable result at its end, and the task record notes the working days actually used. The box is recorded as a scope-control proposal, not as a measured duration and not as a promise to finish the stage.
- Acceptance: At the end of the checkpoint a dated exit decision is recorded with one of three outcomes: continue with the representation, narrow the admitted geometry, or change the implementation or backend. It says for each of the three specimens whether it can be represented, delivered and edited coherently, with the evidence.
- Acceptance: When the box expires with a specimen unmet, the working result is preserved as committed source and evidence, the exact failed requirement of this document is named, the owner is told in plain words, and the same task is not simply continued.
- Acceptance: After the exit decision the remaining stage-2 work is estimated from the checkpoint's outcome, and the estimate is recorded with the same standing as the box.
- Acceptance: After the checkpoint, when the model cannot make useful edits or when curves, seams or openings fail their declared checks, the representation is reassessed in a recorded decision with the same three outcomes before more is built on it.
- Acceptance: An outcome that narrows the admitted geometry or changes the backend so that a requirement of this document can no longer be met as written is recorded as a proposed revision of this document and shown to the owner, whose approval covers this document's exact content; no requirement is silently dropped or reworded.
- Depends on: REQ-001

### REQ-005 — One small set of reusable operations builds all three specimens
- Requirement: The three specimens are built from one small set of reusable geometry operations, starting from the smallest sufficient subset of piecewise cubic profiles, section lofts or restricted patches, revolution, and mirror or reuse; the operations are general, none is written for one particular specimen, and no general Boolean or trimming kernel is built.
- Source: RH2 part 4.1 — "The three specimens should use the same reusable geometry operations" and "Start with the smallest sufficient subset of piecewise cubic profiles, section lofts or restricted patches, revolution, and mirror/reuse."
- Source: RH2 section 2, question 4 — "Test the required wheel and opening-panel geometry before expanding the implementation. Keep a narrow backend boundary. Native-first does not justify building a general Boolean or trimming kernel."
- Source: DR, "GOAL's deferred domains", broad syntax — "Stays deferred. Stage 2 adds only a limited native curve and surface implementation (restricted cubic profiles, section lofts, a surface of revolution, mirror and reuse), each needing its own requirements."
- Acceptance: The specification lists every operation that this scope adds, with its parameters and its declared limits, and each operation is bounded: a source cannot make it produce an unbounded number of segments, sections or triangles.
- Acceptance: Each specimen's source uses only operations of that list and constructs that existed before, and the non-car specimen uses no operation that the two car specimens do not use.
- Acceptance: A search of the implementation finds no branch that is specific to the wheel, the tire, the panel or the non-car object.
- Acceptance: An operation outside RH2's subset is added only with a recorded reason that names the specimen requirement which needs it, and the scope adds no general Boolean operation and no trimming of arbitrary patches.
- Depends on: REQ-006

### REQ-006 — The new parametric representation has an explicit contract
- Requirement: The new parametric representation has an explicit, identified contract that states what the source means, what is authoritative in it, and how its mesh approximation is bounded.
- Source: RH2 part 4.1 — "Any new parametric representation needs an explicit contract stating what the source means and how its mesh approximation is bounded."
- Source: RH, correction 4, in T276 — on making exact curves authoritative and resolution an export setting: "Use that design for the new curve mode. Existing polygon loft contracts make their emitted triangles authoritative; preserve that meaning."
- Source: RH, correction 6, in T276 — "Specify and test arithmetic, traversal, subdivision and serialization behavior. Python alone supplies no whole-pipeline guarantee."
- Source: ENG-009 section 2 — "An incomplete capability must have an actual enforceable entry boundary, such as its explicit source/profile or Agent/destination version."; AG — "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence."
- Acceptance: A specification of the representation is committed before the first specimen is judged. It states the source constructs, the curve or surface that each denotes, their units and frames, their limits and the diagnostics for input outside the limits.
- Acceptance: The contract says that the curve or surface which the source denotes is authoritative and that a delivered mesh approximates it at a declared tessellation quality. It says where that quality is set, that changing it changes no source meaning, and how the mesh deviation is bounded at a given quality.
- Acceptance: The representation is entered only by a source that names it explicitly, and a source that does not name it is compiled and delivered exactly as at the base revision.
- Acceptance: The contract states the arithmetic, the order of traversal, the subdivision rule and the serialization on which a repeated build depends. A test builds each specimen twice on the owner's Mac and compares the delivered bytes, and the result is reported as measured on that host, not as a guarantee for others.
- Acceptance: The representation is reported as experimental in discovery, in the entry document and in the card, with its supported behavior, its limits and its known failures.
- Depends on: REQ-001

### REQ-007 — Existing geometry keeps its meaning
- Requirement: Every existing geometry keeps its meaning: sources of the existing primitive, extrusion, loft and surface routes are compiled and delivered exactly as before, and none acquires an exact-curve interpretation.
- Source: RH2 part 4.1 — "Preserve old geometry meanings. Existing triangle-defined lofts must not silently acquire a new exact-curve interpretation."
- Source: RH section 5, in T276 — "Existing loft profiles define admitted visual geometry through emitted triangles. Do not reinterpret old files under the new rule."; RH2 section 2, question 3 — "Preserve historical meanings and defaults."
- Source: ENG-009 section 2 — "Earlier source, Agent and destination bindings retain their meanings."; AG — "Never change expectations to pass tests."
- Acceptance: The existing tests of the primitive, extrusion, loft and surface routes pass at the scope's final revision with unchanged expectation and fixture files, and the routine driver's conformance, construction and surface steps pass as they do at the base revision.
- Acceptance: The existing loft of `ontokin/surface.py` keeps its admitted inputs and its emitted triangles and normals. Where a file of the existing geometry code changes at all, the change is listed with the legacy tests that cover it.
- Acceptance: No existing example, fixture or frozen evidence file is edited to use the new representation; new examples are new files.
- Depends on: None.

### REQ-008 — The wheel and the tire are distinct components around an explicit axle frame
- Requirement: A wheel and a tire exist as two distinct named components around an explicit axle frame, each made from a bounded revolved profile, with an actual inner opening and with editable radius, width and profile dimensions, at the scale of the nominal 205/55 R16 tire.
- Source: RH2 part 4.1, specimen table — "Distinct named components; an explicit axle frame; an actual inner opening; editable radius, width, and profile dimensions; a bounded revolved profile."
- Source: RH2 section 2 — "Stage 2 needs representative components at this scale, not the complete car." and "The nominal tire diameter is `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`; it is not a measured loaded rolling diameter."
- Source: DR, stage 2 — "Wheel and tire, restricted body patch with an opening, and a small non-car example."
- Acceptance: Accepted source defines the wheel and the tire as two components with their own stable identities, and an inspection through the concise interface lists both with their parameters.
- Acceptance: The axle is an explicit named frame in the source, both components are revolved about its axis, and an inspection reports the frame with its position and orientation.
- Acceptance: Each component is generated by revolving a profile whose number of segments and whose angular resolution have declared limits.
- Acceptance: The specimen has an actual inner opening: at least the tire is a ring whose delivered mesh has no face inside its inner boundary, which a check on the decoded GLB shows. A disc that is only covered or colored does not count.
- Acceptance: Radius, width and the profile's dimensions are named parameters. An executed edit of each through the concise interface is accepted, changes the delivered geometry accordingly, and leaves the other component's identity and values unchanged.
- Acceptance: With the design targets of REQ-012 the tire's evaluated outer diameter equals 631.9 mm within the declared tolerance for source dimensions, and the records call it a nominal diameter.
- Depends on: REQ-005, REQ-012, REQ-019

### REQ-009 — The curved panel has a real opening and declares its kind
- Requirement: A curved panel exists as a restricted window or wheel-arch example in which the surface geometry inside a defined boundary is absent, and its source declares whether the panel is an open surface or a closed thin solid.
- Source: RH2 part 4.1, specimen table — "A restricted window or wheel-arch example with real missing surface geometry and a defined boundary. State whether it is an open surface or a closed thin solid."
- Source: RH2 part 4.1 — "A painted window region does not satisfy the opening requirement."; RH, correction 5, in T276 — "Separate material regions from openings. Actual openings need removed faces or restricted trimming and consistent shared boundaries."
- Source: RH2 part 4.1 — "If the selected opening can be represented directly with bounded topology, it does not automatically require Manifold."
- Acceptance: The panel's parametric surface is curved, and its delivered mesh is not planar.
- Acceptance: The opening's boundary is a named curve of the source with at least one editable dimension. The delivered mesh has no face inside it, and the mesh edges along the opening form closed loops that lie on the declared boundary within the bound of REQ-014.
- Acceptance: The source states the panel's kind, an inspection reports the same kind, and the validity checks of REQ-015 are those of that kind.
- Acceptance: An executed edit of the opening's dimension through the concise interface is accepted and changes the opening in the delivered mesh, and the opening stays real after the edit.
- Acceptance: The report says whether the opening was made by direct bounded topology or by a Boolean operation, and why.
- Depends on: REQ-005, REQ-019

### REQ-010 — A small non-car object is built from the same operations
- Requirement: A small non-car object, a curved enclosure or instrument housing with an opening, is built from the same operations as the car specimens and is edited through the same tools.
- Source: RH2 part 4.1, specimen table — "A small curved enclosure or instrument housing with an opening, built from the same operations and editable through the same tools."
- Source: RH2 section 3 — "The non-car example and the preview correction also belong in this scope."; RH, correction 10, in T276 — "Maintain a small non-car generalization case for each new capability family. Reuse it across stages."
- Acceptance: The object is committed source that is no part of the car's design, and it has a real opening by the criteria of REQ-009.
- Acceptance: It is inspected, edited and previewed through the same operations of the concise interface and the same card as the wheel and the panel, and an executed edit of one of its dimensions is accepted.
- Acceptance: The geometry code, the interface, the adapter and the render path contain no branch that is specific to it, which a search of their code shows.
- Acceptance: The report names it as the non-car generalization case of this capability family, to be reused in later stages.
- Depends on: REQ-005, REQ-019

### REQ-011 — Shared boundaries are named and reused, and smooth regions and sharp edges are defined
- Requirement: Where adjacent surfaces must meet, their shared boundary has an explicit name and both surfaces reuse its sampled positions, and the source defines which regions are smooth and which edges are intentionally sharp.
- Source: RH2 part 4.1 — "Give shared boundaries explicit names and reuse their sampled positions where adjacent surfaces must meet. Define smooth regions and intentional sharp edges."
- Source: RH2 part 4.3 — "Require finite coordinates, nondegenerate triangles, consistent winding, intentional seam behavior, and correctly bounded openings."
- Acceptance: The specimens contain at least one boundary that two adjacent surfaces share, and the source gives it a name that an inspection reports.
- Acceptance: Along every named shared boundary the two surfaces' boundary vertices in the delivered mesh have identical coordinates, value for value, so that a check on the decoded GLB finds neither a gap nor an overlap.
- Acceptance: Every surface region is declared smooth or faceted, and every intentional sharp edge is declared. A check on the decoded GLB shows that the delivered normals follow the declaration: inside a region declared smooth the corner normals of faces that meet at a shared position agree within an angular tolerance declared beforehand, and across a declared sharp edge they differ.
- Acceptance: A seam of a revolved or closed surface is treated as its contract states, and the report says for each specimen where its seams lie and how they are delivered.
- Depends on: REQ-005

### REQ-012 — The car's design targets are named source parameters with declared dependencies
- Requirement: The eight design targets of the compact car are encoded as named source parameters with declared dependencies, as proposed dimensions of an original design, and the specimens take their scale from them without the complete car being built.
- Source: RH2 section 2 — "Keep the compact-car design targets already preserved in the C276 requirements document. They are proposed dimensions for an original design, not measurements of a production vehicle." and the table of targets under "Captured user intent".
- Source: RH2 section 2 — "Encode these as named source parameters with declared dependencies. The nominal tire diameter is `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`; it is not a measured loaded rolling diameter. Stage 2 needs representative components at this scale, not the complete car."
- Source: RH2 section 2, question 2 — "Original proportions avoid making manufacturer-specific reconstruction the acceptance test."
- Acceptance: Accepted source holds the eight targets as named parameters with units: overall length 4,300 mm; body width, excluding mirrors, 1,800 mm; overall height 1,450 mm; wheelbase 2,600 mm; front and rear track 1,550 mm; front and rear overhang 850 mm each; nominal ground clearance 140 mm; and the tire designation 205/55 R16.
- Acceptance: The tire's nominal diameter is no authored literal. The source derives it from the rim diameter of 16 inches, the section width of 205 mm and the aspect ratio of 0.55, it evaluates to 631.9 mm, and an edit of one of the three changes it.
- Acceptance: Every dependency among the targets that the source declares is evaluated from its inputs and listed in the report, and for each an edit of one input is shown to change the dependent value.
- Acceptance: Each specimen dimension that has a counterpart among the targets is taken from these parameters, and no body shell and no complete car is built.
- Acceptance: The records call the targets proposals for an original design and compare the specimens with no production vehicle.
- Depends on: REQ-001

### REQ-013 — Tolerances are declared before the implementation that they judge, in four kinds
- Requirement: The numerical tolerances of the stage are written into the task's requirements before the implementation that they judge, and they keep four kinds apart: source dimensions, mesh approximation error, export and import numerical error, and visual quality.
- Source: RH2 part 4.3 — "Before implementation, put numerical tolerances in the local requirements. Distinguish source dimensions, mesh approximation error, export/import numerical error, and visual quality."
- Source: RH2 part 4.3, on the 1.0 mm target — "it does not replace stricter existing export/import tolerances."
- Source: ENG-001 — scalar error "at most `max(1e-12, 1e-12 × abs(reference))`"; ENG-003 — "Surface local vertex error must not exceed `0.00001 m`"; ENG-002 section 6.1 — position `0.001 m`, orientation `0.001 rad`, time `0.000001 s`; SP — import check tolerance of the render path `0.000001 m`.
- Acceptance: The task's requirements hold one table of tolerances that names the kind of each row, and each row is committed before the first commit that implements the geometry which it judges.
- Acceptance: The row for source dimensions says how closely an evaluated dimension must equal its authored or derived value; the evaluator's existing tolerance of ENG-001 is its starting value, and the row is not looser than that. The row for mesh approximation error holds 1.0 mm (REQ-014). The rows for export and import numerical error hold the existing limits of ENG-002, ENG-003 and SP unchanged.
- Acceptance: Visual quality has no number in the table. It is judged in fixed views by stated criteria (REQ-017, REQ-018), and no numerical tolerance is reported as a statement about visual quality.
- Acceptance: Every tolerance that the scope declares itself, such as the angular tolerances of REQ-011 and REQ-018, is in the table before the implementation that it judges. A setting that is no tolerance, such as the tessellation quality of REQ-027 or the margin of REQ-030, is entered before the test that checks it. A later change of any value is a dated entry with its reason, and no value is loosened after a failure in order to pass.
- Depends on: REQ-001

### REQ-014 — Mesh deviation is at most 1.0 mm, shown by a bound and not by samples alone
- Requirement: For the first specimens the largest deviation between the declared parametric representation and its delivered mesh is at most 1.0 mm at car scale, over the surface interiors, the opening boundaries and the profile curves, and this is established by an independent analytic bound or by a documented verification method.
- Source: RH2 part 4.3 — "**Suggested new starting target:** at car scale, use a maximum permitted curve/surface-to-mesh deviation of 1.0 mm against the declared parametric representation for the first specimens. Cover the admitted surface interiors and opening boundaries as well as the profile curves. Adopt a tighter value only when the required shape or fixed-view inspection justifies it."
- Source: RH2 part 4.3 — "This is a proposed engineering target, not a manufacturing specification or an existing OntoKin result; it does not replace stricter existing export/import tolerances. Use an independent analytic bound or a documented verification method; sampled observations alone should not be presented as a proof of an unsampled global maximum."
- Source: LANG-003 — "A constant-radius round section of radius `R` has ideal-to-polygon radial sagitta `R(1-cos(π/N))`."; ENG-002 — its sphere tessellation "does not claim a maximum deviation between the complete triangle surface and the ideal sphere."
- Acceptance: For each specimen at its declared tessellation quality a bound on the deviation is derived and recorded for the surface interiors, for every opening boundary and for the profile curves, and each bound is at most 1.0 mm.
- Acceptance: The bound comes from an analytic argument about the admitted curves and surfaces or from a verification method whose document says what it proves and what it does not. A maximum over sampled points is reported as an observation and never as the bound.
- Acceptance: The method is independent of the tessellation code that it judges: it does not take that code's own estimate as its reference.
- Acceptance: A control lowers a specimen's tessellation quality until the bound exceeds 1.0 mm, and the check fails on it.
- Acceptance: The report calls 1.0 mm an engineering target that RH2 proposed, gives the derived bounds beside it, and makes no statement about manufacturing accuracy. A tighter value is adopted only with a recorded reason from the required shape or from the fixed-view inspection.
- Depends on: REQ-006, REQ-013

### REQ-015 — Delivered meshes are valid by their declared kind
- Requirement: Every delivered mesh of the new geometry has finite coordinates, nondegenerate triangles, consistent winding, intentional seam behavior and correctly bounded openings; a declared closed solid passes its closure and validity checks; and a declared open panel is not rejected for being open.
- Source: RH2 part 4.3 — "Require finite coordinates, nondegenerate triangles, consistent winding, intentional seam behavior, and correctly bounded openings. A declared closed solid must pass its closure and validity checks."
- Source: RH2 part 4.3 — "For the admitted restricted geometry, reject self-intersections and zero or negative thickness when a closed thin solid is claimed; bounded construction constraints are sufficient if they establish those properties. A declared open panel should not be rejected merely because it is open."
- Source: SF — the existing closed loft "is geometrically watertight by position, but not an indexed welded manifold."
- Acceptance: A check on the decoded GLB of each specimen shows finite coordinates, no triangle of zero area, and a winding that agrees with the declared outward side.
- Acceptance: For a declared closed solid the check shows closure by position, with every face edge matched by a neighboring face, and a positive enclosed volume. The contract states which notion of closure it checks.
- Acceptance: For a declared closed thin solid, a source whose dimensions give zero or negative thickness, or whose admitted surfaces would intersect themselves, is refused with a diagnostic that names the parameter. The refusal rests on a check or on construction constraints that the contract shows to be sufficient for the admitted geometry.
- Acceptance: A declared open surface passes with its free boundary edges, which the check reports as the declared boundaries and openings; a free edge that is neither fails.
- Acceptance: A refused source leaves the accepted revision and its artifacts unchanged.
- Depends on: REQ-006

### REQ-016 — Part identity does not depend on triangle or vertex numbering
- Requirement: The identity of a source part is preserved independently of the numbering of triangles and vertices, which can change with tessellation.
- Source: RH2 part 4.3 — "Preserve source part identity independently of triangle and vertex numbering, which can change during tessellation."
- Source: SF — "Source identity comes from section/material keys. The generated vertex offsets are not stable under topology changes."
- Acceptance: A change of the tessellation quality, and an edit that changes a specimen's triangle count, leave every part's stable identity, name and path unchanged in inspection, in the GLB's metadata and in the sidecar.
- Acceptance: No identity that the interface, the GLB metadata or the sidecar reports is derived from a vertex or triangle index, and named boundaries, regions and openings keep their names across such a change.
- Acceptance: A test builds one specimen at two tessellation qualities and compares the reported identities.
- Depends on: REQ-006

### REQ-017 — Rubber, basic paint and chrome reuse the existing opaque factors and are checked in a small test set
- Requirement: Rubber, basic paint and chrome are expressed with the existing opaque physically based factors of base color, metallic and roughness; their decoded values are checked, and a small material test set is rendered under fixed lighting in Blender first and checked in the web GLB view next.
- Source: RH2 part 4.3 — "Reuse the existing opaque physically based material factors for **rubber, basic paint, and chrome**. Check their decoded values and render a small material test set under fixed lighting. Keep clearcoat, tinted-glass behavior, textures, and normal maps as subsequent qualified increments unless one is essential to a selected specimen. Blender is the first visual destination; check the web GLB view next and disclose any Unreal mapping differences when Stage 1U supplies evidence."
- Source: DR, "GOAL's deferred domains", appearance and textures — "**Selected, bounded:** metallic/roughness materials for rubber, basic paint and chrome, then clearcoat and tinted glass, each qualified with a small material test set in the pinned destinations".
- Source: RH, correction 7, in T276 — "Parser recognition or exporter support is insufficient evidence of faithful import. Test a small material set in the exact pinned destinations."
- Acceptance: The three materials are source values with a base color, a metallic factor and a roughness factor, each is used by at least one specimen, and each can be changed through the concise interface.
- Acceptance: A check decodes the delivered GLB and compares each material's base color, metallic factor and roughness factor with the source values under the documented conversion to the file's number format.
- Acceptance: One small test set shows the three materials under committed, fixed lighting. It is rendered with the pinned Blender 5.2.5, its images are bound to their revision, GLB, renderer and settings, and the report says what was looked at and what was found.
- Acceptance: The same GLB is checked in the web GLB view, and the differences between the two destinations are reported.
- Acceptance: Differences in Unreal's mapping of the three materials are disclosed when the Unreal trial supplies evidence, in this scope's records or, after this scope has closed, in the trial's. No statement about Unreal's rendering is made before that evidence exists.
- Acceptance: No clearcoat, tinted-glass behavior, texture or normal map is added unless a recorded decision shows that a selected specimen cannot be delivered without it.
- Depends on: REQ-006

### REQ-018 — Normals of smooth geometry are checked by correspondence, and the strict-normal failure stays visible
- Requirement: The normals of the new smooth geometry are checked by a method more discriminating than C276's nearest-normal match, with explicit face and corner correspondence where it is available; seams and highlight continuity are assessed; and the historical strict-normal failure stays visible.
- Source: RH2 part 4.3 — "New smooth geometry needs a more discriminating normal check than C276's nearest-normal match at a shared position. Use explicit face/corner correspondence where available, assess seams and highlight continuity, and keep the historical strict-normal failure visible. A pleasing render alone does not qualify normal preservation."
- Source: R276 — "the normal comparison takes, at each corner, the nearest GLB normal at the same position, which is lenient at box corners"; ST — "Strict-normal failure/finite Blender shading loss remain; exact save/reopen persistence does not imply lossless normals."
- Acceptance: The comparison of the normals that the renderer imported with the GLB's own normals follows the correspondence of faces and corners where the importer preserves it, and is no nearest match at a shared position. It reports the largest angular difference against a tolerance declared beforehand. Where the correspondence is not available, the report says so and what the weaker comparison can miss.
- Acceptance: A control changes one corner normal at a seam or a sharp edge, and the check fails on it.
- Acceptance: The seams of each specimen and the continuity of highlights across its smooth regions are assessed in fixed views, and the report says by which method and what was found.
- Acceptance: STATUS and the report keep the strict-normal failure as failed, and no render is cited as evidence that normals are preserved.
- Depends on: REQ-011

### REQ-019 — The new geometry and materials are reachable through the concise interface
- Requirement: The new geometry and the three materials are available through the current concise authoring route, which is extended only as far as they need and keeps its concise results, scoped inspection, request reconciliation, revision-bound artifact handles and its refusal and recovery behavior.
- Source: RH2 section 3, change 2 — "New geometry must become available through the current model-facing workflow."
- Source: RH2 part 4.2 — "Extend the current concise authoring route only as far as the selected geometry and materials need. Whole-store consolidation and migration of all historical routes are not prerequisites."
- Source: RH2 part 4.2 — "Keep concise results, scoped inspection, request reconciliation, and revision-bound artifact handles. New geometry must retain the refusal and recovery behavior already demonstrated by C276."
- Source: SP — the interface is "a wrapper around the existing program service bound to **`ontokin.agent/0.2`**: source profile **construction-0.1**"; AG, check table, "Agent interface" — "Execute actual protocol cases, including failure/retry; schemas are insufficient."
- Acceptance: Through the concise interface and its adapter a client discovers, inspects and edits the parameters of the new geometry and the three materials, obtains the GLB and the sidecar of the result as handles, and requests its preview. The entry document and the card say how.
- Acceptance: The result of a one-part edit of a specimen holds no evaluated state of an unchanged part, no mesh arrays and no artifact bytes; mesh data are reached only through scoped, paged inspection or through a handle. The byte size of the routine one-part edit of each specimen is recorded beside C276's value for the rack.
- Acceptance: Executed protocol cases on the new geometry show the behavior that C276 demonstrated: an invalid candidate and a stale revision are refused with the unchanged accepted revision named, a lost or late response is an unknown outcome that is reconciled by its request identity, and a repeated request is applied at most once.
- Acceptance: The interface keeps its own identifier, a changed public behavior of it gets a new version under REQ-033, and every historical route answers exactly as at the base revision.
- Acceptance: The registry lists the new operations and source features with their support state, and the report says which historical routes and stores the interface still does not reach. No store is consolidated and no historical route is migrated in order to deliver this.
- Acceptance: At the checkpoint this holds for the new geometry of the specimens; the three materials are reachable in the same way by completion.
- Depends on: REQ-006

### REQ-020 — A bounded public construction action exists and is documented
- Requirement: The public interface offers a bounded construction action, such as adding or instantiating a reusable component, and the supported construction path is named and documented; changing numbers in a completely prepared scene is not counted as construction.
- Source: RH2 part 4.2 — "A prepared reusable specimen is acceptable for the first feasibility test. Full Stage 2 completion must also demonstrate a bounded public construction action, such as adding or instantiating a reusable component. Changing numbers in a completely prepared scene alone does not establish that a model can construct the later car."
- Source: RH2 part 4.2 — "The local plan should name the supported construction path and test a model using it."
- Source: SP, "Limits and known failures" — "Edits set authored literal initializers only; a parameter without an authored literal is refused as `not_editable`. Creating a project is a host command, not an operation."
- Acceptance: The plan names the supported construction path before it is implemented, and the specification, the card and the help describe the action with its arguments, its limits and its refusals.
- Acceptance: Through the action a client adds or instantiates a reusable component in an accepted project. The new component has its own stable identity, and the existing components keep theirs.
- Acceptance: The action is bounded: the kinds of component and the arguments that it accepts are declared, a request outside them is refused, and it runs under the ordinary ceilings.
- Acceptance: The action checks the expected revision and can be reconciled by its request identity like an edit, and a refused construction leaves the accepted revision unchanged and names it.
- Acceptance: The action is required for the completion of the stage and not for the checkpoint, where a prepared reusable specimen suffices.
- Depends on: REQ-019

### REQ-021 — A model revises the specimens through the supported route
- Requirement: An AI model, working only through the public interface, discovers and inspects the relevant component parameters, changes a wheel or tire dimension and an opening dimension, changes one basic material, inspects the rendered revision and makes a justified second edit, while an unrelated sibling keeps its stable identity and its relevant geometry and material values.
- Source: RH2 part 4.2 — the model is required to: "Discover and inspect the relevant component parameters.", "Change a wheel/tire dimension and an opening dimension.", "Change one basic material through the same supported route.", "Inspect the rendered revision and make a justified second edit." and "Preserve an unrelated sibling's stable identity and relevant geometry/material values."
- Source: T276, its summary of RH section 5 — the acceptance prototype includes "a model-created edit to each relevant dimension through the authoring interface".
- Source: RH2 section 6, step 5 — "Reassess the representation if the model cannot make useful edits or if curves, seams, and openings fail the declared quality checks."
- Acceptance: At the checkpoint the record of a model session shows, on prepared specimens, an accepted model-created edit of a wheel or tire dimension, of an opening dimension and of a dimension of the non-car object, each through the public interface.
- Acceptance: For the completion of the stage the records show in addition a change of one basic material through the same route, a preview request for the resulting revision, the delivery of that preview to the model as an image, and a second accepted edit whose reason the model states in its own words and which refers to what the preview shows.
- Acceptance: Every action of the model on the project is a tool call of the production adapter, and the instructions given to the model do not supply the second edit.
- Acceptance: After each accepted edit a comparison that reads the stored source and artifacts directly shows that an unrelated sibling component kept its stable identity, its geometry parameters and its material values.
- Acceptance: When the model cannot make a useful edit, the failure is recorded with its cause and enters the exit decision of REQ-004 or a reassessment of the representation; a later success does not silently replace it.
- Depends on: REQ-008, REQ-009, REQ-010, REQ-017, REQ-024

### REQ-022 — The model's sessions include an invalid request and a stale revision
- Requirement: In the model's sessions an invalid dimension or topology request is refused and the model recovers, and an edit against a stale revision is rejected, with the accepted source and the unaffected parts preserved in both cases.
- Source: RH2 part 4.2 — "Recover from an invalid dimension or topology request; reject a stale revision."
- Source: RH2 part 4.2 — "New geometry must retain the refusal and recovery behavior already demonstrated by C276."
- Acceptance: In a model session a request with an invalid dimension or an invalid topology for the new geometry is refused with a diagnostic that says what is wrong, and the record shows what the model did next and that its next valid edit was accepted.
- Acceptance: In a model session an edit against a revision that is no longer accepted is rejected with the current accepted revision named, and the record shows what the model did next.
- Acceptance: After each of the two a comparison of the stored accepted source and artifacts with their state before shows no change.
- Acceptance: The account says how each situation arose: by the model's own action, by its instructions, or by a second client that changed the store.
- Depends on: REQ-015, REQ-021

### REQ-023 — A model constructs or instantiates a supported component through the public action
- Requirement: For the completion of the stage a model constructs or instantiates a supported component through the documented public construction action and then revises it through the same interface.
- Source: RH2 section 6 — "the model can construct/instantiate and revise supported components through documented public tools".
- Source: RH2 part 4.2 — "The local plan should name the supported construction path and test a model using it."
- Acceptance: The record of a model session shows a construction or instantiation through the action of REQ-020, the resulting accepted revision with the new component's stable identity, and an accepted edit of a parameter of that component.
- Acceptance: The model's instructions name the task and the card and do not contain the tool calls, and whatever a person or another agent adds to the session is recorded as an intervention.
- Acceptance: The delivered GLB of the resulting revision passes the checks of REQ-014 and REQ-015, and its preview frames the complete object.
- Depends on: REQ-020, REQ-021

### REQ-024 — The owner names and authorizes the model, and the sessions are recorded as engineering evidence
- Requirement: Which model performs the exercise, through which client, with which settings and at whose cost is the owner's recorded choice, made before the first model session of this scope, and every session is recorded with its model, settings, inputs, interventions and actual outcomes as engineering evidence, not as a comparative benchmark.
- Source: RH2 part 4.2 — "Record the model, settings, inputs, interventions, and actual outcomes; this is engineering evidence, not a new comparative benchmark."
- Source: RH2 section 7 — "Include actual model-use evidence for the authoring/geometry scope".
- Source: OD — the authorization of C276 covered "at most 6 headless sessions" of that scope; T276, REQ-030 — "no model call and no paid execution starts without it."; AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: A record made before the first session names the model, the client and its version, the settings, how a session is started, what a session can see besides the interface, and the owner's authorization with its date and its ceiling.
- Acceptance: The account of the sessions reproduces the instructions, lists every intervention with its reason, and gives for each tool call its name, the bytes of its result and its duration, and every failure, refusal and repeated call with what the model did next.
- Acceptance: The committed account contains no account identifier, no email address and no home-directory path; the raw session records stay outside Git under REQ-035.
- Acceptance: The account names the model, the number of sessions and the objects, and says that it supports no statement about other models, other objects or an advantage over another workflow.
- Acceptance: Tests of the adapter with a scripted client need no such authorization and are never counted as model sessions.
- Depends on: REQ-001

### REQ-025 — The export cost is measured by phase, on the unchanged animated rack and on a static assembly
- Requirement: The unchanged animated 100-part rack of C276 is exported again on the named host and compared with a representative static assembly that uses the new geometry, with the time separated into compiling and evaluating, tessellating, sampling motion, encoding, validating and rendering.
- Source: RH2 part 4.4 — "Reproduce the unchanged C276 animated rack on the named host. Compare it with a representative static assembly using the new geometry. Here, static means a source fixture without authored motion; it does not require a new file format or delivery contract. Separate time spent compiling/evaluating, tessellating, sampling motion, encoding, validating, and rendering."
- Source: RH2 section 3, change 3 — "This is a concrete performance problem, but not a universal “100 or more parts” limit, and it does not establish the eventual car's part count or static-export cost."
- Source: M276, on `examples/authoring/rack-100` — "the export then **fails** at the service's ordinary 30,000 ms ceiling (about 32 to 35 s on this host)".
- Acceptance: The export of `examples/authoring/rack-100` is run again at the scope's base revision on the owner's Mac with unchanged source, and its outcome and time are recorded beside C276's.
- Acceptance: A static assembly that uses the new geometry is exported on the same host, and a table gives for both runs the time of each phase: compiling and evaluating, tessellating, sampling motion, encoding, validating, and rendering where a preview is made. A phase that does not occur in a run is marked as absent.
- Acceptance: The table is committed with the commands that reproduce it, the revision, the interpreter and the host. The report names the phase or phases that carry the cost and states no cause that the measurement does not show.
- Acceptance: The records describe C276's observation as one animated 100-part fixture on one host, and not as a limit at 100 parts.
- Depends on: REQ-001

### REQ-026 — The measured cause is what is optimized, and no historical contract loses animation data silently
- Requirement: The optimization addresses the cause that the measurement shows, and a static delivery, where one is introduced, has explicit behavior and removes no animation data from a historical contract.
- Source: RH2 part 4.4 — "Optimize the measured cause. Reusable mesh caching or avoiding unnecessary work may help, but neither is established as the cause by this review. A static delivery mode must have explicit behavior; do not silently remove animation data from a historical contract to obtain a faster result."
- Source: AG — "preserve prior defaults/behavior/diagnostics/budgets/release gates." and "Never change expectations to pass tests."
- Acceptance: Each optimization is recorded with the measured phase that it addresses and with the measurement before and after it on the same fixture and host.
- Acceptance: The GLB of every existing fixture under its historical contract is byte-identical before and after the optimization, or the difference is a recorded, versioned change of that contract; no historical contract delivers less animation data than before.
- Acceptance: Where a delivery without animation tracks is introduced, it is requested explicitly, documented with what it omits and reported in the artifact's metadata, and a source with authored motion is never delivered through it silently.
- Depends on: REQ-025

### REQ-027 — A representative static assembly of at least 100 visual parts exports within 30,000 ms
- Requirement: A representative static assembly of at least 100 visual parts, with realistic curved components and repeated instances at the declared tessellation quality, exports within the existing 30,000 ms ceiling on the selected host, and its resource use is recorded.
- Source: RH2 part 4.4 — "Proposed Stage 2 scaling gate: a representative static assembly of at least 100 visual parts, at the declared tessellation quality, exports within the existing 30,000 ms ceiling on the selected host. Include realistic curved components and repeated instances. Record triangle count, output size, peak memory, wall time, and the known workload bounds. Set any additional assembly size from the actual Stage 3 design rather than claiming unlimited scale."
- Source: GL — "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**."
- Acceptance: The assembly is committed source without authored motion. It has at least 100 parts with delivered geometry, among them components of the new curved geometry and repeated instances of one definition.
- Acceptance: The record states the assembly's composition: the number of parts of each kind, the number of repeated instances, and the share of the triangles that the new curved geometry contributes. The report gives the reason why this mix represents the exterior that stage 3 will build.
- Acceptance: Its export through the service on the owner's Mac completes under the ordinary ceilings, which nothing raises for the test, at the tessellation quality that is declared for the specimens and at which the bound of REQ-014 holds.
- Acceptance: The record gives the triangle count, the output size, the peak memory, the wall time and the known workload bounds, with the revision, the host and the command.
- Acceptance: The delivered GLB passes the validity checks of REQ-015 and the exporter validation of REQ-036.
- Acceptance: The report calls the gate RH2's proposed scaling gate for stage 2, states the measured values beside it, and claims nothing for larger assemblies.
- Depends on: REQ-014, REQ-025

### REQ-028 — The animated 100-part case is resolved under its semantics or kept as an owned limitation
- Requirement: The original animated case is treated separately from the static gate: it is either resolved under its existing semantics or retained as an explicit, owned limitation to be closed before the motion stage that it affects.
- Source: RH2 part 4.4 — "Treat the original animated case separately. Either resolve it under its existing semantics or retain an explicit owned limitation to close before the affected motion stage. A static pass does not close the animated failure."
- Source: RH2 section 6 — "Record any remaining animated-export limitation explicitly."
- Acceptance: At completion the export of `examples/authoring/rack-100`, with unchanged source and under its unchanged contract, either completes under the ordinary ceilings with its GLB validated, or still fails and is recorded as a limitation.
- Acceptance: A retained limitation is recorded in STATUS and among the interface's known failures with its measured time, its cause as far as REQ-025 shows it, its owner, and the stage before which it must be closed. In DR's stage table authored motion belongs to stage 4.
- Acceptance: No record cites the static gate of REQ-027 as closing the animated failure.
- Depends on: REQ-025

### REQ-029 — The ordinary ceilings stay, and separate tessellation work has explicit limits and atomic publication
- Requirement: The ordinary source ceilings of 100,000 operations and 30,000 ms stay as they are, and if the architecture introduces separate tessellation or asset-processing work, that work has explicit limits of time, memory, triangle count or output size and cancellation, and publishes completed artifacts atomically.
- Source: RH2 part 4.4 — "Keep the **100,000-operation and 30,000 ms ordinary source ceilings**. If the architecture introduces separate tessellation or asset-processing work, adopt explicit time, memory, triangle/output-size, and cancellation limits with atomic publication of completed artifacts. A timed-out or cancelled job must not make a partial result appear accepted."
- Source: DR, "GOAL's deferred domains", scale and performance expansion — "Stays deferred. A separate tessellation or asset-processing budget (stage 2) needs explicit time, memory, output-size and cancellation limits; the ordinary ceilings stay."
- Source: GL — "Explicit larger requests require current host authority; animation duration separate. Unchanged: original fixture limits, cancellation, failure atomicity, other ceilings."
- Acceptance: No default ceiling of source execution is raised, and the concise interface grants no larger ceiling than the service's host policy grants.
- Acceptance: Where tessellation or asset processing runs outside source evaluation, its limits of time, memory, triangle count or output size and its cancellation are declared in the specification before they are tested, and executed cases exceed each limit and cancel a job.
- Acceptance: In each such case the result is an error that names the limit, no partial artifact is registered, the previous valid artifacts keep their bytes and states, and no handle presents the job's output as ready or accepted.
- Acceptance: Where no separate work is introduced, the report says so, and tessellation is counted under the ordinary ceilings.
- Depends on: REQ-006

### REQ-030 — The preview fits the object's projected bounds in both image dimensions
- Requirement: A preview fits the object's projected bounds against both image dimensions with a declared margin, so that no view clips the object, and this is shown on a compact object, a long panel and an object that grows after an edit.
- Source: RH2 part 4.5 — "Fit the object's projected bounds against both image dimensions, with a declared margin. Test a compact object, a long panel, and an object that grows after editing."
- Source: R276 — "The preview's three-quarter view can **clip a compact object** (its scale fits the bounding diagonal to the frame's width); kept framing clips more when an object grows."; SP — "a fix changes every image's binding and is left to a later scope".
- Acceptance: A check computes for each of the four views the object's projected bounds and compares them with the frame: the projection lies inside the image with the declared margin on all four sides.
- Acceptance: The margin is a committed setting, declared before the test, and it is part of each image's binding.
- Acceptance: Three executed cases cover a compact object, a long panel and an object that grows after an edit, and in none of them does a view clip the object.
- Acceptance: Previews that were made before the change stay bound to the settings that produced them, and none is presented as current under the new settings.
- Depends on: REQ-001

### REQ-031 — Framing stays comparable while the object fits, and a change of framing is disclosed
- Requirement: Framing stays comparable between revisions while the object fits; when the object outgrows the frame, the change of framing is disclosed and a fresh overview is provided; and each image keeps identifying the source revision, the artifact hash, the renderer and the camera and settings that produced it.
- Source: RH2 part 4.5 — "Keep comparable framing while the object fits. If it outgrows the frame, explicitly disclose the framing change and provide a fresh overview; do not silently clip or silently rescale an apparent before/after comparison."
- Source: RH2 part 4.5 — "Keep the correction bounded to the current preview workflow. Each image should continue to identify the source revision, artifact hash, renderer, and camera/settings that produced it."
- Source: T276, REQ-023 — "between revisions that are compared the framing is preserved or the image displays the object's dimensions, so that a change of scale stays visible."
- Acceptance: While an edited object still fits the stored framing with the margin, the next preview reuses that framing, and a control with one changed length shows the change in pixels.
- Acceptance: When an edited object no longer fits, the preview is neither clipped nor silently rescaled: its result says that the framing changed and why, and it provides a fresh overview that frames the complete object.
- Acceptance: The handle of every image names its source revision, the GLB's hash, the renderer and its version, and the camera and settings, and says whether the framing was kept or is new.
- Acceptance: The correction changes only the framing of the existing preview workflow: the request keeps its arguments, the studio and the four views keep their definitions, and nothing else is added to the preview.
- Depends on: REQ-030

### REQ-032 — Geometry is native first, Manifold only for a demonstrated closed-solid Boolean, and OpenCASCADE is not added
- Requirement: The new geometry is implemented natively behind a narrow backend boundary; Manifold is used only as an optional backend when a specimen demonstrably needs a union, difference or intersection of closed solids; OpenCASCADE is not added; and the core keeps no runtime dependency.
- Source: RH2 section 2, question 4 — "**Restricted native curves and surfaces first; optional Manifold for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone.**" and "Keep a narrow backend boundary."
- Source: RH2 part 4.1 — "Manifold is relevant when the task needs a union, difference, or intersection of closed solids. Its upstream documentation requires manifold input meshes and describes mesh Boolean operations; it should not be assumed to supply general smooth-surface design or arbitrary open-patch trimming. If the selected opening can be represented directly with bounded topology, it does not automatically require Manifold."
- Source: DR, decision 4 — "The core stays dependency-free. One representative geometry prototype validates the choice; a backend boundary keeps a later CAD requirement possible."; AG — "Decide runtime dependencies, architecture and limits deliberately. Changing the standard-library reference needs a concrete reason, dependency/provenance review and evidence."
- Source: RH section 5, in T276 — "Pin any selected optional dependency and platform artifact with hashes. Record its role in artifact provenance and its tested reproducibility level."
- Acceptance: `pyproject.toml` keeps `dependencies = []`, and the specimens build without any third-party geometry package unless the decision of the third acceptance line is recorded.
- Acceptance: The geometry code reaches a backend only through one narrow, documented boundary, so that a later backend can replace an implementation without a change of source meaning.
- Acceptance: Manifold is added only after a recorded decision that names the specimen requirement which needs a Boolean of closed solids and says why direct bounded topology does not meet it. It is then optional, pinned with hashes, recorded with its role in artifact provenance and its tested reproducibility level, and reviewed under AGENTS's rules for dependencies and locks.
- Acceptance: Manifold receives only closed, manifold input, and no record presents it as a tool for smooth-surface design or for trimming open patches.
- Acceptance: No OpenCASCADE package is added, and the report says whether Manifold was used.
- Depends on: REQ-006

### REQ-033 — Contracts are versioned by compatibility, and no new family is created
- Requirement: The stage keeps one coherent current authoring experience and creates no complete new family of source language, agent protocol, store and export; a contract gets a new version or an explicit migration only where compatibility requires it, and historical meanings and defaults are preserved.
- Source: RH2 section 2, question 3 — "**One coherent current authoring experience; stage releases for delivery, compatibility-driven contract versions.**" and "Do not automatically create another complete source-language, agent-protocol, store, and export family for every feature. Preserve historical meanings and defaults. Introduce a version or explicit migration when compatibility requires it."
- Source: DR, decision 3 — "A stage is a release cadence, not a substitute for semantic versioning. Existing contracts are preserved; explicit migrations only where needed."
- Source: SE — the sidecar's admission accepts the geometry kinds box, sphere and empty; DR — "The milestone keeps one transport, glTF 2.0 GLB with a versioned semantic sidecar".
- Acceptance: The report lists every public identifier that the scope adds or changes, each with the compatibility reason for it, and none is added only because a new feature exists.
- Acceptance: Where an existing contract cannot describe the new geometry, as the semantic sidecar's admission of box, sphere and empty geometry cannot, the new geometry is delivered under an explicitly identified new version or extension. The existing contract keeps its identifier, its meaning and its bytes for existing sources, and a client that asks for it receives what it received before or an explicit refusal.
- Acceptance: The default of the command line and of every historical route is unchanged, and the model-facing workflow stays the one concise interface: a client does not have to choose among parallel interfaces in order to use the new geometry.
- Acceptance: The delivery remains glTF 2.0 GLB with a versioned semantic sidecar, and no second transport is added.
- Depends on: REQ-006

### REQ-034 — GOAL's invariants hold for the new geometry
- Requirement: The new geometry keeps the authority of accepted `.ok` source, stable identities, units and frames, revision safety, the atomicity of failures and explicit loss.
- Source: DR, "What changes and what stays" — these stay authoritative: "the authority of accepted `.ok` source; stable identities; units and frames; revision safety; explicit loss".
- Source: AG — "Keep `.ok` authoritative and GOAL invariants/budgets/completion intact." and "Distinguish represented, constructed, evaluated, exported, destination-validated. Expose unsupported behavior, loss, failure, stale results."
- Source: RH section 6, in T276 — "Destination coordinate conversion and declared material realization are allowed; undeclared geometry changes are not."
- Acceptance: Every dimension of the new geometry is a source value with a unit and a frame, and the delivered GLB and sidecar are derived from the accepted source and never edited by hand.
- Acceptance: A failed or refused edit, export or tessellation leaves the accepted revision and its artifacts unchanged, and no candidate, render or inspection is reported as accepted source.
- Acceptance: The artifact metadata states what the delivery approximates or loses for the new geometry: the tessellation quality, the deviation bound and the number format.
- Acceptance: The render path applies no modifier, merge, normal recalculation or other mesh edit to the new geometry, and its import check passes on each specimen at its declared tolerance.
- Depends on: REQ-006

### REQ-035 — Generated outputs stay outside the checkout, and the specimens are reproducible from accepted source
- Requirement: Generated GLBs, renders and raw model session records are kept outside the checkout with committed manifests and reproducible instructions, and the three specimens are reproducible from accepted source.
- Source: RH2 section 7 — "Keep generated binaries and rendered outputs outside the checkout; retain their reproducible instructions and evidence references."
- Source: RH2 section 6 — "the three specimens are reproducible from accepted source"; RH2 section 7 — "For each scope, deliver the relevant source/contract changes, reproducible examples, measured resource results, exact tool/build pins, limitations, and the next unmet gate."
- Source: LS — "Write driver output **outside the checkout**."; WF, PROTOCOL section 8 — "an ignored directory on one disk is no backup."
- Acceptance: No GLB, image or raw session record that this scope produces is tracked, apart from a small fixture that a committed test reads and that the manifest lists as such. The others lie in a named directory beside the clone, and a committed manifest lists each with its size, its SHA-256, its source revision and the command that produced it.
- Acceptance: One documented command, run in a fresh checkout of the final revision with the pinned Blender present, regenerates the specimens' GLBs and previews from the accepted source, and its result is compared with the manifest. The report says which outputs match byte for byte and which only in their bindings.
- Acceptance: The raw session records, which cannot be regenerated, exist in a second copy on another disk, and the manifest gives both places and one hash.
- Acceptance: The report names the exact pin of every tool that it used: the interpreter, the pinned Blender, the viewer's dependencies and any optional package.
- Depends on: None.

### REQ-036 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: The established tests are retained, the checks that AGENTS names for the actual changed scope are run fresh on the owner's prepared environment, including source-to-GLB validation, protocol failure and retry cases and visual inspection where they apply, and main's known failures are classified by the baseline rule.
- Source: RH2 section 7 — "Keep changes focused. Retain established tests and run the checks required for the code actually changed, including source-to-GLB validation, protocol failure/retry cases, and visual inspection where applicable. Classify unchanged baseline failures using the repository's existing policy."
- Source: AG, check table, "Exporter/viewer" — "Fresh source-to-GLB builds, independent Khronos/Three.js checks, visual inspection"; AG — "A failure, error or skip that main shows too, with the same test ID and reason, is a known baseline: record it and merge. Only a new or worsened failure blocks."
- Source: ENG-009 section 3 — "For changes to shared language, construction, numerical, Agent or delivery machinery, use the complete inherited regression cohort."; AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Acceptance: `tools/check_local.py` is run through `.venv/bin/python` with its output outside the checkout. For the runtime change the unit suite and the conformance command are run; for the exporter, fresh source-to-GLB builds of the specimens with the independent Khronos and Three.js checks and a visual inspection; for the interface, the executed protocol cases with failure and retry; for documentation, the documentation verifier; for workflow records, `tools/chat_workflow.py check`.
- Acceptance: No established test is removed, skipped or weakened, and no expectation file changes in order to pass.
- Acceptance: Where a required check also fails on main, the branch's run is compared with main's run on the same host by test ID and reason, both results are kept, and only a new or worsened failure blocks.
- Acceptance: Each check's record names the revision, the interpreter, the command, the result and what was not run, and a check that was not run is reported as not run. Whether the Agent/0.5 cohort applies is decided from the files actually changed and recorded with its reason.
- Acceptance: A check or gate that would cost far more than the change it checks is reported to the owner in plain words before it is run.
- Depends on: None.

### REQ-037 — An independent reviewer accepts the exact candidate
- Requirement: An actual separate reviewer inspects the exact candidate against this document's requirements, its mandatory findings are resolved, and the affected changes are reviewed again.
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: RH2 section 7 — "Use the existing requirements, planning, ownership, verification, and integration workflow."
- Acceptance: The review record names the reviewer, the inspected commit and a verdict for each requirement of this document that is due at that point.
- Acceptance: A review takes place for each candidate that is integrated. The reviewer builds the specimens itself, runs those of the checks of REQ-011, REQ-014, REQ-015 and REQ-018 that are due at that point and the two refusals of REQ-019 with a scripted client, and views the previews and, at completion, the material test set.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, the changed parts are reviewed again, and a self-review does not close this requirement.
- Depends on: REQ-036

### REQ-038 — The reviewed work is integrated, and the stage hands over to stage 3 on the stated conditions
- Requirement: Completed work is integrated into main under the repository's lease and expected-head procedure with its branch resolved, and the stage is declared ready for stage 3 only when the five handover conditions hold, with any remaining animated-export limitation recorded and the next unmet gate named.
- Source: RH2 section 6 — the handover condition quoted under "Captured user intent", and "Record any remaining animated-export limitation explicitly."
- Source: RH2 section 7 — "Integrate completed work and resolve its branch under the existing repository policy."
- Source: WF, PROTOCOL section 7 — "Integration order: review against current main; resolve dependencies/conflicts; conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks."
- Acceptance: Each integration record names the base, the candidate and the merge commit, the lease's acquisition and release, the checks on the resulting main and their results, and the observed disposition of the branch and the worktree.
- Acceptance: The checkpoint's result may be integrated on its own as integrated development; such an integration is reported as the checkpoint and not as the completion of the stage.
- Acceptance: The closing report states for each of the five handover conditions whether it holds, with its evidence: the specimens reproducible from accepted source (REQ-035); construction and revision by a model through documented public tools (REQ-021, REQ-023); geometry and material checks at their declared bounds (REQ-014, REQ-015, REQ-017, REQ-018); previews that frame the complete objects (REQ-030); and the static export gate (REQ-027).
- Acceptance: STATUS and CURRENT name the result, its limits, any remaining animated-export limitation and the next unmet gate, and they name stage 3 as not started and as needing its own requirements and the owner's selection.
- Acceptance: The closing report says for each requirement of this document whether it is met, with its evidence, and names every requirement that is not met.
- Depends on: REQ-037

### REQ-039 — Results are described within their limits
- Requirement: Every record and document of this scope describes its results within their limits, with measured resource results and exact pins, and claims no advantage, no release, no destination support and no universal limit or accuracy.
- Source: RH2 section 6 — "do not restart the old admitted trial or claim an advantage from these engineering demonstrations."
- Source: RH2 section 3, change 3 — "not a universal “100 or more parts” limit"; RH2 part 4.3 — "a proposed engineering target, not a manufacturing specification or an existing OntoKin result".
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report states its limits in one place: an experimental capability; one host; the named model and number of sessions; three specimens and one static assembly; Blender renders as previews and not as a destination qualification; and 1.0 mm, the box and the scaling gate as engineering targets that RH2 proposed.
- Acceptance: No text of the scope says that OntoKin is better than another workflow, that a comparison was run, that the geometry is exact, that Unreal or another destination is supported, or that a later stage exists.
- Acceptance: The geometry, the interface's extension and the preview correction are reported in the state "integrated development", and no release is claimed.
- Depends on: None.

### REQ-040 — Failures stay visible, and earlier evidence is preserved
- Requirement: Every failure, timeout, refusal, interruption and unknown outcome of the scope is kept in its records and reported, no earlier failed evidence is changed, and the historical runner and the evidence of C253 to C275 are preserved.
- Source: RH2 section 7 — "Preserve historical failed evidence rather than rewriting it."; RH2 section 6 — "Preserve the historical runner and C253–C275 evidence".
- Source: AG — "Expose unsupported behavior, loss, failure, stale results." and "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Acceptance: The report lists every failed or interrupted run of a check, an export, a render and a model session with its cause or with the words "cause unknown", and a failed model session stays in the account.
- Acceptance: A comparison with the base revision shows the directories of `docs/engineering/` whose names end in `-c253` to `-c276` with unchanged bytes; an added link or note that points to this scope's records is the only change permitted in them.
- Acceptance: No expectation, tolerance or historical record is changed to make a check pass, and no attempt of the frozen comparison is started.
- Depends on: None.

### REQ-041 — Nothing of a later stage is started, and changes stay focused
- Requirement: No work of stage 3 to stage 5 and none of the Unreal trial is started in this scope, the complete car is not built, and changes stay focused on what the specimens, the interface, the export gate and the preview correction need.
- Source: RH2 section 2 — "Stage 2 needs representative components at this scale, not the complete car."; RH2 section 7 — "Keep changes focused."
- Source: DR — "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."
- Source: RH2 section 6, step 4 — "Obtain the import/boundary result before committing to substantial full-car delivery assumptions in Stage 3."
- Acceptance: The scope's branch builds no body shell and no complete exterior, adds no authored motion and no engine simulation, and installs no Unreal Engine.
- Acceptance: Every changed file of the scope's branch serves a requirement of this document, and the report lists the shared code that changed with the tests that cover it.
- Acceptance: The closing records name the Unreal trial's import and boundary result as wanted before stage 3 commits to substantial full-car delivery assumptions, and say whether that result exists at that time.
- Depends on: None.

## Decisions

- D01 — Two documents from one handoff. RH2 names two scopes that run in separate worktrees and sessions: stage 2 as "the main development scope" and the Unreal trial as "the small independent trial". DR says that "Stage 1U and stages 2 to 5 each need their own requirements", and T276 says of stage 1U: "It needs its own requirement document." This capture therefore made one document for stage 2 and one for stage 1U from the same invocation. What both scopes need, the record of the approval with the reaffirmed answers and the coordination of parallel work, appears in both with the same meaning (REQ-002, REQ-003).
- D02 — RH2 is a recommendation that the owner supplied. Its statements about stage 2 are captured as requirements because the owner made RH2 the subject of this document. They are settled by the owner's approval of this document, not by this capture. RH2 says of itself: "New tolerances, scheduling choices, and acceptance gates above are recommendations." Each checkable statement was compared with the repository, and the table "RH2's statements checked at capture" gives the result. None was contradicted, and seven facts that RH2 does not mention were added.
- D03 — No selection is recorded. RH2 directs that stage 2 become the main development scope, CUR says that the next action awaits the owner's direction, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The invocation of to-trd asks for requirements. The selection is therefore a separate act of the owner (REQ-001), as it was for C276, where DR records the "Approval of PLAN-20261130-50B5C661 and the instruction to execute it, which selects scope C276." RH2's instruction not to ask again concerns the installation approval and the four answers; REQ-002 keeps it. It does not concern the selection of a scope, which RH2 leaves to "the existing requirements, planning, ownership, verification, and integration workflow".
- D04 — Who decided what, and how the approval reached this document. The four answers are adopted in DR. RH2 adds the owner's explicit approval of the Unreal download and installation and says that the owner delegated decisions 2 to 4 to the reviewer. Both reached this capture as RH2's report, in a document that the owner supplied as the argument of the invocation; this capture could not read the conversation in which they were given. RH2 calls the permission settled and asks that it not be requested again. This document therefore records it as given and asks nothing (REQ-002). The owner's approval of this document confirms that record; it is no condition of the installation approval.
- D05 — The whole stage, with the checkpoint as its first gate. RH2 makes stage 2 the main development scope and tells the local work to start "Stage 2's feasibility checkpoint as the main task"; its section 4 is headed "first prove the representation, then complete the capability", and its section 6 gives the conditions for the handover to stage 3. This document therefore carries the whole stage in two tiers. Due at the checkpoint are REQ-004 to REQ-016, REQ-019 for the new geometry, the first acceptance line of REQ-021, REQ-024, REQ-025, REQ-030 and REQ-031: the specimens with their contract and accuracy method, the access through the current interface, the export diagnosis and the preview correction, which is RH2's list in step 2 of section 6. Due at completion are all requirements in full, among them the materials (REQ-017, and REQ-019 for them), the normal check of the import (REQ-018), the construction action and the model's full exercise (REQ-020 to REQ-023), the optimization and the export gate (REQ-026 to REQ-029) and the handover (REQ-038). REQ-001 to REQ-003, REQ-032 to REQ-036 and REQ-039 to REQ-041 hold throughout, and the review of REQ-037 judges at each integration what is due at that point. Where a requirement has acceptance lines of both tiers, as REQ-019 and REQ-021 have, its dependencies are those of its full satisfaction, and a line that is due at the checkpoint needs only what it names. A plan may place a completion requirement earlier. The box of two to three working days applies to the checkpoint only; the remaining work is estimated after it (REQ-004).
- D06 — What the checkpoint asks of a model. RH2 says that "A prepared reusable specimen is acceptable for the first feasibility test", and its exit decision asks whether the specimens can be "represented, delivered, and edited coherently". T276's summary of RH's stage-2 prototype includes "a model-created edit to each relevant dimension through the authoring interface", and DR's gate for stage 2 names the "interaction needs". The checkpoint therefore includes a model's edits of prepared specimens (the first acceptance line of REQ-021), and the construction action with the rest of RH2's list belongs to completion. The owner's approval settles this reading.
- D07 — The tolerances: what RH2 gives and what the scope declares. RH2 gives one number, 1.0 mm for the mesh deviation of the first specimens. For export and import the existing limits stay, because RH2 says that its target "does not replace stricter existing export/import tolerances". For source dimensions RH2 gives no number; REQ-013 names the evaluator's existing tolerance as the starting value and forbids a looser one. The values that RH2 asks to be declared without giving them are declared by the scope: a tolerance, such as the angular tolerance of the normal checks, before the implementation that it judges, and a setting or limit, such as the preview's margin, the tessellation quality or the limits of any separate tessellation work, before the test that checks it. None of these is an unsettled requirement: RH2 asks that they be declared and says when.
- D08 — What "the local requirements" are. RH2 asks to "put numerical tolerances in the local requirements" and to put the checkpoint's content "into its local requirements and plan". These are read as the selected task's requirements record under PROTOCOL section 3, whose source this document is. This document fixes the kinds, the given values and the rule; the task's table holds every value (REQ-013).
- D09 — Two requirements for the two export cases. RH2 says: "A static pass does not close the animated failure." REQ-027 is the static gate, and REQ-028 the disposition of the animated case. The measurement of REQ-025 comes before both, because RH2 asks to "Optimize the measured cause" and names no cause itself.
- D10 — The sidecar needs a version, and the plan chooses its form. The concise interface delivers a semantic sidecar whose admission accepts box, sphere and empty geometry only. RH2 does not mention this. Under decision 3 the new geometry is delivered under an explicitly identified new version or extension while the existing contract keeps its meaning (REQ-033). Whether that is a new version of the sidecar contract, an extension of it or another explicitly identified record is left to planning.
- D11 — Two conditions come from the first handoff. RH's corrections 6 and 7, on specified and tested arithmetic, traversal, subdivision and serialization and on testing a small material set in the exact pinned destinations, are the reviewer's conditions for this stage. T276 preserved them so that later requirement documents can cite them, and RH2 does not withdraw them. They appear as acceptance lines of REQ-006 and REQ-017, with RH as their source.
- D12 — The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); the model, its client, its settings and its authorization (REQ-024); and, only if they arise, the approval of a revision of this document after an exit decision that changes its requirements (REQ-004). This document records none of them. The installation approval and the four answers are not among them: RH2 settles them, and REQ-002 records them without asking.
- D13 — Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome. Examples are the controls of REQ-014 and REQ-018, the one shared boundary that REQ-011 asks the specimens to contain, the identical coordinates along a shared boundary (RH2: "reuse their sampled positions"), the search for specimen-specific branches (REQ-005, REQ-010), the tire as the ring with the checked inner opening (REQ-008) and the second copy of the raw session records (REQ-035).
- D14 — Stage 3's conditions stay outside. RH2's section 6 ends with the two reassessments at the first body shell and at the completed static exterior and with the point at which comparison readiness is reassessed. They are reproduced under "Captured user intent" for the document that stage 3 will need, and create no requirement here beyond REQ-039 to REQ-041.
- D15 — How RH2's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH2 section 1: the direction; geometry does not wait for Unreal | REQ-001, REQ-003 |
| RH2 section 1: the installation approval | REQ-002; its execution is the sibling document's |
| RH2 section 2: the four answers; who decided | REQ-002 |
| RH2 section 2, question 1 | The sibling document |
| RH2 section 2, question 2 and the design targets | REQ-012, REQ-008; REQ-041 for what is deferred |
| RH2 section 2, question 3 | REQ-033, REQ-007 |
| RH2 section 2, question 4 | REQ-005, REQ-032 |
| RH2 section 3, changes 1 and 5 | REQ-003 |
| RH2 section 3, change 2 | REQ-019, REQ-020 |
| RH2 section 3, change 3 | REQ-025, REQ-039 |
| RH2 section 3, change 4 | REQ-004 |
| RH2 part 4.1: the box, the exit decision | REQ-004 |
| RH2 part 4.1: the three specimens | REQ-008, REQ-009, REQ-010 |
| RH2 part 4.1: the operations; shared boundaries, smooth regions and sharp edges | REQ-005; REQ-011 |
| RH2 part 4.1: old meanings; the contract; Manifold | REQ-007; REQ-006; REQ-032 |
| RH2 part 4.2: the route's extension; what is kept of C276 | REQ-019 |
| RH2 part 4.2: the construction action; the model's list; the record of model use | REQ-020, REQ-023; REQ-021, REQ-022; REQ-024 |
| RH2 part 4.3: tolerances; the 1.0 mm target | REQ-013; REQ-014 |
| RH2 part 4.3: validity; identity | REQ-015; REQ-016 |
| RH2 part 4.3: materials; normals | REQ-017; REQ-018 |
| RH2 part 4.4: the diagnosis; the optimization; the static gate; the animated case; the ceilings | REQ-025; REQ-026; REQ-027; REQ-028; REQ-029 |
| RH2 part 4.5 | REQ-030, REQ-031 |
| RH2 section 5 | The sibling document; from it REQ-003 and one line of REQ-017 |
| RH2 section 6, steps 1 to 3 | REQ-002 and REQ-001; REQ-004; REQ-003 |
| RH2 section 6, steps 4 and 5 | REQ-041; REQ-038, REQ-021 |
| RH2 section 6: the handover condition | REQ-038 with REQ-035, REQ-021, REQ-023, REQ-014, REQ-015, REQ-017, REQ-018, REQ-030, REQ-027, REQ-028 |
| RH2 section 6: stage 3's reassessments; the historical evidence | Out of scope (D14); REQ-040, REQ-039 |
| RH2 section 7: the workflow; focused changes and checks; the deliverables; outputs outside the checkout | REQ-001, REQ-037, REQ-038; REQ-036, REQ-041; REQ-035, REQ-039; REQ-035 |
| RH2 section 7: the reading of the C276 report | REQ-001 |
| RH, corrections 4 to 7 and 10, and RH's sections 5 and 6, as T276 reproduces them | REQ-006, REQ-007, REQ-009, REQ-010, REQ-017, REQ-032, REQ-034 |
| The repository's workflow and policies | REQ-001, REQ-003, REQ-024, REQ-034, REQ-036 to REQ-038, REQ-040 |

- D16 — Left to implementation planning, within the requirements: the task's identifier, its branch and its directories; the names and places of the record of REQ-002, the contract, the operations, the specimens, the static assembly, the tests and the manifests; which of RH2's operations form the smallest sufficient subset, and whether section lofts or restricted patches are used; whether the panel is a window or a wheel-arch example and whether it is an open surface or a closed thin solid, which its source then declares; which non-car object is built; which dependencies among the design targets the source declares beyond the tire's diameter, for example the overall length as the wheelbase plus the two overhangs; how the new representation is identified and how the concise interface reaches it, within REQ-006, REQ-019 and REQ-033; the name and arguments of the construction action; every value that the scope declares under REQ-013; the method of the deviation bound within REQ-014 and of the normal check within REQ-018; the composition of the static assembly within REQ-027; which optimization is made and whether a separate tessellation job exists; the model's instructions and tasks, and how the invalid request and the stale revision arise; the number of sessions within the owner's ceiling; what counts as a working day; the directory beside the clone that holds the outputs; the number of workers and who reviews, provided that REQ-037 is met; and whether one plan or several are made from this document and whether the checkpoint is integrated on its own. None of these changes what the owner receives or how success is recognized.
- D17 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.
- D18 — A changed representation and later stages need their own approval. An exit decision that narrows the admitted geometry or changes the backend so that a requirement here no longer holds leads to a revision of this document, which returns it to draft for the owner's review. Stage 3 and every later stage is selected by the owner and receives its own requirements.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH2, "the local agent" and "the local OntoKin development agent" are a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RH2's words "the existing requirements, planning, ownership, verification, and integration workflow".
- Accepted: In RH2, "the local recommendation" is LR. Basis: the sentences of LR that are reproduced above are the ones that RH2's five changes correct.
- Accepted: In RH2, "the unchanged C276 animated rack" is the fixture `examples/authoring/rack-100`. Basis: M276 names it as the 100-part fixture, and R276 gives its export failure as that of "100 animated parts".
- Accepted: In RH2, "the named host" and "the selected host" are the owner's Mac. Basis: RH2's change 3 places C276's observation "on the owner's Mac", and R276 lists one host.
- Accepted: In RH2, "the current concise authoring route", "the current model-facing workflow" and "current-interface access" refer to `ontokin.author/0.1` with its MCP adapter. Basis: RH2's change 2 describes "C276's concise interface", and SP identifies it.
- Accepted: In RH2, "the web GLB view" is the repository's existing web viewer for delivered GLB files with its Three.js checks. Basis: AG's check table names "independent Khronos/Three.js checks" for exporter and viewer work, and DR orders the destinations as Blender first, "a web glTF viewer second" and Unreal third.
- Accepted: In RH2, "the model" is an existing AI model that uses the interface as a client; nothing is trained. Basis: DR keeps model training deferred: "the project trains no model."
- Accepted: In RH2 part 4.4, "the affected motion stage" is the stage of authored motion, stage 4 in DR's table. Basis: DR's stage 4 delivers "a short driving animation".
- Accepted: RH2 and RH come from the same reviewer. Basis: RH2 says that the owner delegated decisions 2 to 4 "to this reviewer", and DR records that the reviewer of RH resolved questions 2 to 4 at the owner's request.
