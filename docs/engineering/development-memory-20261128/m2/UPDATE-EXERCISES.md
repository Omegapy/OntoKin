# Update-sequence exercises (MEM-AC-14 and MEM-AC-15)

Task [MEMORY-M2-20261128](../../../workflow/tasks/MEMORY-M2-20261128/task.json), step TASK-030.
Requirements REQ-040 and REQ-041 of TRD-20261128-54FA8D46.

Two kinds of evidence cover these cases. The focused tests `UpdateSequenceTests` in
[test_workflow_memory.py](../../../../tests/test_workflow_memory.py) run them on fixture
repositories in every test run. The recorded exercise below ran the same sequence once through
the helper's command line on a fixture repository outside the checkout, and its full log is
[UPDATE-EXERCISE.json](UPDATE-EXERCISE.json) (SHA-256
`c3dc73cbf46e0a843604d75ee68fa61bcca0a4bfd1ec6aaf8c80c9ffb0487db3`).

- **Helper:** the M2 worktree at `ee70eae355ffb073c7548b6ecd5fff3f3c095965`, run with its
  `.venv/bin/python -I -B` (CPython 3.12.13, macOS 26.6.2 arm64).
- **Fixture:** `<OntoKin-local>/memory-m2/update-run/repo`, built by the same builder as the
  closeout fixture (a schema-2 project with Git history; base commit
  `8c07ad0fed2e03dd7651dd13ccf3b9034139763e`). Candidates were prepared in
  `<OntoKin-local>/memory-m2/update-run/candidates/`, outside the fixture.
- **How the interruption was made:** the helper's process ran with its file replacement failing
  for `knowledge.json` only. The first replacement, of `memory.json`, really happened, and every
  reader afterwards ran as an ordinary command on the files as they were.

## MEM-AC-14: two candidates from the same base

| Step | What happened |
| --- | --- |
| A0 | Both writers read the catalogs at `8c07ad0f` and recorded the digests `826968c0…` (memory) and `00bd93b9…` (knowledge). Writer A added record M10, writer B record M11, each in its own candidate directory. |
| A1, A2 | Writer A's check planned `replace` for memory and `already_applied` for knowledge; its `--write` replaced `docs/workflow/memory.json` only. |
| A3 | Writer B's `--write` with the same expected digests was refused with result 1: the memory catalog had SHA-256 `28c09028…`, "neither the expected base … nor the candidate: another writer changed it". Nothing was written. |
| A4 | Writer A's change was intact, and writer B's candidate files had their original digests: both proposals survived. |
| A5 to A7 | B's record was reconciled onto the current catalog as a new candidate, applied against the new digests, `check` passed, and the commit `e03c14b4` holds both M10 and M11. |

## MEM-AC-15: a coordinated update interrupted after one file

| Step | What happened |
| --- | --- |
| B1 | One candidate added the capability `later` to the knowledge catalog and the record M12, linked to it, to the memory catalog. The apply replaced `memory.json` and stopped at `knowledge.json` with result 1, naming what it had replaced: "already replaced: docs/workflow/memory.json. Inspect both catalogs and Git before any retry." |
| B2 | The working-tree reader (`memory-audit`) refused the mixed pair with result 1: `catalog_inconsistent: memory M12.related_capabilities names unknown capability later`. |
| B3, B4 | The readers of the last commit (`memory-audit --ref e03c14b4` and `lookup … --mode ranked --ref e03c14b4`) returned the committed pair, with the committed blob digests and without M12. |
| B5 | `HEAD` was still `e03c14b4`; Git showed only `memory.json` modified. The committed state was kept. |
| B6, B7 | After inspecting the files, the same apply ran again with the same expected digests: memory `already_applied` (the change that already existed was reused), knowledge `replace`. `check` passed. |
| B8 | The completed pair was committed as `a33a2fe4`. |

## What these exercises do not show

They exercise one helper on one fixture with one simulated interruption. The interrupted update
used a candidate whose two halves refer to each other, so the working-tree reader could detect the
mixed pair; when the halves do not refer to each other, `check`, the audit and the ranked lookup
accept the half-applied working tree and only its dirty state and the expected digests show it,
as the first independent review showed (finding M-3). Both writers of MEM-AC-14 applied to one
working tree; writers in two worktrees would each pass `memory-apply` and meet only when the second
publication meets the first at the conditional Git or pull-request step. They show neither a
crash at another point of the write, nor concurrent processes on two machines, nor the
publication through GitHub, which the integration of this task exercises separately. No lease,
lock shared across worktrees, journal or automatic replay was added: recovery is the writer's
inspection followed by the same digest-guarded command.
