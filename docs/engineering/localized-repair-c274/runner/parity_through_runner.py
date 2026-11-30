"""The OntoKin route's parity controls taken through the integrated runner (TASK-035, REQ-026).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/parity_through_runner.py --out NEW_DIR

Each variant of `checks/ontokin_parity_controls.py` becomes one attempt of the runner on the real
Agent/0.2 service: the fake provider inspects the accepted program to learn its revision, then
submits the variant's exact patches through `edit`, then ends. The checks' `run_controls` judges
each record and asserts the variant's fault code. P-B2, a starting state without its pin, cannot
come from a thread (no tool creates a program); it keeps the checks' own service path. These are
tests of the runner, never attempts.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import finalize  # noqa: E402
import limits  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402


def producer(out: Path, collector, parity):
    (out / "service-material").mkdir(parents=True, exist_ok=True)
    default = parity.default_produce(out / "service-material")

    def produce(variant: dict, attempt_dir: Path):
        if variant["name"] == "P-B2":
            return default(variant, attempt_dir)
        patches = variant["toolCalls"][0]["arguments"]["patches"]

        def edit(messages):
            inspected = json.loads(scripts.results(messages)[-1]["text"])
            return {"blocks": [scripts.call(2, "edit", {"expected_program_revision": inspected["accepted_program_revision"],
                                                        "patches": patches})]}
        script = [{"blocks": [scripts.call(1, "inspect", {"selector": {"path": "first"}, "fields": ["identity"], "limit": 1})]},
                  edit, scripts.text("done")]
        spec = attempt.AttemptSpec("ontokin", "V1", 1, attempt_dir, FakeProvider(script), limits.load_plan(),
                                   {"revision": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"),
                                    "clean": git("status", "--porcelain") == ""}, {}, collector=collector)
        attempt.run_attempt(spec)
        return attempt_dir
    return produce


def git(*args):
    import subprocess
    return subprocess.run(["git", *args], cwd=common.ROOT, capture_output=True, text=True).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    parity = common.load("c274_checks_parity", common.SCOPE / "checks" / "ontokin_parity_controls.py", common.SCOPE / "checks")
    c272_rebuild = common.load("c272_rebuild", common.C272 / "rebuild.py")
    prepared = c272_rebuild.prepare(out / "ontokin-rebuild-env", git("rev-parse", "HEAD"))
    collector = finalize.Collector(prepared, out / "ontokin-rebuild-env")
    result = parity.run_controls(out / "controls", common.ROOT, produce=producer(out, collector, parity))
    result["producer"] = "runner/parity_through_runner.py: each variant is one attempt of the integrated runner (P-B2 excepted)"
    (out / "results.json").write_text(json.dumps(parity.portable(result, out), indent=1, default=str))
    print(json.dumps([{k: r[k] for k in ("id", "kind", "passed")} for r in result["controls"]], indent=1))
    return 0 if result["allPassed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
