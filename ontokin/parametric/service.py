"""The service binding that the concise interface uses for ``parametric-0.1`` sources.

ENTRY-BOUNDARY.md: the ``ontokin.agent/0.2`` request envelope, request lifecycle, store schema,
expected-revision check and request identities of ``ProgramAgentService``, bound to entry profile
``parametric-0.1`` and destination ``ontokin.parametric-glb/0.1``. It is not entered in
``PROGRAM_BINDINGS``: no new ``ontokin.agent/0.N`` route exists for clients.
"""
from __future__ import annotations

import dataclasses
import hashlib

from .. import program_runtime
from ..agent_protocol import ProtocolError
from ..program_agent import ProgramAgentService
from ..program_protocol import ProgramProtocol
from . import DESTINATION, PROFILE

ENVELOPE = "ontokin.agent/0.2"
ENVELOPE_DESTINATION = "ontokin.glb/0.2"


class ParametricProtocol(ProgramProtocol):
    def __init__(self):
        super().__init__(ENVELOPE)
        self.definition = dataclasses.replace(self.definition, profile=PROFILE, destination=DESTINATION)
        self.profile, self.destination = PROFILE, DESTINATION

    def validate_request(self, request):
        if "destination" in request:
            if request["destination"] != DESTINATION:
                raise ProtocolError("OKA-E-REQUEST", "The program destination contract is " + DESTINATION + ".")
            request = dict(request, destination=ENVELOPE_DESTINATION)
        return super().validate_request(request)


class ParametricRuntime(program_runtime.ProgramRuntime):
    def __init__(self):
        self.profile = PROFILE


class ParametricService(ProgramAgentService):
    """``ProgramAgentService`` with the parametric profile, its runtime and its delivery."""

    def __init__(self, store_path):
        super().__init__(store_path, protocol=ENVELOPE)
        self._protocol = ParametricProtocol()
        self._profile, self._destination = PROFILE, DESTINATION
        self._runtime = ParametricRuntime()

    def _context_binding(self):
        return {**super()._context_binding(), "entry_profile": PROFILE, "destination": DESTINATION}

    def _export(self, task, check, *, compiler=None):
        from .delivery import build_glb
        check()
        if compiler is None:
            compiler = self._runtime.compile_program(task.source, budgets=task.request.get("budgets"), check=check)
        data, report = build_glb(compiler, program_revision=task.source.program_revision,
                                 entry_sha256=task.source.entry.revision)
        check()
        sha = hashlib.sha256(data).hexdigest()
        artifact_id = "artifact:" + sha
        task.artifact = (data, report, artifact_id)
        task.response["result"].update(artifact_id=artifact_id, report=report,
                                       program_revision=task.source.program_revision, total_bytes=len(data),
                                       sha256="sha256:" + sha, mime_type="model/gltf-binary", destination=DESTINATION)


def compile_accepted(service: ParametricService, project_id: str, revision: str, check=None):
    """The compiler of an accepted revision, for the sidecar and inspection of the delivery."""
    program = service.read_program(project_id, revision)
    return program, service._runtime.compile_program(program, check=check)
