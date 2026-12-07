#!/usr/bin/env python3
"""The sequence script of C286's attempts (TASK-016; REQ-012; plan DEC-010 to DEC-013).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/runner/run_sequence.py init --ledger LEDGER
    .venv/bin/python -B docs/engineering/authoring-repair-c286/runner/run_sequence.py run --ledger LEDGER \
        --use development|after --client KEPT --attempts-dir DIR --second-root DIR --records-dir DIR \
        --no-slot-after 2026-12-08T06:59:59Z [--only TASK ...] [--candidate CANDIDATE.json] [--second] \
        [--stop-file FILE] [--resume-decision "WORDS AND DATE OF THE OWNER'S DECISION"]
    .venv/bin/python -B docs/engineering/authoring-repair-c286/runner/run_sequence.py status --ledger LEDGER

A copy of C285's ``driver/run_sequence.py`` (which keeps its bytes), changed where its record
(``evidence/RUNNER-TESTS.json``, ``differences``) names a difference. It starts nothing without the owner's
authorization: ``init`` and ``run`` read the authorized numbers and the ceiling from the committed record
``evidence/AUTHORIZATION.json`` (TASK-017), which must be in the checkout's HEAD with no change, and refuse without it.

``run --use development`` starts the scope's runner (``runner/run_attempt.py``) once for each of C284's ten practice
cases, in the manifest's order (DEC-012), or for the cases given with ``--only`` (the further development attempts
that check a repair); its attempts are numbered D01 onwards. ``run --use after`` follows C284's pilot plan for the
OntoKin route, which C285 ran: three rounds over the ten spent variants in the manifest's order (DEC-011), numbered
A01 to A30, each on the fixed candidate (``--candidate``, CANDIDATE.json, whose interface code identity the runner
checks); ``--second`` marks a second after-measurement (B01 to B30), which the authorization allows only after a
missed exit measure. Each launch passes ``--task``, ``--route ontokin``, ``--use``, ``--client``, ``--output-dir``
and ``--second-copy`` (and ``--candidate`` for ``after``) and nothing else; the runner applies the limits of the
case's kind.

Before the first launch and before a resumed one it requires a checkout with no tracked change and the kept client
executable's SHA-256 named by the authorization. It writes each launch to the ledger before it starts it, and
completes the entry from the runner's exit status and the attempt's record. It starts no further launch (DEC-011)
after an attempt that ends as ``client_error`` or ``runner_error``; at a launch that the runner refuses (exit status
2); when the runner ends without an attempt record (an interruption); when an attempt's record lists a tool or a
server besides the route's, or its second copy disagrees; when the authorized number of the use is reached; when the
further launches (for a launch that started no attempt) are used up; when the counted tokens of every started attempt
of the scope reach the authorized ceiling; and at the stop file, at the time given by ``--no-slot-after`` or at a
signal, each after the attempt in progress has ended. It does not stop at ``time_limit``, ``tool_call_limit`` or
``ceiling_exceeded``. A refused launch and a launch whose record ends as ``runner_error`` with no call of the model
started no attempt; every other launch whose client was started with the task did, and none is run again. A resume
needs ``--resume-decision`` with the owner's words and starts at the first slot that has not started.

The ledger lies outside every checkout. Its list ``attempts`` holds one entry for each started attempt, with what the
analysis reads (``id``, ``use``, ``output``, ``repetition``) and the slot's number, the case, its kind, the times, the
runner's exit status, the end, the counted tokens and whether the second copy agrees. The driver prints one line for
each launch and no content of an attempt.

Test mode (``--test``) may be given a stand-in for the runner (``--runner``), another authorization record
(``--authorization-record``), the expected client SHA-256 of a stand-in client and ``--allow-tracked-changes``. None of
these options is accepted without ``--test``.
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
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
RUNNER = HERE / "run_attempt.py"
PLAN = C284 / "PILOT-PLAN.json"
MANIFEST = C284 / "MANIFEST.json"
AUTHORIZATION = SCOPE / "evidence/AUTHORIZATION.json"
STOPPING_ENDS = ("client_error", "runner_error")
SCHEMA = "ontokin.c286.ledger/1"
PREFIX = {"development": "D", "after": "A", "second": "B"}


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


def authorization(path: Path, test: bool) -> dict:
    """The owner's authorization (TASK-017): the committed record, unchanged in the checkout, or refused."""
    if not path.is_file():
        raise Refused("no authorization record: nothing starts without the owner's recorded authorization")
    record = json.loads(path.read_text(encoding="utf-8"))
    if not test:
        relative = path.resolve().relative_to(ROOT).as_posix()
        committed = subprocess.run(["git", "show", f"HEAD:{relative}"], cwd=ROOT, capture_output=True)
        if committed.returncode != 0 or committed.stdout != path.read_bytes():
            raise Refused("the authorization record is not committed as it stands")
    if record.get("authorized") is not True:
        raise Refused("the owner's record authorizes no attempt")
    for key in ("model", "effort", "client_version", "client_sha256", "development_attempts", "after_attempts",
                "second_after_attempts", "further_launches", "ceiling_counted_tokens"):
        if key not in record:
            raise Refused(f"the authorization record names no {key}")
    return record


def sequence(use: str, only: list | None) -> list[dict]:
    """The slots of a use: the practice cases once (or those given), or C284's pilot order for the OntoKin route."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if use == "development":
        practice = [t for t in manifest["tasks"] if t["set"] == "practice"]
        if only:
            unknown = [t for t in only if t not in {p["id"] for p in practice}]
            if unknown:
                raise Refused(f"a development attempt runs practice cases only: {unknown}")
            practice = [next(p for p in practice if p["id"] == t) for t in only]
        return [{"n": i + 1, "task": t["id"], "kind": t["kind"], "route": "ontokin", "repetition": None}
                for i, t in enumerate(practice)]
    if only:
        raise Refused("--only is for development attempts")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    slots = [s for s in plan["sequence"] if s["route"] == "ontokin"]
    return [{"n": i + 1, "task": s["task"], "kind": s["kind"], "route": "ontokin", "repetition": s["repetition"]}
            for i, s in enumerate(slots)]


def outside(path: Path) -> bool:
    path = path.resolve()
    return not (ROOT == path or ROOT in path.parents)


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
    allowed = {"development": a["development_attempts"], "after": a["after_attempts"],
               "second": a["second_after_attempts"]}
    c = {}
    for use, number in allowed.items():
        started = [l for l in ledger["launches"] if l["use"] == use and l.get("started") is True]
        c[f"{use}_started"] = len(started)
        c[f"{use}_remaining"] = number - len(started)
    without = [l for l in ledger["launches"] if l.get("started") is False]
    c["launches"] = len(ledger["launches"])
    c["launches_without_attempt"] = len(without)
    c["launches_unresolved"] = sum(1 for l in ledger["launches"] if l.get("started") not in (True, False))
    c["further_launches_remaining"] = a["further_launches"] - len(without)
    counted = [l.get("counted_tokens") for l in ledger["launches"] if l.get("started") is True]
    c["counted_tokens"] = sum(int(n or 0) for n in counted)
    c["counted_tokens_unreported"] = sum(1 for n in counted if n is None)
    c["ceiling_counted_tokens"] = a["ceiling_counted_tokens"]
    c["counted_tokens_remaining"] = a["ceiling_counted_tokens"] - c["counted_tokens"]
    ledger["counts"] = c
    return c


def init(args) -> int:
    ledger = args.ledger.resolve()
    if ledger.exists():
        raise Refused("the ledger exists already")
    if not outside(ledger):
        raise Refused("the ledger must lie outside the checkout")
    owner = authorization(Path(args.authorization_record), args.test)
    record = {"schema": SCHEMA, "record": "C286 ledger of launches and attempts (DEC-011); apart from C284's and C285's",
              "mode": "test" if args.test else "attempts",
              "authorization": {k: owner.get(k) for k in ("decided_utc", "record", "owner_words")},
              "authorized": {k: owner[k] for k in ("model", "effort", "client_version", "client_sha256",
                                                   "development_attempts", "after_attempts", "second_after_attempts",
                                                   "further_launches", "ceiling_counted_tokens")},
              "rule_for_a_stop": "DEC-011: no further launch after client_error or runner_error, a refused launch, a "
                                 "runner that ends without a record, a tool or server besides the route's, a second copy "
                                 "that disagrees, the authorized number of the use, the further launches used up, the "
                                 "ceiling of counted tokens, the stop file, the time limit of the day or a signal; a "
                                 "resume needs the owner's recorded decision and starts at the first slot that has not "
                                 "started; no started attempt runs again.",
              "created_utc": now(),
              "launches": [], "attempts": [], "launches_without_attempt": [], "started_without_records": [],
              "stops": [], "resumes": [], "preflights": []}
    ledger.parent.mkdir(parents=True, exist_ok=True)
    save(ledger, record)
    print(json.dumps({"ledger": "created", "authorized": record["authorized"]}))
    return 0


# -- the checks before a launch -------------------------------------------------------------------------------------
def preflight(args, ledger: dict, label: str) -> None:
    owner = authorization(Path(args.authorization_record), args.test)
    if owner["client_sha256"] != ledger["authorized"]["client_sha256"]:
        raise Refused("the authorization record differs from the one the ledger was created with")
    dirty = "" if args.allow_tracked_changes else subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    client_sha = sha256_file(Path(args.client))
    expected = args.expect_client_sha256 or owner["client_sha256"]
    check = {"label": label, "at_utc": now(), "tracked_changes": bool(dirty), "client_sha256": client_sha,
             "client_is_the_authorized": client_sha == expected,
             "candidate": str(Path(args.candidate).name) if args.candidate else None}
    ledger["preflights"].append(check)
    if dirty:
        raise Refused("the checkout has tracked changes")
    if client_sha != expected:
        raise Refused("the client executable is not the kept client that the authorization names")
    if args.use in ("after", "second") and not (args.candidate and Path(args.candidate).is_file()):
        raise Refused("the after-measurement runs on the fixed candidate: its record (--candidate) is missing")


# -- one launch -----------------------------------------------------------------------------------------------------
STOP = {"signal": None}


def on_signal(signum, frame):  # noqa: ARG001
    STOP["signal"] = signal.Signals(signum).name


def launch(args, ledger_path: Path, ledger: dict, use: str, slot: dict | None, task: str, route: str,
           repetition: int | None) -> dict:
    """Start the runner once; write the launch first; complete it from the exit status and the record."""
    n = sum(1 for l in ledger["launches"] if l["use"] == use) + 1
    ident = f"{PREFIX[use]}{n:02d}"
    name = f"{ident}-{task}-{route}"
    out = Path(args.attempts_dir).resolve() / name
    copy = Path(args.second_root).resolve() / name
    for p in (out, copy):
        if p.exists() or not outside(p):
            raise Refused(f"{p.name}: the output and copy directories must be new and outside the checkout")
    command = [sys.executable, "-B", str(Path(args.runner).resolve()), "--task", task, "--route", route,
               "--use", "development" if use == "development" else "after"]
    if args.test:
        command.append("--test-client")
    if use in ("after", "second"):
        command += ["--candidate", str(Path(args.candidate).resolve())]
    command += ["--client", str(Path(args.client).resolve()), "--output-dir", str(out), "--second-copy", str(copy)]
    entry = {"id": ident, "use": use, "slot": slot["n"] if slot else None, "task": task, "kind": slot["kind"],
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
                      "use_in_record": r.get("use"),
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
def slot_state(ledger: dict, use: str, n: int, task: str) -> str:
    states = [l.get("started") for l in ledger["launches"] if l["use"] == use and l["slot"] == n and l["task"] == task]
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
    use = "second" if args.second else args.use
    if args.second and args.use != "after":
        raise Refused("--second is a second after-measurement")
    if use == "second" and not any(l["use"] == "after" and l.get("started") for l in ledger["launches"]):
        raise Refused("a second after-measurement follows a first one")
    records = Path(args.records_dir).resolve()
    if not outside(records) or not outside(Path(args.attempts_dir)) or not outside(Path(args.second_root)):
        raise Refused("the records, attempts and second-copy directories must lie outside the checkout")
    for d in (records, Path(args.attempts_dir), Path(args.second_root)):
        d.mkdir(parents=True, exist_ok=True)
    slots = sequence(args.use, args.only)
    if args.use == "development" and args.only:
        offset = max([l["slot"] for l in ledger["launches"] if l["use"] == "development"] + [0])
        slots = [{**s, "n": offset + s["n"]} for s in slots]       # further development attempts: new slots
    mine = [l for l in ledger["launches"] if l["use"] == use]
    unresolved = [l for l in ledger["launches"] if l.get("started") is None]
    if (mine and not (args.use == "development" and args.only)) or ledger["stops"] or unresolved:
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
        for st in ledger["stops"]:
            if st["owner_decision"] is None:
                st["owner_decision"] = args.resume_decision
        ledger["resumes"].append({"at_utc": now(), "decision": args.resume_decision, "use": use})
        save(ledger_path, ledger)
    try:
        preflight(args, ledger, f"{use}-{len(ledger['preflights']) + 1:02d}")
    finally:
        save(ledger_path, ledger)
    deadline = dt.datetime.strptime(args.no_slot_after, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, on_signal)
    launched = 0
    cause = None
    for slot in slots:
        if slot_state(ledger, use, slot["n"], slot["task"]) == "started":
            continue
        c = counts(ledger)
        if c[f"{use}_remaining"] <= 0:
            cause = f"the authorized number of {use} attempts"
            break
        if c["further_launches_remaining"] < 0:  # each launch that started no attempt uses one (DEC-010)
            cause = "the further launches are used up"
            break
        if c["counted_tokens_remaining"] <= 0:
            cause = "the ceiling of counted tokens"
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
        entry = launch(args, ledger_path, ledger, use, slot, slot["task"], slot["route"], slot["repetition"])
        launched += 1
        if entry["stop"]:
            cause = entry["stop"]
            break
    remaining = [s["n"] for s in slots if slot_state(ledger, use, s["n"], s["task"]) != "started"]
    if cause:
        stop(ledger_path, ledger, cause, f"ledger entry {ledger['launches'][-1]['id'] if ledger['launches'] else '-'}; "
                                         f"slots not started: {remaining}")
    print(json.dumps({"use": use, "launched": launched, "stopped": cause, "slots_not_started": remaining,
                      "counts": counts(ledger)}), flush=True)
    return 0 if not cause and not remaining else 3


def status(args) -> int:
    ledger = load(args.ledger.resolve())
    print(json.dumps({"counts": counts(ledger), "stops": [st["cause"] for st in ledger["stops"]],
                      "attempts": len(ledger["attempts"])}, indent=1))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "run", "status"):
        p = sub.add_parser(name)
        p.add_argument("--ledger", type=Path, required=True)
        p.add_argument("--test", action="store_true")
        p.add_argument("--authorization-record", default=str(AUTHORIZATION))
        if name == "run":
            p.add_argument("--use", choices=("development", "after"), required=True)
            p.add_argument("--second", action="store_true", help="a second after-measurement (after a missed exit measure)")
            p.add_argument("--only", nargs="+", help="further development attempts: these practice cases")
            p.add_argument("--candidate", help="the fixed candidate's record (CANDIDATE.json), for --use after")
            p.add_argument("--client", required=True)
            p.add_argument("--attempts-dir", required=True)
            p.add_argument("--second-root", required=True)
            p.add_argument("--records-dir", required=True)
            p.add_argument("--runner", default=str(RUNNER))
            p.add_argument("--expect-client-sha256")
            p.add_argument("--no-slot-after", required=True, help="UTC, YYYY-MM-DDTHH:MM:SSZ")
            p.add_argument("--stop-file")
            p.add_argument("--resume-decision")
            p.add_argument("--unfinished-started", choices=("yes", "no"))
            p.add_argument("--allow-tracked-changes", action="store_true")
    args = parser.parse_args(argv)
    if not args.test:
        if getattr(args, "expect_client_sha256", None):
            raise SystemExit("--expect-client-sha256 is accepted only with --test")
        if getattr(args, "allow_tracked_changes", False) or getattr(args, "runner", str(RUNNER)) != str(RUNNER):
            raise SystemExit("--allow-tracked-changes and --runner are accepted only with --test")
        if args.authorization_record != str(AUTHORIZATION):
            raise SystemExit("--authorization-record is accepted only with --test")
    try:
        return {"init": init, "run": run, "status": status}[args.command](args)
    except Refused as refusal:
        print(json.dumps({"refused": str(refusal)}), file=sys.stderr, flush=True)
        return 2


if __name__ == "__main__":
    sys.exit(main())
