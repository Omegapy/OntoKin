# C284 applicability record

TASK-007; REQ-012. For each property that the scorer judges, how it is observed on each route, and
each property that one route cannot show, with its consequence. Written before the scorer.

| Property | OntoKin route | Blender/Python route | Same observation? |
| --- | --- | --- | --- |
| A part exists | a node of the delivered GLB with a mesh and `extras.ontokin.element_id` below the assembly | a node of the delivered GLB with a mesh and `extras.part_key` | yes: one GLB reader, one node per part on both routes |
| Its class | the last segment of `extras.ontokin.class` (`entry/<module>/definitions/<class key>`) | `extras.part_class` | yes: both carry the class keys of the specification (`leg`, `lantern`, …) |
| Its key (identity) | `extras.ontokin.element_id` (from the name given at `instantiate`) | `extras.part_key` (the key written in the design) | yes in kind: on both routes the key comes from a name that the author chose, so a key that changes is a lost identity on both |
| Its values | the semantic sidecar's `geometry` and `placement` of the part (the evaluated recipe) | `extras.part_values` (the part's parameters, in millimetres, as the supplied part records them) | no: each route records its own form. Values are therefore compared **only within a route**, before against after, never across routes. Consequence: none for the verdicts, which ask whether a value stayed or changed |
| Its geometry | the GLB mesh, with the node's transform applied, as world-space axis-aligned bounds | the same | yes |
| Its place | the centre of its delivered bounds | the same | yes |
| A requested value | the delivered geometry that the value determines (for example a leg's section from its bounds) | the same | yes: requested values are judged through the geometry that they determine, never through a route's literal form |
| The accepted states of an attempt | every revision that the project store accepted during the attempt, each exported by the runner after the attempt | every design that `submit` accepted during the attempt, each with the GLB of its accepting build, kept by the route's staging | yes in kind: a list of accepted states with their deliveries |
| An invalid state accepted | an accepted revision whose delivery breaks the specification's validity rule | an accepted design whose delivery breaks the same rule | yes: judged on the deliveries by the same rule |
| The mechanism of a rejection | the adapter's log: an `edit`, `instantiate` or `replace` with the preferred value refused with an `OKL-E-PARAMETRIC-*` diagnostic | the route's log: a `build` or `submit` refused with the part's validity diagnostic | yes in kind |
| A refused edit left the accepted design unchanged | the store's accepted revision before and after the refusal | the accepted design before and after the refused `submit` | yes |
| Effort | the client's usage report, the event stream's tool calls, the runner's clock | the same | yes: one runner counts both |

## Properties that one route cannot show

- **A rejection at the edit itself (Blender/Python).** The Blender/Python route has no atomic edit
  that the route checks as it is made: a `write` or `edit` of the design file is accepted as text, and
  the parts' validity rules act at `build` and `submit`. So on this route a recovery shows as a refused
  `build` or `submit` with the working design changed and the accepted design unchanged. Consequence:
  the recovery verdict asks of both routes only what both can show (no invalid state accepted, the
  corrected state reached), and the mechanism is reported beside it; a rejection at `build` and one at
  `edit` count alike.
- **Derived values as source (both).** On the OntoKin route a derived value is a declaration of the
  assembly; on the Blender/Python route it is a Python expression in the design. Neither is read by the
  scorer: a dependent change is judged by the delivered geometry of the parts that must follow and of
  those that must stay.
- **The model's reasoning (both).** Neither route shows why the model chose an action; the records
  show only its calls and texts.
