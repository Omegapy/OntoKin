# C279: the prepared starting project and what the host supplied

The record of REQ-017 (TASK-027 to TASK-030, TASK-032). It is committed before the first session.

**The starting revision** is `examples/authoring/compact-car-shell/bundle.json`:

- bundle SHA-256 `e17365849759fa240230652a09d66c5451d7272a788aaa16c6f7d0ef38bab639`;
- program revision `sha256:f6d85e2248c3cfc85a2757f0e628dbce064bdf255c5a19cc646657157cdf5c9b`.

Session 1 creates its project from this bundle, and its session record names the accepted revision
that results.

## What the host supplied

Everything below was prepared by the Director, the scope's local agent session, on 2026-12-01
(America/Denver). It was written by `checks/body_source.py`, and its bundle was built by
`checks/bundles.py`.

| Item | Where | Purpose | Parameters |
| --- | --- | --- | --- |
| `RearBody` (placeable) | entry unit `main.ok` | the rear body: tail, deck, the rear wheel arch, the rear bumper; from the rear end (z = 0) to the rear joint | `rear_axle_station`, `half_width`, `ground_clearance`, `hub_height`, `arch_radius` (and `parent_frame`, `offset`) |
| `Cabin` (placeable) | entry unit | the cabin: rear window, level roof, windshield; from the rear joint to the cowl | `rear_axle_station`, `front_axle_station`, `half_width`, `roof_height`, `ground_clearance`, `arch_radius` |
| `FrontBody` (placeable) | entry unit | the front body: cowl, hood, fenders, the front wheel arch, the nose; from the cowl to the front end | `front_axle_station`, `front_overhang`, `half_width`, `ground_clearance`, `hub_height`, `arch_radius` |
| `WheelSet` (placeable) | entry unit | one wheel and tire reference made of the existing `Wheel` and `Tire`, with no wheel detail added | `rim_radius`, `outer_radius`, `section_width` |
| `CarShell` and the object `car` | entry unit | the assembly. It carries the named dimensions (the design targets, authored as literals of `car`) and the four wheel references at `(±track/2, hub_height, axle station)`. **It holds no body component.** | the targets, and `arch_crown_clearance` (45 mm) and `arch_minimum_clearance` (20 mm) |
| `CompactCarDimensions` | module `ontokin.compact-car-dimensions` (`dimensions.ok`) | the body's derived dimensions ([EDITS.md](EDITS.md), first table) | derived, no literal |
| `CompactCarTargets`, `Wheel`, `Tire` | the existing modules, unchanged | the design targets and the wheel components of C277 | — |

**No component contains the complete shell.** Each body component is one bounded, mirrored loft of
the half profile settled in step 2 ([BODY-SECTION.md](BODY-SECTION.md)), in neutral clay: an opaque
material with base color (0.62, 0.60, 0.57), metallic 0 and roughness 0.55. No glazing, lamp,
texture or normal map is delivered (REQ-031).

**The project holds the wheel references.** The model does not place them. Their centres are
expressions of the wheelbase, the overhangs, the tracks and the tire's nominal radius, so they
follow the wheelbase edit.

**Discovery and construction.** The model finds the components through the interface's
discovery, which lists the placeable classes of the entry by their `parent_frame` parameter. It
adds them with `instantiate`, giving each dimension parameter a value that names the matching
dimension of `car`, for example `car.front_axle_station`. No class of the shell is named in the
interface's code: the non-car check's search of `ontokin/` finds none.

## The interface: the existing operations suffice (TASK-027, TASK-028, REQ-019)

**Probe, on a small project.** A part added by `instantiate`, with a value naming the assembly's
own parameter (`pair.span`), follows a later edit of that parameter: its value is reported with an
`effective_value_dependency` on it. A value written with `self` is refused (`OKL-E-NAME`).

**Probe, on the prepared project (the readiness check below).** The three components are bound to
the dimensions of `car`, and the wheelbase and height edits of `car` reach them. Every row holds
at the edited revisions.

**No operation is added**, and the interface's identifier stays `ontokin.author/0.2`. The
construction help says that a value may name a parameter of the assembly's object, so that the
part follows it, and the parametric help names the bounded joint. Both stay within their
1,024-byte bound.

## The host's readiness check (TASK-030)

[evidence/SHELL-READINESS.json](evidence/SHELL-READINESS.json) records it. It is no model session,
and its store is not the judged project's. A scripted client, driving the production adapter in a
scratch store:

1. discovered the components;
2. added `RearBody`, `Cabin` and `FrontBody`, each bound to `car`;
3. changed the wheelbase to 2,700 mm;
4. changed the overall height to 1,500 mm.

At the assembled revision and at both edited revisions:

- every E1, E2, B1, B2 and S1 row holds, for the whole car: the overall length, the width, the
  height and the lowest point; the level roof; the floors; the two shared boundaries; both arches;
  the mirrors;
- the deviation bound is at most 0.963 mm against 1.0 mm;
- the GLB structure and the normals pass.

Tool calls took 5.4 to 10.7 s for `instantiate` and 10.6 to 11.7 s for an edit, against the
adapter's 30 s per call.

**The first readiness run** failed in two ways, and both led to changes before this record:

- The third `instantiate` took 28.1 s, and the wheelbase edit passed the 30 s call limit, so its
  outcome was unknown. Tessellation is 96 % of a compilation, and an edit compiles one revision
  about six times. The parametric specification's section 5 now lets a process keep a recipe's mesh
  across compilations, charged exactly as before, and the delivered bytes and counts are unchanged
  (`tests/test_parametric_tessellation_memo.py`).
- The rear body's deviation bound was 1.064 mm, from its closing span. The tail's crown was made
  narrower (200 mm inset), and the bound is now 0.928 mm.

## Setup effort

The setup effort is the Director's working time on the starting project and its components, apart
from the sessions. It is reconstructed from the branch's commit times on 2026-12-01 (America/Denver):

| Work | Time |
| --- | --- |
| The components' profile, stations and generator | Shared with step 2's body section, about 15:30 to 16:35. That work also settled the shape control, the arch and the boundaries. |
| The starting project itself (the three components, the wheel references, the assembly) | about 16:35 to 17:15 |
| The readiness check, both runs | about 25 minutes of machine time. The second run took 1,487 s, most of it the independent checkers judging three revisions of about 610,000 triangles. |

These are estimates from the records, not measurements of a person's effort.
