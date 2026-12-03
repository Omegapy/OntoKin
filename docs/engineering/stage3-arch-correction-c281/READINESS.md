# C281 readiness gate

Readiness record of 2026-12-03, for TASK-007 and TASK-008 (REQ-006, REQ-007, REQ-008). It gives the
gate's two verdicts before any model session:

- the numerical checks, which pass;
- the host's preliminary visual assessment, which passes.

The visual verdict is **the host's assessment, not the gate's judgment**. The judged shell's rubric
comes later, after the sessions, under RUBRIC.md.

## Numerical checks: pass

Record: [evidence/READINESS-CHECKS.json](evidence/READINESS-CHECKS.json)
(`ontokin.c281.shell-configurations/1`).

- **The run.** [`checks/configurations.py`](checks/configurations.py) ran at code revision `ae152ca7`
  with a clean tree, over the 18 configurations of [CONFIGURATIONS.md](CONFIGURATIONS.md), which
  were committed before the run. It used 9 workers and wrote its outputs to
  `OntoKin-local/c281/readiness/configurations-1/`, outside Git.
- **Runtime.** 1,025 s of wall time, from about 14:51 to 15:08 UTC. Each configuration took 495 to
  518 s with nine running at once.
- **What passes at every configuration:**
  - two fresh deliveries, byte-identical, with the sidecar naming its GLB and the revision;
  - structure, normals, free edges, and Khronos with Three.js;
  - the deviation bound, at most 0.9227 mm against 1.0 mm;
  - every shape row of C280's rubric (E1, E2, B1, B2, S1, O1, O2, G1, G2, self-intersection), with
    expected values from the configuration's own named dimensions;
  - units and frames, identity under a changed quality, and the budget.

**B2 against the prediction** (REQ-005, REQ-006). Row B2 is measured on the source-defined boundary,
at 256 points per cubic piece of the top curve and of both legs. The predicted value is
`max(sin 72° (R + c) − R, m)`.

| Crown clearance | Tire | Predicted | Measured (both arches) | Delivered-mesh probe | Configurations |
| --- | --- | --- | --- | --- | --- |
| 20 mm | 205/55 R16 | 20.0000 mm | 20.0000 mm | 20.0000 mm | 4 |
| 30 mm | 205/55 R16 | 20.0000 mm | 20.0002 mm | 20.0222 mm | 4 |
| 45 mm | 205/55 R16 | 27.3338 mm | 27.3340 mm | 27.3349 mm | 4 |
| 60 mm | 205/55 R16 | 41.5997 mm | 41.5997 mm | 41.6059 mm | 4 |
| 20 mm | 195/60 R15 | 20.0000 mm | 20.0000 mm | 20.0000 mm | 1 |
| 80 mm | 195/60 R15 | 61.0344 mm | 61.0347 mm | 61.0345 mm | 1 |

- **Prediction.** The largest difference between prediction and measurement is 0.0003 mm, against
  the 0.05 mm of REQ-005.
- **Minimum.** Every measured minimum is at least `m` = 20 mm, so it is within row B2's 0.5 mm.
- **Crown.** The crown clearance equals `c` (B2's crown row passes at every configuration).
- **C280's failing configuration.** The configuration at which C280's shell failed, 2,700 mm and
  1,500 mm at 30 mm, measures 20.0002 mm.

**Controls** at `wb2600-h1450-c30`. Each fails as declared:

- the axle declared 1 mm away fails B2;
- the cowl displaced 0.05 mm fails B1;
- a half gap of 0.30 mm fails G1;
- **the legs reverted to C280's `0.951 r` fail B2** at 13.068 mm, against a prediction of 13.06 mm
  (REQ-006).

## Host's preliminary visual assessment: pass

Record: [evidence/READINESS-VIEWS.json](evidence/READINESS-VIEWS.json).

- **The run.** [`checks/readiness_views.py`](checks/readiness_views.py) ran at `502a22f5`, with the
  pinned Blender 5.2.5 and the interface's own renderers. The images are in
  `OntoKin-local/c281/readiness/views-1/`, outside Git, and each is bound to its project's revision
  and GLB SHA-256.
- **Runtime.** About 4 minutes, from 15:08 to 15:12 UTC, for five projects.
- **Enlarged crops.** The host cropped both arches of each side view at 2× (`sips`, into `crops/`
  beside the views).

| Project | Revision | What the host saw |
| --- | --- | --- |
| `arch-c20`, 2,600 / 1,450 at 20 mm, the smallest crown clearance | `dafb9ff8…` | A narrow light band runs all round each tire: over the crown, down both legs at hub height, to the sill. The legs stand clear of the tire. |
| `c280-c20`, C280's construction at the same dimensions, same framing (comparable pair) | `9cbbbaec…` | The legs meet the tire's sides at hub height, with no band there; the band shows only over the crown. This is the defect C280's B2 found, now visible beside the correction. |
| `arch-c60`, 2,600 / 1,450 at 60 mm, C280's largest | `a4bfb930…` | An even, wider ring. |
| `arch-c80-t195`, 2,650 / 1,480 with 195/60 R15 at 80 mm, the largest crown clearance checked | `df0f6dd5…` | The widest ring. The arch's top is flatter and its shoulders squarer than at the smaller clearances, because the 37° knots stand outside the crown's circle. It still reads as a wheel arch, with nothing folded or broken. |
| `arch-start`, the starting dimensions at 45 mm | `83983aa6…` | The whole shell is as C280's: hood, cabin, rear greenhouse and closed ends. The highlight-line views show continuous lines over the body, and no new break or kink at the arches' edges. |

**Verdict.** The ring between tire and arch is visible at the smallest and largest crown clearances.
The legs no longer meet the tire, and the rest of the shell is unchanged. The flatter top at large
clearances is recorded as an observation for the judged views, not a defect of the gate.

## Preparation effort

From the opening commit (`a37914ca`, 14:23 UTC) to this record (about 15:15 UTC), about 52 minutes of
host time. That covers:

- the baseline, the design probes and the model;
- the construction, the design note and the configuration record;
- the smoke run;
- the readiness run, about 17 minutes;
- the views, about 4 minutes;
- this assessment.

PREPARED-PROJECT.md gives the breakdown up to the construction commit.

## Gate

Both verdicts pass, so the sessions may start (REQ-008). The model sessions are declared in
[MODEL-SESSIONS.md](MODEL-SESSIONS.md), which is committed before the first launch.
