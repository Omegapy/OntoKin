# C284 measured limits

TASK-019; REQ-016. Measured on 2026-12-06 from 03:53:19Z to 03:59:58Z (run N009, `evidence/NOTICES.json`) by
`checks/measures.py` at commit `9689f710`, with nothing in this scope uncommitted. The record is
`evidence/MEASURES.json`; it passed. The results lie in the run's working directory outside every checkout.

## What was measured, and how

- **The OntoKin route.** Each of the 20 tasks' scripted references, as `evidence/REFERENCES.json` records them, was
  carried out again in a new store through C283's counting client (`stage3-geometry-repair-c283/checks/configurations.py`,
  its `Client` and `resources`, imported unchanged, with C279's counting harness). Every service request behind each
  call is counted against the ordinary ceiling of 100,000 operations and 30,000 ms, and every accepted revision's
  resources (tessellation units, triangles per scene and per geometry, mesh memory, GLB bytes) stand beside the
  product's limits.
- **The Blender/Python route.** The time of each reference request, from `evidence/REFERENCES.json`, beside the
  server's bound for that tool (60 s for `build` and `submit`, 180 s for `preview`, 30 s for any other).
- **The car.** C283's construction and line of exercises (`readiness_sequence.build_start` and `build_line`,
  unchanged), measured again because C283 left it the narrowest margins.
- **The limits themselves**, read from `ontokin.parametric` and the ordinary ceiling, and `git diff --stat 6baa9228 --
  ontokin/`, which is empty: no limit was raised and no tolerance loosened.

**A disclosure.** The OntoKin part is a second execution of each task's scripted reference, the scored variants'
included. No model took part, and nothing was developed or changed from it: the requests are the reference run's,
and every replay's final GLB equals the reference run's byte for byte. REQ-006 permits only the scripted reference to
execute on a scored variant; this run repeats that reference for measurement and is recorded here for that reason.

## The OntoKin route and the Blender/Python route, task by task

| Task | Kind | OntoKin: largest request (operations) | its time (ms) | largest tessellation units | largest geometry (triangles) | Blender/Python: slowest build or submit (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| WB-P1 | construction | 16,429 | 115.2 | 139 | 16 | 0.898 |
| WB-P2 | local edit | 23,421 | 173.4 | 345 | 16 | 0.904 |
| WB-P3 | dependent change | 23,421 | 183.8 | 345 | 16 | 0.899 |
| WB-P4 | replacement | 23,449 | 183.5 | 412 | 16 | 0.902 |
| WB-P5 | recovery | 23,421 | 174.8 | 345 | 16 | 0.897 |
| LP-P1 | construction | 9,382 | 100.2 | 35,584 | 9,216 | 0.903 |
| LP-P2 | local edit | 12,037 | 146.1 | 35,586 | 9,216 | 0.909 |
| LP-P3 | dependent change | 12,037 | 106.6 | 35,586 | 9,216 | 0.914 |
| LP-P4 | replacement | 12,021 | 112.6 | 42,185 | 9,216 | 0.915 |
| LP-P5 | recovery | 12,037 | 121.0 | 35,586 | 9,216 | 0.901 |
| WB-S1 | construction | 17,838 | 130.0 | 140 | 16 | 0.904 |
| WB-S2 | local edit | 23,421 | 183.4 | 345 | 16 | 0.904 |
| WB-S3 | dependent change | 23,421 | 184.4 | 345 | 16 | 0.898 |
| WB-S4 | replacement | 23,449 | 185.6 | 412 | 16 | 0.904 |
| WB-S5 | recovery | 23,421 | 174.5 | 345 | 16 | 1.062 |
| LP-S1 | construction | 10,681 | 91.9 | 16,570 | 4,608 | 0.951 |
| LP-S2 | local edit | 12,037 | 120.2 | 35,586 | 9,216 | 0.914 |
| LP-S3 | dependent change | 12,037 | 124.5 | 35,586 | 9,216 | 0.915 |
| LP-S4 | replacement | 12,021 | 102.9 | 42,185 | 9,216 | 0.912 |
| LP-S5 | recovery | 12,037 | 124.9 | 35,586 | 9,216 | 0.913 |

| Largest of all | Value | Limit | Margin |
| --- | ---: | ---: | ---: |
| OntoKin request, operations (WB-P4) | 23,449 | 100,000 | 76,551 |
| OntoKin request, time (WB-S4) | 185.6 ms | 30,000 ms | 29,814.4 ms |
| Tessellation units of a revision (LP-P4) | 42,185 | 4,000,000 | 3,957,815 |
| Triangles of one geometry (LP-P1, `lamp_post.base`) | 9,216 | 200,000 | 190,784 |
| GLB of a revision (LP-S5) | 695,588 bytes | 268,435,456 bytes | 267,739,868 bytes |
| Blender/Python build or submit (WB-S5) | 1.062 s | 60 s | 58.9 s |

Every OntoKin request is within the ordinary ceiling, every accepted revision within the product's limits, and every
Blender/Python call within its server's bound. The two assemblies leave wide margins: neither the workbench nor the
lamp post comes near a limit, and the limits are not what a model's attempt will meet first.

## The car

| Measure | C284 | C283 | Limit | Margin |
| --- | ---: | ---: | ---: | ---: |
| Largest request: replacing `wheel_rear_right` with `WheelSetDished` | 98,870 operations | 98,868 | 100,000 | 1,130 |
| Slowest request | 5,385.6 ms | — | 30,000 ms | — |
| Largest geometry: `car.cabin` | 193,140 triangles | 193,140 | 200,000 | 6,860 |

The car's 26 actions and every revision of its line are within the unchanged limits. The largest request is two
operations above C283's figure, within the same margin; the cabin is the same. A development run of the car alone
(N008, 03:46:39Z to 03:52:58Z) gave the same figures, with a slowest request of 4,993.1 ms. The car's refusals
behave as C283 recorded: an invalid value and a stale revision are each refused, and the accepted program, its
source and its GLB stay unchanged.

## What this shows, and what it does not

It shows that the limits of the product stand where C283 left them, that the comparison's two assemblies keep far
inside them on every task's reference, and that the Blender/Python route's server answers each reference call in
about a second, against bounds of 30 to 180 s. It does not show what a model's attempts will request: a model may
make more or larger requests than the reference. The ceilings of an attempt are set in TASK-022 from the practice
attempts' workload.
