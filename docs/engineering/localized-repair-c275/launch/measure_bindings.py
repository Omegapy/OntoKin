"""Measure the bound identities of the C274 launch command against its admission record (C275 TASK-008).

    .venv/bin/python -I -B docs/engineering/localized-repair-c275/launch/measure_bindings.py \
        --admission docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json --out FILE

Run from the top of the executing checkout. The script makes no call to a model and starts no attempt. It
uses the launch command's own functions for reading only: `qualify_trial.bindings` with the configuration of
the Claude Code adapter, `qualify_trial.compare`, and `qualify_trial.ceiling_problems`. The adapter reads the
client's bytes and runs `claude --version`; nothing else of the client runs, except `claude auth status`,
whose output is reduced to `loggedIn` before anything is kept.

It adds four observations that the launch command does not make (REQ-003, DEC-006):
- the checkout's head and whether its tree is clean;
- the target of the client's link;
- the SHA-256 of the client's user settings file, whose content is not read into the output.
The access-boundary test of the preflight is not run here; the launch runs it.

The output replaces the home directory with `~` and the checkout root with `<checkout>`, and holds no account
name. Exit status 0 means no difference from the admission record; 1 means at least one difference.
Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
RUNNER = ROOT / "docs" / "engineering" / "localized-repair-c274" / "runner"
BOUND_KEYS = ("runner", "plan", "inputs", "tools", "checks", "interpreter", "model")


def scrub(value, root: Path = ROOT, home: str | None = None):
    """Replace host paths in every string of VALUE: the checkout root first, then the home directory."""
    home = home if home is not None else os.path.expanduser("~")
    if isinstance(value, dict):
        return {k: scrub(v, root, home) for k, v in value.items()}
    if isinstance(value, list):
        return [scrub(v, root, home) for v in value]
    if isinstance(value, str):
        text = value.replace(str(root), "<checkout>")
        if home and home != "/":
            text = text.replace(home, "~")
        return text
    return value


def sha256_file(path: Path) -> str | None:
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except FileNotFoundError:
        return None


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def checkout_state() -> dict:
    porcelain = git("status", "--porcelain")
    return {"head": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"),
            "branch": git("rev-parse", "--abbrev-ref", "HEAD"), "clean": porcelain == "",
            "changes": len(porcelain.splitlines()) if porcelain else 0}


def client_state(claude: Path | None, settings: Path) -> dict:
    """The client as found through the search path, its link's target, and its settings file's digest."""
    if claude is None:
        return {"found": False}
    link = Path(claude)
    target = link.resolve()
    state = {"found": True, "path": str(link), "isLink": link.is_symlink(), "target": str(target),
             "executableSha256": sha256_file(target),
             "userSettings": {"path": str(settings), "exists": settings.is_file(), "sha256": sha256_file(settings),
                              "note": "digest only; the content is not read into this record"}}
    try:
        auth = subprocess.run([str(link), "auth", "status"], capture_output=True, text=True, timeout=60)
        logged = json.loads(auth.stdout).get("loggedIn") if auth.returncode == 0 else None
    except (ValueError, OSError, subprocess.TimeoutExpired):
        logged = None
    state["auth"] = {"loggedIn": logged, "note": "only loggedIn is kept; the account's names are not recorded"}
    return state


def compare_bindings(admission: dict, measured: dict, compare) -> dict:
    """The launch command's own comparison for each bound key; a missing admitted key is a difference."""
    admitted = admission.get("bindings") or {}
    result = {}
    for key in BOUND_KEYS:
        if admitted.get(key) is None:
            result[key] = [f"the admission record has no {key}"]
        else:
            result[key] = compare(admitted[key], measured.get(key), key)
    return result


def measure(admission_path: Path, claude: Path | None = None, settings: Path | None = None) -> dict:
    sys.path.insert(0, str(RUNNER))
    import qualify_trial  # noqa: E402  (the launch command, imported for its reading functions)
    import limits  # noqa: E402
    from adapter import ClaudeCliProvider  # noqa: E402

    admission = json.loads(Path(admission_path).read_bytes())
    claude = claude or (Path(shutil.which("claude")) if shutil.which("claude") else None)
    settings = settings or Path(os.path.expanduser("~")) / ".claude" / "settings.json"
    configuration = None
    if claude is not None:
        work = Path(tempfile.mkdtemp(prefix="c275-measure-"))
        configuration = ClaudeCliProvider(claude, work).configuration()   # --version only; no model call
    measured = qualify_trial.bindings(configuration)
    differences = compare_bindings(admission, measured, qualify_trial.compare)
    blender = measured["tools"]["blender_python"]
    differences["blender executable"] = ([] if blender["executableSha256"] == blender["recordedExecutableSha256"]
                                         else ["the Blender executable differs from C273's dependency record"])
    authorization = (admission.get("authorization") or {}).get("measuredRun")
    differences["authorization and ceiling"] = (
        qualify_trial.ceiling_problems(authorization, limits.plan_in_force(), len(qualify_trial.schedule()))
        if authorization else ["no authorization of the measured run is recorded"])
    differences["decision"] = [] if admission.get("decision") == "admitted" else ["the admission record does not admit the run"]
    ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", admission.get("admittedRevision") or "", "HEAD"],
                              cwd=ROOT, capture_output=True).returncode == 0
    differences["admitted revision"] = [] if ancestor else ["the admitted revision is not an ancestor of the head"]
    checkout = checkout_state()
    differences["clean tree"] = [] if checkout["clean"] else ["the checkout has changes"]
    client = client_state(claude, settings)
    found = [problem for problems in differences.values() for problem in problems]
    return {"schema": "ontokin.c275.bindings-measurement/1",
            "measuredAtUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "admission": {"path": str(admission_path), "sha256": sha256_file(Path(admission_path))},
            "admittedRevision": admission.get("admittedRevision"),
            "checkout": checkout, "client": client, "measured": measured,
            "differences": differences, "differenceCount": len(found),
            "verdict": "no difference" if not found else "difference",
            "notMeasuredHere": ["the access-boundary test of the preflight (the launch command runs it)"],
            "modelCalls": 0}


def compare_measurements(before: dict, after: dict) -> list[str]:
    """Field by field: what changed between two measurements of this script (TASK-015)."""
    out = []

    def walk(a, b, where):
        if isinstance(a, dict) and isinstance(b, dict):
            for key in sorted(set(a) | set(b)):
                if key in ("measuredAtUtc",):
                    continue
                walk(a.get(key), b.get(key), f"{where}.{key}" if where else key)
        elif a != b:
            out.append(f"{where}: before {json.dumps(a)[:120]} after {json.dumps(b)[:120]}")
    for key in ("checkout", "client", "measured", "admittedRevision"):
        walk(before.get(key), after.get(key), key)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--admission", required=True)
    parser.add_argument("--out", required=True, help="a new file outside every checkout")
    parser.add_argument("--before", help="an earlier measurement of this script to compare with, field by field")
    args = parser.parse_args(argv)
    out = Path(args.out).resolve()
    if out.exists():
        print("refused: the output file must be new")
        return 2
    if out.is_relative_to(ROOT):
        print("refused: the output file must lie outside the checkout")
        return 2
    record = measure(Path(args.admission))
    if args.before:
        record["sinceBefore"] = compare_measurements(scrub(json.loads(Path(args.before).read_bytes())), scrub(record))
    record = scrub(record)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": record["verdict"], "differences": {k: v for k, v in record["differences"].items() if v},
                      "head": record["checkout"]["head"], "clean": record["checkout"]["clean"],
                      "client": {k: record["client"].get(k) for k in ("target", "executableSha256")},
                      "loggedIn": record["client"].get("auth", {}).get("loggedIn"),
                      "settingsSha256": record["client"].get("userSettings", {}).get("sha256"),
                      "sinceBefore": record.get("sinceBefore"), "out": scrub(str(out))}, indent=1))
    return 0 if record["verdict"] == "no difference" else 1


if __name__ == "__main__":
    raise SystemExit(main())
