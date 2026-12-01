"""Run the installed Unreal editor unattended with one editor script (TASK-009 onward, REQ-007, REQ-009).

Runs in OntoKin's environment; it starts the editor as a separate process and never imports
anything of the engine:

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/run_editor.py \
        --project ../OntoKin-local/c278/project/NAME/C278Trial.uproject \
        --script docs/engineering/unreal-trial-c278/scripts/editor/probe.py \
        --run-dir ../OntoKin-local/c278/runs/NAME [--env KEY=VALUE ...] [--extra-arg=-FLAG ...] \
        [--expect FILE ...] [--timeout-s 5400]

Relative paths are resolved against the main clone's parent directory, never against a worktree,
so that `../OntoKin-local/...` names the same place from every checkout. The engine is the pinned
installation `OntoKin-local/tools/unreal-engine-5.8.4/UE_5.8`. The derived-data cache is kept in
`OntoKin-local/c278/ddc` through the engine's own override `UE-LocalDataCachePath` (environment)
and `-LocalDataCachePath` (command line), both read from the engine's BaseEngine.ini.
When Xcode 26.1.1 is present in `OntoKin-local/tools/xcode-26.1.1`, the editor process gets
`DEVELOPER_DIR` pointing at it (unless --no-xcode); nothing else on the machine changes.

The run directory receives the editor's standard output (`editor-stdout.log`) and `run.json`:
the exact command, the environment overrides, the start and end times, the exit code, and the
SHA-256 of the script that was run. C278_RUN_DIR is passed to the editor script; an editor
script writes its own results there. The run directory must not exist yet.

The editor's exit code alone does not show that the script ran: at the first start the editor
stopped before any script, after RequestExit(1), and the process still exited with 0. A run
therefore succeeds only if every file named by --expect exists in the run directory afterwards,
and the process exits with 0.

Two launch forms exist. With --launch execute-python-script the Python plugin issues QUIT_EDITOR by
itself once the script has returned and the editor is idle, which cut off a tick-driven script after
its second step (run import-calibration-2), and a script that quits the editor itself makes it crash
in its teardown. The default, --launch exec-cmds, starts the script with -ExecCmds="py SCRIPT",
which does not quit by itself; the script quits the editor when its last step is done, and
--timeout-s ends a run that hangs.

The installed 5.8.4 editor also crashes in its static teardown after it logs "LogExit: Exiting."
(Slate text layout, ICU BiDi close), with any renderer, and then exits with 1. With
--allow-shutdown-crash, such an exit counts as a success when the log shows "LogExit: Exiting."
and the expected files exist; run.json records it as shutdown_crash_after_exit_log either way.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]


def clone_parent() -> Path:
    """The directory that holds the main clone and OntoKin-local, found from Git's common directory."""
    common = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            check=True, capture_output=True, text=True).stdout.strip()
    return Path(common).parent.parent


BASE = clone_parent()
LOCAL = BASE / "OntoKin-local"
ENGINE = LOCAL / "tools" / "unreal-engine-5.8.4" / "UE_5.8"
EDITOR = ENGINE / "Engine" / "Binaries" / "Mac" / "UnrealEditor.app" / "Contents" / "MacOS" / "UnrealEditor"
DDC = LOCAL / "c278" / "ddc"
# Xcode 26.1.1 beside the clone (OWNER-STEPS.md, blocker B2). The engine finds Xcode through
# /usr/bin/xcode-select --print-path and /usr/bin/xcrun, which follow DEVELOPER_DIR, so the
# editor is pointed at it for its own process only; the machine's selection is not changed.
XCODE_DEVELOPER = LOCAL / "tools" / "xcode-26.1.1" / "Xcode.app" / "Contents" / "Developer"
# -nocrashreports is a parameter that this build's libUnrealEditor-Core names, but on this Mac it
# did not stop the crash reporter (run first-start-3-nocrashreports). The project's
# bSendUnattendedBugReports=False (make_project.py) is what is meant to stop it; a crash stays
# visible in the exit code, the log and the expected files.
FLAGS = ["-unattended", "-nosplash", "-nosound", "-nocrashreports", "-stdout", "-FullStdOutLogOutput", "-NoLogTimes"]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else (BASE / "OntoKin" / path).resolve()


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def developer_tools(env: dict) -> dict:
    """What the editor will find: the selected developer directory, Xcode's version and the Metal compiler."""
    def run(*cmd: str) -> str:
        try:
            out = subprocess.run(list(cmd), capture_output=True, text=True, env=env, timeout=60)
            return (out.stdout + out.stderr).strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            return f"unavailable: {exc}"
    return {
        "xcode_select_print_path": run("/usr/bin/xcode-select", "--print-path"),
        "xcodebuild_version": run("/usr/bin/xcodebuild", "-version"),
        "metal_version": run("/usr/bin/xcrun", "metal", "--version").splitlines()[0:1],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--script", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--env", action="append", default=[], help="KEY=VALUE passed to the editor")
    parser.add_argument("--extra-arg", action="append", default=[], help="an additional editor argument, such as -nullrhi")
    parser.add_argument("--expect", action="append", default=[], help="a file that the editor script must write into the run directory")
    parser.add_argument("--no-xcode", action="store_true", help="do not set DEVELOPER_DIR even if Xcode 26.1.1 is present")
    parser.add_argument("--allow-shutdown-crash", action="store_true",
                        help="count a non-zero exit after 'LogExit: Exiting.' as a success when the expected files exist")
    # Default exec-cmds since 2026-12-01 17:36Z: with -ExecutePythonScript the editor crashed in its
    # teardown after the script quit it, and each crash started a crash reporter that crashed in turn
    # and showed the owner a dialog; through -ExecCmds the probe exits with 0 and starts none
    # (runs first-start-4-no-bug-reports and first-start-5-exec-cmds).
    parser.add_argument("--launch", choices=["execute-python-script", "exec-cmds"], default="exec-cmds")
    parser.add_argument("--timeout-s", type=float, default=5400.0)
    args = parser.parse_args()

    project = resolve(args.project)
    script = (ROOT / args.script).resolve() if not args.script.is_absolute() else args.script
    run_dir = resolve(args.run_dir)
    for p in (project, run_dir):
        if p.is_relative_to(ROOT) or p.is_relative_to(BASE / "OntoKin"):
            raise SystemExit(f"{p} lies inside a checkout")
    if run_dir.exists():
        raise SystemExit(f"{run_dir} exists; each run gets a new directory")
    if not EDITOR.is_file():
        raise SystemExit(f"no editor at {EDITOR}")
    run_dir.mkdir(parents=True)
    DDC.mkdir(parents=True, exist_ok=True)

    overrides = {"UE-LocalDataCachePath": str(DDC), "C278_RUN_DIR": str(run_dir)}
    if XCODE_DEVELOPER.is_dir() and not args.no_xcode:
        overrides["DEVELOPER_DIR"] = str(XCODE_DEVELOPER)
    for item in args.env:
        key, _, value = item.partition("=")
        overrides[key] = value
    env = dict(os.environ)
    env.update(overrides)
    if " " in str(script):
        raise SystemExit("the script path must not contain spaces")
    launch = f"-ExecutePythonScript={script}" if args.launch == "execute-python-script" else f'-ExecCmds=py {script}'
    command = [str(EDITOR), str(project), launch, f"-LocalDataCachePath={DDC}", *FLAGS, *args.extra_arg]

    record = {
        "schema": "ontokin.c278.editor-run/1",
        "command": command,
        "environment_overrides": overrides,
        "launch": args.launch,
        "script_sha256": sha256(script),
        "editor_sha256": sha256(EDITOR),
        "developer_tools": developer_tools(env),
        "started_at_utc": utc(),
    }
    t0 = time.monotonic()
    with open(run_dir / "editor-stdout.log", "wb") as log:
        proc = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT, env=env, cwd=run_dir)
        try:
            code = proc.wait(timeout=args.timeout_s)
            record["timed_out"] = False
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                code = proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                proc.kill()
                code = proc.wait()
            record["timed_out"] = True
    record["ended_at_utc"] = utc()
    record["duration_s"] = round(time.monotonic() - t0, 1)
    record["exit_code"] = code
    record["expected_files"] = {name: (run_dir / name).is_file() for name in args.expect}
    record["files_after_run"] = sorted(p.name for p in run_dir.iterdir())
    log_text = (run_dir / "editor-stdout.log").read_text(encoding="utf-8", errors="replace")
    record["shutdown_crash_after_exit_log"] = code != 0 and "LogExit: Exiting." in log_text
    exit_ok = code == 0 or (args.allow_shutdown_crash and record["shutdown_crash_after_exit_log"])
    record["allow_shutdown_crash"] = args.allow_shutdown_crash
    record["succeeded"] = exit_ok and not record["timed_out"] and all(record["expected_files"].values())
    (run_dir / "run.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("started_at_utc", "ended_at_utc", "duration_s", "exit_code", "timed_out",
                                             "shutdown_crash_after_exit_log", "expected_files", "succeeded")}))
    return 0 if record["succeeded"] else 1


if __name__ == "__main__":
    sys.exit(main())
