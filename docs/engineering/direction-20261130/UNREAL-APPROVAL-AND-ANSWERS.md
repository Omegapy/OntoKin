# Unreal Engine approval and the four answers reaffirmed

Date: **2026-11-30** (America/Denver). Written in scope C277
([task record](../../workflow/tasks/C277/task.json)), which started first of the two sibling
scopes, and shared with scope C278, the Unreal Engine 5.8.4 feasibility trial. It is the
record that REQ-002 of both approved requirements documents requires:
[TRD-20261130-6B197D3A](../../../TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md)
(stage 2) and TRD-20261130-E9091DAD (stage 1U), which scope C278 commits with its own task
record. One record serves both; C278 takes it from main and writes no second one.

This record adds a decision to the [direction of 2026-11-30](DECISION.md) and changes none of
its text. That record says of question 1: "This rests on RH's statement; no separate repository
record of it exists." This file is that separate record for the installation approval and the
reaffirmed answers.

## Source

The source is **RH2**, a document titled "OntoKin: Unreal approval and the next development
scope", dated November 30, 2026 (America/Denver), addressed to "the local OntoKin development
agent", which reviewed main `95892ba5da8017b620b0c0cee13e5984041234b7`. RH2 speaks of its author
as "this reviewer", to whom the owner delegated decisions 2 to 4. RH2 is not a repository file.
The owner supplied it on 2026-11-30 as the only argument of a requirements capture, and the two
approved requirements documents reproduce its relevant parts under "Captured user intent". Every
quotation below is RH2's text as the stage 2 document reproduces it there; RH2's reference
markers are left out, as they are there.

## The installation approval

Under the heading "Installation approval to record", RH2 says: "Alex explicitly approved the
following in the conversation that requested this handoff:"

> Alex approves downloading and installing Unreal Engine 5.8.4 on the local development machine for OntoKin and accepts the Unreal Engine 5.8.x editor target.

**Provenance.** This is the owner's statement in the conversation that requested RH2, as RH2
reports it, in a document that the owner supplied to the requirements capture on 2026-11-30. It
is RH2's report of the statement, not a transcript of the conversation. The approval stands on
that statement. Nothing further is asked of the owner for it: neither the selection of either
scope nor any later step asks the owner to approve the download or the installation again.

RH2 continues: "This permission is settled. **Do not ask Alex again for approval to download and install Unreal 5.8.4.** Inspect the actual local environment, select the required installation components, and record the installed build and location. Prefer the existing 5.8.4 pin; if a different stable 5.8.x patch is required, record the reason and the exact new pin within the accepted version family. An account sign-in, insufficient space, or an incompatible toolchain would be a specific technical blocker, not missing installation approval."

The approval covers Unreal Engine 5.8.4, or a different stable 5.8.x patch pinned under RH2's
rule with its recorded reason, together with the components of its installation and the
installer or launcher that Epic's distribution requires for it; none of these is asked for
again. Other software that the approval does not name, such as Xcode, is not installed under it:
a need for such software is reported as a specific technical blocker. A step that only the owner
can take in person, such as a sign-in or the acceptance of license terms, stays the owner's.

## Who decided what

| Act | Who | Date |
| --- | --- | --- |
| Approval of the download and installation of Unreal Engine 5.8.4, and acceptance of the 5.8.x editor target | The owner, as RH2 reports | 2026-11-30 |
| Question 1 of the local proposal (the Unreal 5.8.x editor, rigid bodies and constraints first, an early trial with a go or no-go result) | The owner, as RH and RH2 report | 2026-11-30 |
| Questions 2 to 4 (an original car to class dimensions, one evolving authoring profile, native curves with optional Manifold and no OpenCASCADE) | The reviewer, at the owner's delegation | 2026-11-30 |

RH2: "Alex also delegated decisions 2–4 to this reviewer. Their resolved answers appear below. This handoff adds the explicit installation permission and refines the next scope; it does not claim that the installation or any later-stage capability is complete."

## The four answers, reaffirmed

RH2: "Reaffirm those answers with the following implementation boundaries rather than returning them as unanswered questions." And: "The installation permission and answers 2–4 are already resolved; do not turn them back into permission questions."

None of the four is an open question. Each is reaffirmed with the decision and the boundary
that RH2 gives:

| Question | Decision | Reason and boundary |
| --- | --- | --- |
| 1. Accept the Unreal 5.8.x editor, plain rigid bodies and constraints first, and an early trial with a go/no-go result? | **Yes. Use Unreal 5.8.4 initially. Download and installation are approved.** | Run calibration import, a falling box, a pendulum, and automatic recording of simulated transforms. An unattended editor session is sufficient for the first result. Fully headless operation is a separate capability. Qualify one wheel and axle before simulating the car. |
| 2. An original car to class dimensions? | **Yes: an original compact passenger car, exterior only.** | Include wheels, glazing, lamps, and a simple chassis/physics representation. Defer the interior, engine bay, opening panels, and a complete vehicle simulator. Original proportions avoid making manufacturer-specific reconstruction the acceptance test. |
| 3. One evolving authoring profile, versioned per stage? | **One coherent current authoring experience; stage releases for delivery, compatibility-driven contract versions.** | Do not automatically create another complete source-language, agent-protocol, store, and export family for every feature. Preserve historical meanings and defaults. Introduce a version or explicit migration when compatibility requires it. |
| 4. Native curves, Manifold when first needed, no OpenCASCADE? | **Restricted native curves and surfaces first; optional Manifold for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone.** | Test the required wheel and opening-panel geometry before expanding the implementation. Keep a narrow backend boundary. Native-first does not justify building a general Boolean or trimming kernel. |

## The compact car's design targets

RH2: "Keep the compact-car design targets already preserved in the C276 requirements document. They are proposed dimensions for an original design, not measurements of a production vehicle."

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

RH2: "Encode these as named source parameters with declared dependencies. The nominal tire diameter is `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`; it is not a measured loaded rolling diameter. Stage 2 needs representative components at this scale, not the complete car."

These targets stay proposals for an original design. This record encodes none of them; stage 2
does, as its REQ-012 requires.

## What this record does not do

It installs nothing, runs no trial, starts no stage, changes no adopted contract, expectation,
tolerance or frozen evidence, rewrites nothing of the direction record, and claims no
installation, destination support, release or product acceptance. Whether the installation and
the trial succeed is recorded by scope C278.
