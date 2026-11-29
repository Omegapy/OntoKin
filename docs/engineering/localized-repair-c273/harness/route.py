"""The Blender route's build command as the harness runs it (contract section 3.2).

``BlenderRoute.build`` runs ``route/build.py`` of a closure with the recorded Blender executable
through ``blender_env``'s recipe, in the closure's own directory, and classifies the outcome with
``staging.classify``. The harness's records name machine paths only by labels. Standard library
only; it computes no expected value.
"""
from __future__ import annotations

from pathlib import Path
import uuid
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blender_env  # noqa: E402
import staging  # noqa: E402

BUILD_SCRIPT = "route/build.py"
ENTRY = "assembly.py"


class BlenderRoute:
    """The direct Blender/Python route's own build, run by explicit path in background mode."""

    name = "blender-python"

    def __init__(self, blender: Path | None = None, timeout: float = 600.0):
        self.blender = Path(blender or blender_env.default_blender()).resolve()
        self.timeout = timeout

    def build(self, closure_dir: Path, output_dir: Path, scratch: Path) -> staging.BuildResult:
        closure_dir, output_dir = Path(closure_dir).resolve(), Path(output_dir).resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        if any(output_dir.iterdir()):
            raise staging.HarnessError("the build's output directory must be new or empty")
        script = closure_dir / BUILD_SCRIPT
        isolation = Path(scratch).resolve() / f"isolation-{uuid.uuid4().hex[:12]}"
        args = ["--entry", ENTRY, "--out", str(output_dir)]
        started = staging.utc_now()
        try:
            proc = blender_env.run(self.blender, script, args, isolation, cwd=closure_dir, timeout=self.timeout)
            exit_status, stdout, stderr = proc.returncode, proc.stdout, proc.stderr
        except Exception as error:  # a timeout or a failure to start is a failed build, kept as such
            exit_status, stdout, stderr = None, "", f"{type(error).__name__}: {error}"
        finished = staging.utc_now()
        status, artifacts, diagnostic, refusal, reason = staging.classify(exit_status, stdout, output_dir)
        refusal_lines, output_files = staging.observe_build(exit_status, stdout, output_dir)
        labels = {str(self.blender): blender_env.EXECUTABLE_LABEL, str(closure_dir): "<closure>",
                  str(output_dir): "<output>", str(isolation): "<isolation>"}
        argv = blender_env.labelled(blender_env.command(self.blender, script, args), labels)
        return staging.BuildResult(status, exit_status, artifacts, diagnostic, refusal, reason, argv, started,
                                   finished, stdout.strip().splitlines()[-8:], stderr.strip().splitlines()[-8:],
                                   blender_env.describe_env(), refusal_lines, output_files)
