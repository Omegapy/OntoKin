"""The Blender route's builds, confined (review 1, M1): a versioned addition beside C273's harness.

C273's `BlenderRoute` runs the thread's own Python inside Blender with an isolated environment but
no confinement of the file system or the network. `ConfinedBlenderRoute` runs the same command,
in the same isolated environment, under the macOS sandbox profile `blender.sb`: the build may read
only its closure, the Blender bundle and its own isolation directory, write only its output and
isolation directories, and reach no network. Every Blender build of a trial uses it: the start's,
each `build` and `submit`, and the collector's rebuilds. C273's harness is used unchanged; `build`
below is C273's `BlenderRoute.build` with the run replaced by the confined run, and its record
names the confined command.
"""
from __future__ import annotations

from pathlib import Path
import subprocess
import uuid

from common import c273_harness, sha256

PROFILE = Path(__file__).resolve().with_name("blender.sb")
SANDBOX = Path("/usr/bin/sandbox-exec")
route = c273_harness("route")
blender_env, staging = route.blender_env, route.staging


def bundle_of(blender: Path) -> Path:
    """The application bundle that holds the executable (…/Blender.app), or the executable's directory."""
    path = Path(blender).resolve()
    return next((p for p in path.parents if p.suffix == ".app"), path.parent)


def identity() -> dict:
    """What the confinement is: the profile's and the sandbox tool's SHA-256."""
    return {"profile": "docs/engineering/localized-repair-c274/runner/blender.sb", "profileSha256": sha256(PROFILE.read_bytes()),
            "sandboxExec": str(SANDBOX), "sandboxExecSha256": sha256(SANDBOX.read_bytes()),
            "reads": "the closure, the Blender bundle, the isolation directory, the output directory and the system's own files",
            "writes": "the output and isolation directories", "network": "none"}


def confined_command(blender: Path, script: Path, args, closure: Path, output: Path, isolation: Path) -> list[str]:
    params = {"CLOSURE": closure, "OUTPUT": output, "ISOLATION": isolation, "BUNDLE": bundle_of(blender)}
    argv = [str(SANDBOX), "-f", str(PROFILE)]
    for key, value in params.items():
        argv += ["-D", f"{key}={Path(value).resolve()}"]
    return argv + blender_env.command(blender, script, args)


class ConfinedBlenderRoute(route.BlenderRoute):
    def build(self, closure_dir: Path, output_dir: Path, scratch: Path):
        closure_dir, output_dir = Path(closure_dir).resolve(), Path(output_dir).resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        if any(output_dir.iterdir()):
            raise staging.HarnessError("the build's output directory must be new or empty")
        script = closure_dir / route.BUILD_SCRIPT
        isolation = Path(scratch).resolve() / f"isolation-{uuid.uuid4().hex[:12]}"
        args = ["--entry", route.ENTRY, "--out", str(output_dir)]
        started = staging.utc_now()
        try:
            if not Path(self.blender).is_file():
                raise FileNotFoundError(f"Blender executable not found: {self.blender}")
            env = blender_env.isolated_env(isolation)
            argv = confined_command(self.blender, script, args, closure_dir, output_dir, isolation)
            proc = subprocess.run(argv, cwd=str(closure_dir), env=env, stdin=subprocess.DEVNULL, capture_output=True,
                                  text=True, timeout=self.timeout, check=False)
            exit_status, stdout, stderr = proc.returncode, proc.stdout, proc.stderr
        except Exception as error:  # a timeout or a failure to start is a failed build, kept as such (as C273)
            exit_status, stdout, stderr = None, "", f"{type(error).__name__}: {error}"
        finished = staging.utc_now()
        status, artifacts, diagnostic, refusal, reason = staging.classify(exit_status, stdout, output_dir)
        refusal_lines, output_files = staging.observe_build(exit_status, stdout, output_dir)
        labels = {str(self.blender): blender_env.EXECUTABLE_LABEL, str(closure_dir): "<closure>",
                  str(output_dir): "<output>", str(isolation): "<isolation>", str(PROFILE): "<profile>",
                  str(bundle_of(self.blender)): "<bundle>"}
        argv = blender_env.labelled(confined_command(self.blender, script, args, closure_dir, output_dir, isolation), labels)
        return staging.BuildResult(status, exit_status, artifacts, diagnostic, refusal, reason, argv, started,
                                   finished, stdout.strip().splitlines()[-8:], stderr.strip().splitlines()[-8:],
                                   blender_env.describe_env(), refusal_lines, output_files)
