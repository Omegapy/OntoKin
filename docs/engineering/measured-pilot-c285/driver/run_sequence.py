#!/usr/bin/env python3
"""The driver of C285's measured sequence (TASK-007; REQ-007, REQ-010, REQ-013; plan DEC-012 to DEC-014).

    .venv/bin/python -B docs/engineering/measured-pilot-c285/driver/run_sequence.py init --ledger LEDGER \
        --measured 60 --further-launches 6 --launch-check 4 --authorization "WORDS AND DATE OF THE OWNER'S DECISION"
    .venv/bin/python -B docs/engineering/measured-pilot-c285/driver/run_sequence.py launch-check --ledger LEDGER \
        --task LP-P2 --route ontokin --client KEPT --attempts-dir DIR --second-root DIR --records-dir DIR
    .venv/bin/python -B docs/engineering/measured-pilot-c285/driver/run_sequence.py run --ledger LEDGER \
        --client KEPT --attempts-dir DIR --second-root DIR --records-dir DIR --no-slot-after 2026-12-07T06:59:59Z \
        [--stop-file FILE] [--resume-decision "WORDS AND DATE OF THE OWNER'S DECISION"]
    .venv/bin/python -B docs/engineering/measured-pilot-c285/driver/run_sequence.py status --ledger LEDGER

``run`` starts the frozen runner (``route-comparison-c284/runner/run_attempt.py``) once for each slot of
``PILOT-PLAN.json``'s sequence, in its order, with ``--task``, ``--route``, ``--measured``, ``--client``,
``--output-dir`` and ``--second-copy`` and nothing else, each in a session of its own, and waits for it. It changes
nothing that the runner does, and it passes no limit: the runner applies the frozen limits of the task's kind.

Before the first launch and before a resumed one it verifies the SHA-256 of the plan's sequence as
``checks/freeze.py`` computes it (``add996e2…7c88``), requires a checkout with no tracked change, runs ``checks/freeze.py
check`` with the kept client first on the search path and requires that every difference is permitted and that the
platform is the only one, and takes the kept executable's SHA-256 (it must be the frozen client's). It writes each
launch to the ledger before it starts it, and completes the entry from the runner's exit status and the attempt's
record. Measured launches are numbered M01 onwards in the order of their launches.

It starts no further slot (DEC-014) after an attempt that ends as ``client_error`` or ``runner_error``; at a launch
that the runner refuses (exit status 2); when the runner ends without an attempt record (an interruption); when an
attempt's record lists a tool or a server besides its route's, or its second copy disagrees; at the ceiling of
launches; and at the stop file, at the time given by ``--no-slot-after`` or at a signal, each after the attempt in
progress has ended. It does not stop at ``time_limit``, ``tool_call_limit`` or ``ceiling_exceeded``. A refused launch
and a launch whose record ends as ``runner_error`` with no call of the model started no attempt; every other launch
whose client was started with the task did. A resume needs ``--resume-decision`` with the owner's words and starts at
the first slot that has not started; a launch found without an end on a resume is an interruption by the host and
stops the driver until the owner classifies it (``--unfinished-started yes|no`` with the decision). After the last
slot, and after any stop that follows a launch, it runs the freeze check again.

The ledger lies outside every checkout. Its list ``attempts`` holds one entry for each started attempt, with what the
frozen analysis reads (``id``, ``use``, ``output``, ``repetition``) and the slot's number, the scored variant, its kind,
the route, the times of the launch and of the end, the runner's exit status, the end and whether the second copy
agrees. Launches that started no attempt, stops, resumes and freeze checks are listed apart. The driver prints one
line for each launch (slot, identifier, task, route, end, success, counted tokens, seconds) and no content of an
attempt: the runner's own output goes to files beside the attempt directories.

Test mode (``--test``) follows a given sequence of practice cases (``--test-sequence``), refuses a scored variant,
starts the runner with ``--test-client`` in place of ``--measured``, and may be given a stand-in for the runner
(``--runner``), a stand-in for the freeze check (``--freeze-command``), the expected client SHA-256 of a stand-in
client and ``--allow-tracked-changes``. None of these options is accepted without ``--test``.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
C285 = HERE.parent
ROOT = C285.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
RUNNER = C284 / "runner/run_attempt.py"
FREEZE_PY = C284 / "checks/freeze.py"
PLAN = C284 / "PILOT-PLAN.json"
MANIFEST = C284 / "MANIFEST.json"
SEQUENCE_SHA256 = "add996e2dad777c3ddafcea6eed89ad1d5c675107a8a8e21dcd2d7765dcc7c88"
CLIENT_SHA256 = "5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f"
STOPPING_ENDS = ("client_error", "runner_error")
SCHEMA = "ontokin.c285.ledger/1"


class Refused(Exception):
    """The driver refuses to start (or to go on): nothing is launched."""


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def sequence_sha256(plan: dict) -> str:
    """As checks/freeze.py computes it: the JSON of the sequence with sorted keys."""
    return hashlib.sha256(json.dumps(plan["sequence"], sort_keys=True).encode()).hexdigest()


def outside(path: Path) -> bool:
    path = path.resolve()
    return not (ROOT == path or ROOT in path.parents)


def practice_tasks() -> set:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {t["id"] for t in manifest["tasks"] if t["set"] == "practice"}


def kind_of(task: str) -> str:
    """The kind of a practice case (launch check, test mode); a measured slot takes its kind from the plan."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return next(t["kind"] for t in manifest["tasks"] if t["id"] == task)


# -- the ledger ----------------------------------------------------------------------------------------------------
def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, ledger: dict) -> None:
    counts(ledger)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def counts(ledger: dict) -> dict:
    a = ledger["authorized"]
    measured = [l for l in ledger["launches"] if l["use"] == "measured"]
    check = [l for l in ledger["launches"] if l["use"] == "launch-check"]
    started = [l for l in measured if l.get("started") is True]
    c = {"measured_launches": len(measured), "measured_started": len(started),
         "measured_launches_without_attempt": sum(1 for l in measured if l.get("started") is False),
         "measured_launches_unresolved": sum(1 for l in measured if l.get("started") not in (True, False)),
         "ceiling_of_measured_launches": a["measured"] + a["further_launches"],
         "remaining_measured_launches": a["measured"] + a["further_launches"] - len(measured),
         "launch_check_launches": len(check), "remaining_launch_check": a["launch_check"] - len(check)}
    ledger["counts"] = c
    return c


def init(args) -> int:
    ledger = args.ledger.resolve()
    if ledger.exists():
        raise Refused("the ledger exists already")
    if not outside(ledger):
        raise Refused("the ledger must lie outside the checkout")
    record = {"schema": SCHEMA, "record": "C285 ledger of launches and attempts (DEC-013); apart from C284's ledger",
              "mode": "test" if args.test else "measured",
              "authorization": args.authorization,
              "authorized": {"measured": args.measured, "further_launches": args.further_launches,
                             "launch_check": args.launch_check},
              "rule_for_a_stop": "DEC-014: no further slot after client_error or runner_error, a refused launch, a runner "
                                 "that ends without a record, a tool or server besides the route's, a second copy that "
                                 "disagrees, the ceiling, the stop file, the time limit of the day or a signal; a resume "
                                 "needs the owner's recorded decision and starts at the first slot that has not started.",
              "sequence_sha256": SEQUENCE_SHA256, "created_utc": now(),
              "launches": [], "attempts": [], "launches_without_attempt": [], "started_without_records": [],
              "stops": [], "resumes": [], "freeze_checks": []}
    ledger.parent.mkdir(parents=True, exist_ok=True)
    save(ledger, record)
    print(json.dumps({"ledger": "created", "authorized": record["authorized"]}))
    return 0


# -- the checks before a launch -------------------------------------------------------------------------------------
def freeze_check(args, records: Path, label: str) -> dict:
    out = records / f"FREEZE-CHECK-{label}.json"
    if out.exists():
        raise Refused(f"the freeze check's record {out.name} exists already")
    kept_dir = str(Path(args.client).resolve().parent)
    env = {**os.environ, "PATH": kept_dir + os.pathsep + os.environ.get("PATH", "")}
    command = list(args.freeze_command) if args.freeze_command else [
        sys.executable, "-B", str(FREEZE_PY), "check", "--record", str(out)]
    if args.freeze_command:
        command += ["--record", str(out)]
    started = now()
    done = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True)
    result = json.loads(out.read_text(encoding="utf-8")) if out.is_file() else {}
    names = sorted({d["name"] for d in result.get("differences", [])})
    ok = (out.is_file() and result.get("files_frozen") == result.get("files_now")
          and (result.get("clean") or result.get("all_permitted")) and names in ([], ["platform"]))
    return {"label": label, "started_utc": started, "ended_utc": now(), "exit_status": done.returncode,
            "record": out.name, "record_sha256": sha256_file(out) if out.is_file() else None,
            "differences": names, "all_permitted": result.get("all_permitted"), "clean": result.get("clean"),
            "files_frozen": result.get("files_frozen"), "files_now": result.get("files_now"),
            "runner_admits_every_scored_variant": result.get("runner_admits_every_scored_variant"),
            "passes": bool(ok)}


def preflight(args, ledger: dict, records: Path, label: str) -> dict:
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    if sequence_sha256(plan) != SEQUENCE_SHA256:
        raise Refused("the sequence of the pilot plan does not have the frozen SHA-256")
    if not args.allow_tracked_changes:
        dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT,
                               capture_output=True, text=True).stdout.strip()
        if dirty:
            raise Refused("the checkout has tracked changes")
    client_sha = sha256_file(Path(args.client))
    if client_sha != (args.expect_client_sha256 or CLIENT_SHA256):
        raise Refused("the client executable is not the kept frozen client")
    check = freeze_check(args, records, label)
    check["client_sha256"] = client_sha
    ledger["freeze_checks"].append(check)
    if not check["passes"]:
        raise Refused("the freeze check names a difference that is not permitted, or one besides the platform")
    return plan


# -- one launch -----------------------------------------------------------------------------------------------------
STOP = {"signal": None}


def on_signal(signum, frame):  # noqa: ARG001
    STOP["signal"] = signal.Signals(signum).name


def launch(args, ledger_path: Path, ledger: dict, use: str, slot: dict | None, task: str, route: str,
           repetition: int | None) -> dict:
    """Start the runner once; write the launch first; complete it from the exit status and the record."""
    n = sum(1 for l in ledger["launches"] if l["use"] == use) + 1
    ident = (f"M{n:02d}" if use == "measured" else f"L{n:02d}")
    name = f"{ident}-{task}-{route}"
    out = Path(args.attempts_dir).resolve() / name
    copy = Path(args.second_root).resolve() / name
    for p in (out, copy):
        if p.exists() or not outside(p):
            raise Refused(f"{p.name}: the output and copy directories must be new and outside the checkout")
    measured_flag = "--measured" if (use == "measured" and not args.test) else "--test-client" if args.test else None
    command = [sys.executable, "-B", str(Path(args.runner).resolve()), "--task", task, "--route", route]
    if measured_flag:
        command.append(measured_flag)
    command += ["--client", str(Path(args.client).resolve()), "--output-dir", str(out), "--second-copy", str(copy)]
    entry = {"id": ident, "use": use, "slot": slot["n"] if slot else None, "task": task,
             "kind": slot["kind"] if slot else kind_of(task),
             "route": route, "repetition": repetition, "output": name, "second_copy": name,
             "launched_utc": now(), "ended_utc": None, "runner_exit": None, "started": None,
             "argv": [Path(c).name if c.startswith("/") else c for c in command]}
    ledger["launches"].append(entry)
    save(ledger_path, ledger)                                      # the launch is on record before it starts
    side = Path(args.attempts_dir).resolve()
    with open(side / f"{ident}.out", "wb") as so, open(side / f"{ident}.err", "wb") as se:
        proc = subprocess.Popen(command, cwd=ROOT, stdout=so, stderr=se, stdin=subprocess.DEVNULL,
                                start_new_session=True)
        while True:
            try:
                code = proc.wait()
                break
            except InterruptedError:
                continue
    entry["runner_exit"] = code
    entry["ended_utc"] = now()
    record = out / "ATTEMPT-RECORD.json"
    verdicts = out / "VERDICTS.json"
    entry["stop"] = None
    if code == 2:
        entry["started"] = False
        try:
            entry["refusal"] = json.loads((side / f"{ident}.err").read_text(encoding="utf-8").strip().splitlines()[-1])["refused"]
        except Exception:
            entry["refusal"] = "the runner refused (exit status 2)"
        entry["stop"] = "the runner refused the launch"
    elif record.is_file():
        r = json.loads(record.read_text(encoding="utf-8"))
        v = json.loads(verdicts.read_text(encoding="utf-8")) if verdicts.is_file() else {}
        entry.update({"end": r["end"], "model_called": r["model_called"], "seconds": r["seconds"],
                      "tool_calls": r["tool_calls"], "counted_tokens": r["usage"].get("counted_tokens"),
                      "successful": v.get("successful"), "client_version": r["client_version"],
                      "measured_flag_in_record": r["measured"],
                      "tools_other_than_the_routes": r.get("tools_other_than_the_routes", []),
                      "servers_other_than_the_routes": r.get("servers_other_than_the_routes", [])})
        entry["second_copy_agrees"] = agree(out, copy)
        if r["end"] == "runner_error" and not r["model_called"]:
            entry["started"] = False
            entry["stop"] = "runner_error before the model's first call: no attempt started"
        else:
            entry["started"] = True
            if r["end"] in STOPPING_ENDS:
                entry["stop"] = f"the attempt ended as {r['end']}"
            elif entry["tools_other_than_the_routes"] or entry["servers_other_than_the_routes"]:
                entry["stop"] = "the record lists a tool or a server besides the route's"
            elif not entry["second_copy_agrees"]:
                entry["stop"] = "the second copy disagrees"
    else:
        client_started = (out / "given.json").is_file() and (out / "stream.jsonl").is_file()
        entry["started"] = True if client_started else False
        entry["stop"] = "the runner ended without an attempt record (an interruption)"
        entry["second_copy_agrees"] = None
    keys = ("id", "use", "output", "repetition", "slot", "task", "kind", "route", "launched_utc", "ended_utc",
            "runner_exit", "end", "successful", "counted_tokens", "seconds", "second_copy_agrees")
    if entry["started"] is True and record.is_file():
        ledger["attempts"].append({k: entry.get(k) for k in keys})
    elif entry["started"] is True:
        ledger["started_without_records"].append({k: entry.get(k) for k in keys} | {
            "note": "Started (the client was launched with the task) and counts as unsuccessful; the frozen analysis "
                    "cannot read it (DEC-014). Put to the owner at once."})
    else:
        ledger["launches_without_attempt"].append({k: entry.get(k) for k in ("id", "use", "slot", "task", "route",
                                                                              "launched_utc", "ended_utc", "runner_exit")}
                                                  | {"reason": entry["stop"], "refusal": entry.get("refusal")})
    save(ledger_path, ledger)
    print(" ".join(str(x) for x in (
        f"slot={entry['slot'] if entry['slot'] is not None else '-'}", ident, task, route,
        f"end={entry.get('end', 'refused' if code == 2 else 'no-record')}", f"success={entry.get('successful')}",
        f"counted={entry.get('counted_tokens')}", f"s={entry.get('seconds')}")), flush=True)
    return entry


def agree(out: Path, copy: Path) -> bool:
    """File by file: the same relative paths and the same SHA-256 (links compared by their targets)."""
    def files(base: Path) -> dict:
        found = {}
        for p in base.rglob("*"):
            if p.is_symlink():
                found[p.relative_to(base).as_posix()] = "link:" + os.readlink(p)
            elif p.is_file():
                found[p.relative_to(base).as_posix()] = sha256_file(p)
        return found
    return copy.is_dir() and files(out) == files(copy)


# -- the sequence ---------------------------------------------------------------------------------------------------
def slot_state(ledger: dict, n: int) -> str:
    states = [l.get("started") for l in ledger["launches"] if l["use"] == "measured" and l["slot"] == n]
    if True in states:
        return "started"
    if None in states:
        return "unresolved"
    return "not started"


def stop(ledger_path: Path, ledger: dict, cause: str, evidence: str) -> None:
    ledger["stops"].append({"at_utc": now(), "cause": cause, "evidence": evidence, "owner_decision": None})
    save(ledger_path, ledger)
    print(json.dumps({"stopped": cause}), flush=True)


def run(args) -> int:
    ledger_path = args.ledger.resolve()
    ledger = load(ledger_path)
    if (ledger["mode"] == "test") != bool(args.test):
        raise Refused("the ledger's mode and the driver's mode differ")
    records = Path(args.records_dir).resolve()
    if not outside(records) or not outside(Path(args.attempts_dir)) or not outside(Path(args.second_root)):
        raise Refused("the records, attempts and second-copy directories must lie outside the checkout")
    for d in (records, Path(args.attempts_dir), Path(args.second_root)):
        d.mkdir(parents=True, exist_ok=True)
    if args.test:
        sequence = json.loads(Path(args.test_sequence).read_text(encoding="utf-8"))
        allowed = practice_tasks()
        if any(s["task"] not in allowed for s in sequence):
            raise Refused("test mode follows practice cases only; a scored variant is refused")
    measured = [l for l in ledger["launches"] if l["use"] == "measured"]
    unresolved = [l for l in measured if l.get("started") is None]
    if measured or ledger["stops"]:
        if not args.resume_decision:
            raise Refused("the sequence has launched before: a resume needs the owner's recorded decision (--resume-decision)")
        if unresolved:
            if args.unfinished_started not in ("yes", "no"):
                raise Refused("a launch has no end (an interruption by the host): the owner classifies it with --unfinished-started")
            for l in unresolved:
                l["started"] = args.unfinished_started == "yes"
                l["ended_utc"] = l.get("ended_utc") or "unknown (interrupted)"
                l["classified_by_the_owner"] = args.resume_decision
                target = "started_without_records" if l["started"] else "launches_without_attempt"
                ledger[target].append({k: l.get(k) for k in ("id", "use", "slot", "task", "route", "launched_utc")}
                                      | {"reason": "interrupted by the host; classified by the owner's decision"})
        for s in ledger["stops"]:
            if s["owner_decision"] is None:
                s["owner_decision"] = args.resume_decision
        ledger["resumes"].append({"at_utc": now(), "decision": args.resume_decision})
        save(ledger_path, ledger)
    label = f"BEFORE-{len(ledger['freeze_checks']) + 1:02d}"
    try:
        plan = preflight(args, ledger, records, label)
    finally:
        save(ledger_path, ledger)
    if not args.test:
        sequence = plan["sequence"]
    deadline = dt.datetime.strptime(args.no_slot_after, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, on_signal)
    launched = 0
    cause = None
    for slot in sequence:
        if slot_state(ledger, slot["n"]) == "started":
            continue
        c = counts(ledger)
        if c["remaining_measured_launches"] <= 0:
            cause = "the ceiling of launches"
            break
        if STOP["signal"]:
            cause = f"a signal ({STOP['signal']})"
            break
        if args.stop_file and Path(args.stop_file).exists():
            cause = "the stop file"
            break
        if dt.datetime.now(dt.timezone.utc) > deadline:
            cause = "the time after which no slot starts (--no-slot-after)"
            break
        entry = launch(args, ledger_path, ledger, "measured", slot, slot["task"], slot["route"], slot["repetition"])
        launched += 1
        if entry["stop"]:
            cause = entry["stop"]
            break
    remaining = [s["n"] for s in sequence if slot_state(ledger, s["n"]) != "started"]
    if cause:
        stop(ledger_path, ledger, cause, f"ledger entry {ledger['launches'][-1]['id'] if ledger['launches'] else '-'}; "
                                         f"slots not started: {remaining}")
    if launched:
        check = freeze_check(args, records, f"AFTER-{len(ledger['freeze_checks']) + 1:02d}")
        ledger["freeze_checks"].append(check)
        save(ledger_path, ledger)
    print(json.dumps({"launched": launched, "stopped": cause, "slots_not_started": remaining,
                      "counts": counts(ledger)}), flush=True)
    return 0 if not cause and not remaining else 3


def launch_check(args) -> int:
    ledger_path = args.ledger.resolve()
    ledger = load(ledger_path)
    if args.task not in practice_tasks():
        raise Refused("the launch check uses practice cases only")
    if counts(ledger)["remaining_launch_check"] <= 0:
        raise Refused("the practice allowance of the launch check is used up")
    if any(l["use"] == "measured" for l in ledger["launches"]):
        raise Refused("the launch check precedes the first measured launch")
    records = Path(args.records_dir).resolve()
    for d in (records, Path(args.attempts_dir), Path(args.second_root)):
        d.mkdir(parents=True, exist_ok=True)
    client_sha = sha256_file(Path(args.client))
    if client_sha != (args.expect_client_sha256 or CLIENT_SHA256):
        raise Refused("the client executable is not the kept frozen client")
    entry = launch(args, ledger_path, ledger, "launch-check", None, args.task, args.route, None)
    return 0 if entry.get("end") == "model_ended" else 1


def status(args) -> int:
    ledger = load(args.ledger.resolve())
    print(json.dumps({"counts": counts(ledger), "stops": [s["cause"] for s in ledger["stops"]],
                      "attempts": len(ledger["attempts"])}, indent=1))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "launch-check", "run", "status"):
        p = sub.add_parser(name)
        p.add_argument("--ledger", type=Path, required=True)
        p.add_argument("--test", action="store_true")
        if name == "init":
            p.add_argument("--measured", type=int, required=True)
            p.add_argument("--further-launches", type=int, required=True)
            p.add_argument("--launch-check", type=int, required=True)
            p.add_argument("--authorization", required=True)
        if name in ("launch-check", "run"):
            p.add_argument("--client", required=True)
            p.add_argument("--attempts-dir", required=True)
            p.add_argument("--second-root", required=True)
            p.add_argument("--records-dir", required=True)
            p.add_argument("--runner", default=str(RUNNER))
            p.add_argument("--expect-client-sha256")
        if name == "launch-check":
            p.add_argument("--task", required=True)
            p.add_argument("--route", choices=("ontokin", "blender"), required=True)
        if name == "run":
            p.add_argument("--no-slot-after", required=True, help="UTC, YYYY-MM-DDTHH:MM:SSZ")
            p.add_argument("--stop-file")
            p.add_argument("--resume-decision")
            p.add_argument("--unfinished-started", choices=("yes", "no"))
            p.add_argument("--plan", default=str(PLAN))
            p.add_argument("--test-sequence")
            p.add_argument("--freeze-command", nargs="+")
            p.add_argument("--allow-tracked-changes", action="store_true")
    args = parser.parse_args(argv)
    if not args.test:
        for option in ("test_sequence", "freeze_command", "expect_client_sha256"):
            if getattr(args, option, None):
                raise SystemExit(f"--{option.replace('_', '-')} is accepted only with --test")
        if getattr(args, "allow_tracked_changes", False) or getattr(args, "runner", str(RUNNER)) != str(RUNNER):
            raise SystemExit("--allow-tracked-changes and --runner are accepted only with --test")
        if getattr(args, "plan", str(PLAN)) != str(PLAN):
            raise SystemExit("--plan is accepted only with --test")
    elif args.command == "run" and not args.test_sequence:
        raise SystemExit("test mode needs --test-sequence")
    try:
        return {"init": init, "launch-check": launch_check, "run": run, "status": status}[args.command](args)
    except Refused as refusal:
        print(json.dumps({"refused": str(refusal)}), file=sys.stderr, flush=True)
        return 2


if __name__ == "__main__":
    sys.exit(main())
