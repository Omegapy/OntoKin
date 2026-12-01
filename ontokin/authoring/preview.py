"""Previews of accepted revisions, rendered by the pinned Blender as an external executable.

The previewer obtains the GLB of the requested accepted revision through the service (no second
export path), checks the executable's SHA-256 against the pin, runs ``blender_studio.py`` in the
background with factory settings in a new isolated environment, and registers the contact sheet
only after Blender has ended with success and the record and images verify. A failed, timed-out
or cancelled render registers nothing and changes nothing; the latest earlier preview is named
only with its own revision and state. Standard library only.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import threading
import time
import uuid
import zlib

from .handles import sha256
from .preview_settings import RENDERER, SETTINGS, settings_sha256

SCRIPT = Path(__file__).with_name("blender_studio.py")
ISOLATED_DIRS = ("home", "tmp", "user-resources", "user-config", "user-scripts", "user-extensions", "user-datafiles")


class RenderFailure(Exception):
    def __init__(self, reason: str, message: str):
        super().__init__(message)
        self.reason, self.message = reason, message


def png_size(raw: bytes) -> tuple[int, int]:
    if raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR":
        raise ValueError("not a PNG")
    return struct.unpack(">II", raw[16:24])


def with_text_chunk(raw: bytes, keyword: str, text: str) -> bytes:
    """Insert one PNG tEXt chunk before IEND (Latin-1 text; JSON is ASCII here)."""
    data = keyword.encode("latin-1") + b"\0" + text.encode("latin-1")
    chunk = struct.pack(">I", len(data)) + b"tEXt" + data + struct.pack(">I", zlib.crc32(b"tEXt" + data) & 0xFFFFFFFF)
    end = raw.rindex(b"IEND") - 4
    return raw[:end] + chunk + raw[end:]


def isolated_environment(isolation: Path) -> dict:
    for name in ISOLATED_DIRS:
        (isolation / name).mkdir(parents=True, exist_ok=True)
    return {"PATH": "/usr/bin:/bin", "HOME": str(isolation / "home"), "TMPDIR": str(isolation / "tmp") + "/",
            "LANG": "C", "LC_ALL": "C", "BLENDER_USER_RESOURCES": str(isolation / "user-resources"),
            "BLENDER_USER_CONFIG": str(isolation / "user-config"), "BLENDER_USER_SCRIPTS": str(isolation / "user-scripts"),
            "BLENDER_USER_EXTENSIONS": str(isolation / "user-extensions"),
            "BLENDER_USER_DATAFILES": str(isolation / "user-datafiles")}


class Previewer:
    def __init__(self, executable: Path, *, session_code: str | None = None, render_timeout: float = 180.0,
                 fault: str | None = None, expected_sha256: str = RENDERER["executable_sha256"]):
        self.executable = Path(executable)
        self.session_code = session_code
        self.render_timeout = render_timeout
        self.fault = fault  # "abort" only, for the executed failure cases
        self.expected_sha256 = expected_sha256
        self._process = None
        self._cancelled = False
        self._lock = threading.Lock()

    # -- records -------------------------------------------------------------------------------
    @staticmethod
    def _dir(interface) -> Path:
        return interface.outputs / "previews"

    def _index(self, interface) -> list[dict]:
        path = self._dir(interface) / "index.jsonl"
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def latest_summary(self, interface, accepted: str) -> dict | None:
        return self._latest(self._index(interface), accepted)

    def _framing(self, interface):
        path = self._dir(interface) / "framing.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None

    def cancel(self) -> bool:
        with self._lock:
            self._cancelled = True
            process = self._process
        if process is not None and process.poll() is None:
            process.kill()
            return True
        return False

    # -- the request -----------------------------------------------------------------------------
    def preview(self, interface, revision: str, fresh_framing: bool) -> dict:
        from .interface import AuthoringError
        with self._lock:
            self._cancelled = False  # a cancel belongs to the request it was sent for (review 1, O3)
        accepted = interface.accepted()
        index = self._index(interface)
        settings_digest = settings_sha256()
        try:
            self._check_executable()
            program = interface.service.read_program(interface.project, revision)  # noqa: F841 (exists)
            glb, glb_handle = interface.glb_bytes(revision, timeout=min(150.0, self.render_timeout))
        except RenderFailure as failure:
            raise AuthoringError("renderer_unavailable" if failure.reason == "executable" else "render_failed",
                                 failure.message, "Ask the host to check the pinned renderer.",
                                 latest_preview=self._latest(index, accepted))
        except AuthoringError:
            raise
        except Exception as exc:
            raise AuthoringError("not_found", f"No accepted GLB is available for {revision}: {exc}",
                                 "Preview an accepted revision.", latest_preview=self._latest(index, accepted))
        framing = None if fresh_framing else self._framing(interface)
        glb_digest = sha256(glb)
        cached = next((e for e in reversed(index) if e["glb_sha256"] == glb_digest and e["revision"] == revision
                       and e["settings_sha256"] == settings_digest and e["camera"] == framing
                       and e.get("session_code_printed") == bool(self.session_code)), None) if framing else None
        if cached is not None:
            return self._result(interface, cached, accepted, reused=True)
        try:
            entry = self._render(interface, revision, glb, glb_digest, framing, fresh_framing)
        except RenderFailure as failure:
            raise AuthoringError("render_failed", failure.message,
                                 "Nothing was registered and the accepted revision is unchanged; call preview again "
                                 "or ask the host to check the renderer.",
                                 reason=failure.reason, latest_preview=self._latest(index, accepted))
        return self._result(interface, entry, accepted, reused=False)

    def _latest(self, index, accepted):
        if not index:
            return None
        last = index[-1]
        # An image made under other settings (C277 changed the framing rule) is not current for the
        # accepted revision either: it stays bound to the settings that produced it (REQ-030).
        same_settings = last.get("settings_sha256") == settings_sha256()
        result = {"revision": last["revision"],
                  "state": "current" if last["revision"] == accepted and same_settings else "stale",
                  "settings_sha256": last.get("settings_sha256"),
                  "note": "An earlier preview; it is not the result of this request."}
        if last["revision"] == accepted and not same_settings:
            result["note"] = "An earlier preview made under other preview settings; preview again for a current image."
        return result

    def _result(self, interface, entry, accepted, *, reused: bool) -> dict:
        state = "current" if entry["revision"] == accepted else "stale"
        compact = interface.files.handle("preview", entry["compact_sha256"], entry["revision"], accepted)
        large = interface.files.handle("preview-large", entry["large_sha256"], entry["revision"], accepted)
        return {"revision": entry["revision"], "accepted_revision": accepted, "state": state,
                "image": compact, "large": large, "framing": entry["framing_state"], "reused": reused,
                **({"framing_reason": entry["framing_reason"]} if entry.get("framing_reason") else {}),
                "views": entry["views"],
                "binding": {"glb_sha256": "sha256:" + entry["glb_sha256"], "renderer": entry["renderer"],
                            "settings_sha256": entry["settings_sha256"], "camera_sha256": entry["camera_sha256"]},
                "import_check": {"passed": entry["import_check"]["passed"],
                                 "max_coordinate_difference_m": entry["import_check"]["max_coordinate_difference_m"]},
                "next": ("This image shows the accepted revision." if state == "current" else
                         "This preview belongs to an earlier revision; preview the accepted revision.")}

    def _check_executable(self):
        if not self.executable.is_file():
            raise RenderFailure("executable", f"The renderer {self.executable.name} is missing.")
        digest = sha256(self.executable.read_bytes())
        if digest != self.expected_sha256:
            raise RenderFailure("executable", "The renderer's SHA-256 differs from the pinned Blender 5.2.5; nothing was rendered.")

    def _render(self, interface, revision, glb, glb_digest, framing, fresh) -> dict:
        root = self._dir(interface)
        root.mkdir(parents=True, exist_ok=True)
        work = Path(tempfile.mkdtemp(prefix="render-", dir=root))
        try:
            (work / "out").mkdir()
            (work / "scene.glb").write_bytes(glb)
            job = {"glb": str(work / "scene.glb"), "output_dir": str(work / "out"), "settings": SETTINGS,
                   "framing": framing, "revision_label": revision.split(":", 1)[1][:12],
                   "session_code": self.session_code, "fault": self.fault}
            (work / "job.json").write_text(json.dumps(job), encoding="utf-8")
            command = [str(self.executable), *RENDERER["flags"], "--python", str(SCRIPT), "--", str(work / "job.json")]
            with self._lock:
                if self._cancelled:
                    self._cancelled = False
                    raise RenderFailure("cancelled", "The render was cancelled before it started.")
                log = (work / "blender.log").open("wb")
                self._process = subprocess.Popen(command, cwd=str(work), env=isolated_environment(work / "isolation"),
                                                 stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
            started = time.monotonic()
            try:
                code = self._process.wait(self.render_timeout)
            except subprocess.TimeoutExpired:
                self._process.kill()
                self._process.wait(10)
                raise RenderFailure("timeout", f"The render passed its time limit of {self.render_timeout:g} s and was stopped.")
            finally:
                log.close()
                with self._lock:
                    cancelled, self._cancelled, self._process = self._cancelled, False, None
            if cancelled:
                raise RenderFailure("cancelled", "The render was cancelled.")
            if code != 0:
                tail = (work / "blender.log").read_text(encoding="utf-8", errors="replace").strip().splitlines()[-1:]
                raise RenderFailure("blender_exit", f"Blender ended with status {code}: {' '.join(tail)[:300]}")
            out = work / "out"
            record = json.loads((out / ".record.partial.json").read_text(encoding="utf-8"))
            compact_raw, large_raw = (out / ".sheet-compact.partial.png").read_bytes(), (out / ".sheet-large.partial.png").read_bytes()
            if png_size(compact_raw) != tuple(SETTINGS["compact_pixels"]) or png_size(large_raw) != tuple(SETTINGS["large_pixels"]):
                raise RenderFailure("output", "The rendered sheet does not have the declared pixel size.")
            camera = record["framing"]
            camera_digest = "sha256:" + hashlib.sha256(json.dumps(camera, sort_keys=True).encode()).hexdigest()
            binding = {"revision": revision, "glb_sha256": "sha256:" + glb_digest, "camera": camera,
                       "renderer": {"name": "Blender", "version": record["blender_version"],
                                    "executable_sha256": "sha256:" + self.expected_sha256},
                       "settings_sha256": settings_sha256(), "material_realization": SETTINGS["material_realization"],
                       "pose": SETTINGS["pose"]}
            text = json.dumps(binding, sort_keys=True, ensure_ascii=True)
            compact_raw = with_text_chunk(compact_raw, "ontokin-preview", text)
            large_raw = with_text_chunk(large_raw, "ontokin-preview", text)
            if len(compact_raw) > SETTINGS["compact_max_bytes"]:
                raise RenderFailure("output", f"The compact sheet is {len(compact_raw)} bytes, over its bound of "
                                              f"{SETTINGS['compact_max_bytes']}.")
            entry = {"revision": revision, "glb_sha256": glb_digest, "camera": camera, "camera_sha256": camera_digest,
                     "renderer": binding["renderer"], "settings_sha256": binding["settings_sha256"],
                     "framing_state": "fresh" if fresh else record["framing_state"],
                     "framing_reason": record.get("framing_reason"), "frame_report": record.get("frame_report"),
                     "views": record["views"],
                     "import_check": record["import_check"], "seconds": round(time.monotonic() - started, 3),
                     "session_code_printed": bool(self.session_code), "render_timeout_s": self.render_timeout,
                     "compact_sha256": interface.files.write("preview", compact_raw),
                     "large_sha256": interface.files.write("preview-large", large_raw),
                     "recorded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            (root / f"{entry['compact_sha256']}.binding.json").write_text(json.dumps({**binding, **entry}, indent=1),
                                                                          encoding="utf-8")
            if framing is None or record["framing_state"] == "changed":
                (root / "framing.json").write_text(json.dumps(camera, sort_keys=True), encoding="utf-8")
            with (root / "index.jsonl").open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(entry, sort_keys=True) + "\n")
            return entry
        finally:
            shutil.rmtree(work, ignore_errors=True)
