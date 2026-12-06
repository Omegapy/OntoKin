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
| R001 | ontokin | one-object | The prepared lamp-post project: the divisions of each straight profile segment of its solids of revolution (`Base`, `Pole`, `Lantern`, `LanternCone`) | With one division, the independent deviation bound of the 48-step solids exceeded the unchanged 1.0 mm target (base 6.24 mm, run N002). The project now sets 24 divisions for the base and 8 for the others; the bound is 0.63 mm at the named dimensions and 0.77 mm at the largest base of a practice case. The defect is of this prepared object, not of the product: the product's revolve takes its divisions from the project, and a subdivided straight segment adds no shape | yes (the variants were fixed at TASK-010's commit `6f47e257`); not caused by a scored variant's reference, none of which has run | ROUTE-PREPARATION.md; `routes/ontokin/projects.py` (`DIVISIONS`) |
| R002 | ontokin | check | `routes/ontokin/projects.py`: the call of C279's counting harness for an edit | The script passed the interface's `set` list where the harness takes one change (KeyError, run N001). A fault of the new script on its first run; no judged result was affected | yes (the variants were fixed at TASK-010's commit `6f47e257`); not caused by a scored variant's reference, none of which has run | ROUTE-PREPARATION.md; NOTICES.json N001 |
| R003 | blender | check | `routes/blender/check_route.py`: the writing of its records | Its own guard refused to write a record holding a machine path (run N003). Known paths are now replaced by labels, the unlabelled record is kept in the work directory, and any path that remains is reported. No judged result was affected | yes (the variants were fixed at TASK-010's commit `6f47e257`); not caused by a scored variant's reference, none of which has run | ROUTE-PREPARATION.md; NOTICES.json N003 |
| R004 | blender | product-or-reusable-parts | `routes/blender/serve.py`: `write` and `edit` of `assembly.py` | A guard added while the access-boundary test (TASK-015) was being written, before its first run: if `assembly.py` were a symbolic link, the server's `write` and `edit` would have followed it. They now refuse anything but a regular file. No run observed the defect; the boundary test's `symbolic link out of the workspace` rows are refused (`evidence/BOUNDARY.json`) | yes (the variants were fixed at TASK-010's commit `6f47e257`); not caused by a scored variant's reference, none of which has run | `evidence/BOUNDARY.json`; `runner/test_boundary.py` |
| R005 | blender | product-or-reusable-parts | The publication of the route's parts library, `routes/blender/parts/` (`common.py`, `workbench.py`, `lamp_post.py`) | The repository's `.gitignore` ignores every directory named `parts/`, so the three files were never committed: every local run used them from disk, but a clone of the branch would have lacked them. Found by the freeze's check of untracked files under frozen paths (TASK-025); the files are now tracked (`git add -f`), unchanged. Every Blender/Python practice attempt recorded their SHA-256 in its identities, and those equal the files' (no run used other bytes). The same rule hid two evidence logs (`*.log`), now tracked too | yes (the variants were fixed at TASK-010's commit `6f47e257`); not caused by a scored variant's reference | `FREEZE.json` (`repository.untracked_under_frozen_paths` is empty) |

The product is unchanged: no repair touched `ontokin/`, which at the end of TASK-011 and TASK-012 is the base's (`git diff 6baa9228 -- ontokin/` is empty). Through TASK-012, the OntoKin route needed one repair of one prepared object (R001) and the Blender route none; R002 and R003 are faults of this comparison's own scripts, found on their first runs. In TASK-015 the Blender route's server gained one guard (R004). In TASK-025 the freeze found the route's parts library untracked because of a repository-wide ignore rule, and it was committed unchanged (R005).
