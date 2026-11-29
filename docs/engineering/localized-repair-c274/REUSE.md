# C274 reuse record

This record serves TASK-008 (REQ-002, REQ-003). For each qualified component that the agent
trial uses, it names its path, the revision at which it was qualified and its last change, how
the trial uses it, what an actual agent needs that it lacks, and the new file of this scope that
supplies that. **No reused file is edited** (DEC-006): each lack is met by a new file of this
scope with its own schema name and version, and C273's package keeps running C273's own files.

"Qualified at" names the revision of the run that qualified the component: C272's at
`30e27479` (merge of PR283), C273's package run at `3c59e828`, accepted by review 2 at
`9e329f0b` and merged at `c5ad5636`. "Last change" is `git log -1 --format=%h -- PATH` at
the base `a5382960`; every SHA-256 prefix is that of the bytes at the base.

## Components of the OntoKin route

| Component | Path | Last change, SHA-256 | Used | Lack for an actual agent | Supplied by (new file of this scope) |
| --- | --- | --- | --- | --- | --- |
| The Agent/0.2 service and its CLI binding | `ontokin/program_agent.py`; `python -m ontokin agent --protocol ontokin.agent/0.2` | `623aea72`, `88302cdb…` | Unchanged: every OntoKin tool of a thread runs one Agent/0.2 request through the CLI binding as a child process, so that the runner can end it at the limit for a tool call | None in the product; the runner must pass the model's own requests, bound each response and enforce 30 s | `runner/tools_ontokin.py` |
| C272's harness and scripted client | `docs/engineering/localized-repair-c272/runner.py` | `cad34f35`, `b41a4ca4…` | Unchanged as a library: `corpus_inputs` (frozen inputs with SHA-256), `program_files`, `sidecar`, `accepted_identity`, `translate_diagnostic` (the service's `OKL-E-UNIT` to C255's mechanism `compiler`), `encode_authority`, `Client.export` and `retrieve` for the collector's exports after an attempt | The scripted client takes its edit from the corpus patch and its records say "not applicable" for the model fields; one candidate per case | The trial's attempt record (`runner/record.py`, schema `ontokin.c274.attempt-record/1`); the candidates come only from the thread's `edit` calls |
| C272's rebuild | `docs/engineering/localized-repair-c272/rebuild.py`, `rebuild_entry.py` | `3c206ac7`, `e41c5f20…`; `e2a6b139`, `cacf0886…` | Unchanged: the accepted final source of an attempt is rebuilt in a new empty workspace with the installed wheel; byte identity of `scene.glb` and `scene.semantic.json` | None | Called from `runner/finalize.py` |
| C272's observers and scoring | `docs/engineering/localized-repair-c272/observe.py`, `semantic_observe.py`, `score.py` (and the observer files of C256 to C267 that C272 pins) | `e2a6b139`, `11e167fb…`; `3c206ac7`, `7ec26257…`; `3c206ac7`, `0def2441…` | Unchanged: they read the delivered GLB and sidecar and score a case with C255 | One candidate, its parent the start; no form for an agent's refusal | `checks/outcomes.py` (composition over an attempt's candidates), `checks/refusal.py` |
| C272's command | `docs/engineering/localized-repair-c272/qualify.py` | `4aff6024`, `bdd6d9c6…` | Unchanged; it runs inside C273's package, which REQ-002 runs again at the final revision | Not used by the trial | — |

## Components of the Blender route

| Component | Path | Last change, SHA-256 | Used | Lack for an actual agent | Supplied by |
| --- | --- | --- | --- | --- | --- |
| The staging, revision and promotion rule | `docs/engineering/localized-repair-c273/harness/staging.py` | `5218c840`, `ef2a1fd4…` | Unchanged: `AcceptedStore.initialize` and `submit`, `Decision`, `classify`, `source_revision`, `read_tree`, `write_tree` | It records exchanges in its own `ExchangeLog`, not in the trial's attempt record | The attempt record names the store's decisions; the store's own `exchanges.jsonl` is kept beside it |
| The route build | `docs/engineering/localized-repair-c273/harness/route.py`, `blender_env.py` | `5218c840`, `79773257…`; `6426213e`, `a77950c4…` | Unchanged, through a versioned addition: `runner/confined_blender.py` subclasses `BlenderRoute` and runs C273's unchanged command, in C273's unchanged isolated environment, under the sandbox profile `runner/blender.sb` (trial contract version 5, section 12; review 1, M1) | Its default timeout is 600 s; it runs the thread's Python with no confinement of the file system or the network | The runner constructs the confined route with `timeout=30.0`, the admitted limit for a tool call (`runner/tools_blender.py`); every Blender build of a trial is confined, and its artifacts are byte-identical to unconfined builds |
| The clean rebuild | `docs/engineering/localized-repair-c273/harness/rebuild.py` | `5218c840`, `38e1fff4…` | Unchanged: `rebuild` of the final accepted closure in a new empty workspace; byte identity of `assembly.glb` | None | Called from `runner/finalize.py` |
| The accepted-state record | `docs/engineering/localized-repair-c273/harness/records.py` (schema `ontokin.c273.python-route-authority/1`) | `5218c840`, `3d8cc64c…` | Its helpers `state`, `diagnostic`, `to_transport` and `tools_record` | `notApplicable` holds the model fields with the text "not applicable to a scripted client"; no form for an agent's refusal | A new record `ontokin.c274.python-route-trial-authority/1` (`runner/finalize.py`, contract section 9) |
| The scripted client | `docs/engineering/localized-repair-c273/harness/client.py` | `9bc5899e`, `7db13baa…` | Not by the trial. Its `load_manifest`, `verify_route` and `closure_for` read the route manifest | It builds its candidate with `apply_patch` from the manifest's patch | The thread's own `edit_file` calls build the working copy; the trial never calls `apply_patch` (REQ-017) |
| The route manifest and the design | `docs/engineering/localized-repair-c273/blender_route/MANIFEST.json`, `route/`, `start/` | `25b68154`, `edb680fd…` | Unchanged: the starting closure of each case | None | — |
| The reader | `docs/engineering/localized-repair-c273/checks/glb_reader.py` | `cdba46f2`, `b904ce4b…` | Unchanged | None | — |
| The extension of the Python route | `docs/engineering/localized-repair-c273/checks/route_extension.py` (EXTENSION-CONTRACT) | `cdba46f2`, `f2da6154…` | Unchanged for the scripted package | It accepts only `script_unit_validator` for N1, requires the scripted record's three model fields with their exact values, and requires that the candidate equals the start patched with the manifest's patch | A versioned trial extension in `checks/` (`checks/attempt_record.py`, `checks/refusal.py`, `checks/outcomes.py`), which imports the reused file and edits nothing |
| The scoring step and the case judgment | `docs/engineering/localized-repair-c273/checks/score_route.py`, `judge.py`, `c255.py` | `205c09c0`, `d31a34d5…`; `205c09c0`, `1ac1ca2f…`; `cdba46f2`, `09695fe1…` | Unchanged: the predicates on a delivery and the locality gate | `judge_case` reads one C273 authority record | `checks/outcomes.py` |
| The controls of C273 | `docs/engineering/localized-repair-c273/harness/controls.py`, `checks/corruption_controls.py`, `checks/extension_controls.py` | `5218c840`; `cdba46f2`; `cdba46f2` | Unchanged; they run in C273's package | Timeouts, incidents, tolerance boundaries end to end and an agent's refusal stay open (C273's CONTROLS.md) | `runner/controls.py`, `runner/parity_through_runner.py`, `checks/boundary_controls.py`, `checks/ontokin_parity_controls.py` |
| The Blender identity record | `docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json` | `3909e95c`, `ec29b569…` | Unchanged: the executable's identity is measured again against it before every run | None | `runner/qualify_trial.py` (`bindings`, `preflight`) |
| The exposure manifest | `docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json` | `9e329f0b`, `d13bedda…` | Unchanged: `trialWorkspace`, `mustNotHold` and `neverInATrialWorkspace` for each route and case | None | `runner/workspace.py` |

## The shared checker

| Component | Path | Last change, SHA-256 | Used | Lack | Supplied by |
| --- | --- | --- | --- | --- | --- |
| C255's inert checker and its contract | `docs/engineering/localized-repair-c255/oracle.py`, `CONTRACT.md` | `53e05111`, `b7275bd4…`; `53e05111`, `e561b4bd…` | Unchanged and loaded by its SHA-256 pin, as C272 and C273 do: `semantic_state`, `pose_for`, the predicates and `evaluate` | Its authority record has no form for a refusal without a candidate; it judges one candidate whose source equals the frozen endpoint | `checks/refusal.py` for an agent's own refusal; `checks/outcomes.py` for an attempt with several candidates (contract section 10) |

## What is new and not a reuse

The provider interface, the fake provider and one provider adapter; the request composer; the
attempt workspace and its boundary; the tool interface of both routes; the attempt record; the
counters of the limits and the usage accounting; the reconciliation after an interruption; the
read-only monitor and the account of use; the launch command and its preflight. None exists
in C272 or C273. Their files are listed in [TRIAL-CONTRACT.md](TRIAL-CONTRACT.md), section 1.

## How the list was checked

- Every path and revision above was read with `git log -1 --format=%h -- PATH` and
  `shasum -a 256 PATH` in the scope's worktree at the base.
- The list was compared with the modules that C273's `harness/package.py` imports
  (`blender_env`, `client`, `controls`, `records`, `rebuild`, `record_blender_identity`,
  `route`) and that its `checks/judge.py` imports (`c255`, `route_extension`, `score_route`),
  and with C272's `qualify.py`, which imports `runner`, `controls`, `rebuild` and `score`.
  `record_blender_identity.py` and `exposure.py` serve C273's own admission and are read, not
  imported, by the trial's preflight.
