# C280: the new starting project and what the host supplied

The record of REQ-022 and REQ-016 (TASK-025, TASK-026). **Host preparation**: the engineering copy, its
changes, its checks and the starting project below were made by the scope's local agent session, not by a
model's session, and no record presents them as a model's work or as evidence of a session. Committed
before the first session of this scope.

**The starting revision** is [examples/authoring/corrected-shell/bundle.json](../../../examples/authoring/corrected-shell/bundle.json),
written by `checks/shell_source.py --starting` (commit `56a550ee`, with the closing ends' slot at 0.25 mm):

- bundle SHA-256 `20b40314da943eb4d4f7734ce6819658f90ede567897e412ba008bbdc3a9c49c`;
- program revision `sha256:ec9939b5183cd4ddfc89568ad2370bd7efaf9c8c4772dc154bf6df6e677bea63`.

It replaced, before any session, the first starting bundle of commit `c90423a2` (SHA-256 `224ea7e8…a8df`,
program revision `sha256:618583895df7…b187`), whose slot was 0.5 mm: the slot showed as a hairline at the
nose ([SHELL-CORRECTION.md](SHELL-CORRECTION.md), change 11; [READINESS.md](READINESS.md), second record).

It is apart from C279's `examples/authoring/compact-car-shell`, which keeps its bytes. Each session
creates its project from this bundle, and its session record names the accepted revision that results.

## What the host supplied

Prepared on 2026-12-02 (America/Denver) by the scope's local agent session, from 17:47 to about 19:05,
after the option in the product (16:49 to 17:47); about 2 h 20 min in all, estimated from the commit times,
apart from the planning and the opening records. Every body component is written by
[checks/shell_source.py](checks/shell_source.py) in DEC-010's second form; [SHELL-CORRECTION.md](SHELL-CORRECTION.md)
lists every change against C279's shell.

| Item | Where in `main.ok` | Purpose | Parameters |
| --- | --- | --- | --- |
| `RearBody` (placeable) | entry unit | the rear body: tail, a short level deck, the rear window over the rear wheel arch, and the roof's rear end, from the rear end (z = 0) to the rear joint | `rear_axle_station`, `half_width`, `roof_height`, `ground_clearance`, `hub_height`, `arch_radius`, `closure_gap` (and `parent_frame`, `offset`) |
| `Cabin` (placeable) | entry unit | the cabin: the level roof from the rear joint, the windshield, from the rear joint to the cowl | `rear_axle_station`, `front_axle_station`, `half_width`, `roof_height`, `ground_clearance`, `arch_radius` |
| `FrontBody` (placeable) | entry unit | the front body: cowl, hood, fenders, the front wheel arch, the nose | `front_axle_station`, `front_overhang`, `half_width`, `ground_clearance`, `hub_height`, `arch_radius`, `closure_gap` |
| `WheelSet` (placeable) | entry unit | one wheel and tire reference made of the existing `Wheel` and `Tire`, unchanged, with no wheel detail | `rim_radius`, `outer_radius`, `section_width` |
| `CarShell` and the object `car` | entry unit | the assembly: the named dimensions (the design targets authored as literals of `car`) and the four wheel references at `(±track/2, hub_height, axle station)`. **It holds no body component.** | the targets, `arch_crown_clearance` (45 mm), `arch_minimum_clearance` (20 mm) |
| `CompactCarDimensions` | module `ontokin.compact-car-dimensions`, C279's `dimensions.ok`, unchanged | the body's derived dimensions, among them the overall length and the nominal tire diameter | derived, no literal |
| `CompactCarTargets`, `Wheel`, `Tire` | the existing modules, unchanged | the design targets and the wheel components | — |

**No component contains the complete shell.** Each body component is one mirrored section loft of a half
profile, with knotwise interior sections and, for `FrontBody` and `RearBody`, a square closing end with a
declared slot of `closure_gap` between the halves. Neutral clay, as C279's.

**Parameters added by the host.** Two, each narrow, each with its dependencies in the source, each checked
at the eight configurations before the first session ([evidence/SHELL-CONFIGURATIONS.json](evidence/SHELL-CONFIGURATIONS.json)):

- `closure_gap` of `FrontBody` and `RearBody`: the width of the slot at the nose's and the tail's closing
  ends, 0.25 mm (0.5 mm until change 11), not bound to the car. It must stay below 0.558 mm ([SHELL-CORRECTION.md](SHELL-CORRECTION.md),
  change 6). It is not a styling parameter.
- `roof_height` of `RearBody` (DEC-010's second form): bound to the car's `roof_height`, which derives from
  the overall height, so the height edit changes the rear body as well as the cabin.

**The parameters through which a model makes a supported correction from a preview.** The car's named
dimensions and design targets (edits of `car`, which the body follows through the bindings), the arch
clearances `arch_crown_clearance` and `arch_minimum_clearance`, and each component's placement (`offset`,
`parent_frame`) and dimension bindings. The host added no styling parameter: the section heights and the
greenhouse's fractions are fixed in the components, as C279's were.

**Discovery and construction.** The interface's discovery lists the placeable classes by their
`parent_frame` parameter; `instantiate` adds each, with every dimension parameter naming the matching
dimension of `car` (for example `car.roof_height`). No operation is added, and the interface stays
`ontokin.author/0.2`.

## The host's scripted probe (TASK-025)

[evidence/SHELL-ASSEMBLY.json](evidence/SHELL-ASSEMBLY.json), by [checks/assemble_shell.py](checks/assemble_shell.py)
at `56a550ee`, this scope's copy of C279's probe, run again on the new bundle (the first run, at
`c90423a2` on the 0.5 mm bundle, also passed: 1,431.5 s, every call under 11.3 s). It is no model session, and its store is a scratch store,
not the judged project's. A scripted client, through the production MCP adapter
(`python -m ontokin.authoring serve`):

1. discovered `Cabin`, `FrontBody`, `RearBody` and `WheelSet`;
2. added `RearBody`, `Cabin` and `FrontBody`, each bound to `car` (accepted);
3. changed the wheelbase to 2,700 mm (accepted; the cabin, the front body and the front wheels changed);
4. changed the overall height to 1,500 mm (accepted; the cabin and the rear body changed).

At the assembled revision and at both edited revisions every shape row holds, with this scope's outline and
closure rows (55 rows), the deviation bound is 0.923 mm against 1.0 mm, and the GLB structure and normals
pass. Each tool call's elapsed time is recorded against the adapter's 30 s per call: `instantiate` 5.9 to
11.0 s, `edit` 11.1 s, every other call under 0.4 s; none reached the limit. The run took 1,440.8 s.
