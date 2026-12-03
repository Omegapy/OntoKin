"""Experimental parametric geometry, source profile ``parametric-0.1`` (C277, stage 2).

The contract is docs/engineering/parametric-geometry/SPECIFICATION.md; the entry boundary, the
two gated hooks in ``ontokin/syntax02.py`` and ``ontokin/construction.py`` and the backend
boundary are fixed in docs/engineering/parametric-geometry/ENTRY-BOUNDARY.md. Standard library
only.
"""
from __future__ import annotations

PROFILE = "parametric-0.1"
DESTINATION = "ontokin.parametric-glb/0.1"
SIDECAR_CONTRACT = "ontokin.semantic-export/0.2"
# A sidecar whose recipes name the bounded joint (SPECIFICATION section 4.6; C279 COMPATIBILITY.md).
SIDECAR_CONTRACT_BOUNDED = "ontokin.semantic-export/0.3"
# A sidecar whose recipes name the knotwise or square section joint (section 4.7; C280 COMPATIBILITY.md).
SIDECAR_CONTRACT_SECTION_JOINTS = "ontokin.semantic-export/0.4"

MAX_COORDINATE_M = 8.0
MIN_KNOT_SPACING_M = 1e-4
MIN_REVOLVE_RADIUS_M = 1e-3
MAX_KNOTS = 64
MAX_SECTIONS = 32
MAX_OPENINGS = 8
ANGULAR_STEPS = (8, 512)
DIVISIONS = (1, 64)
MAX_TRIANGLES_PER_GEOMETRY = 200_000
MAX_TRIANGLES_PER_SCENE = 2_000_000
# The tessellation budget (SPECIFICATION section 5, TASK-044): separate from the ordinary ceilings.
MAX_TESSELLATION_UNITS = 4_000_000
MAX_TESSELLATION_MEMORY_BYTES = 268_435_456
MAX_GLB_BYTES = 268_435_456
POLL_UNITS = 4096
BYTES_PER_VERTEX = 24
BYTES_PER_TRIANGLE = 12
QUANTIZATION_TERM_M = 1e-6
NORMAL_SMOOTH_DEG = 0.01     # tolerance T8 and T9 of C277's requirements
MIN_TRIANGLE_AREA_M2 = 1e-12


class ParametricError(Exception):
    """A refusal of the parametric representation with its diagnostic code and details."""

    def __init__(self, code: str, message: str, **details):
        super().__init__(message)
        self.code, self.message, self.details = code, message, details
