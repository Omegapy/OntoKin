# C276 engineering measures before and after the interface work

Same fixture, same edit, scripted client, no model: from the frozen C253 starting source of the
keyed rack, an inspection of the edit target, case V1 (`first.fingers["middle"].length` from 0.65 m
to 0.75 m), and the retrieval of the resulting GLB. Bytes are the UTF-8 bytes of each response's
compact JSON. Data: [evidence/MEASURES.json](evidence/MEASURES.json). These are engineering measures
of this scope on one host; they are **not** a comparison with another workflow, not a token
measurement and not an advantage result.

## Sizes and round trips

| Run | Revision | Round trips | Response bytes, all calls | Inspection | Edit result | Edit envelope seen by the client | GLB delivery |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Base: `ontokin.agent/0.2` | `baf1d7c9` (product tree = base `7f8459ed`) | 6 | 352,561 | 8,718 | 30,400 | not applicable | export 61,936 + three base64 chunks 88,887 / 88,892 / 73,728 |
| Final: `ontokin.agent/0.2`, unchanged | `30bb8d9c` | 6 | 352,561 | 8,718 | 30,400 | not applicable | the same |
| Final: `ontokin.author/0.1` in process | `30bb8d9c` | 3 | 4,654 | 2,663 | 1,404 | not applicable | handle 587 bytes; bytes read from the handle's path |
| Final: `ontokin.author/0.1` through the MCP adapter | `30bb8d9c` | 4 | 4,666 | 2,663 (envelope 5,739) | 1,402 | 3,067 | handle 585 bytes (envelope 1,321); then `resources/read` of 185,236 bytes in a 247,175-byte envelope |
| After review 1: `ontokin.agent/0.2`, unchanged | `caf2b649` | 6 | 352,561 | 8,718 | 30,400 | not applicable | the same as at the base |
| After review 1: `ontokin.author/0.1` in process | `caf2b649` | 3 | 4,746 | 2,663 | 1,495 | not applicable | handle 588 bytes |
| After review 1: `ontokin.author/0.1` through the MCP adapter | `caf2b649` | 4 | 4,758 | 2,663 (envelope 5,739) | 1,493 | 3,253 | handle 586 bytes (envelope 1,323); then `resources/read` as above |

- **The 2,048-byte engineering acceptance target** for the routine one-object edit, which RH
  proposed, is met: **1,493 to 1,495 bytes** at the candidate `caf2b649`, after independent review 1
  (M1) added `edit_revision`; 1,402 to 1,404 bytes at `30bb8d9c` before it. Across the runs the
  size varies by some bytes with the length of the output path in the GLB handle. The complete
  tool-result envelope that the adapter sends is **3,253 bytes** at the candidate (3,067 before),
  because it carries the structured result and the same JSON again as text (the protocol's
  recommendation for compatibility).
- Both routes deliver the same GLB (185,236 bytes, the same SHA-256) for the same accepted revision.
- The existing route's numbers are identical at the base and at the final revision: the historical
  route was not changed.

## The same one-part edit at 18 and at 100 parts

| Fixture | Source objects | Edit result bytes | Changed parts listed | GLB handle after the edit |
| --- | ---: | ---: | ---: | --- |
| Keyed rack | 18 | 1,495 (1,404 before review 1) | 1 | `ready` |
| `examples/authoring/rack-100` | 100 | 1,154 (1,064 before review 1) | 1 | `not_ready` within the 10 s wait; the export then **fails** at the service's ordinary 30,000 ms ceiling (about 32 to 35 s on this host) |

Neither result holds an entry for an unchanged part. The 100-part result is smaller only because
its GLB handle is not ready. No byte target is set for the 100-part fixture.

## New measures with no earlier value

| Measure | Value | Source |
| --- | --- | --- |
| Time from an accepted edit to the delivered preview image (model sessions) | 20.6 to 27.7 s (four cases) | [evidence/SESSIONS.json](evidence/SESSIONS.json) |
| Render of the four-view contact sheet in Blender 5.2.5 (Cycles, CPU, 24 samples) | about 16 to 20 s, including Blender's start | [evidence/PROTOCOL-CASES.json](evidence/PROTOCOL-CASES.json), render section |
| GLB export by the existing service, keyed rack | about 5.3 s | timing of the service's `export` during development |
| Card and help topics | card 2,236 bytes at the candidate (1,482 when the model sessions ran); help topics 250 to 530 bytes | `python -m ontokin.authoring card`; [registry](../../../ontokin/authoring/registry.py) |
| Model interventions | none in three sessions | [ACCOUNT.md](ACCOUNT.md) |
| Invalid-edit recovery | both refusals left the accepted revision unchanged; the model's next edit was accepted | [ACCOUNT.md](ACCOUNT.md) |

Tessellation time and memory: not applicable; this scope adds no tessellation.

## Reproduce

From the root of a checkout at the named revision, with outputs outside the checkout:

```bash
.venv/bin/python -B docs/engineering/authoring-loop-c276/measure/measure_routes.py --route agent0.2 --output-dir ../OntoKin-local/c276/measures/NEW_NAME
```

```bash
.venv/bin/python -B docs/engineering/authoring-loop-c276/measure/measure_routes.py --route author0.1 --output-dir ../OntoKin-local/c276/measures/NEW_NAME
```

```bash
.venv/bin/python -B docs/engineering/authoring-loop-c276/measure/measure_routes.py --route author0.1 --adapter --output-dir ../OntoKin-local/c276/measures/NEW_NAME
```

```bash
.venv/bin/python -B docs/engineering/authoring-loop-c276/measure/measure_routes.py --route author0.1 --fixture examples/authoring/rack-100/bundle.json --output-dir ../OntoKin-local/c276/measures/NEW_NAME
```

The base run used the first command at `baf1d7c9`, whose `ontokin/` tree and `pyproject.toml`
equal the base revision's.
