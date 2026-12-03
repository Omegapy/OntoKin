# C280 readiness gate: the corrected shell before the model's sessions

Two records, both made by the scope's local agent session before any model session of this scope
(TASK-024, REQ-021). The **second record is the gate's result**: after the first, the closing ends' slot was
narrowed from 0.5 to 0.25 mm ([SHELL-CORRECTION.md](SHELL-CORRECTION.md), change 11), which changed every
delivered shell, so every check of the first record was run again. The first record is kept below as it was
committed (`b85b1b8f`); its evidence files are in the history at that commit. The compact record of the
second is [evidence/READINESS.json](evidence/READINESS.json).

No model session of C280 has started: the cumulative ledger stands at C279's three sessions of eight, five
remaining.

## Second record: 2026-12-02, at about 19:50 (America/Denver)

**Why again.** The first record's three-quarter view showed the 0.5 mm slot as a hairline down the nose's
centre, and the rubric asks that the closing ends' slots "do not show". The product's minimum knot spacing
(0.1 mm) refuses a slot below 0.2 mm; 0.25 mm keeps a margin above it and stays below the floor edge's
limit of 0.558 mm. [evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json)
([checks/slot_visibility.py](checks/slot_visibility.py)) measures the nose's centre column in the
three-quarter view under one camera: its mean dip against its neighbours is 1.13 grey levels of 255 at
0.5 mm, 0.24 at 0.25 mm and 0.17 at 0.2 mm, against about 0.12 at the window's other columns. The numbers
support the reading of the views below and do not replace it.

The shell judged is the engineering copy
[examples/authoring/corrected-shell-engineering/](../../../examples/authoring/corrected-shell-engineering/)
in DEC-010's second form with `closure_gap` 0.25 mm (source SHA-256 `5bd41bd6…7017`), at code revision
`c7ee3aee` on a clean tree.

### Verdict 1: the numerical checks of REQ-020 — pass

[evidence/SHELL-CONFIGURATIONS.json](evidence/SHELL-CONFIGURATIONS.json):

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/configurations.py \
        --output-dir ../OntoKin-local/c280/configurations/run-2 --tools ../OntoKin-worktrees/c280-check/tools \
        --record docs/engineering/stage3-shell-correction-c280/evidence/SHELL-CONFIGURATIONS.json --workers 4

All eight configurations of DEC-011 were executed, none missing, each with both closing components' slot at
0.25 mm. At every one:

| Check | Result at every configuration |
| --- | --- |
| Shape rows on the source-defined surface: E1, E2, B1, B2, S1, O1, O2, G1, G2 and the closing span's self-intersection | 55 rows pass, 30 listed exclusions; smallest O1 ratio 0.588 (the nose region) against 0.5; G2 0.0° at the nose and the tail against 0.01° |
| Independent deviation bound, every region | 0.923 mm at most, against 1.0 mm |
| Independent GLB checker: structure, winding, free edges on declared boundaries and openings only | pass |
| Normal rows T8 and T9 | pass |
| Khronos validator, the sidecar's names in the GLB, units and frames, identity, two fresh deliveries byte-identical | pass |
| Budget | 977,930 tessellation units of 4,000,000; 563,564 triangles of 2,000,000 |

The three failing controls failed as they should: the axle declared 1 mm away (B2), the cowl displaced by
0.05 mm (B1), a closure declared at a half gap of 0.30 mm (G1).
[evidence/STATIONS.json](evidence/STATIONS.json), by [checks/stations.py](checks/stations.py) on the eight
new sidecars: the stations of every loft increase strictly (smallest step 88.1 mm), the rear joint stands
137.7 to 138.4 mm behind the rear arch's last station and the cowl as far ahead of the front arch's first,
each arch is an opening that touches no outer boundary, and the control (the rear joint moved 10 mm inside
the arch) fails.

**The starting project's scripted probe**, again ([evidence/SHELL-ASSEMBLY.json](evidence/SHELL-ASSEMBLY.json),
[checks/assemble_shell.py](checks/assemble_shell.py) at `56a550ee`; no model session, a scratch store): from
the new bundle (SHA-256 `20b40314…c49c`, program revision `sha256:ec9939b5…ea63`) it discovered the four
placeable classes, added the three body components bound to `car`, and made both declared edits, all
accepted. At the assembled revision and at both edited revisions the 55 rows hold, the bound is 0.923 mm,
and structure and normals pass. Every call stayed under the adapter's 30 s: `instantiate` 5.9 to 11.0 s,
`edit` 11.1 s, every other call under 0.4 s.

**A correction to the first record.** The first record gave the smallest O1 ratio as 1.0. Its own evidence
(`evidence/SHELL-CONFIGURATIONS.json` at `b85b1b8f`) gives 0.588 at the nose region, the same as this run;
the row passed then as now, against 0.5. The figure in the first record's text below is kept as committed.

### Verdict 2: the host's preliminary visual assessment — pass

**This is the host's own preliminary assessment**, not a verdict of the first-shell gate (REQ-033, REQ-034).

[evidence/READINESS-VIEWS.json](evidence/READINESS-VIEWS.json), by
[checks/readiness_views.py](checks/readiness_views.py) at `c7ee3aee` with the pinned Blender 5.2.5; the
pair shares one camera for the fixed views and one for the highlight-line views (the record confirms both).
Images under `../OntoKin-local/c280/readiness/readiness-2/` (outside Git):

| Image | Project | Revision | GLB SHA-256 | Image SHA-256 |
| --- | --- | --- | --- | --- |
| `corrected-judged-views.png` | corrected, at C279's judged dimensions (2,700, 1,500, 60 mm) | `a0af2e4f8b17` | `858307e7…159d` | `c3c2a5a9…03ca` |
| `corrected-judged-highlight.png` | the same | `a0af2e4f8b17` | `858307e7…159d` | `0e013d8d…e61d` |
| `c279-judged-views.png` | C279's judged shell, same framing | `c48a2aaa138a` | `1e936bc1…7d3d` | `ad357438…bf8b` |
| `c279-judged-highlight.png` | the same | `c48a2aaa138a` | `1e936bc1…7d3d` | `3cbb6913…9ff7` |
| `corrected-start-views.png` | corrected, at the starting dimensions | `3a110b9a681a` | `90319dc3…ab7d` | `cbf96a67…5d90` |
| `corrected-start-highlight.png` | the same | `3a110b9a681a` | `90319dc3…ab7d` | `7917f2a1…f0ea` |

The corrected judged GLB is the one the slot measurement rendered at 0.25 mm (the same SHA-256).

**What the views show.** Everything the first record describes, but one: the nose's centre shows no line.
The three-quarter view's front face has the same shading across the centre plane, and so has the tail in
the rear three-quarter view. The side reads as a three-box compact saloon. The highlight-line bands run
continuously over the hood, windshield, roof, rear window and deck, and the creases are those at the cowl,
the rear joint and the greenhouse's top edges.

| Criterion of the rubric | Preliminary result | Why |
| --- | --- | --- |
| Proportion (check 1) | pass | an original compact passenger car, a three-box saloon; no open load deck |
| Highlight continuity | pass | continuous bands over every region; no step at an interior section |
| Shared boundaries | pass | the cowl and the rear joint meet without a gap (B1); each shows as a declared crease |
| Sharp edges | pass | the declared component boundaries and the greenhouse's top edges only; no ridge at the nose or the tail (G2 0.0°), and the closing ends' slots do not show |

### Runtime of the second record's scripted runs

| Run | Wall time |
| --- | --- |
| eight configurations (4 workers; 504 to 510 s each) | 1,015.7 s |
| the starting project's scripted probe | 1,440.8 s |
| readiness views (three projects) | about 3 min |
| slot measurement (three renders) | about 3 min |

The narrowing and its re-run took the scope's local agent session from about 19:15 to 19:50, after the
first record's preparation (about 2 h 20 min).

### Gate

Both verdicts pass at the 0.25 mm slot. *(Added after the independent review, 2026-12-02, finding A8:)* the
gate covers the crown clearances of REQ-020, 45 and 60 mm. The starting project admits other values, and
below 37.3 mm the arch's legs break the declared minimum clearance (FIRST-SHELL-DECISION.md); no value
below 45 mm was tried. The model's sessions may start after the declarations of PHASE-006
(the launcher, the declared edits and the rubric), once the owner has received this result with the views.

## First record: 2026-12-02, at about 19:05 (America/Denver), kept as committed

Recorded on 2026-12-02 at about 19:05 (America/Denver), by the scope's local agent session, before any
model session of this scope (TASK-024, REQ-021). No model session of C280 has started: the cumulative
ledger stands at C279's three sessions of eight, five remaining. The compact record is
[evidence/READINESS.json](evidence/READINESS.json).

The shell judged is the host's engineering copy in DEC-010's second form,
[examples/authoring/corrected-shell-engineering/](../../../examples/authoring/corrected-shell-engineering/)
at code revision `c90423a2` (source SHA-256 `ff23ab5e…18e8`); its changes against C279's shell are listed in
[SHELL-CORRECTION.md](SHELL-CORRECTION.md).

### Verdict 1: the numerical checks of REQ-020 — pass

[evidence/SHELL-CONFIGURATIONS.json](evidence/SHELL-CONFIGURATIONS.json), written by
[checks/configurations.py](checks/configurations.py) on a clean tree at `c90423a2`:

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/configurations.py \
        --output-dir ../OntoKin-local/c280/configurations/run-1 --tools ../OntoKin-worktrees/c280-check/tools \
        --record docs/engineering/stage3-shell-correction-c280/evidence/SHELL-CONFIGURATIONS.json --workers 4

All eight configurations of DEC-011 were executed; none is missing: wheelbase 2,600 and 2,700 mm × overall
height 1,450 and 1,500 mm × crown clearance 45 and 60 mm, including C279's judged shell's
(2,700, 1,500, 60 mm). At every one:

| Check | Result at every configuration |
| --- | --- |
| Shape rows on the source-defined surface (no product tessellation): E1, E2, B1, B2, S1, O1, O2, G1, G2 and the closing span's self-intersection | 55 rows pass, 30 listed exclusions (the square ends' parameters under O2); smallest O1 ratio 1.0 against 0.5; G2 0.0° at the nose and the tail against 0.01° |
| Independent deviation bound, every region | 0.923 mm at most, against 1.0 mm (a bound, not a sampled maximum) |
| Independent GLB checker: structure, winding, free edges on declared boundaries and openings only | pass |
| Normal rows T8 and T9 | pass |
| Khronos validator, the sidecar's names in the GLB, units and frames, identity, two fresh deliveries byte-identical | pass |
| Budget | 977,930 tessellation units of 4,000,000; 563,564 triangles of 2,000,000 |

Each check's failing control failed as it should (run at the first configuration): the axle declared 1 mm
away fails B2; the cowl section displaced by 0.05 mm fails B1; a closure declared at a half gap of 0.30 mm
fails G1. C279's judged shell fails O1 at its five sections and G2 with its ridge of about 14.5°
([CHECKS.md](CHECKS.md), [evidence/CHECK-CONTROLS.json](evidence/CHECK-CONTROLS.json)); a form limiting each
control point on its own fails T8 on the focused cases ([evidence/FOCUSED-CASES.json](evidence/FOCUSED-CASES.json)).
[evidence/STATIONS.json](evidence/STATIONS.json), by [checks/stations.py](checks/stations.py) on the eight
delivered sidecars: the stations of every loft increase strictly (smallest step 88.1 mm), the rear joint
stands 137.7 to 138.4 mm behind the rear arch's last station and the cowl as far ahead of the front arch's
first, and each arch is an opening that touches no outer boundary; its control, the rear joint moved 10 mm
inside the arch's span, fails. The declared tessellation quality is unchanged (29 × 29).

### Verdict 2: the host's preliminary visual assessment — pass

**This is the host's own preliminary assessment.** It is not a verdict of the first-shell gate (REQ-033,
REQ-034): the independent reviewer reads the views later, first, and the rubric is applied to the model's
judged revision.

The views: [evidence/READINESS-VIEWS.json](evidence/READINESS-VIEWS.json), written by
[checks/readiness_views.py](checks/readiness_views.py) at `c90423a2` through the concise interface with
the pinned Blender 5.2.5. Each image is bound to its GLB's SHA-256; the pair below shares one camera for the
fixed views and one for the highlight-line views (the record confirms both). Images under
`../OntoKin-local/c280/readiness/readiness-1/` (outside Git):

| Image | Project | GLB SHA-256 | Image SHA-256 |
| --- | --- | --- | --- |
| `corrected-judged-views.png` | corrected, at C279's judged dimensions | `462ebbbd…2523` | `6ff53e83…8944` |
| `corrected-judged-highlight.png` | the same | `462ebbbd…2523` | `b5732722…fbfd5b` |
| `c279-judged-views.png` | C279's judged shell, same framing | `1e936bc1…3d3d` | `ad357438…bf8b` |
| `c279-judged-highlight.png` | the same | `1e936bc1…3d3d` | `3cbb6913…9ff7` |
| `corrected-start-views.png` | corrected, at the starting dimensions | `6e629229…384c` | `b013f1bb…27fe` |
| `corrected-start-highlight.png` | the same | `6e629229…384c` | `03436a24…1777` |

**What each view shows over the whole shell.**

- *Side.* Nose, hood, windshield rising at a moderate slope, a long level roof, a rear window falling at
  about 40° to a short level deck over the rear wheel, and the tail. The wheels sit in their arches with an
  even clearance. C279's shell, under the same camera, shows a short cab with a deck as long as the hood.
- *Three-quarter, front.* A three-box body: hood, greenhouse, and a deck lower than the roof. The nose's
  centre shows a hairline, the declared 0.5 mm slot, with the same shading on both sides; C279's shows a
  crease with a change of shading and a kink in the outline of the hood's front edge.
- *Front and rear.* Symmetric; the shoulders, the crown and the closing ends without a centre crease.
- *Highlight lines.* The bands run continuously over the hood, the windshield, the roof, the rear window
  and the deck, and down the greenhouse's sides. The bands that bunch at a section in C279's shell are
  gone; the roof's and the rear window's bands are evenly spaced. Creases appear at the cowl and at the
  rear joint, the two declared component boundaries, and at the top edges of the greenhouse.

**Per criterion.**

| Criterion of the rubric | Preliminary result | Why |
| --- | --- | --- |
| Proportion (check 1) | pass | the side reads as an original compact passenger car, a three-box saloon; no open load deck |
| Highlight continuity | pass | continuous bands over every region; no step at an interior section |
| Shared boundaries | pass | the cowl and the rear joint meet without a gap (B1); each shows as a declared crease |
| Sharp edges | pass | the creases are the declared component boundaries and the greenhouse's top edges; the nose's and the tail's ridges are gone (G2 0.0°) |

### The runtime of the scripted checks and the preparation effort

Scripted runs, none of them a model session:

| Run | Wall time |
| --- | --- |
| eight configurations (4 workers; about 505 s each) | 1,017.7 s |
| the starting project's scripted probe (TASK-025, [evidence/SHELL-ASSEMBLY.json](evidence/SHELL-ASSEMBLY.json)) | 1,431.5 s |
| readiness views (three projects, fixed and highlight-line views) | about 6 min |
| exploratory checks at the starting dimensions (four runs, first and second forms) | about 8 min each |

Preparation effort of the corrected shell, an estimate from the commit times: the focused cases and the
option in the product from 16:49 to 17:47, the whole shell from 17:47 to about 19:05, on 2026-12-02 (America
/Denver), by one local agent session; about 2 h 20 min, apart from the planning and the opening records
earlier that day.

### Gate

Both verdicts pass. The model's sessions may start after the declarations of PHASE-006 (the launcher, the
declared edits and the rubric), and the owner has received this result with the views.
