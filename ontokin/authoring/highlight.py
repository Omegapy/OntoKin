"""The highlight-line view: a host diagnostic of surface quality (C279, DEC-014; the interface's specification,
section "The highlight-line diagnostic").

It renders the stored GLB of an accepted revision, obtained through the service like every preview, with
the pinned Blender in a second committed studio. Every material is replaced, for this view only, by one
polished metal. The world is a regular pattern of bright and dark bands, so that each smooth region shows
evenly running reflected lines, and an unintended wave or kink shows as a disturbance in them. It is a host
command, not an operation of the adapter: the tool list does not change, its images are not artifacts of
the interface (the adapter cannot resolve them), and the model does not receive them. It takes no script,
path or renderer argument from a client, and it registers nothing for a failed, cancelled or timed-out
render. Standard library only.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

from .handles import sha256
from .preview import RenderFailure, SCRIPT, isolated_environment, png_size, with_text_chunk
from .preview_settings import HIGHLIGHT_SETTINGS, RENDERER, settings_sha256


class HighlightRenderer:
    """Renders the highlight-line view of one accepted revision into a host directory."""

    def __init__(self, executable: Path, directory: Path, *, render_timeout: float = 300.0,
                 expected_sha256: str = RENDERER["executable_sha256"], fault: str | None = None):
        self.executable = Path(executable)
        self.directory = Path(directory)
        self.render_timeout = render_timeout
        self.expected_sha256 = expected_sha256
        self.fault = fault  # "abort" only, for the executed failure cases

    def _check_executable(self):
        if not self.executable.is_file():
            raise RenderFailure("executable", f"The renderer {self.executable.name} is missing.")
        if sha256(self.executable.read_bytes()) != self.expected_sha256:
            raise RenderFailure("executable", "The renderer's SHA-256 differs from the pinned Blender 5.2.5; nothing was rendered.")

    def index(self) -> list[dict]:
        path = self.directory / "index.jsonl"
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def state(self, entry: dict, accepted: str | None) -> str:
        """A view is current only for the accepted revision and the committed settings; later it is stale."""
        current = entry["revision"] == accepted and entry["settings_sha256"] == settings_sha256(HIGHLIGHT_SETTINGS)
        return "current" if current else "stale"

    def render(self, interface, revision: str, framing: dict | None = None) -> dict:
        """Render the view of ``revision``; ``framing`` is a stored framing to keep for a comparable pair."""
        self._check_executable()
        if revision != interface.accepted() and not interface.service._store.source_accepted_once(
                interface.project, revision):
            raise RenderFailure("revision", f"{revision} has never been accepted; only accepted revisions are viewed.")
        glb, _ = interface.glb_bytes(revision, timeout=min(150.0, self.render_timeout))
        glb_digest = sha256(glb)
        self.directory.mkdir(parents=True, exist_ok=True)
        work = Path(tempfile.mkdtemp(prefix="highlight-", dir=self.directory))
        try:
            (work / "out").mkdir()
            (work / "scene.glb").write_bytes(glb)
            job = {"glb": str(work / "scene.glb"), "output_dir": str(work / "out"), "settings": HIGHLIGHT_SETTINGS,
                   "framing": framing, "revision_label": revision.split(":", 1)[1][:12], "session_code": None,
                   "fault": self.fault}
            (work / "job.json").write_text(json.dumps(job), encoding="utf-8")
            command = [str(self.executable), *RENDERER["flags"], "--python", str(SCRIPT), "--", str(work / "job.json")]
            started = time.monotonic()
            with (work / "blender.log").open("wb") as log:
                process = subprocess.Popen(command, cwd=str(work), env=isolated_environment(work / "isolation"),
                                           stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
                try:
                    code = process.wait(self.render_timeout)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(10)
                    raise RenderFailure("timeout", f"The render passed its time limit of {self.render_timeout:g} s and was stopped.")
            if code != 0:
                tail = (work / "blender.log").read_text(encoding="utf-8", errors="replace").strip().splitlines()[-1:]
                raise RenderFailure("blender_exit", f"Blender ended with status {code}: {' '.join(tail)[:300]}")
            out = work / "out"
            record = json.loads((out / ".record.partial.json").read_text(encoding="utf-8"))
            large = (out / ".sheet-large.partial.png").read_bytes()
            if png_size(large) != tuple(HIGHLIGHT_SETTINGS["large_pixels"]):
                raise RenderFailure("output", "The rendered sheet does not have the declared pixel size.")
            camera = record["framing"]
            binding = {"view": "highlight-line", "revision": revision, "glb_sha256": "sha256:" + glb_digest,
                       "camera": camera, "pattern": HIGHLIGHT_SETTINGS["highlight"],
                       "renderer": {"name": "Blender", "version": record["blender_version"],
                                    "executable_sha256": "sha256:" + self.expected_sha256},
                       "settings_sha256": settings_sha256(HIGHLIGHT_SETTINGS)}
            large = with_text_chunk(large, "ontokin-highlight", json.dumps(binding, sort_keys=True, ensure_ascii=True))
            digest = hashlib.sha256(large).hexdigest()
            image = self.directory / f"{digest}.png"
            image.write_bytes(large)
            entry = {**binding, "image": image.name, "image_sha256": "sha256:" + digest,
                     "views": record["views"], "framing_state": record["framing_state"],
                     "framing_reason": record.get("framing_reason"), "import_check": record["import_check"],
                     "seconds": round(time.monotonic() - started, 3),
                     "recorded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            (self.directory / f"{digest}.binding.json").write_text(json.dumps(entry, indent=1, sort_keys=True),
                                                                   encoding="utf-8")
            with (self.directory / "index.jsonl").open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(entry, sort_keys=True) + "\n")
            return {**entry, "path": str(image), "state": self.state(entry, interface.accepted())}
        finally:
            shutil.rmtree(work, ignore_errors=True)
