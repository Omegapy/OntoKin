# C282: the five exercises, judged from the store

TASK-034 (REQ-014 to REQ-017, REQ-019). Each exercise is judged by
[checks/exercises.py](checks/exercises.py) against its declaration in
[evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json), which is part of the criteria record
(CRITERIA.md, section 5). The record is [evidence/EXERCISES.json](evidence/EXERCISES.json). It was made at code
revision `d6611679` with a clean tree, in 127 s, from a copy of the store of sessions 1 to 4. The first record, made
at `65673997`, is kept as [evidence/EXERCISES-RUN-1.json](evidence/EXERCISES-RUN-1.json). The independent review
found (R2) that its judge listed only the mutating calls between a refusal and its recovery. The judge now lists
every call. Only exercise 5's `calls_between` changed; every outcome is the same.

The revisions come from the sessions' raw event streams: the accepted `edit` and `replace` answers. They do not
come from the model's reports. Each pair of revisions is read in two ways:

- by the concise interface's public `inspect`: every object's path, element identity and class, and each part's
  and the car's parameter values;
- by the delivered GLB: every node's vertex positions and material factors.

Row PR (`compare_revisions.judge`) then compares the pair with the declaration. A part that must stay keeps its
class, its identity, every value, its node set, every vertex within T6 (0.01 mm) and every material factor exactly.

## Result

| Exercise | Revisions | Result | Counts toward the two |
| --- | --- | --- | --- |
| 1. Dependent dimension change | `3afc59c6` → `f47e99b7` | passed | yes |
| 2. Component replacement | `f47e99b7` → `331906fb` | passed, judged under the model's names (finding 1) | yes |
| 3. Localized appearance change | `331906fb` → `3dc401e0` (the judged revision) | passed | no |
| 4. Invalid edit and recovery | refusal at `3dc401e0`; `3dc401e0` → `b6669f75` | passed | yes (the recovery) |
| 5. Stale revision and recovery | refusal naming `b6669f75`; `b6669f75` → `dd3e1ff9` | passed (finding 3) | no |

Exercises 1, 2 and 4 count toward the two structural successes, so REQ-020's condition of at least two holds by
this comparison. The rows of REQ-005, REQ-008 and REQ-029 at each edited revision are judged separately, in
EXTERIOR-CHECKS.json. That includes T3 and B2 after the replacement.

### 1. The wheelbase, 2,600 → 2,700 mm

The store holds `wheelbase` 2.6 → 2.7 m, `overall_length` 4.3 → 4.4 m and `front_axle_station` 3.45 → 3.55 m. No
other value of `car` changed.

The eight parts that bind `front_axle_station` carry its new value and moved:

- the front bumper, the hood, the head lamps, the two front wheel sets and the windshield, by 100 mm;
- the cabin, by 100 mm at its front;
- the side glazing, by at most 60 mm. The side glass lies between fractions of the cabin's length (the cabin's
  `side-glass-front` section is at `cabin_start + 0.54 × cabin_length`). The cabin's length grows by 100 mm, so the
  glass's front end moves by a fraction of it, as the source's own expressions place it.

The six parts that must stay did not move (largest move 0.0 m): the rear bumper, the rear quarter, the rear
window, the tail lamps and the two rear wheel sets. Their identities, values and materials are unchanged.

### 2. The four replacements

Each old wheel set's key and identity ended. Each successor has:

- the class `wheel-set-dished` and an element identity of its own;
- every bound value carried, apart from `offset`;
- its tire's delivered mesh unchanged (largest move 0.0 m);
- its wheel's mesh changed (the rim of the variant: largest move 28 mm, same vertex count).

The ten body, glazing and lamp parts kept everything.

### 3. The paint

`car.paint` is rgba(0.1, 0.22, 0.42, 1) → rgba(0.55, 0.08, 0.06, 1). The five panels, with the closure strips
under their bumpers, hold the new value, and their GLB materials carry exactly that base color. Every one of
their vertices stayed in place (largest move 0.0 m). The glazing, the lamps and the four dished wheel sets kept
their geometry and materials.

### 4. The unitless height, then 1,500 mm

**The refusal.** Session 4's call 5 sent `overall_height` = `1500`. It was refused as `invalid_candidate` with
the diagnostic `OKL-E-UNIT` ("Expected Length, received Int."), and the answer named the unchanged accepted
revision `3dc401e0`. The session's verification record shows the accepted revision unchanged and the candidate
never accepted.

The store keeps the rejected candidate `f355a4f0` as a source that was never accepted (`accepted_once` false). The
accepted revision's stored source still gives back its own revision when loaded. A revision is the content's
address, so those are the bytes that were accepted.

**The recovery.** Call 6, `1500[mm]`, was accepted as `b6669f75`. `overall_height` and `roof_height` are 1.45 →
1.5 m. The cabin, the rear quarter, the windshield, the side glazing and the rear window moved by 50 mm at most
(the glazing followed the cabin). The bumpers, the hood, the lamps and the four wheel sets stayed.

### 5. The stale revision, then 150 mm

**The refusal.** Call 13 sent the clearance edit with the session's starting revision `3dc401e0`. It was refused
as `stale_revision` (`OKL-E-REVISION`), and the answer named the current accepted revision `b6669f75`. Nothing
changed.

**The recovery.** Call 15 sent the same edit against `b6669f75`, and it was accepted as `dd3e1ff9`.
`ground_clearance` and `underside_height` are 0.14 → 0.15 m, and the five panels moved by 10 mm. The glazing, the
lamps and the wheel sets stayed.

## Findings

1. **The successors' names.** The declaration names the new wheel sets `<wheel>_dished` (for example
   `wheel_front_left_dished`). Session 3's instructions asked for the replacement "keeping each one's place and
   dimensions" and named no part. The model named them `dished_front_left`, `dished_front_right`,
   `dished_rear_left` and `dished_rear_right`.

   The judge reads each successor under the name the model's accepted `replace` gave it. It maps the declared
   names to the model's in exercise 2's structural changes and in the `must_stay` lists of exercises 3 to 5. The
   mapping and the four differences are in the record (`names`). Nothing else in the declaration was changed. This
   follows CRITERIA.md's rule for a model that binds differently from the prepared plan: the declaration is
   recomputed from what the store holds, and the account says so. The names are a difference of the request,
   not of the result.
2. **The replacement's `set`.** The declared request sends no `set`, because `replace` carries the bound values.
   The model sent each wheel's seven bindings again in `set`. The values carried are judged from the store either
   way, and all of them equal the old part's.
3. **The stale recovery.** CRITERIA.md describes the recovery as `reconcile` (or `state`) and then the edit
   against the current revision. Between the refusal (call 13) and the recovery (call 15) the model made one
   call, an `inspect` of `car.ground_clearance` (call 14; `calls_between`). It made no `reconcile` or `state`
   call, and it used the accepted revision that the refusal itself named. The first record said that no call
   stood between, because its judge read only the mutating calls (review finding R2). The expected outcome
   holds: the edit was against the current revision and changed what was declared. The difference is in the
   path, not in the result. Exercise 5 does not count toward the two.

No part changed that was neither declared nor named. No part that must stay changed in any exercise.
