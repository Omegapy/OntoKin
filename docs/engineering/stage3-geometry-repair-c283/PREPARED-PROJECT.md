# C283: the corrected starting project

The record of TASK-014 (REQ-008, REQ-021; DEC-005, DEC-011), written on 2026-12-04 (America/Denver). C283's model
sessions start from [examples/authoring/closed-exterior](../../../examples/authoring/closed-exterior/), a new
directory. C282's projects, `examples/authoring/static-exterior` and `examples/authoring/static-exterior-engineering`,
keep their bytes: `git diff --stat main --` on both directories and on C282's scope directory is empty at this
record's commit.

Both new projects are written by [checks/exterior_source.py](checks/exterior_source.py) (C283's copy of C282's
generator, which keeps its bytes), from one table: `--starting` writes the starting project, the default the host's
assembled copy. `exterior_source.py --check` confirms that the committed files are its output.

## The projects

| Item | Value |
| --- | --- |
| Starting project | `examples/authoring/closed-exterior/` (`main.ok`, `bundle.json`) |
| `bundle.json` SHA-256 | `1152f1e644fc156d0f573addb3fe4d1e71be44071121342b3cee1b75b0038c35` |
| `main.ok` SHA-256 (the bundle's entry revision) | `df289486fb3967305f2b9606e7072709ec246c35920a5ce61b5adb94db7c014f` |
| Program revision of the starting project (`ontokin.bundle.load_bundle`, the revision that `create` accepts) | `sha256:9b4fd609c220a06ce5e25499c694ce7c773e7ab063527d24b32a52541074bbf3` |
| Assembled copy (the host's) | `examples/authoring/closed-exterior-engineering/` |
| Its `bundle.json` SHA-256 | `768550f3296836f71f182e508a7f26c022111688e0d556c10a96f230928cdbc4` |
| Its program revision | `sha256:204726d8c44f01fa958b591d90e4fb80652b608f0b99cde264be993b4d8b38bc` |
| C282's starting project, for comparison | program revision `sha256:ec6eea48dae564cdf975e221d6bc4cd34e28948053ae12f29eb0ed6d60e49a35` |
| Modules | C282's three, unchanged and pinned by digest: `ontokin.compact-car-targets` 0.1.0, `ontokin.wheel-tire-components` 0.1.0, `ontokin.compact-car-dimensions` 0.1.0 |

## Every difference from C282's projects

The starting project and the assembled copy differ from C282's in the same places; only the assembled copy's part
placements differ between the two, as in C282.

| Difference | Where | Why |
| --- | --- | --- |
| The module and scene are named `ClosedExterior @ "closed-exterior"` in place of `StaticExterior @ "static-exterior"` | the module header and the scene | a new project in a new directory; C282's keeps its bytes. Every element identity therefore begins with `closed-exterior` |
| The header comment names C283, the closing repair and the new generator | the header | provenance |
| The bumpers' comments say that the closure strip closes the slot and the floor closure the slit under it | `FrontBumper`, `RearBumper` | describes the repair |
| A part `floor_closure @ "floor-closure": FloorClosure` in each bumper: the front one at the closing station (`offset = vec3(0[m], 0[m], self.front_axle_station + self.front_overhang)`, `floor = 220[mm]`), the rear one turned half a turn (`turn = quat(0, 0, 1, 0)`, `floor = 240[mm]`); both bind `ground_clearance`, `closure_gap` and `paint` to the bumper's | `FrontBumper`, `RearBumper` | the closing repair (CLOSING-REPAIR.md); `floor` is each closure strip's own floor height in C282 |
| A class `FloorClosure @ "floor-closure"`: public parameters `parent_frame`, `offset`, `turn` (a `Rotation`), `floor`, `ground_clearance`, `closure_gap`, `paint`; an open `section_loft` with four sections and a two-knot open profile; the paint material; a `follow mounting` with `pose(self.parent_frame, self.offset, self.turn)` | after `ClosureStrip` | the closing repair. It is not placeable by the model: the bumpers place it, as they place their closure strips |

Nothing else differs: the dimensions, the panels and their sections, the glazing, the lamps, the closure strips, the
wheel sets and their variant, the paint, the materials and the quality settings are C282's. The model's placeable
components are C282's twelve classes; the instantiate plan (`exterior_source.instantiate_plan()`) has C282's 14
actions with C282's bindings, except that each bumper's binding list is computed from the parameters its class uses,
which are unchanged (the bumpers already bound `ground_clearance`, `closure_gap` and `paint`).

## The admitted ranges and the exercises

The five exercises and the non-car task are C282's (DEC-011). Their declarations are computed again for the corrected
project by C283's copy of C282's `checks/exercise_declarations.py`: the floor closures are nested parts of the bumpers,
so they move and change with their bumper, and the declarations' part lists are C282's. The admitted ranges stay
C282's (CONFIGURATIONS.md of C282); the repair changes none of them. The configurations are C282's ten and `crown60`
(2,600 mm, 1,450 mm, 140 mm, a crown clearance of 60 mm).
