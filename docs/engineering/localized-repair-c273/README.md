# C273: the direct Blender/Python route and the comparison package

C273 completes the second route of the frozen [C253](../localized-repair-c253/README.md)
comparison beside the OntoKin route that [C272](../localized-repair-c272/README.md) qualified:
an ordinary, editable Blender/Python design of the same keyed-rack assembly with its two-second
recorded animation, taken through the three frozen cases by a scripted client:
- V1 changes the first rack's middle finger from 0.65 m to 0.75 m;
- V2 changes it back from 0.75 m to 0.65 m;
- N1 must refuse 0.75 kg given as a length.

An independent reader measures the Blender route's actual GLB, C255's unchanged expectations and
predicates judge it, and a separately reviewed extension checks the Python route's source,
accepted revision and rebuild. One command runs both routes at one revision.

Records: [requirements](../../workflow/tasks/C273/REQUIREMENTS.md), [coverage](COVERAGE.md),
[common data contract](CONTRACT.md), [applicability](APPLICABILITY.md), the setup-effort record
[SETUP-EFFORT.md](SETUP-EFFORT.md); the Blender route's identity in
[BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json).

## Run it

Prerequisites:
- the checkout's `.venv` with the `python-verification` profile ready (`.venv/bin/python tools/doctor_local.py`);
- Blender 4.3.2 for macOS arm64 at `../OntoKin-local/tools/blender-4.3.2-macos-arm64/Blender.app` beside the clone, as [BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json) identifies it (or pass `--blender PATH`);
- what C272's command needs for the OntoKin route: `python3.12` on `PATH` and network access to the package index once per run;
- a clean commit: the command refuses to run while the product, the frozen inputs or C272's or C273's directories hold uncommitted changes.

On macOS, with the resolved temporary directory:

```sh
export TMPDIR="$(cd "${TMPDIR:-/tmp}" && pwd -P)"
.venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/package.py --output-dir ../OntoKin-local/c273/package/NEW_NAME
```

The output directory must be new or empty and outside every checkout. No model is called and no
step is done by hand. The command exits with 0 only when both routes pass every case and check.

## What a run writes

| Path in the output directory | Content |
| --- | --- |
| `RESULTS.json` | The revision, the executor, the tool identities, the contract version, and for each route, case and check `passed`, `failed` or `not_run` |
| `ontokin/` | C272's unchanged `qualify.py` output for the OntoKin route, with its own `RESULTS.json` |
| `blender/cases/CASE/record/` | The harness's external record of each Blender case: `exchanges.jsonl`, `authority.json` (hex transport), `accepted-state.json`, `decision.json`, `outcome.json`, and the start, candidate and retained files |
| `blender/cases/CASE/store/`, `client/`, `rebuild/` | The accepted store, the scripted client's workspace, and the clean rebuild with its record and both raw artifacts |
| `blender/cases/CASE/*-judgment.json` | The scoring step's judgments of the start, final and rebuilt deliveries and the extension's judgment of the records |
| `blender/protocol/` | The stale-candidate, failed-build and retry exercise |
| `blender/controls/` | The reader's corruption controls and the end-to-end controls on actual bytes |

## Limits

One public, previously used assembly family; seven sampled times; a scripted client and no model;
one host. The two routes use different exporters, so the comparison is one of end-to-end
workflows. Two passing routes say nothing about which route an agent uses better. The Blender
route here is a direct authoring route; nothing in C273 tests or changes what earlier records say
about Blender receiving OntoKin's output. No live physics, collision response or action execution
in a destination is established.
