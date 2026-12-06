# C284 repairs record

REQ-018 and DEC-020. One row for each repair that the preparation of a selected assembly needs, on
either route, entered when the repair is made.

- **Route**: `ontokin`, `blender` or `shared`.
- **Kind**: `product-or-reusable-parts` (the product, or the route's reusable parts and tools),
  `check` (a check, the scorer or the runner), or `one-object` (one prepared assembly or task).
- **Object or check**: what was repaired.
- **Cause**: why, and whether the defect is general.
- **After the scored variants were fixed**: `yes` or `no`; when `yes`, whether a scored variant's
  reference caused it (REQ-006).
- **Where described**: the record or commit that describes it.

A repair is general where the defect is general. A product change is specified before it is
implemented and carries its compatibility decision (REQ-029). The report states how many repairs each
new assembly needed on each route, beside the seven of C282 and C283.

| ID | Route | Kind | Object or check | Cause | After the variants were fixed | Where described |
| --- | --- | --- | --- | --- | --- | --- |

No repair has been needed so far. The product is unchanged at the opening.
