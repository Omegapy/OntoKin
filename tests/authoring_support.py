"""Shared fixtures of the C276 concise-interface tests (ontokin.author/0.1). No model, no renderer."""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
import tempfile

from ontokin.authoring.interface import AuthoringInterface, compact
from ontokin.program_agent import ProgramAgentService

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "docs/engineering/localized-repair-c253/corpus.json"
RACK_100 = ROOT / "examples/authoring/rack-100/bundle.json"
TARGET = 'first.fingers["middle"].length'
V1_VALUE, N1_VALUE = "0.75[m]", "0.75[kg]"
# The implementation identity hashes every Python file directly in ontokin/. C276 recorded
# sha256:920575745f5661c85c64cd6ff172812df82a9808fda3abb8cf55e16d66bb2d80. C277 changes two of those
# files by gated blocks (docs/engineering/parametric-geometry/ENTRY-BOUNDARY.md), which changes the
# identity of every route by design under DEC-006 of PLAN-20261201-1DEE3381; the value below is the
# identity after that recorded change, and the routes' other answers stay as they were.
SERVICE_IDENTITY = "sha256:e1c9593497e79e324983a0bff2a2755bc6fd8c95f441ac2eb660e987f07440a8"


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def frozen_bundle() -> dict:
    """The frozen C253 starting bundle, verified against the corpus."""
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))
    binding = corpus["files"]["bundle_065"]
    raw = (ROOT / binding["path"]).read_bytes()
    assert sha256(raw) == binding["sha256"], "the frozen bundle differs from its corpus binding"
    return json.loads(raw)


def rack100_bundle() -> dict:
    return json.loads(RACK_100.read_text(encoding="utf-8"))


class Project:
    """A temporary program store with one project, reached through the concise interface."""

    def __init__(self, bundle: dict | None = None, **options):
        self._dir = tempfile.TemporaryDirectory(prefix="c276-author-")
        self.dir = Path(self._dir.name)
        self.interface = AuthoringInterface.create_project(self.dir / "store", "rack", bundle or frozen_bundle(),
                                                           outputs=self.dir / "outputs", **options)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.interface.close()
        self._dir.cleanup()

    def call(self, operation: str, arguments: dict | None = None) -> dict:
        result = self.interface.call(operation, arguments or {})
        json.loads(compact(result))  # every result is whole, valid JSON
        return result

    def edit(self, request_id: str, value: str, expected: str | None = None, path: str = TARGET, **extra) -> dict:
        return self.call("edit", {"request_id": request_id, "expected_revision": expected or self.accepted(),
                                  "set": [{"path": path, "value": value}], **extra})

    def accepted(self) -> str:
        return self.interface.accepted()

    def snapshot(self) -> dict:
        """The accepted revision, its source bytes and every stored artifact, read from the store directly."""
        service = self.interface.service
        accepted = self.accepted()
        program = service.read_program("rack", accepted)
        files = {program.entry.filename: sha256(program.entry.raw)}
        for module in program.modules:
            files[module.filename] = sha256(module.raw)
        with service._store.connection() as db:
            artifacts = sorted((row[0], row[1]) for row in db.execute(
                "SELECT id, sha256 FROM artifacts WHERE project_id=?", ("rack",)))
        return {"accepted": accepted, "files": files, "artifacts": artifacts}


def agent02_v1(store: Path) -> dict:
    """Case V1 through the existing ontokin.agent/0.2 route, as C272's runner sends it."""
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))
    patch = next(t for t in corpus["tasks"] if t["id"] == "V1")["patch"]
    serial = [0]
    with ProgramAgentService(store, protocol="ontokin.agent/0.2") as service:
        def call(operation, **fields):
            serial[0] += 1
            return service.handle({"schema_version": "ontokin.agent/0.2", "project_id": "rack",
                                   "request_id": f"h-{serial[0]}", "operation": operation, **fields})
        start = call("create", bundle=frozen_bundle(), expected_program_revision=None, requested_level="evaluated")["program_revision"]
        program = service.read_program("rack", start)
        target = call("inspect", program_revision=start, selector={"path": TARGET}, fields=["source"],
                      limit=1)["result"]["items"][0]["source"]["initializer_target"]
        edited = call("edit", expected_program_revision=start, requested_level="evaluated", patches=[{
            "source_id": "entry", "source_revision": program.entry.revision, "element_id": target["element_id"],
            "start_byte": patch["startByte"], "end_byte": patch["endByteExclusive"],
            "expected_text": patch["expectedText"], "replacement": patch["replacement"]}])
        revision = edited["accepted_program_revision"]
        exported = call("export", program_revision=revision, destination="ontokin.glb/0.2", options={"helpers": False})
        data, offset = bytearray(), 0
        while offset is not None:
            chunk = call("artifact", artifact_id=exported["result"]["artifact_id"], offset=offset, max_bytes=65536)
            data.extend(base64.b64decode(chunk["result"]["data_base64"]))
            offset = chunk["result"]["next_offset"]
        accepted = service.read_program("rack", revision)
        return {"revision": revision, "entry": accepted.entry.raw, "glb": bytes(data), "implementation": service.implementation}


# C282: a second placeable component beside the instrument housing's Bezel, for the replacement and the
# focused inspection. Knob shares outer_radius (Length) with Bezel, declares inner_radius with another
# type (Real), so that a replacement drops it, and derives grip from outer_radius.
HOUSING = ROOT / "examples/authoring/instrument-housing/bundle.json"
KNOB_CLASS = '''public class Knob @ "knob" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param outer_radius @ "outer-radius": Length = 20[mm];
    public param inner_radius @ "inner-radius": Real = 0.5;
    public param height @ "height": Length = 10[mm];
    public param color @ "color": Color = rgba(0.7, 0.05, 0.04, 1);
    public param metallic @ "metallic": Real = 0.0;
    public param roughness @ "roughness": Real = 0.15;
    public derive grip @ "grip": Length = self.outer_radius - 2[mm];
    geometry = revolve("knob", "closed_solid", cubic_profile("closed",
        knot("inner-base", vec3(4[mm], 0[m], 0[m]), "sharp"),
        knot("outer-base", vec3(self.outer_radius, 0[m], 0[m]), "sharp"),
        knot("outer-top", vec3(self.grip, self.height, 0[m]), "smooth"),
        knot("inner-top", vec3(4[mm], self.height, 0[m]), "sharp")),
        48, 4, material("lamp-red", self.color, self.metallic, self.roughness));
    appearance = self.color;
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset, quat(0.7071067811865476, 0.7071067811865476, 0, 0));
    }
}

'''
DIAL = {"assembly": "housing", "component": "Bezel", "name": "dial", "offset": [0.035, 0.0, 0.15],
        "set": [{"param": "outer_radius", "value": "12[mm]"}, {"param": "inner_radius", "value": "8[mm]"}]}


def variant_housing_bundle() -> dict:
    """The instrument housing with the placeable component Knob added before the class Housing."""
    bundle = json.loads(HOUSING.read_text(encoding="utf-8"))
    source = bundle["entry"]["source"]
    marker = 'public class Housing @ "housing" {'
    assert source.count(marker) == 1
    bundle["entry"]["source"] = source.replace(marker, KNOB_CLASS + marker)
    return bundle
