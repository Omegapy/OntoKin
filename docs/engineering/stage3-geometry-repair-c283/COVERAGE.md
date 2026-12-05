# C283: the coverage matrix

The record of TASK-007 (REQ-005, REQ-006, REQ-007), written on 2026-12-04 (America/Denver) and committed before the
scripted sequence of REQ-016 runs. The matrix is [COVERAGE.json](COVERAGE.json). The script
[checks/coverage.py](checks/coverage.py) builds it (`--build`), checks that the committed file is its build
(`--check`) and evaluates it against the evidence files (`--evaluate readiness` or `--evaluate result`). Its focused
test is [checks/test_coverage.py](checks/test_coverage.py).

## What an entry is

Each entry names a check, what it applies to (a configuration of the car, a revision of the scripted construction, a
state of the enclosure, an inspection, an exercise, a destination), the evaluation that it belongs to, the
requirements that it serves, and the evidence file and field in which its result must appear. The evaluation gives
each entry one state: passed, failed, missing, skipped, inconclusive, or not applicable with its reason. Its overall
result is a pass only when every entry is passed or not applicable. The script's docstring gives how a field's value
is read; an absent file or field is *missing*, never a pass.

An entry is not applicable only for a stated reason. In this matrix that happens in one place: a row of glazing,
lamps or wheels on a revision of the scripted construction on which no such part yet stands (for example GZ on the
revision after the rear bumper). The reviewer of REQ-018 reads these reasons in `COVERAGE.json`.

## The two evaluations (REQ-007)

- **Readiness**, before any session: the scripted sequence's evidence. `evidence/READINESS-SEQUENCE.json` (the
  configurations, the scripted construction's revisions, the inspections, the exercises, the resources),
  `evidence/CONTROLS.json` (the decisive rows' controls) and `evidence/ENCLOSURE-ASSEMBLY.json` (the enclosure's three
  states). The readiness record (READINESS.md) holds this evaluation.
- **Result**, after the sessions: every revision that a judged session accepted, the partial ones included
  (`evidence/RESULT-CHECKS.json`, with `*` over the revisions), the decisive controls at the judged revision, the
  destinations (`evidence/DESTINATIONS.json`), the reading of the views, the session ledger, the effort record and the
  required checks. The result record holds this evaluation.

The entries of the decisive controls belong to both. Every other entry says which one it belongs to. The second
evaluation uses this script and the matrix as frozen under REQ-019.

## The configurations and states

The car: C282's ten configurations (C282's [CONFIGURATIONS.md](../stage3-static-exterior-c282/CONFIGURATIONS.md):
`start`, `ex1` to `ex5`, `crown20`, `crown85`, `low`, `high`), which hold every state that an exercise starts from or
reaches and the ends of each admitted range, and `crown60`: the wheelbase of 2,600 mm with an overall height of
1,450 mm and a crown clearance of 60 mm, the earlier shell's configuration (C281's S281), which C282's `start` did not
reproduce (it has 45 mm). The enclosure: assembled at its starting width (240 mm), after its width edit (300 mm) and
after its replacement.

## The checks

- Every row of the criteria record at every configuration of the car (`cfg/<configuration>/<row>`): the rows of C282's
  CRITERIA.md section 4 (O1 and O2 among them), with C282's row SL replaced by row **CB**, the geometric check of both
  closing ends (`tools/parametric_boundary_check.py`), and row **CV**, the visual check of both closing ends
  (`checks/closing_views.py`); and row **MT**, the materials of C282's subset as delivered (C282 judged them at each
  configuration without a row of their own). CB's control, the exterior without its floor closures (C282's
  construction), at every configuration (`cfg/<configuration>/CB-control`). CV's controls are part of CV's own result: a configuration at which a control is
  not detected is inconclusive.
- Each revision of the scripted construction (`build/<part>/<row>`): the delivery rows (T2, T6, T8, T9, ID, DL, RS)
  on every revision, and GZ, LP, T3 and B2 from the first revision on which glazing, lamps or wheels stand.
- The bytes of every inspection that the construction and the exercises need (`inspect/<name>`): the car, each of the
  fourteen placed parts and the four parameters that the exercises edit, and, at each configuration, the
  configuration's inspections (`cfg/<configuration>/inspections`).
- The exercises: row PR after each valid edit and both refusals with the accepted revision and its artifacts unchanged.
- The decisive rows' controls (B2, G1, SB, GZ, LP, CB, CV, PR).
- The enclosure's three states: T2, the independent GLB checker, the normal rows, the Khronos validator and RS.
- The execution resources of REQ-025 over the whole sequence, and the sequence's completeness.
- In the result evaluation, in addition: each of the seven tasks' declared outcomes, each destination observation of
  REQ-024 (extents, identities, material factors, and how glazing and lamps show, in Blender, the web viewer and
  Unreal), the reading of the views, the ceilings' derivation, the effort record, the notices and the `--full` run.

## The unmet lines of T282 and their entries

| T282 requirement | C282's unmet line (C282's DECISION.md and REQUIREMENTS-AUDIT.md) | Entries of this matrix |
| --- | --- | --- |
| T282 REQ-004 | The views fail the Openings criterion: the closing ends show a faint light line | `cfg/*/CB`, `cfg/*/CV` at all eleven configurations; `result/revisions/CB`, `result/revisions/CV`; `result/views` |
| T282 REQ-005 | No record of GZ, LP or T3 at the partial revisions on which glazing, lamps or wheels stand | `build/<part>/GZ`, `/LP`, `/T3` from the first such revision; `result/revisions/GZ`, `/LP`, `/T3` over every accepted revision |
| T282 REQ-008 | No record of T3 or B2 at the partial revisions on which wheels stand | `build/wheel_*/T3` and `/B2`; `result/revisions/T3`, `/B2` |
| T282 REQ-009 | The slot check ran at three of the ten configurations, and never at 2,600 mm with a crown clearance of 60 mm | `cfg/<configuration>/CB` and `/CV` at all eleven, `crown60` among them; `cfg/*/CB-control` |
| T282 REQ-012 | No record of the bytes of an inspection of the parameters that the exercises edit | `inspect/car.wheelbase`, `inspect/car.paint`, `inspect/car.overall_height`, `inspect/car.ground_clearance`, with the car and the fourteen parts; `cfg/*/inspections` |
| T282 REQ-021 | No record of the time spent on part of the preparation | `result/effort` (EFFORT.json, written as the work is done in five categories under REQ-028) |
| T282 REQ-024 | No record naming the measured sessions from which the ceilings derive | `result/sessions/ceilings` (SESSIONS.json `ceilings_derived_from`; MODEL-SESSIONS.md) |
| T282 REQ-026 | The readiness gate did not cover the slot check at seven configurations or the inspections at each | the readiness evaluation as a whole: every `cfg/`, `build/`, `inspect/`, `exercise/`, `control/`, `enclosure/` and `sequence/` entry |
| T282 REQ-027 | T2 fails on the enclosure's deliveries | `enclosure/<state>/T2` in the three states; `result/enclosure/T2` |
| T282 REQ-029 | SL's control does not fail as declared; at partial revisions only the delivery rows ran | `control/<row>` for the decisive rows, CB and CV in place of SL; the `build/` entries |
| T282 REQ-031 | No record of identities or material factors read in Blender, nor of extents, identities or factors in the web viewer | `result/destination/<destination>/<observation>` for Blender, the web viewer and Unreal |
| T282 REQ-038 | The notice before the `--full` run was not given | `result/checks/notice`, `result/checks/full` |

## Limits

The matrix names the evidence that the scripted sequence and the result checks must write; the scripts that write
`READINESS-SEQUENCE.json`, `CONTROLS.json`, `RESULT-CHECKS.json` and `DESTINATIONS.json` are TASK-016's adaptations
of C282's and are written after this record. The matrix is frozen with the candidate (TASK-024); an entry added
after the first judged session needs the owner's decision.
