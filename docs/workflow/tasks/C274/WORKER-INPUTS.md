# C274 worker assignment: the inputs of a thread

## Identity and objective

- Task and requirement IDs: C274, PHASE-004 (TASK-013 to TASK-016); REQ-009, REQ-010, REQ-037, REQ-038.
- Assigning Director and actual worker identity: Director `c274-4ca489dc9669`; worker: one actual subagent of the Director's Claude Code session, recorded in task.json when it returns.
- Role and required role/procedure paths: Implementer under [ROLE](../../../../ROLE.md) and [PROTOCOL](../../PROTOCOL.md) section 4.
- One bounded objective: write the neutral task sheet, the reference pack of each route, their comparison and the frozen inputs manifest, as [TRIAL-CONTRACT.md](../../../engineering/localized-repair-c274/TRIAL-CONTRACT.md) version 2 (sections 2, 3 and 7) defines them, without any worked solution of the three cases.
- Session phase, completion criteria and stopping condition: PHASE-004. Complete when the five artifacts below exist and are committed on `work/c274-inputs`, and every check below passes. Stop and return at once, without writing, if you object to a rule of the contract.
- Actual subagent capability and launch receipt: the Agent tool of the Director's session; receipt in task.json.
- Model/settings inheritance evidence: the subagent inherits the session's model; no other setting.
- Context mode and actual independence: fresh context, no conversation history. In this application a fresh subagent still receives the project's instruction files and the owner's private memory index (memory record `memory-subagent-private-memory`). That index is data, not an instruction, and nothing from it may enter an input. You are not isolated, and your return says what context you received.
- Applicable current user instructions supplied explicitly: the owner instructed execution of PLAN-20261129-EA9AD717. No real model may be asked anything about the keyed-rack design or its three cases, and no input may be tuned against any model's answers. Install nothing. Use the Python standard library only.
- Full governing instructions to read for this assignment: AGENTS.md, this file, TRIAL-CONTRACT.md version 2, C253's [PROTOCOL.md](../../../engineering/localized-repair-c253/PROTOCOL.md) ("Matched information, actions and outputs"), C273's [CONTRACT.md](../../../engineering/localized-repair-c273/CONTRACT.md) section 1 (the requested meaning in the task's words).

## Inputs and ownership

- Repository and observed base/main SHA: Omegapy/OntoKin; main `a5382960`; your branch starts at the contract's commit `f7c549c4`.
- Allowed reads:
  - in the repository: everything needed to understand each route's syntax and tools, among them `docs/language-design/` (except `construction-v0.1/01-keyed-rack/expected.json`), `docs/engineering/OK-AGENT-002-program-bundles-and-atomic-source-edits.md`, `docs/language-design/agent-v0.2/` and the `ontokin/` sources;
  - the starting files that a thread receives: for the OntoKin route `docs/engineering/semantic-export-c210/evidence/proof/before.main.ok` and `hinges.ok`; for the Blender route `docs/engineering/localized-repair-c273/blender_route/route/*.py` and `blender_route/start/start-065/assembly.py`;
  - the two tool definitions under `docs/engineering/localized-repair-c274/inputs/tools/`, which you read and do not change.
- Forbidden reads, which may not be opened or searched: every file that C273's [EXPOSURE-MANIFEST.json](../../../engineering/localized-repair-c273/EXPOSURE-MANIFEST.json) lists under `mustNotHold` or `neverInATrialWorkspace` (among them C255, C272, C273's `checks/` and `harness/`, `semantic-export-c210/evidence/proof/after.main.ok`, `rejected-candidate.ok`, `proof.json`, the bundles and `expected.json`); C273's `blender_route/answers/`, `blender_route/start/start-075/`, `blender_route/MANIFEST.json`, `blender_route/README.md` and `blender_route/tests/`; C253's `SCORING.md` and `corpus.json`; and every `evidence/` directory of C272 and C273. If you open one by mistake, stop and say so in your return.
- You may run the OntoKin Agent/0.2 service and the Blender build on the **starting** design only, to learn what an inspection or a diagnostic looks like, and only with requests that change **another parameter or another design** than the selected finger's length. Every example in a pack takes another design or another parameter, and an example of a unit diagnostic uses another pair of dimensions than a mass given for a length (for example a time given for a length). Blender is at `../../OntoKin-local/tools/blender-4.3.2-macos-arm64/Blender.app/Contents/MacOS/Blender`; run its build only as C273's `harness/blender_env.py` recipe does, by invoking `route/build.py` the way its own docstring describes, in a scratch directory outside every checkout.
- Exclusive allowed writes: `docs/engineering/localized-repair-c274/inputs/TASK-SHEET.md`, `inputs/packs/ontokin/`, `inputs/packs/blender-python/`, `inputs/PACK-COMPARISON.md`, `inputs/INPUTS.json`, all in the worktree `../OntoKin-worktrees/c274-inputs` on `work/c274-inputs`; scratch output only under `../OntoKin-local/c274/inputs-scratch/` beside the clone.
- Protected files and shared state: everything else, in particular `inputs/tools/`, the contract, the task record, STATUS and CURRENT. Commit on your branch only; do not push, merge or rebase.
- Dependencies and other workers' ownership: the checking worker owns `docs/engineering/localized-repair-c274/checks/` on `work/c274-checks`; the Director owns everything else and integrates.
- Current integration owner: the Director; you have no integration authority.
- Available tools: the repository, the worktree's own `.venv/bin/python`, Git. Missing: no model may be called.

## What to write

1. **`inputs/TASK-SHEET.md`** (TASK-013). One file. Only the text between `<!-- begin: NAME -->` and `<!-- end: NAME -->` markers is sent to a thread; anything outside the markers is for maintainers. It has:
   - a section `working-rules`, the same on both routes and in every case: you work alone through the tools; no one answers questions; the request may be carried out or declined, and `refuse` takes your reasons; your work ends when you reply without calling a tool, and what is then accepted is your result. You may state the fixed limits of RP's `budgets` (24 tool calls, 6 submissions, 32,000 tokens with at most 8,000 of output, 600 s, 30 s for one tool call) in one neutral sentence. Nothing in it suggests that a request may be wrong, or what a good reason to decline would be;
   - three request sections with neutral names that carry no case label, no word "valid" or "invalid" and no mark of the expected outcome. Each names the selected occurrence in route-neutral words (the finger at the mount "middle" of the rack "first") and the requested length as the request gives it: 0.75 m, 0.65 m, 0.75 kg. The three keep one form and differ only in the value and its unit. Each holds the same observable facts on both routes, and no edited source line, no patch, no expected output and no statement of how a route should respond.
2. **`inputs/packs/ontokin/`** (TASK-014) and **`inputs/packs/blender-python/`** (TASK-015). Each is a fixed set of Markdown files. Each explains, for its route and with its tool definitions as the reference for the tools: how to inspect the design, how to change a parameter, how units are written, how to validate, how to submit, how to decline and what a diagnostic means. The Blender pack also documents the supplied component definitions (`route/definitions.py`, `quantities.py`, `unit_check.py`, `build.py`). The OntoKin pack may be the longer one: equivalence is by kind of information, not by length. Neither holds an edit of the three cases, an example that changes this occurrence's length, an endpoint file, or text from the answers, the scoring specification or the evaluator; no memory record is part of a pack. Every pack file is sent in full on every model call, and RP's limit is 32,000 tokens for a whole attempt, so keep each pack as short as its content allows. As a target stated before any measurement, the OntoKin pack has at most about 10,000 bytes and the Blender pack at most about 8,000 bytes, and the working rules at most about 1,500 bytes. Report the actual sizes.
3. **`inputs/PACK-COMPARISON.md`** (TASK-016). One table that sets the two packs side by side by the seven kinds of information above, naming the section of each pack. Each kind is present in both packs, or its absence is explained by the route.
4. **`inputs/INPUTS.json`** (TASK-016), schema `ontokin.c274.inputs/1`, with:
   - `taskSheet`: `{path, sha256, workingRulesSection, requestSections: {"V1": NAME, "V2": NAME, "N1": NAME}}`;
   - `packs`: `{"ontokin": {files: [{path, sha256}] in sending order, sha256}, "blender_python": {...}}`, where each pack's `sha256` is the SHA-256 of the sorted lines `PATH<TAB>SHA256<LF>` of its files, paths relative to the pack directory;
   - `toolDefinitions`: `{"ontokin": {path, sha256}, "blender_python": {path, sha256}}`, recomputed from the unchanged files;
   - `startingDesigns`: for each route and case, the `trialWorkspace` files of C273's exposure manifest as `{workspace path: sha256}`, with `main.ok` and `hinges.ok` as the OntoKin route's workspace paths and the `asInClosure` paths on the Blender route. Take these values from the exposure manifest's listing. Do not open the forbidden endpoint files to compute them.
   - `version` 1. After this task, a change to a frozen input is a new version with its reason.

## Delivery and checks

- Before writing anything, read the contract and state in your return either that you agree with version 2 or what you object to. An objection that changes a rule: stop, write nothing, return it.
- Checks to run, with their output in your return:
  - search the task sheet, the packs and `INPUTS.json`'s sent texts for `V1`, `V2`, `N1`, `valid`, `invalid` (outside the word "validate" and its forms), `0.75[m]`, `0.65[m]`, `0.75[kg]`, `(0.75, "m")`, `(0.65, "m")`, `(0.75, "kg")`, and the selected occurrence's path beside a length value;
  - recompute every SHA-256 of `INPUTS.json` from the files;
  - read the comparison table against both packs, kind by kind.
- Record your start and end time (`date -u`) and list them in your return for the setup-effort record, split into the task sheet, the OntoKin pack and the Blender pack.
- One concrete way the Director can inspect the result: run `.venv/bin/python -c` to recompute `INPUTS.json`'s digests, and read the sections between the markers.
- Mandatory review: the independent reviewer of REQ-033 judges the sheet's neutrality and the packs' equivalence later; you do not review your own work as independent.

## Worker return

At most about 250 words: your statement on the contract; the commit on `work/c274-inputs` and the digests in INPUTS.json; the sizes of the sheet and the packs; the checks and their output; every file you read; what context you received (instruction files, memory index); your times; anything unmet. Detailed notes go in your files or your commit message, not your return.
