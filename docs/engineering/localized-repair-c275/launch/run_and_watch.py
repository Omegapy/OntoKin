"""Run the unchanged C274 launch command as a child process and apply C275's halt rule (TASK-008, DEC-007).

    .venv/bin/python -I -B docs/engineering/localized-repair-c275/launch/run_and_watch.py \
        --console FILE --halt-record FILE -- COMMAND...

COMMAND is the launch command exactly as it is to run, for instance
`.venv/bin/python -I -B docs/engineering/localized-repair-c274/runner/qualify_trial.py run --admission
docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json --provider cli --out ../../OntoKin-local/c275/measured/run-1`.
The wrapper passes it to the operating system unchanged, copies everything the child prints (standard output
and standard error together) to FILE and to its own standard output, and applies one rule without any model:

    When two attempts in a row have ended with the terminal cause `incident`, send the child one interrupt
    (SIGINT) and write the halt record, which names the two attempts and the kinds of their incidents.

It halts for nothing else, and never because of an outcome on a case. It sends at most one interrupt. The kinds
of the two incidents are read from the two finished attempts' terminal entries, opened read-only, through the
run's `run-state.json`, when the run directory is given with `--run-dir`; otherwise the record says that they
were not read. The wrapper writes nothing into the run directory or into any checkout. It exits with the
child's exit status. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys

LINE = re.compile(r"^\s*(?P<n>\d+)/(?P<of>\d+)\s+(?P<route>\S+)\s+(?P<case>\S+)\s+rep\s+(?P<rep>\d+):\s+(?P<cause>\S+)\s*$")
HALT_AFTER = 2


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def parse(line: str) -> dict | None:
    """One finished attempt's console line of the launch command, or None for any other line."""
    m = LINE.match(line)
    if not m:
        return None
    return {"n": int(m["n"]), "of": int(m["of"]), "routeId": m["route"], "caseId": m["case"],
            "repetition": int(m["rep"]), "cause": m["cause"]}


class HaltRule:
    """Counts the finished attempts that ended with `incident` one after another."""

    def __init__(self, after: int = HALT_AFTER):
        self.after, self.run, self.fired = after, [], False

    def feed(self, finished: dict) -> bool:
        """True exactly once: when the rule fires on this finished attempt."""
        if finished["cause"] == "incident":
            self.run.append(finished)
        else:
            self.run = []
        if not self.fired and len(self.run) >= self.after:
            self.fired = True
            return True
        return False


def incident_kinds(run_dir: Path | None, attempts: list[dict]) -> list[dict]:
    """The kind and detail of each attempt's incident, from its terminal entry, read-only."""
    if run_dir is None:
        return [{"n": a["n"], "read": False, "reason": "no run directory given"} for a in attempts]
    try:
        with open(run_dir / "run-state.json", "rb") as f:
            slots = {s["n"]: s for s in json.load(f)["slots"]}
    except (OSError, ValueError, KeyError) as exc:
        return [{"n": a["n"], "read": False, "reason": f"run-state.json not read: {exc.__class__.__name__}"} for a in attempts]
    found = []
    for a in attempts:
        opaque = (slots.get(a["n"]) or {}).get("opaqueId")
        entry = {"n": a["n"], "opaqueId": opaque, "read": False}
        try:
            with open(run_dir / "attempts" / opaque / "attempt.jsonl", "rb") as f:
                for raw in f:
                    item = json.loads(raw)
                    if item.get("kind") == "terminal":
                        body = item.get("body") or {}
                        entry.update({"read": True, "cause": body.get("cause"), "incidentKind": body.get("incidentKind"),
                                      "incident": body.get("incident")})
        except (OSError, ValueError, TypeError) as exc:
            entry["reason"] = f"terminal entry not read: {exc.__class__.__name__}"
        found.append(entry)
    return found


def watch(command: list[str], console: Path, halt_record: Path, run_dir: Path | None = None,
          echo=sys.stdout) -> int:
    rule = HaltRule()
    started = now()
    child = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    finished = []
    halted = None
    with open(console, "ab") as log:
        log.write(f"# run_and_watch {started}: child {child.pid}\n".encode())
        log.flush()
        for raw in child.stdout:
            log.write(raw)
            log.flush()
            text = raw.decode("utf-8", "replace")
            echo.write(text)
            echo.flush()
            item = parse(text)
            if item is None:
                continue
            finished.append(item)
            if rule.feed(item):
                os.kill(child.pid, signal.SIGINT)
                halted = {"at": now(), "signal": "SIGINT", "childPid": child.pid,
                          "rule": "two attempts in a row ended with the terminal cause incident",
                          "attempts": list(rule.run[-HALT_AFTER:])}
                log.write(f"# run_and_watch {halted['at']}: halt rule fired; SIGINT sent once\n".encode())
                log.flush()
        child.stdout.close()
        status = child.wait()
        log.write(f"# run_and_watch {now()}: child exited {status}\n".encode())
    record = {"schema": "ontokin.c275.watch-record/1", "command": command, "startedUtc": started, "endedUtc": now(),
              "childExit": status, "finishedAttempts": len(finished),
              "causes": {c: sum(1 for f in finished if f["cause"] == c) for c in sorted({f["cause"] for f in finished})},
              "halted": halted is not None}
    if halted is not None:
        halted["incidents"] = incident_kinds(run_dir, halted["attempts"])
        record["halt"] = halted
    halt_record.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return status


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--" not in argv:
        print("usage: run_and_watch.py --console FILE --halt-record FILE [--run-dir DIR] -- COMMAND...")
        return 2
    split = argv.index("--")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--console", required=True)
    parser.add_argument("--halt-record", required=True)
    parser.add_argument("--run-dir")
    args = parser.parse_args(argv[:split])
    command = argv[split + 1:]
    if not command:
        print("refused: no command after --")
        return 2
    console, record = Path(args.console), Path(args.halt_record)
    for path in (console, record):
        if path.exists():
            print(f"refused: {path.name} must be new")
            return 2
    return watch(command, console, record, Path(args.run_dir).resolve() if args.run_dir else None)


if __name__ == "__main__":
    raise SystemExit(main())
