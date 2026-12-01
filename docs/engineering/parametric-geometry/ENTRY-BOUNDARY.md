# Entry boundary of the parametric representation

Design note of C277, TASK-009, written 2026-11-30 (America/Denver) after an executed probe and
committed before the first commit that implements the representation. It fixes how a source
enters the new representation, which code changes where, and what stays as it was. Plan
PLAN-20261201-1DEE3381, DEC-006 and DEC-011, govern the choices; TRD-20261130-6B197D3A,
REQ-006, REQ-007, REQ-019, REQ-032 and REQ-033, are the requirements it serves.

## Result in one paragraph

The preferred design of DEC-006, product code confined to subpackages, is **not possible**: the
parser and the linker of language 0.2 admit exactly one profile, `construction-0.1`, and the
compiler resolves built-in calls inside its own methods with no extension point. Two shared
modules therefore change, each by a small block that runs only for a source unit whose header
names `parametric-0.1`: `ontokin/syntax02.py` (the profile a 0.2 header may name) and
`ontokin/construction.py` (three hooks that delegate to `ontokin/parametric/`). Everything else
lives in `ontokin/parametric/` and `ontokin/authoring/`. Under the probe, the keyed rack and the
wall cabinet export the same GLB bytes as at the base revision, and the only change in the
historical routes' answers is the implementation identity, which hashes every Python file
directly in `ontokin/`.

## Identifiers and their compatibility reasons (REQ-033)

| Identifier | Value | Compatibility reason |
| --- | --- | --- |
| Source profile | `parametric-0.1` | A new, explicitly named profile is the enforceable entry boundary of an incomplete capability (OK-ENG-009, section 2). A source enters the representation only by naming it in its profile line; every source that names another profile is parsed, compiled and delivered as at the base revision. |
| Language version in the header | `ontokin "0.2";` (unchanged) | The profile extends construction-0.1 with geometry constructors only: classes, parameters, parts, keyed parts, sites, follows, joints, methods and scenes keep their 0.2 meaning. One coherent authoring experience (REQ-033) means no new language version for one geometry feature. |
| Compilation | the existing parser `Parser02`, the existing linker and `ConstructionCompiler`, with the gated hooks below | Reusing the one compiler keeps a single meaning of every construct the profile shares with construction-0.1. |
| Service binding used by the concise interface | `ontokin/parametric/service.py`: a subclass of `ProgramAgentService` with the `ontokin.agent/0.2` request envelope, request lifecycle, store schema `ontokin.program-agent-store/0.1`, expected-revision check and request identities, bound to entry profile `parametric-0.1` and destination `ontokin.parametric-glb/0.1`; its context binding reports `entry_profile` | The interface keeps one service model (revision safety, reconciliation by request identity, at-most-once) without a new protocol family. The binding is not entered in `PROGRAM_BINDINGS`, so no new `ontokin.agent/0.N` route exists for clients, and the command line's routes, its default `ontokin.agent/0.1` among them, are unchanged. |
| Destination contract | `ontokin.parametric-glb/0.1`: glTF 2.0 GLB, static in this version | The adopted `ontokin.glb/0.2` contract defines and independently validates only `empty`, `box` and `sphere` geometry (`ontokin/gltf.py`, its geometry validation). Delivering curved meshes under that identifier would change the meaning of an adopted contract, which REQ-007 and the constraints forbid. A source of the new profile that authors motion is refused at delivery with an explicit unsupported diagnostic; authored motion is stage 4. |
| Semantic sidecar | `ontokin.semantic-export/0.2`, built in `ontokin/parametric/` | The admission of `ontokin.semantic-export/0.1` accepts box, sphere and empty geometry only (`ontokin/semantic_export.py`). That contract keeps its identifier, its meaning and its bytes for existing sources; a request for it on a source with the new geometry receives an explicit refusal (DEC-011). |
| Concise interface | `ontokin.author/0.2` | Its public behavior changes (the new profile is reachable; later, the construction action), so the version changes and each result names it (DEC-011). |

No new store schema is needed: a program revision of the new profile is an ordinary immutable
bundle in the existing store.

## The changed shared modules (DEC-006)

| File | Change | Gate | Legacy tests that cover it | Effect on the implementation identity |
| --- | --- | --- | --- | --- |
| `ontokin/syntax02.py` | In `parse_source_unit`, for a header that declares `"0.2"`, the parser's expected profile becomes `parametric-0.1` when the unit's header names that profile; otherwise it stays `construction-0.1`. About 5 lines. | the profile string in the unit's own header | `tests/test_parser.py`, `tests/test_linker.py`, `tests/test_construction*.py`, `tests/test_program_*.py`, the conformance command, and every route's tests that parse 0.2 sources | changes `source_code_sha256` of `implementation_identity()` for every route |
| `ontokin/construction.py` | Three hooks: in `name()`, a parametric call name resolves to a built-in callable; in `builtin()`, a parametric call is delegated to `ontokin.parametric`; at the end of `resolve_objects()`, the parametric geometry is materialized (tessellated) under the compiler's work budget. About 12 lines. | the declaring module's profile is `parametric-0.1`, and for evaluation and materialization also the entry's | `tests/test_construction*.py`, `tests/test_program_*.py`, the C272 qualification, the conformance command, `tests/test_authoring_*.py` and every route that compiles construction sources | as above |

No other Python file directly in `ontokin/` changes. `ontokin/gltf.py`, `ontokin/scene.py`,
`ontokin/semantic_export.py`, `ontokin/program_bindings.py`, `ontokin/program_runtime.py`,
`ontokin/program_agent.py`, `ontokin/linker.py` and `ontokin/validator.py` keep their bytes.

Because the identity changes, the complete inherited regression cohort that the routine driver
holds is the governing check (OK-ENG-009, section 3), and a comparison of recorded exchanges
shows that the historical routes' answers differ from the base revision only in the fields that
carry the implementation identity. Under the owner's approval of DEC-006 that is the reading of
"answers exactly as at the base revision". The owner is told this in plain words before the
first implementation commit.

## Executed probe

The probe ran on 2026-11-30 in a separate, uncommitted worktree at the branch head `0e1ebaa4`;
its code is not product code. Outputs are in `../OntoKin-local/c277/probe/` (location label
`OntoKin-local/c277/probe`):

| Output | SHA-256 | What it shows |
| --- | --- | --- |
| `probe-shared.diff` | `2adb7a6766dc7303f434827ab96233d6ee3a9ab852787366b586b901d6369b20` | the 17 added lines in the two shared modules, nothing else |
| `probe-parametric-subpackage/entry.py` | `189c4a3a1c2f6cb55ae88f4e2d8a658bd9873610c99fcf7abe190af8e94ffd20` | the probe's subpackage: one call `probe_disc`, its materialization, a service subclass with an overridden `_export` |
| `probe_source.ok` | `7f114f73a1cacfe25e1bdba2bd9e4d625cbb32260729b0ee93e7d5edd8ba3564` | a 0.2 source naming `parametric-0.1` |
| `probe1.py` | `981cbe45ac73592b3dedec89d070668f070620a7997342b2555930f9074b4413` | the existing runtime functions with `profile="parametric-0.1"`: valid at `represented`, `constructed` and `evaluated`; the object's geometry is the parametric recipe and its mesh is materialized |
| `probe2.py` | `08738aeed114ae6178d18cf2c98026e1fa5d0c284bd0cfe5c640387e4faa099e` | the subclassed service creates a project of the new profile in an ordinary store and exports through its own `_export`; the 0.2 request validator still demands the destination `ontokin.glb/0.2`, so the service's protocol subclass maps its own destination for validation |
| `probe3.py`, `base.json`, `probe.json` | `f3192a4f…dfe`, `ebf942e9…e1f9`, `158e998e…f1e9` | GLB SHA-256 of the keyed rack (`05ebe856…b5d8`) and of the wall cabinet (`692fc782…34ce`) at `ontokin.glb/0.2`: identical at the base and under the probe; `source_code_sha256` changes from `920575…2d80` to `b5981b…ed4` |
| `probe4.py` | `228bf7a70fbf34fa9a61f0defe7d937801d3a2afef7a757c19fbfb609dfa4b3c` | the construction-0.1 binding still refuses a source that names `parametric-0.1` with `OKL-E-CAPABILITY-UNSUPPORTED`, category `unsupported`; only its message and primary location move from the profile line ("This source unit requires construction-0.1.") to the binding ("This program binding requires a construction-0.1 entry source."). No historical request names `parametric-0.1`. |

## The backend boundary (REQ-032)

The geometry code reaches a geometry backend through one boundary, `ontokin/parametric/backend.py`:
a backend turns an evaluated, validated recipe of the admitted operations and its declared
quality into an indexed triangle mesh with named regions, named boundary curves and declared
sharp edges, plus its stated deviation bound. The native backend in the same subpackage
implements it with the Python standard library. A later backend, such as Manifold for a
demonstrated closed-solid Boolean need, would implement the same boundary without changing
what a source means. No backend other than the native one is added in this scope.

## What stays as it was

- Every source that names another profile, its parse, compilation, evaluation and delivery.
- The `ontokin.agent/0.1` to `/0.6` routes and their bindings, the command line's default, the
  store schemas and the adopted GLB and sidecar contracts.
- The ordinary ceilings of 100,000 operations and 30,000 ms: tessellation is charged to the
  compiler's existing work budget, and no separate tessellation or asset-processing work exists.
