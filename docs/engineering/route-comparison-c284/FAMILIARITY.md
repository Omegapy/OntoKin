# C284 familiarity record

TASK-006; REQ-005 and REQ-004. The objects that the project has already used, and the search that
shows that neither selected assembly is among them. Written before any part is prepared.

## Objects the project has already used

- **Model sessions and trials:** the keyed rack of C253 to C275 (cases V1, V2, N1), the wall cabinet
  of C276, the keyed rack edited in C276, the wheel and tire, the curved panel and the instrument
  housing of C277, the body shell and its corrections of C279 to C281, the static car exterior and its
  engineering copies of C282 and C283, and the instrument enclosure of C282 and C283.
- **Every project under `examples/authoring/` at the base revision `3e690bd6`** (22):
  `arch-corrected-shell`, `arch-corrected-shell-engineering`, `body-section`, `closed-exterior`,
  `closed-exterior-engineering`, `compact-car-shell`, `corrected-shell`, `corrected-shell-engineering`,
  `curved-panel`, `design-targets`, `exterior-material-set`, `instrument-enclosure`,
  `instrument-enclosure-fine`, `instrument-housing`, `material-set`, `rack-100`, `second-object`,
  `section-option-cover`, `static-assembly`, `static-exterior`, `static-exterior-engineering`,
  `wheel-tire`.
- **Other examples and fixtures** under `examples/` (agent, construction, keyed, polygon, force,
  textured surfaces, the service entrance, the connected duct, the Unreal trial and others) and the
  static tray of C198 to C201.

## The search (2026-12-06, 02:21Z)

The search's time is that of the session record; an earlier version of this record gave an estimate, about 02:55Z, that ran ahead of the clock.

Run in the scope's worktree. The requirements document and the plan tracker of this scope are
excluded, because they name the proposed assemblies.

```sh
for w in workbench "work bench" "lamp post" "lamp-post" lamppost lamp_post lantern "street lamp" \
         "street light" pergola rafter "signal head" "traffic light" "table leg"; do
  git grep -i -l -I "$w" 3e690bd6 -- . ':!TRDs/trd_runnable-comparison*' ':!Implementation_Plans/Plan_runnable-comparison*' | wc -l
done
git grep -i -l -I workbench 3e690bd6
cd ../OntoKin-local && grep -r -l -i -E 'lantern|lamp[ _-]?post|workbench' --include='*.jsonl' --include='*.md' \
    --include='*.ok' c272 c273 c274 c275 c276 c277 c279 c280 c281 c282 c283
```

| Term | Files at `3e690bd6` | What they are |
| --- | ---: | --- |
| workbench | 21 | Every hit is Blender's Workbench render engine (`BLENDER_WORKBENCH`, "Workbench view") in the static tray's records (C198 to C201), the surface validation and one user-guide line; none is an object. |
| work bench, lamp post, lamp-post, lamppost, lamp_post, lantern, street lamp, street light, pergola, rafter, signal head, traffic light | 0 | — |
| table leg | 1 | One phrase of prose, no object of the project. |

The raw records of the model sessions and trials beside the clone (`OntoKin-local/c272` to `c283`:
event streams, instructions, accounts and sources) hold no match.

**Result:** neither the workbench nor the lamp post, nor any of their parts by name, has been used by
an example, test, fixture, trial or model session of the project. The car, the instrument enclosure,
the keyed rack and the wall cabinet are no assembly of this comparison, and no scored variant can be
one of them (REQ-004).

The lamp post's lanterns are not the car's lamps: they share no class, no source and no material name
(the comparison's lantern material is its own).
