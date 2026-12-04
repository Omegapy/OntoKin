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
                       and not e.get("pair")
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

    def _run_blender(self, job: dict, work: Path) -> float:
        """One run of the pinned Blender on a job, within the render limit; returns its start time."""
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
        return started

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
            started = self._run_blender(job, work)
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

    # -- the comparable pair (C282, the specification's section A) -------------------------------------
    def preview_pair(self, interface, after: str, before: str) -> dict:
        """Render ``before`` and ``after`` in one Blender run under one camera fitted to both (no stored framing)."""
        from .interface import AuthoringError
        with self._lock:
            self._cancelled = False
        accepted = interface.accepted()
        index = self._index(interface)
        revisions = {"before": before, "after": after}
        glbs = {}
        try:
            self._check_executable()
        except RenderFailure as failure:
            raise AuthoringError("renderer_unavailable", failure.message, "Ask the host to check the pinned renderer.",
                                 latest_preview=self._latest(index, accepted))
        # The GLBs of both halves share the one wait that a single preview has for its GLB.
        deadline = time.monotonic() + min(150.0, self.render_timeout)
        # Both revisions are checked before either is exported, so a refused pair exports nothing.
        for role in ("before", "after"):
            try:
                interface.service.read_program(interface.project, revisions[role])
            except Exception:
                raise AuthoringError("not_found", f"The {role} revision {revisions[role]} is not in this project.",
                                     "Compare two revisions of this project (compare_with names the earlier one).",
                                     argument="compare_with" if role == "before" else "revision",
                                     latest_preview=self._latest(index, accepted))
        for role in ("before", "after"):
            revision = revisions[role]
            try:
                glbs[role], _ = interface.glb_bytes(revision, timeout=max(0.1, deadline - time.monotonic()))
            except AuthoringError:
                raise  # as the single preview does: the interface's own error, unchanged
            except Exception as exc:
                raise AuthoringError("not_found", f"No GLB of the {role} revision {revision} is available: {exc}",
                                     "Compare two revisions of this project (compare_with names the earlier one).",
                                     argument="compare_with" if role == "before" else "revision",
                                     latest_preview=self._latest(index, accepted))
        digests = {role: sha256(raw) for role, raw in glbs.items()}
        cached = self._cached_pair(index, revisions, digests)
        if cached is not None:
            return self._pair_result(interface, cached, accepted, reused=True)
        try:
            entries = self._render_pair(interface, revisions, glbs, digests)
        except RenderFailure as failure:
            raise AuthoringError("render_failed", failure.message,
                                 "Nothing was registered for either half and the accepted revision is unchanged; call "
                                 "preview again or ask the host to check the renderer.",
                                 reason=failure.reason, latest_preview=self._latest(index, accepted))
        return self._pair_result(interface, entries, accepted, reused=False)

    def _cached_pair(self, index, revisions, digests):
        settings_digest = settings_sha256()
        for entry in reversed(index):
            pair = entry.get("pair") or {}
            if (pair.get("role") == "after" and entry["revision"] == revisions["after"]
                    and entry["glb_sha256"] == digests["after"] and entry["settings_sha256"] == settings_digest
                    and pair.get("other_revision") == revisions["before"]
                    and pair.get("other_glb_sha256") == "sha256:" + digests["before"]
                    and entry.get("session_code_printed") == bool(self.session_code)):
                before = next((e for e in index if (e.get("pair") or {}).get("id") == pair["id"]
                               and e["pair"].get("role") == "before"), None)
                if before is not None:
                    return {"before": before, "after": entry}
        return None

    def _pair_result(self, interface, entries, accepted, *, reused: bool) -> dict:
        result = self._result(interface, entries["after"], accepted, reused=reused)
        halves, report = {}, {}
        for role in ("before", "after"):
            entry = entries[role]
            halves[role] = {"revision": entry["revision"],
                            "image": interface.files.handle("preview", entry["compact_sha256"], entry["revision"], accepted),
                            "large": interface.files.handle("preview-large", entry["large_sha256"], entry["revision"],
                                                            accepted),
                            "state": "current" if entry["revision"] == accepted else "stale"}
            report[role] = [{"view": v["view"], "width_m": round(v["width_m"], 6), "height_m": round(v["height_m"], 6),
                             "frame_width_m": round(v["frame_width_m"], 6), "frame_height_m": round(v["frame_height_m"], 6),
                             "inside": v["inside_with_margin"]} for v in entry["frame_report"]]
        result["pair"] = {**halves, "camera_sha256": entries["after"]["camera_sha256"],
                          "same_camera": entries["before"]["camera_sha256"] == entries["after"]["camera_sha256"],
                          "frame_report": report}
        result["next"] = ("Both sheets share one camera fitted to both revisions: compare the before image with the "
                          "after image directly.")
        return result

    def _render_pair(self, interface, revisions, glbs, digests) -> dict:
        root = self._dir(interface)
        root.mkdir(parents=True, exist_ok=True)
        work = Path(tempfile.mkdtemp(prefix="render-pair-", dir=root))
        try:
            out = work / "out"
            out.mkdir()
            halves = {}
            for role in ("before", "after"):
                (work / f"{role}.glb").write_bytes(glbs[role])
                halves[role] = {"glb": str(work / f"{role}.glb"),
                                "revision_label": revisions[role].split(":", 1)[1][:12] + " " + role.upper()}
            job = {"glb": halves["after"]["glb"], "output_dir": str(out), "settings": SETTINGS, "framing": None,
                   "revision_label": halves["after"]["revision_label"], "session_code": self.session_code,
                   "fault": self.fault, "pair": halves}
            started = self._run_blender(job, work)
            record = json.loads((out / ".record.partial.json").read_text(encoding="utf-8"))
            camera = record["framing"]
            camera_digest = "sha256:" + hashlib.sha256(json.dumps(camera, sort_keys=True).encode()).hexdigest()
            renderer = {"name": "Blender", "version": record["blender_version"],
                        "executable_sha256": "sha256:" + self.expected_sha256}
            pair_id = uuid.uuid4().hex
            prepared = {}
            # Both halves are verified before either is registered: a failure of one registers neither.
            for role in ("before", "after"):
                other = "after" if role == "before" else "before"
                compact_raw = (out / f".{role}-sheet-compact.partial.png").read_bytes()
                large_raw = (out / f".{role}-sheet-large.partial.png").read_bytes()
                if (png_size(compact_raw) != tuple(SETTINGS["compact_pixels"])
                        or png_size(large_raw) != tuple(SETTINGS["large_pixels"])):
                    raise RenderFailure("output", f"The {role} sheet does not have the declared pixel size.")
                binding = {"revision": revisions[role], "glb_sha256": "sha256:" + digests[role], "camera": camera,
                           "renderer": renderer, "settings_sha256": settings_sha256(),
                           "material_realization": SETTINGS["material_realization"], "pose": SETTINGS["pose"],
                           "pair": {"id": pair_id, "role": role, "other_revision": revisions[other],
                                    "other_glb_sha256": "sha256:" + digests[other]}}
                text = json.dumps(binding, sort_keys=True, ensure_ascii=True)
                compact_raw = with_text_chunk(compact_raw, "ontokin-preview", text)
                large_raw = with_text_chunk(large_raw, "ontokin-preview", text)
                if len(compact_raw) > SETTINGS["compact_max_bytes"]:
                    raise RenderFailure("output", f"The compact {role} sheet is {len(compact_raw)} bytes, over its bound "
                                                  f"of {SETTINGS['compact_max_bytes']}.")
                prepared[role] = (binding, compact_raw, large_raw)
            # Registration: if any file of either half or the index cannot be written, the files this call
            # created are removed again, so neither half is visible without the other (review finding 6).
            entries, created = {}, []
            try:
                for role in ("before", "after"):
                    binding, compact_raw, large_raw = prepared[role]
                    for kind, raw in (("preview", compact_raw), ("preview-large", large_raw)):
                        target = interface.files.path(kind, sha256(raw))
                        if not target.exists():
                            created.append(target)
                    half = record["pair"][role]
                    entry = {"revision": revisions[role], "glb_sha256": digests[role], "camera": camera,
                             "camera_sha256": camera_digest, "renderer": renderer,
                             "settings_sha256": binding["settings_sha256"],
                             "framing_state": "pair", "framing_reason": None, "frame_report": half["frame_report"],
                             "views": half["views"], "import_check": half["import_check"],
                             "seconds": round(time.monotonic() - started, 3),
                             "session_code_printed": bool(self.session_code), "render_timeout_s": self.render_timeout,
                             "compact_sha256": interface.files.write("preview", compact_raw),
                             "large_sha256": interface.files.write("preview-large", large_raw),
                             "recorded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                             "pair": binding["pair"]}
                    binding_path = root / f"{entry['compact_sha256']}.binding.json"
                    if not binding_path.exists():
                        created.append(binding_path)
                    binding_path.write_text(json.dumps({**binding, **entry}, indent=1), encoding="utf-8")
                    entries[role] = entry
                # The project's stored framing (framing.json) is neither read nor written by a pair.
                lines = "".join(json.dumps(entries[role], sort_keys=True) + "\n" for role in ("before", "after"))
                with (root / "index.jsonl").open("a", encoding="utf-8") as stream:
                    stream.write(lines)
            except Exception as exc:
                for path in created:
                    path.unlink(missing_ok=True)
                raise RenderFailure("output", f"The pair could not be registered: {exc}") from exc
            return entries
        finally:
            shutil.rmtree(work, ignore_errors=True)
