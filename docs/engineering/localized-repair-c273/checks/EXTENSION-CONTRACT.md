# C273 extension contract: the Python route's source and revision checks

This contract belongs to [`route_extension.py`](route_extension.py) (TASK-017, REQ-015) under the
[common data contract](../CONTRACT.md), version 3. The extension stands beside the unchanged C255
checker ([contract](../../localized-repair-c255/CONTRACT.md), `oracle.py` at SHA-256
`b7275bd4…f593`, loaded from its pinned bytes). It replaces only C255's `authority_check`. With
[`judge.py`](judge.py), it also replaces `provenance_check`. C255 binds both to `main.ok` and
`hinges.ok`; the extension binds the Blender route's closure instead. C255's `semantic_check`,
`geometry_check` and `pose_check` keep judging the delivery, unchanged. The extension reuses
C255's helpers `keys`, `exact`, `text`, `file_map`, `unique`, `read_json` and `decode_authority`
unchanged.

## What it judges

It judges one accepted-state record (`authority.json`, contract appendix A.3), the route
manifest's bytes and their parsed form (A.1), the case, and the parsed `BLENDER-DEPENDENCY.json`.
Each item below is one row of its result:

1. **Record form.** The record has exactly the eleven top-level fields of A.3, schema
   `ontokin.c273.python-route-authority/1`, the given case and a non-empty opaque `attemptId`.
2. **Manifest binding.** `routeManifestSha256` is the SHA-256 of the given manifest bytes, and
   those bytes, parsed strictly (no duplicate key, finite numbers), are the given manifest.
3. **Manifest form (A.1).**
   - Every file has a positive size, a lowercase SHA-256 and a role.
   - No file is empty and none is an `.ok` file (3.1).
   - `shared` lists exactly the manifest's `route/` files, sorted, including `route/definitions.py`,
     `route/build.py` and `route/unit_check.py` with their roles.
   - `definitions` lists the files whose role is `definitions`.
   - The five states are entry files, and there is no other file.
   - The three cases have the pairings, kinds and parameter `first.fingers["middle"].length` of
     A.1, and each patch lies inside its start.
4. **Starts equal endpoints (3.1).** `start-075` equals `endpoint-075`, and `start-065` equals
   `endpoint-065`, by size and SHA-256.
5. **State, decision and artifact forms (A.3).**
   - `start`, `retained` and `candidate` have exactly their fields.
   - Revisions are text, and source revisions have the form `sha256:<64 hex>`.
   - Byte maps pass C255's `file_map` (safe relative paths, actual non-empty bytes).
   - Artifacts are exactly `{"assembly.glb"}`, except N1's candidate, which has none.
   - `decision` has exactly its ten fields, with `boundary` `staged-before-accepted-replacement`
     and `invalidEverAccepted` false.
   - `routeBuild` and `decidedBy` have exactly their fields, with
     `decidedBy.route.status = routeBuild.status`.
6. **Closures bound to the manifest.** Every closure (start, candidate, retained, rebuild) is
   exactly `assembly.py` plus every `shared` file, each with the manifest's size and SHA-256.
   - The start's entry is the case's frozen start.
   - The candidate's entry is the frozen endpoint or candidate, and it equals the start's actual
     bytes with the manifest's patch applied.
   - The retained and rebuild closures are the candidate's (V1, V2) or the start's (N1).
7. **Definitions unchanged.** Every file in the manifest's `definitions` has its frozen bytes in
   all four closures.
8. **No undeclared file.**
   - Every closure is exactly the declared paths, and the rebuild's `undeclaredInputs` and
     `writtenByBuild` are empty.
   - No closure file is an `.ok` file, and no Python token sequence imports `ontokin` (3.1).
9. **Source revisions (A.2).** Each recorded `sourceRevision` (start, retained) is checked twice:
   - it equals the revision **recomputed from the closure's bytes** (sorted lines
     `PATH\tSHA256\n`, UTF-8);
   - it equals the revision that the manifest's own digests give the same closure.
10. **Source locality (A.3), by Python's `tokenize`, never by executing an entry.**
    - The start and candidate entries are byte-identical outside the patch, and the candidate is
      the start with the patch applied.
    - The token sequences have equal length. The changed tokens lie at the patch, meaning their
      bytes meet the patch range in both entries. No other token moves.
    - The first changed token is a NUMBER token whose decimal value goes 0.65 → 0.75 (V1, N1) or
      0.75 → 0.65 (V2).
    - The unit token is the next STRING or NAME token, with only operator tokens between it and
      the number. In V1 and V2 it is a metre spelling, unchanged, and nothing else changes.
    - In N1 exactly the NUMBER token and that unit token change, and the unit goes from a metre
      spelling to a kilogram spelling.
    - Every other closure file equals the start's.
11. **Parent and staleness.**
    - The candidate's and the decision's `parentAcceptedRevision` are the starting accepted
      revision, and `decision.candidateId` is the candidate's.
    - The harness rule is not `stale-parent`, and `routeBuild.status` is not `not_run`.
12. **Decision forms.**
    - **V1 and V2.** The decision has `status` `accepted`, a null `diagnostic` and a null
      `routeDiagnostic`.
      - `routeBuild` is exactly `{built, 0, 0, ["assembly.glb"]}`, and the harness rule is
        `promoted`.
      - `acceptedRevision` is the retained one, and it differs from the start's.
      - The retained source and artifact bytes equal the candidate's.
    - **N1.** The decision has `status` `rejected`.
      - `retained` equals `start` in every field and byte, and the candidate has no artifact.
      - `acceptedRevision` is the start's, and the harness rule is `kept-accepted`.
13. **The N1 route-refusal predicate (A.3).** It holds only when all of these hold:
    - `routeBuild` is `{refused, 3, 1, []}`;
    - `routeDiagnostic` is one line `C273-REFUSAL ` followed by a strict JSON object with exactly
      the seven keys of 3.2: `code` `incompatible-dimension`, the manifest's N1 `parameter`,
      `expected_dimension` `length`, `received_dimension` `mass`, `received_unit` `kg`, `check`
      `script-level unit check` and a non-empty `message`;
    - `diagnostic` repeats those values with the mechanism `script_unit_validator`.

    A harness-only rejection (mechanism `harness`) keeps the accepted state protected, which
    item 12 records, and earns nothing: fault `N1_ROUTE_REJECTION`. So does
    `unclassified-route-refusal` or any other mechanism.
14. **Rebuild under the byte-identity rule (3.6).**
    - The record has exactly the twelve fields of A.3.
    - Its source is the retained closure, and its artifact is byte-identical to the retained one.
    - `cleanWorkspace` and `outsideEveryCheckout` are true.
    - `declaredInputs` is the sorted retained paths, and `placed` is exactly those inputs with
      their sizes and digests. `undeclaredInputs` and `writtenByBuild` are empty.
    - `determinism` is `byte-exact`, `rule` names section 3.6's byte identity, `result` is
      `passed` and `contractVersion` is 3.
15. **Tools (A.3).**
    - The dependency given is the committed `BLENDER-DEPENDENCY.json`.
    - `tools.blender` equals its identity (version, build hash, executable SHA-256, bundle
      manifest SHA-256, exporter version, Python version).
    - `exporterSettings` equals section 3.3 exactly, `sceneSettings` is exactly the A.3 values,
      and `notApplicable` has exactly the three keys and values of A.3.
16. **Closure source scan (4.2).** The start, candidate and retained closures' Python tokens hold
    no token of Blender's rigid-body and physics interface: the name tokens of 4.2's list, the
    attribute `mass` after a dot, or the string tokens of the list. Comments and docstrings are
    excluded; docstring spans come from `ast.parse`, which only parses. Non-Python files are
    listed as not scanned. The declarations found also feed the matter rows of the scoring step.

## Rules that differ from C255's, and why

| C255 rule (`authority_check`, `provenance_check`) | The extension's rule | Reason |
| --- | --- | --- |
| Schema `ontokin.c255.inert-authority/0.1`, eight top-level keys | Schema `ontokin.c273.python-route-authority/1`, eleven keys: adds `routeManifestSha256`, `tools`, `notApplicable` | Contract A.3: the closure is bound by the route manifest; the route's dependency is the recorded Blender; a scripted client has no model |
| `programRevision` equals the frozen `PROGRAMS` identity of `start_065` or `target_075` | `sourceRevision` equals the revision recomputed from the closure bytes (A.2) and the revision of the manifest's digests | The Python closure has no OntoKin program identity; A.2 defines a content revision of the closure |
| `sourceFiles` are exactly `main.ok` and `hinges.ok` with the C253 corpus's frozen bytes | `sourceFiles` are exactly `assembly.py` plus every `shared` file, each with the manifest's size and SHA-256, and the manifest's bytes have the record's `routeManifestSha256` | The route's frozen files are the design's and are bound by the manifest (A.1); C253's corpus binds only the OntoKin sources |
| The candidate is exactly the frozen endpoint or kg candidate | The same, against the manifest's endpoint or candidate entry, **and** that entry equals the start with the manifest's byte patch applied | The patch check is the counterpart of C255's `load_corpus` check that the start with bytes 1044 to 1051 replaced gives the target |
| `load_corpus`'s locality: fixed bytes 1044 to 1051 replaced by the fixed literals `0.75[m]`, `0.65[m]`, `0.75[kg]` | Byte identity outside the manifest's patch and A.3's token rule; the values must be 0.65 and 0.75 as decimals; the unit text is a metre spelling (`m`, `metre`, `meter`, `metres`, `meters`) or, for N1's candidate, a kilogram spelling (`kg`, `kilogram`, `kilograms`) | The design's entry has no fixed offsets. Tokens show one value and its unit without executing Python, and the decimal values keep C255's exact literals |
| (none; C253's corpus uses one file for V1's target and V2's start) | `start-075` equals `endpoint-075` and `start-065` equals `endpoint-065` | Contract 3.1 |
| Artifacts: any non-empty map of relative names | Exactly `{"assembly.glb"}` (start, retained, rebuild, valid candidate) | The build writes exactly that file (contract 3.2) |
| Decision: seven keys | Ten keys: adds `routeDiagnostic`, `routeBuild`, `decidedBy`, each in A.3's exact form; for V1 and V2 also `routeBuild` `{built, 0, 0, [assembly.glb]}` and the harness rule `promoted` | A.3 states what the harness observed of the build and what each part decided; a self-asserted acceptance cannot then match a failed or unpromoted build |
| N1 mechanism in `compiler`, `script_unit_validator`, `author_refusal`; `harness` fails `N1_ROUTE_REJECTION` | Only `script_unit_validator`, and only with the full route-refusal predicate (item 13); `harness`, `unclassified-route-refusal` and any other mechanism fail `N1_ROUTE_REJECTION` | A.3: this route has no compiler and no author in a scripted run; the predicate binds the claimed mechanism to the build's observed exit status, refusal line and empty output |
| N1 `diagnostic` code and dimensions are checked before the mechanism, so a harness-only diagnostic fails with `SEMANTIC` on its code | The mechanism is checked first, so a harness-only diagnostic (`harness-rejection`, null dimensions) fails with `N1_ROUTE_REJECTION` | The same verdict, a more precise fault: A.3's harness form states no dimension, since the harness reads no unit |
| Rebuild: five keys; `declaredInputs` exactly `["hinges.ok", "main.ok"]` | Twelve keys; `declaredInputs` the sorted retained closure; `outsideEveryCheckout` true; `placed` exactly the declared inputs; `undeclaredInputs` and `writtenByBuild` empty; `rule` naming 3.6; `result` `passed`; `contractVersion` 3. Byte-exact artifacts as in C255 | A.3 and contract 5.2; the byte-identity rule itself is unchanged (DEC-009) |
| (none) | `tools` equal BLENDER-DEPENDENCY.json and section 3.3; the given dependency equals the committed file; `notApplicable` exact | A.3; a case is judged from committed records, never from a caller's values (4.1) |
| (none) | No `.ok` file and no `ontokin` import in the closure | Contract 3.1 |
| (none) | The closure's source scan for Blender's rigid-body and physics interface | Contract 4.2: matter and initial velocities are observed in the delivery **and** in the closure's source, because Blender's exporter cannot write a body at all |
| `provenance_check`: the observation's `acceptedRevision`, `programRevision`, `sourceHashes`, `artifactHashes` and `semanticOrigin` equal those of `retained`, for the final and the rebuilt observation | `judge.judge_case`'s provenance join, for the start, final and rebuild deliveries. The observation's accepted revision, recomputed source revision, source hashes and the reader's artifact hash must equal the record state that holds those bytes. Every geometry and pose origin passes C255's `check_origin` against that state's artifacts and recorded source revision. There is no `semanticOrigin` | Contract 4.1. There is no sidecar: the per-field origins are in the per-property table. Scoring the start too covers the locality gate's start delivery |
| `evaluate` compares `observation.decision` and `attemptId` with the authority | No observation record exists on this route; the extension judges the decision itself and the judgment reports the record's `attemptId` | The route delivers a GLB, not an observation record |

C255's other rules are kept as they are:
- the candidate's parent is the starting revision;
- `invalidEverAccepted` is false;
- a valid edit has a new accepted revision (`STALE_REVISION`);
- the retained bytes equal the candidate's (`ACCEPTED_BYTES`);
- N1 keeps the start in every byte (`RETAINED_STATE`) with no candidate artifact;
- the rebuild's bytes equal the retained ones (`REBUILD_BYTES`), with `cleanWorkspace` true and
  `byte-exact` determinism.

## What it establishes and what not

It establishes that the record, the manifest and the bytes they carry agree with each other and
with these rules. In particular:
- the closures are the manifest's frozen files;
- the edit changes one value (V1, V2), or one value and its unit (N1), at the manifest's patch;
- the recorded revisions are the closures' content;
- the decision and the rebuild record have the forms that A.3 allows for the case;
- N1's refusal is credited only to the route's own script-level unit check.

It does **not** establish:
- that the harness actually ran the build or the rebuild;
- that the harness printed nothing itself;
- that the workspace really was clean;
- that `route/` on disk holds no other file (the harness's route verification does that);
- that the manifest is the reviewed design (its digest is pinned by the route admission record);
- what the entry means when executed (it is never executed);
- anything about the delivered GLB, which the scoring step and C255's predicates judge.

Like C255, it checks inert records: a passing result is consistency, not proof that the facts
were measured.

## Controls

[`extension_controls.py`](extension_controls.py) changes one thing in a labelled synthetic record
and keeps the rest of the record consistent, so the rule under test must catch it. For each
control, the fault is rejected by the named check and the clean twin is accepted:

| Control | Fault |
| --- | --- |
| X01 | A changed definition |
| X02 | A changed sibling parameter (not the frozen endpoint) |
| X03 | A manifest whose patch also changes a sibling value (only the token rule catches it) |
| X04, X05 | An undeclared file in the closure or in the rebuild workspace |
| X06, X07 | A stale parent; a valid edit without a new accepted revision |
| X08 | A self-asserted acceptance while the accepted state is the start |
| X09, X10 | A promoted invalid candidate; `invalidEverAccepted` true |
| X11 | A harness-only rejection: protected, no credit |
| X12 | An unclassified route refusal |
| X13 | Another received unit |
| X14 | Manifest bytes other than the record's digest |
| X15 | An empty closure file |
| X16 | `obj.rigid_body.mass` in the closure; its twin mentions it only in a comment and a docstring |
| X17 | A rebuild that differs |
| X18 | An exporter setting other than 3.3's |

The retained result is [`results/extension-controls.json`](results/extension-controls.json).
A focused test also builds a record with the Director's harness functions (`records`, `staging`,
`rebuild`), writes and reads it through the hex transport, and checks that the extension accepts
it.
