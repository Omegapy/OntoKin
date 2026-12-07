# OntoKin

**A typed semantic language for AI agents to construct, inspect, repair and transport physically meaningful 3D objects.**

**What works now (experimental).** An AI model connected through OntoKin's [concise authoring interface](docs/user-guide/authoring-interface.md) and its MCP adapter inspected an existing assembly, the keyed rack, made a valid localized edit, looked at a rendered Blender preview of the result, and made a second edit from what it saw. An edit with a wrong unit and an edit against a replaced revision were refused without changing the accepted design, and the same interface edited a second object, a small wall cabinet. A routine edit returns about 1.5 KB instead of 30 KB, and every artifact and image names the source revision that produced it. This was shown with one model in three sessions on one machine: see the [report](docs/engineering/authoring-loop-c276/REPORT.md) and the [account of the sessions](docs/engineering/authoring-loop-c276/ACCOUNT.md).

> **Note: this project does not train an AI model.** OntoKin is a tool that AI can use to create 3D shapes and animations. An agent writes and edits `.ok` source; OntoKin checks the change, keeps the accepted design and delivers the result. When the project runs an AI model, as in C275's measured comparison and C276's authoring sessions, it tests how well an existing model uses the tool. It trains nothing.

OntoKin (pronounced **ON-toh-kin**) gives an agent editable `.ok` source that names parts, records dimensions and units, declares physical properties and preserves source identity. Its intermediate representation is the structured object description between that source and specialist tools. The accepted source revision remains authoritative; a delivered mesh is one checked result of it.

For example, an agent can change one component in a reusable assembly, reject a value with the wrong unit, preserve an unchanged sibling and retrieve an artifact tied to the accepted source. Engines and specialist tools provide rendering, general simulation and gameplay.

## Licensing and attribution

Original OntoKin code, scripts, tests, configuration and code examples are licensed
under the **Apache License 2.0** ([LICENSE](LICENSE), [LICENSE-CODE](LICENSE-CODE)).
Original explanatory documentation is licensed under **CC BY 4.0**
([LICENSE-DOCS](LICENSE-DOCS)). Copyright 2026 **Alexander Samuel Ricciardi**
(GitHub: **Omegapy**). [NOTICE](NOTICE) records attribution; [LICENSING.md](LICENSING.md)
explains the scope and third-party license exceptions.

## How the pieces fit

| Stage | Responsibility |
| --- | --- |
| Request and `.ok` source | Express named parts, supported dimensions, relationships and physical intent. |
| Checked edit and evaluation | Validate the requested change, retain accepted source on failure and inspect supported state. |
| Specialist tools and transport | Produce or consume geometry, recorded motion and destination-specific results under a named contract. |
| Artifact and provenance | Identify the source revision and artifact bytes; disclose measured preservation, loss and unsupported behavior. |

External generators are potential geometry suppliers. That integration is a planned experiment. Current exports use the implemented source geometry and named GLB profiles.

## Current status and research question

OntoKin is a research prototype with released finite capabilities and explicitly experimental development. The reference package is **0.4.0**. Named profiles cover reusable assemblies, native surfaces/materials, bounded motion, revision-safe agent edits and recorded GLB export. [Current status](STATUS.md) separates implemented behavior, complete finite release evidence and unresolved requirements.

Since the [direction of November 30, 2026](docs/engineering/direction-20261130/DECISION.md), the priority is whether an AI model can use OntoKin to build and revise dimensioned 3D objects reliably, with rendered feedback and checked delivery, and whether OntoKin is easy for a model to use. The interface above is the first step. Stage 2 has been integrated as experimental development ([report](docs/engineering/stage2-geometry-c277/REPORT.md)). It adds bounded curved geometry in the opt-in source profile `parametric-0.1`, three basic opaque materials and the construction action `instantiate`, checked on three specimens and one 103-part static assembly. One model exercised it in four sessions on the owner's Mac. It is not a release and qualifies no destination, and editing an assembly of about a hundred parts exhausted the ordinary operation ceiling until C279 repaired that for the parametric binding. An Unreal Engine 5.8.4 feasibility trial ([report](docs/engineering/unreal-trial-c278/REPORT.md)) found the GLB import through Interchange exact under its declared conversion, with identity kept through import, simulation, capture and replay. That makes the import route a go for the static exterior. Physics is a no-go at the declared 1/60 s step without substeps, because a hinge loses about 43 % of its amplitude in two periods. That result comes from one host, one build and three calibration objects, and claims no Unreal support. The original car exterior, a qualified material subset and short authored motion are not yet available; the first body-shell checkpoint of the car exterior ([decision](docs/engineering/stage3-first-shell-c279/FIRST-SHELL-DECISION.md)) failed on shape control: one model built and edited the shell through the public tools and its delivery passed every numerical check, but the views show steps from the bounded section rule, a ridge at the closing ends and pickup-like proportions, all from the prepared shape construction. Its correction ([decision](docs/engineering/stage3-shell-correction-c280/FIRST-SHELL-DECISION.md)) removed those three defects with new section joints, but failed again on shape control: after a correction that the source admits, the wheel arch openings keep less than their declared minimum clearance, because the prepared arch construction does not use that minimum. The arch correction ([decision](docs/engineering/stage3-arch-correction-c281/DECISION.md)) builds the arch from that minimum, and the first-shell gate passed: one model built, corrected and edited the shell through the public tools, every check passed, and an independent reviewer accepted it. That is the first shell only; the full static exterior is not yet reached. The complete static exterior ([decision](docs/engineering/stage3-static-exterior-c282/DECISION.md)) did not pass stage 3's gate: one model built the exterior from prepared components and passed all five declared edits through the public tools, but the closing ends show a faint line from the floor construction, a geometry control did not discriminate as declared, some records are missing, and a small non-car task failed its tessellation tolerance. The geometry repair after it ([decision](docs/engineering/stage3-geometry-repair-c283/DECISION.md)) closed the floor slit in the prepared construction, repaired the loft's seam in general, added a geometric boundary check and a two-sided visual line check and re-tessellated the non-car object; in a fresh judged run one model built the exterior, passed all five declared edits and completed the non-car task, an independent reviewer accepted, and stage 3's gate passed. It covers one car exterior and one small object with one model and does not establish a comparative advantage.

Formal comparative trials are paused while these capabilities are built; engineering measurements and real model use continue. The earlier question, whether the **same agent** achieves more correct localized repairs, better preservation or lower correction cost with OntoKin than with direct Blender/Python or OpenUSD workflows, stays open: **a comparative advantage has not been established.** C275 ran one measured comparison on one public family and found equal success at about twice the counted tokens; it establishes no advantage either way. C284 then prepared and froze a runnable comparison with direct Blender/Python on two unfamiliar assemblies, reviewed separately and ready for a measured pilot ([decision](docs/engineering/route-comparison-c284/DECISION.md)); it ran practice attempts only and establishes no result. C285 ran that pilot once: on its ten scored variants, with one model, the Blender/Python route used fewer counted tokens (median paired ratio 8.20), conditional on a quality of success the pilot cannot resolve, with success 30 of 30 against OntoKin's 29 of 30 ([decision](docs/engineering/measured-pilot-c285/DECISION.md)); it establishes no result beyond those tasks. C286 then repaired the authoring interface as `ontokin.author/0.3`: on the same spent variants, the OntoKin route's median of counted tokens came within twice Blender/Python's on every kind of task, with 30 of 30 successful ([decision](docs/engineering/authoring-repair-c286/DECISION.md)); it is an engineering measurement on tasks the interface was tuned on and establishes no advantage of either route. Existing scripted demonstrations and receiver checks establish only their documented scopes.

The [November 16 review decision](docs/engineering/review-integration-c252/DECISION.md) retained semantic authoring and checked transport; the November 30 direction keeps both and changes its priority on a controlled benchmark. A finite Blender receiving result includes disclosed normal loss; the original strict normal failure remains. The Godot second-target proof is incomplete. Unreal/Verse mappings are [conceptual integration boundaries](docs/engineering/semantic-export-c210/UNREAL-INTEROP.md).

## Try an agent edit

Use **Python 3.11 or later**, from this repository's root. The reference uses the standard library; this checkout workflow needs no package installation. The complete test suite needs the environment of the [local setup guide](docs/development/LOCAL-SETUP.md).

```sh
python3 tools/build_agent_demo.py --output-dir /tmp/ontokin-first-model
```

Open the checkout's [offline viewer](examples/visual/viewer.html), choose **Open GLB**, and select `/tmp/ontokin-first-model/repaired.glb`. At **1.5 s**, the moving assembly's blue head is wider than the stationary assembly's head. The scripted client rejects an invalid units edit, repairs one occurrence and retrieves the recorded animation. It is a reproducible API example, not a model benchmark.

Start your own edit with the [scene](examples/agent/authoring-demo.ok), [Agent/0.1 request schema](docs/language-design/agent-v0.1/request.schema.json) and [agent workflow guide](docs/user-guide/agent-workflows.md). A [pinned-library example](docs/user-guide/agent-workflows.md#build-an-assembly-from-a-pinned-component-library) demonstrates multi-file assemblies through Agent/0.2.

<a id="run-the-core-prototype"></a><a id="commands-and-failure-results"></a>

To inspect the existing CLI or check a core source file:

```sh
python3 -m ontokin capabilities
python3 -m ontokin check docs/language-design/core-v0.1/01-independent-parts.ok
```

See [core commands and failure results](docs/user-guide/core-and-cli.md) for evaluation, exact time boundaries, exit codes and optional installation. Examples requiring later profiles name them explicitly; default Agent/0.1 and GLB/0.1 contracts remain unchanged.

<a id="continue-from-current-checkpoint"></a>

## Develop OntoKin

**Ordinary development is local.** Start from [LOCAL-START-HERE.md](LOCAL-START-HERE.md) in the local clone, normally from the Code tab of the Claude desktop application. The [local setup guide](docs/development/LOCAL-SETUP.md) prepares and checks the environment, and [short prompts](docs/workflow/LOCAL-PROMPTS.md) start, continue, recover or checkpoint a session. The [workflow guide](docs/workflow/README.md) explains how requirements, plans, roles, skills, project memory and evidence stay in the repository; the [current checkpoint](docs/workflow/CURRENT.json) and [STATUS](STATUS.md) name the selected work.

<a id="continue-development-in-a-browser-chat"></a>

**ChatGPT browser threads** start from [CHATGPT-START-HERE.md](CHATGPT-START-HERE.md) and the [continuation/recovery prompts](docs/workflow/BROWSER-PROMPTS.md). Each bounded browser development or recovery scope also delivers a verified session ZIP under the [handoff contract](docs/workflow/HANDOFF.md). Read the supplied ZIP, [current checkpoint](docs/workflow/CURRENT.json) and [STATUS](STATUS.md) before selecting work; reconcile saved observations with live GitHub.

The workflow checks what the current session can actually do. Repository instructions do not install browser tools or guarantee automatic loading. Agents explicitly read the required files, use available subagents, verify the actual change, integrate completed work and resolve its branch.

C261's raw GLB hinge reader and C262's historical handoff are complete in their bounded scopes. [C265](docs/engineering/localized-repair-c265/README.md) adds the bounded independent source hinge observer under unchanged C260, including ordered endpoint identities, literal values and exact byte witnesses; site poses stay unevaluated. [C266](docs/engineering/localized-repair-c266/README.md) checks that source/program/object provenance belongs together, including both repeated object mappings. Its [task record](docs/workflow/tasks/C266/task.json) identifies actual verification, integration and saved-delivery state. Hinge-field/set/endpoint comparison, historical admission, full semantics, native/model trials and comparative advantage remain unqualified. The [C252 roadmap](docs/engineering/review-integration-c252/ROADMAP.md) governs product priorities; the older C251 native-sampling task stays deferred. Current user direction selects the next scope.

## Start reading

The [user-guide index](docs/user-guide/README.md) holds the detailed workflows moved from this README. The [documentation guide](docs/README.md) indexes specifications, adoption records and engineering evidence.

<!-- Preserve links to sections moved into the user guides. -->

<a id="select-sparse-per-key-component-overrides"></a><a id="give-reusable-part-groups-computed-namespaces"></a><a id="pair-named-attributes-with-exact-key-agreement"></a><a id="combine-named-part-groups-with-explicit-collision-refusal"></a><a id="select-optional-keyed-parts-while-preserving-surviving-identities"></a><a id="compute-reusable-construction-parameters-from-keyed-values"></a>
<a id="add-opaque-image-labels-to-native-surfaces"></a><a id="author-recessed-trays-panels-and-housings"></a><a id="author-bent-ducts-and-handles-with-explicit-section-frames"></a><a id="author-tapered-polygon-forms-and-hollow-ducts"></a><a id="author-plates-slots-and-through-holes"></a><a id="author-polygon-plates-and-concave-brackets"></a><a id="export-native-exterior-surfaces"></a><a id="inspect-and-repair-a-native-surface-program"></a>
<a id="configurable-execution-budgets-source-cli-and-agent-workflows"></a><a id="current-development-experimental-planar-reach"></a><a id="apply-source-impulses-and-export-their-motion"></a><a id="apply-finite-force-intervals-and-retrieve-recorded-motion"></a>
<a id="build-an-assembly-from-a-pinned-component-library"></a><a id="author-and-repair-through-the-agent-interface"></a><a id="see-the-animations"></a><a id="export-an-ontokin-program"></a>

| Need | Guide |
| --- | --- |
| Atomic edits, reusable libraries and agent interfaces | [Agent workflows](docs/user-guide/agent-workflows.md) |
| Named groups, overrides, filtering, merging and reduction | [Keyed construction](docs/user-guide/keyed-construction.md) |
| Polygon parts, surfaces, materials and image labels | [Geometry and appearance](docs/user-guide/geometry-and-appearance.md) |
| Impulses, forces, execution budgets and deferred reach | [Motion and budgets](docs/user-guide/motion-and-budgets.md) |
| GLB export, playback and numerical limits | [Export and view](docs/user-guide/export-and-view.md) |
| CLI options, diagnostics and source checking | [Core and CLI](docs/user-guide/core-and-cli.md) |
| Local verification, archive storage and historical design | [Development and scope](docs/user-guide/development-and-scope.md) |

## Language and implementation scope

Source authority, stable identities, units/frames, distinct ownership/following/connections and explicit failure remain central invariants. Recorded animation is sampled output; it does not establish live destination physics. Each supported profile states its own limits and release evidence.

General gameplay, a replacement physics engine, broad syntax, creature/vehicle/fluid systems, model training and simultaneous production backends remain deferred. OpenUSD transport and generated-asset integration are bounded future candidates, subject to the [evidence-first roadmap](docs/engineering/review-integration-c252/ROADMAP.md). [GOAL.md](GOAL.md) owns the current scope; [detailed language limits](docs/user-guide/development-and-scope.md#language-and-implementation-scope) explain existing profiles.

## Verification

Read [AGENTS.md](AGENTS.md) for branch ownership and integration rules. For documentation/navigation changes, run:

```sh
python3 docs/maintenance/reorganization-2026-10-17/verify_reorganization.py
```

Workflow records additionally use `python3 tools/chat_workflow.py check`.

Runtime work uses [the local validation policy](docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md) and the affected contracts. [Verification details](docs/user-guide/development-and-scope.md#verification) explain the existing local driver, optional visual checks and environment limits. A test result covers only its recorded inputs and executed roles.

<a id="git-lfs-for-engineering-archives"></a>

The [archive storage guide](docs/engineering/OK-ENG-010-git-lfs-archive-storage.md) covers Git LFS requirements and preservation. Historical evidence stays intact when documentation moves.

## About the name

**OntoKin** combines **onto-**, referring to ontology—what exists and how entities relate—with **kin-**, referring to kinematics, or motion. Earlier drafts used *OntoKine*. The [documentation reorganization record](docs/maintenance/reorganization-2026-10-17/reorganization-record.md) preserves the earlier organization and source mapping.
