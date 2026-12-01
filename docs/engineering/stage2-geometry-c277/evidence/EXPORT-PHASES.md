# Export phases (C277, REQ-025)

Measured on the owner's Mac (Apple M3 Ultra, macOS 26.6.2, arm64) with Python 3.12.13 by
[`measure/measure_export.py`](../measure/measure_export.py), which times the product's own phase functions in its
own process (exclusive times; `other` is the rest of the total). The records with their commands
are in [EXPORT-PHASES.json](EXPORT-PHASES.json); the outputs lie in `OntoKin-local/c277/measures/`.

## The animated rack, `examples/authoring/rack-100` (unchanged source, base tree, `c83b8e7e`)

| Run | Outcome | Total s | Construct and evaluate | Tessellate | Sample motion | Scene assembly | Encode | Validate | Render |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Service (`ontokin.agent/0.2` export, ordinary budgets) | failed, `OKL-E-RESOURCE` (max_elapsed_ms) | 31.51 | 0.11 | 0.0003 | 5.38 | 0.31 | 0.10 | 24.86 | absent |
| Direct (outside the service's limit) | succeeded | 32.50 | 0.16 | 0.0004 | 5.87 | 0.33 | 0.11 | 25.99 | absent |

C276 recorded 32 to 35 s for this one animated fixture on this host; it is no limit at 100 parts.
The cost lies in the exporter's validation of the decoded GLB (80 %) and in motion sampling (18 %).

## The static assembly, `examples/authoring/static-assembly` (`7c91e23a`)

103 parts with delivered geometry, no authored motion: 4 wheels and 4 tires (revolved), 4 door panels
with windows (lofted), 1 mirrored roof panel, 90 boxes. Curved geometry carries 99.2 % of the
127,872 triangles.

| Run | Outcome | Total s | Construct and evaluate | Tessellate | Sample motion | Scene assembly | Encode | Validate | Render |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: | ---: | --- |
| Service (parametric binding, create and export, ordinary budgets) | failed at create, `OKL-E-RESOURCE` (max_operations) | 0.32 | (in other) | 0.07 | absent | absent | absent | 0.14 | absent |
| Direct (ordinary budgets) | failed, `OKL-E-RESOURCE` (max_operations) | 0.38 | 0.15 | 0.06 | absent | absent | absent | 0.14 | absent |
| Diagnosis (ceilings lifted in the measuring process only) | succeeded; 291,834 operations; 3,553,180-byte GLB | 0.98 | 0.24 | 0.13 | absent | absent | 0.002 | 0.50 | absent |

The measurement names the binding limit: the ordinary operation ceiling, reached during
construction because tessellation is charged one unit per vertex and per triangle for each of 13
curved instances of four definitions. Time is not the binding limit for this assembly on this host.
No ceiling was raised for any product path; the gate of REQ-027 is judged at completion.
