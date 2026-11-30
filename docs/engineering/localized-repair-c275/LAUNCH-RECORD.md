# C275 launch record

This record serves TASK-009 to TASK-015 and REQ-004 to REQ-006, REQ-008 to REQ-010 and
REQ-022. Everything above "After the run" is committed before the measurement that precedes
the launch. From that measurement to the measurement after the last attempt, nothing is
written into the executing checkout (DEC-005). What happened during and after the run is added
afterwards, below that heading.

## The owner's answers (TASK-009)

The session put one message with four questions to the owner (DEC-013). The owner answered
all four at about 2026-11-30T13:51Z.

| Question | The owner's answer | What follows |
| --- | --- | --- |
| The authorization of the measured run: the 36 attempts with `claude-opus-5-5` at effort `medium` through Claude Code on the owner's subscription, with a ceiling of 19,958,400 counted tokens | "Yes, 19,958,400" | `authorization.measuredRun` is recorded in [TRIAL-ADMISSION.json](../localized-repair-c274/TRIAL-ADMISSION.json) with the date 2026-11-30, the method `cli` and `ceiling.countedTokens` 19,958,400. The commit changes nothing else in the record and no bound path. The launch command's own ceiling check (`qualify_trial.ceiling_problems`) finds no problem. |
| What the owner sees of the plan's remaining usage allowance | "Plenty left" | See "The allowance" below. |
| Whether to switch off the client's automatic updates for the run | "Yes, switch off for the run" | See "The client's configuration" below. |
| Where the verified second copy of the raw-record archive goes | "Mac internal disk" | The copy is written and verified on the Mac's internal disk, at a place under the owner's home directory. The repository records the label **Mac internal disk** and never the path (DEC-008). |

## What the budget figures mean (REQ-005)

| Label | Figure | Meaning |
| --- | --- | --- |
| B1 | 128,000 counted tokens for one attempt | The amended stopping threshold for one attempt, checked after each model response ([RUN-PLAN-AMENDMENT-1.json](../localized-repair-c274/RUN-PLAN-AMENDMENT-1.json)). |
| B2 | 19,958,400 counted tokens for the run | The bound that the launch command compares with the ceiling. It is 36 times 554,400, and it includes the call that takes an attempt past its threshold. It is the authorized ceiling: **the maximum authorized exposure**. It is no prediction of consumption, no price and no guarantee that the plan allowance covers the run. |
| B3 | About 0.7 to 2.9 million counted tokens for the run | Planning arithmetic from illustrative call sequences: 36 times the 20,000 to 80,000 tokens for one attempt that [PRICED-PROPOSAL.md](../localized-repair-c274/PRICED-PROPOSAL.md) expects. It is not observed consumption. |
| B4 | 600 s for one attempt; six hours for 36 | The sum of the attempt limits. Setup, collection, reporting and review add time. "Half a day, mostly unattended" is a working estimate. |

No figure in money is given anywhere in this scope.

## The allowance (REQ-006)

- **What was observed:** the owner's own report that the plan has "Plenty left".
- **By what means:** the owner looked at their own view of the plan's usage. The question named
  the usage page of the Claude settings as an example.
- **When:** at about 2026-11-30T13:51Z.
- **What the session read:** no figure. The session has no means to read the allowance, and none
  is invented here.

## Notices to the owner (REQ-006, DEC-013)

The question about the allowance carried three notices:

- other sessions on the same subscription compete with the run;
- the session had seen two such sessions: an interactive `claude` session that had been open
  for 4 days in a terminal (`ttys003`), and a second Claude Code session in the desktop
  application;
- they should be closed or left idle during the run, and the Mac kept on power and awake.

At 13:51Z, after the answers, both sessions were still running as processes. Whether they were
idle cannot be seen from outside. The launch runs under `caffeinate -ims`, so the Mac does not
sleep while it runs.

## The client's configuration (DEC-006)

The client was measured before any change:

- `claude` 2.1.332 (Claude Code);
- link `~/.local/bin/claude` pointing to `~/.local/share/claude/versions/2.1.332`;
- executable SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`,
  the admitted value.

The documented setting was checked in the client's current documentation before it was
proposed. A subagent read the setup page at `https://code.claude.com/docs/en/setup`. The page
says to set `DISABLE_AUTOUPDATER` to "1" in the `env` key of `settings.json`, and that this
"only stops the background check". The threads already run with
`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, among the adapter's switches.

On the owner's word, at 13:51:50Z, the session changed the user settings file
`~/.claude/settings.json`:

1. **Backup.** The file was copied unchanged to a backup in the working output beside the
   clone, outside every checkout, with mode 600. The copy was compared byte for byte.
2. **Change.** The file had no `env` key. The one entry `"env": {"DISABLE_AUTOUPDATER": "1"}`
   was added, and every other top-level key was kept. The content was not printed or recorded.
3. **Digests.** SHA-256 before the change:
   `58d6fc87c7452e45bc978d29f1d2da04f413a18aa044c8e4060c2fabf20c08d4`. After the change:
   `a91677ce9e38d86327f619aac68c4118b8395556073496e0557ef06d64c6b8b1`.
4. **How it is put back.** After the measurement that follows the last attempt, the backup is
   copied back over the file. The file's SHA-256 is then compared with the value before the
   change, and the result is added below.

The threads read the user settings file too. This entry changes nothing that a thread sends to
the model: it only stops the client's background update check. Both measurements of REQ-003
are taken with the changed file, so they compare like with like.

## The command line (TASK-012)

Written down before the start. It is run from the top of the executing checkout
(`../OntoKin-worktrees/c275`), whose search path finds the client at `~/.local/bin/claude`:

```sh
caffeinate -ims .venv/bin/python -I -B docs/engineering/localized-repair-c275/launch/run_and_watch.py \
  --console ../../OntoKin-local/c275/measured/run-1.console.log \
  --halt-record ../../OntoKin-local/c275/measured/run-1.watch.json \
  --run-dir ../../OntoKin-local/c275/measured/run-1 \
  -- .venv/bin/python -I -B docs/engineering/localized-repair-c274/runner/qualify_trial.py run \
  --admission docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json --provider cli \
  --out ../../OntoKin-local/c275/measured/run-1
```

- **The run directory** `../../OntoKin-local/c275/measured/run-1` does not exist before the start
  and lies outside every checkout. The console file and the watch record lie beside it.
- **A continuation,** if one is needed, uses `continue` in place of `run`, with
  `--admission docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json --provider cli`
  character for character and the same `--out`. It also uses new console and watch-record
  names: `run-1.continue-N.console.log` and `run-1.continue-N.watch.json`.
- **A further launch** after a refusal uses a new directory: `run-2` and so on.

## The session during the run (TASK-013)

- **What the session does:** it waits for the wrapper to end. The harness reports the end of the
  background job. It reads a running attempt only through `runner/monitor.py --once`, which
  opens the record read-only.
- **What it does not do:**
  - it starts no subagent and does no other model work;
  - it sends nothing to a thread, and stops, resumes or retries no attempt;
  - it runs no check and writes no file in the executing checkout, and commits nothing there.
- **Its notes during the run** are kept outside the worktree.
- **Its own turns:** any turn that the session takes while the run executes is waiting or
  record keeping. Those turns draw on the same allowance, and they are counted below.

## After the run

Added after the measurement that follows the last attempt.

### Before the start (TASK-011)

The measurement before the launch was taken in the executing checkout at 13:53Z, at the pushed
head `e35ff509e76f49680a33144e88043ab0e38fbe43` with a clean tree. It found no difference from
the admission record:

- the code digest, the plan and its amendment, and the inputs;
- the Blender executable and its confinement, and the checking path;
- the interpreter's binary and library;
- the client's version and SHA-256.

The client reported `loggedIn` true. The measurement is published as
[evidence/launch/BINDINGS-BEFORE.json](evidence/launch/BINDINGS-BEFORE.json). The session
reported the go to the owner and started the command line above, unchanged, as a background
job.

### The launch and the run (TASK-012, TASK-013)

- **Start:** 2026-11-30T13:53:32Z (the wrapper's start). The run's `preflight.json` was written
  at 13:53:40Z, after 7.5 s. Its 14 checks all passed:
  - the clean tree and the admitted revision as an ancestor;
  - the bindings `runner`, `plan`, `inputs`, `tools`, `checks`, `interpreter` and `model`;
  - the Blender executable;
  - the decision, and the authorization with its ceiling;
  - the access boundary, and the null model fields with their reasons.

  It is published as [evidence/launch/PREFLIGHT.json](evidence/launch/PREFLIGHT.json).
- **Order of commits and preflight:** the decision record and the analysis specification
  (commit `2081ccaf`, 2026-11-30T03:43:23Z) and the authorization (commit `e35ff509`,
  13:53:15Z) are earlier than the preflight.
- **End:** the launch command exited with status 0 at 14:08:08Z, 14 min 36 s after the start.
  - All 36 slots finished in the frozen order: 24 with the terminal cause `model_ended` and 12
    with `refusal`.
  - No slot was interrupted, none was abandoned before its start, and none did not run.
  - The halt rule did not fire. The wrapper's record is
    [evidence/launch/WATCH.json](evidence/launch/WATCH.json).
- **Time:** the slots took 837.2 s by the launch command's own wall time of each slot, and the
  attempts' own clocks sum to 283.4 s. B4's sum of the attempt limits is 21,600 s.
- **Tokens:** the counted tokens of the 36 attempts are 836,358 in all, the sum of the official
  totals.
  - B1, the threshold for one attempt, is 128,000. No attempt reached a limit.
  - B2, the ceiling, is 19,958,400.
  - B3, the planning arithmetic, is about 0.7 to 2.9 million.
- **Nothing to handle (TASK-014):** no refused launch, no halt, no interruption, no
  reconciliation, no continuation and no rerun occurred. The report's table of failures
  therefore has no entry from them.

What the session did while the run executed:

- **The preflight record.** Once, after the start, it read the run's `preflight.json` through a
  background job that waited for the file.
- **The console file.** At 13:55Z it read the wrapper's console file, which named three
  finished attempts.
- **The wait.** It waited on the wrapper's process: first for 10 min in one blocking command,
  then for its end, which the application reported.
- **What it did not do:**
  - it opened no running attempt's record;
  - it wrote no file into the executing checkout and committed nothing there;
  - it ran no check and started no subagent;
  - it sent nothing to any thread.
- **Its own model turns during the run:** about five short turns of waiting and reading. Three
  of them started on the owner's message "continue" or on the application's notices. They drew
  on the same allowance, and their usage is not reported by the application.

### The measurement after the last attempt (TASK-015)

The measurement after the last attempt was taken at 14:08Z, as the first command after the run.
It found no difference from the admission record, and its field-by-field comparison with the
measurement before the launch is empty:

- the same head and the same clean tree;
- the same client link target, executable SHA-256 and settings digest;
- the same bindings.

It is published as [evidence/launch/BINDINGS-AFTER.json](evidence/launch/BINDINGS-AFTER.json).
No attempt needs a flag under REQ-003.

### The client's configuration, put back

At 14:08:22Z the backup was copied back over `~/.claude/settings.json`. Before that, the file's
SHA-256 still equalled the changed value `a91677ce…b8b1`. Afterwards it is
`58d6fc87c7452e45bc978d29f1d2da04f413a18aa044c8e4060c2fabf20c08d4`, the value before the
change, and the file is byte-identical to the backup.

### Preservation (TASK-016, TASK-017)

See [evidence/PRESERVATION.json](evidence/PRESERVATION.json):

- the chains of all 36 attempts verify, and their heads agree with the judgments;
- the inventory holds 2,110 entries: 2,108 files and 2 links, 75,272,210 bytes;
- the archive is `c275-run-1-raw-records.tar.gz`: 9,098,826 bytes, SHA-256
  `d523e572934d61eeaf52416c949c821ae6f273355cdc1a539fe4273d68d76077`, verified against the
  inventory;
- its copy on the **Mac internal disk** was verified from the copy itself;
- the run directory still equals the inventory.
