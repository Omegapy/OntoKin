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
from ..agent import _Check
from ..agent_protocol import ProtocolError
from ..agent_runtime import _Interrupt
from ..diagnostics import OntoKinError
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


class _EditCheck(_Check):
    """The request check of one ``edit``: ``_Check`` with one slot for the candidate's compiler.

    COMPILE-HANDOVER.md (C282, DEC-016): validation puts the candidate's compiler here and the
    identity comparison of the same request takes it instead of compiling the candidate again.
    The slot lives as long as the request's check; nothing is kept for another request.
    """
    def __init__(self, service, request):
        super().__init__(service, request)
        self.validated = None  # (program_revision, effective limits, compiler)


def _limits(budget):
    return tuple(sorted(budget.limits.items()))


class ParametricRuntime(program_runtime.ProgramRuntime):
    def __init__(self):
        self.profile = PROFILE

    def compile_program(self, source, *, kept=False, budgets=None, check=None):
        """``ProgramRuntime.compile_program``; with ``kept``, the compiler that this request's validation handed over.

        The handed compiler is used only for the same program revision under the same effective
        limits, and only after the same support check that a fresh compilation applies.
        """
        slot = getattr(check, "validated", None) if kept and isinstance(check, _EditCheck) else None
        if slot is not None and slot[0] == source.program_revision:
            try:
                budget = program_runtime._request_budget(budgets, check, self.profile)
            except _Interrupt as exc:
                raise exc.error
            if slot[1] == _limits(budget):
                program_runtime._support(slot[2])
                return slot[2]
        return program_runtime.compile_program(source, budgets=budgets, check=check, profile=self.profile)

    def validate_revision(self, source, *, level="represented", budgets=None, check=None):
        """``program_runtime.validate_revision``; in an edit request, it also hands its compiler over.

        The same stages, helpers and results as ``program_runtime.validate_revision`` for a profile
        outside the execution and reach profiles, which ``parametric-0.1`` is. A differential test
        holds the two equal.
        """
        if not isinstance(check, _EditCheck):
            return program_runtime.validate_revision(source, level=level, budgets=budgets, check=check, profile=self.profile)
        rt = program_runtime
        achieved = None
        diagnostics = []
        stages = {"represented": "unavailable", "constructed": "not_requested", "evaluated": "not_requested"}
        try:
            budget = rt._request_budget(budgets, check, self.profile)
            compiler = rt._compile(source, budget)
            check.validated = (source.program_revision, _limits(budget), compiler)
            diagnostics = [rt.diagnostic_dict(d, source) for d in compiler.model.diagnostics]
            achieved = "represented"
            stages.update(rt._levels(compiler))
            if level not in ("represented", "constructed", "evaluated", "delivered"):
                raise OntoKinError("OKL-E-CAPABILITY-UNSUPPORTED", f"Unknown requested output level {level!r}.",
                                   compiler.program, category="unsupported", phase="support")
            if level == "represented":
                return rt._result(source, level, achieved, diagnostics, stages=stages,
                                  duration_seconds=rt.time_text(compiler.model.duration))
            if level == "delivered":
                raise OntoKinError("OKL-E-CAPABILITY-UNSUPPORTED", "A delivered request requires an explicit supported destination contract.",
                                   compiler.program, category="unsupported", phase="support", blocks=["delivered"])
            rt._support(compiler)
            prefix = rt.evaluate_prefix(compiler.model, "0", side="before", check=budget.tick, **rt._reach_work(compiler))
            if prefix["failure"] is not None:
                error = prefix["failure"]
                if error.diagnostic.category == "numerical_failure":
                    error.diagnostic.phase = "elaboration"
                    error.diagnostic.blocks = ["constructed", "evaluated", "delivered"]
                return rt._error_result(source, level, achieved, error, diagnostics, stages=stages,
                                        run_state=rt._run_state(source, prefix, budget=budget))
            achieved = "constructed"
            stages["constructed"] = "valid"
            if level == "constructed":
                return rt._result(source, level, achieved, diagnostics, stages=stages,
                                  duration_seconds=rt.time_text(compiler.model.duration),
                                  initial_state=budget.data(prefix["last_valid_state"]))
            prefix = rt.evaluate_prefix(compiler.model, compiler.model.duration, check=budget.tick, **rt._reach_work(compiler))
            run = rt._run_state(source, prefix, budget=budget)
            if prefix["failure"] is not None:
                stages["evaluated"] = prefix["failure"].diagnostic.category
                return rt._error_result(source, level, achieved, prefix["failure"], diagnostics, stages=stages, run_state=run)
            stages["evaluated"] = "valid"
            return rt._result(source, level, "evaluated", diagnostics, stages=stages, run_state=run,
                              duration_seconds=rt.time_text(compiler.model.duration))
        except _Interrupt as exc:
            raise exc.error
        except OntoKinError as exc:
            return rt._error_result(source, level, achieved, exc, diagnostics, stages=stages)


class ParametricService(ProgramAgentService):
    """``ProgramAgentService`` with the parametric profile, its runtime and its delivery."""

    def __init__(self, store_path):
        super().__init__(store_path, protocol=ENVELOPE)
        self._protocol = ParametricProtocol()
        self._profile, self._destination = PROFILE, DESTINATION
        self._runtime = ParametricRuntime()

    def _discover(self, task, check=None):
        """``ProgramAgentService._discover`` with this profile's catalog (``catalog.py``), stated here in full."""
        from ..agent_store import dumps
        from ..bundle import load_bundle
        from ..json_limits import measure_json
        from ..linker import link_program
        from .catalog import catalog
        request = task.request
        if request["profile"] != self._profile:
            raise ProtocolError("OKL-E-CAPABILITY-UNSUPPORTED", "This binding requires " + self._profile + ".",
                                available_profiles=[self._profile])
        if request["limit"] > request.get("budgets", {}).get("max_result_items", 1000):
            raise ProtocolError("OKA-E-RESOURCE", "Discovery limit exceeds its requested result-item budget.")
        linked = None
        if "bundle" in request:
            task.source = load_bundle(request["bundle"])
        elif "program_revision" in request:
            task.source = self.read_program(request["project_id"], request["program_revision"])
        if task.source is not None:
            task.response["program_revision"] = task.source.program_revision
            linked = link_program(task.source, check=check)
            if linked.entry.ast.profile != self._profile:
                raise ProtocolError("OKL-E-CAPABILITY-UNSUPPORTED", "Discovery entry does not match this program binding.",
                                    required_profile=self._profile, actual_profile=linked.entry.ast.profile)
        result = catalog(linked_program=linked, check=check)
        context = {"project_id": request["project_id"], "operation": "discover", "catalog_revision": result["revision"],
                   "program_revision": None if task.source is None else task.source.program_revision,
                   "profile": request["profile"], "filter": request.get("filter"), **self._context_binding()}
        offset = self._offset(request.get("cursor"), context)
        items = result["items"]
        filter_ = request.get("filter")
        if isinstance(filter_, str):
            selected = []
            for item in items:
                if check is not None:
                    check()
                measure_json(item)
                if filter_.lower() in dumps(item).lower():
                    selected.append(item)
            items = selected
        elif isinstance(filter_, dict):
            items = [item for item in items if all(item.get(key) == value for key, value in filter_.items())]
        total = len(items)
        result.update(items=items[offset:offset + request["limit"]], total=total, offset=offset)
        next_offset = offset + len(result["items"]) if offset + len(result["items"]) < total else None
        task.response.update(status="succeeded", result=result, truncated=next_offset is not None,
                             next_cursor=None if next_offset is None else self._cursor(context, next_offset))

    def _context_binding(self):
        return {**super()._context_binding(), "entry_profile": PROFILE, "destination": DESTINATION}

    def _make_check(self, task):
        """An edit's check holds the candidate's compiler for the comparison (COMPILE-HANDOVER.md)."""
        if task.request.get("operation") == "edit":
            return _EditCheck(self, task.request)
        return super()._make_check(task)

    # -- the identity comparison (C279, docs/engineering/stage3-first-shell-c279/IDENTITY-COMPARISON.md) --
    def _occurrence_definitions(self, program, *, check, budgets, kept=False):
        """Every object occurrence of ``program`` with its nominal class definition.

        The pairs the generic gate reads from a whole ``inspect_revision`` (one per object record,
        ``identity.definition_id``), taken from one compilation of the revision's own bundle by this
        binding's runtime, inside the request and counted by its check. Nothing is kept for another
        request. A compilation that fails other than by the request's exhausted budget or its
        cancellation refuses as the generic gate refuses an invalid inspection.
        """
        try:
            compiler = self._runtime.compile_program(program, kept=kept, budgets=budgets, check=check)
        except OntoKinError as error:
            if error.diagnostic.code == "OKL-E-RESOURCE":
                raise
            raise _gate_refusal() from error
        objects = compiler.model.objects
        if len(objects) > min(1000, (budgets or {}).get("max_result_items", 1000)):
            raise _gate_refusal()
        pairs = {}
        for path, obj in objects.items():
            check()
            definition = compiler.occurrence_provenance[path]["definition_id"]
            pairs[tuple(obj.element_id)] = None if definition is None else list(definition)
        return pairs

    def _identity_gate(self, before, candidate, check, budgets):
        """``AgentService._identity_gate``'s rule and refusal, on compiled occurrences, not whole inspections.

        An object occurrence must not silently change its nominal class definition (LANG-007). The
        generic gate inspects both revisions whole and measures every record; for parametric
        assemblies that alone exceeded the ordinary ceiling (C277, review 2, M1).
        """
        identity = {}
        # Only the candidate takes the compiler that this request's validation handed over
        # (COMPILE-HANDOVER.md); the base is compiled as before, even when its revision is the candidate's.
        for program, kept in ((before, False), (candidate, True)):
            current = self._occurrence_definitions(program, check=check, budgets=budgets, kept=kept)
            if identity:
                changed = [key for key in identity.keys() & current.keys() if identity[key] != current[key]]
                if changed:
                    raise OntoKinError("OKL-E-ID", "Replacing an occurrence with a different class definition requires a new occurrence key.",
                                       category="invalid", phase="binding", rule_ids=["LANG-007"],
                                       details={"changed_occurrences": [list(key) for key in sorted(changed)]})
            identity = current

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


def _gate_refusal():
    return OntoKinError("OKL-E-RESOURCE", "The edit's identity comparison did not fit its complete object-result budget.",
                        category="resource_limit", phase="edit")


def compile_accepted(service: ParametricService, project_id: str, revision: str, check=None):
    """The compiler of an accepted revision, for the sidecar and inspection of the delivery."""
    program = service.read_program(project_id, revision)
    return program, service._runtime.compile_program(program, check=check)
