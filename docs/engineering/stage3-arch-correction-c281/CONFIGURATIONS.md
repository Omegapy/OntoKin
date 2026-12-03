# C281 readiness configurations

Recorded on 2026-12-03 for TASK-006 (REQ-007), and committed before the readiness run. The list is
`CONFIGURATIONS` in [`checks/configurations.py`](checks/configurations.py).

Every configuration is the engineering copy that [`checks/shell_source.py`](checks/shell_source.py)
writes, with the values below. All other named dimensions keep the starting values:

- front and rear overhang 850 mm;
- body width 1,800 mm;
- front and rear track 1,550 mm;
- ground clearance 140 mm;
- arch minimum clearance 20 mm.

| # | Name | Wheelbase | Overall height | Tire | Tire radius | Crown clearance | Predicted smallest arch clearance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `wb2600-h1450-c20` | 2,600 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 20 mm | 20.000 mm |
| 2 | `wb2600-h1450-c30` | 2,600 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 30 mm | 20.000 mm |
| 3 | `wb2600-h1450-c45` | 2,600 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 45 mm | 27.334 mm |
| 4 | `wb2600-h1450-c60` | 2,600 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 60 mm | 41.600 mm |
| 5 | `wb2600-h1500-c20` | 2,600 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 20 mm | 20.000 mm |
| 6 | `wb2600-h1500-c30` | 2,600 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 30 mm | 20.000 mm |
| 7 | `wb2600-h1500-c45` | 2,600 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 45 mm | 27.334 mm |
| 8 | `wb2600-h1500-c60` | 2,600 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 60 mm | 41.600 mm |
| 9 | `wb2700-h1450-c20` | 2,700 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 20 mm | 20.000 mm |
| 10 | `wb2700-h1450-c30` | 2,700 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 30 mm | 20.000 mm |
| 11 | `wb2700-h1450-c45` | 2,700 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 45 mm | 27.334 mm |
| 12 | `wb2700-h1450-c60` | 2,700 mm | 1,450 mm | 205/55 R16 | 315.95 mm | 60 mm | 41.600 mm |
| 13 | `wb2700-h1500-c20` | 2,700 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 20 mm | 20.000 mm |
| 14 | `wb2700-h1500-c30` | 2,700 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 30 mm | 20.000 mm |
| 15 | `wb2700-h1500-c45` | 2,700 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 45 mm | 27.334 mm |
| 16 | `wb2700-h1500-c60` | 2,700 mm | 1,500 mm | 205/55 R16 | 315.95 mm | 60 mm | 41.600 mm |
| 17 | `wb2650-h1480-c20-t195-60r15` | 2,650 mm | 1,480 mm | 195/60 R15 | 307.50 mm | 20 mm | 20.000 mm |
| 18 | `wb2650-h1480-c80-t195-60r15` | 2,650 mm | 1,480 mm | 195/60 R15 | 307.50 mm | 80 mm | 61.034 mm |

**What the rows cover.**

- Rows 1 to 16 are C280's four dimension sets, each at crown clearances of 20, 30, 45 and 60 mm.
- Row 14 is the configuration at which C280's shell failed B2: 2,700 mm wheelbase and 1,500 mm
  height at 30 mm.
- Rows 17 and 18 are the further dimension set, with a changed tire. Row 18's crown clearance is
  above 60 mm.
- The predicted clearance is `max(sin 72° (R + c) − R, m)` from
  [ARCH-CONSTRUCTION.md](ARCH-CONSTRUCTION.md).

**Why 195/60 R15.** This tire was chosen after 225/45 R18 was tried first, on 2026-12-03, before any
readiness run. At 80 mm, 225/45 R18 puts the crown at 739.7 mm, above the side knot's fixed 720 mm,
and the product refuses the project. ARCH-CONSTRUCTION.md gives that limit. 195/60 R15 at 80 mm puts
the crown at 695 mm.

**What is judged at every configuration.** Everything C280 judged:

- two fresh deliveries, which must be byte-identical;
- C279's delivery check: structure, normals, free edges, the deviation bound against 1.0 mm, and
  Khronos with Three.js;
- every shape row of C280's rubric, with expected values from the configuration's own named
  dimensions: E1, E2, B1, B2, S1, O1, O2, G1, G2, and self-intersection;
- units and frames, identity under a changed quality, and the tessellation budget.

C281 adds two judgments at every configuration:

- the predicted smallest clearance against row B2's measured one, within 0.05 mm;
- the delivered-mesh probe of the arch.

**Controls.** These run at row 2:

- C280's three controls: an axle 1 mm away fails B2, the cowl displaced 0.05 mm fails B1, and a half
  gap of 0.30 mm fails G1;
- REQ-006's control: the legs reverted to `0.951 r` fail B2.

**Where the results go.** Outputs go to a new directory under `../OntoKin-local/c281/` (outside
Git). The committed record is
[evidence/READINESS-CHECKS.json](evidence/READINESS-CHECKS.json).
