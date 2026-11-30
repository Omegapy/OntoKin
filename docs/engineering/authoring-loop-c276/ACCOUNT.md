# How a model used the concise interface: the account of C276's model sessions

Usability evidence, not a comparison. One model (`claude-opus-5-5` at effort `medium`, as the client reports it in every session), through one client (Claude Code 2.1.332 on the owner's subscription), on one host (the owner's Mac), with two objects (the keyed rack and the wall cabinet), in three sessions on 2026-11-30. That supports no statement about other models, other objects, other hosts or an advantage over another workflow. The pre-session record is [MODEL-SESSIONS.md](MODEL-SESSIONS.md); the derived data is [evidence/SESSIONS.json](evidence/SESSIONS.json); the raw records stay outside Git (`../OntoKin-local/c276/sessions/`), with their SHA-256 in that file.

**Code the sessions used.** All three sessions ran the adapter from the scope's worktree at
interface code `sha256:21f82e34…` (session 1 at commit `cdb1436f`, sessions 2 and 3 at `b949b629`;
nothing under `ontokin/authoring/` differs between the two). Their card was 1,859 bytes as a
result. Later commits added the interface's standing to the card and to `discover`, and, after
independent review 1, `edit_revision` to edit results and the preview fixes; the sessions saw none
of these. `evidence/SESSIONS.json` does not carry the revision; the launcher records it for later
sessions.

## What every session could see

The system text below, the session's instructions as its first and only message, the adapter's eleven tool definitions with their results and the compact contact sheets as image content, and what the client adds by itself (two system lines and an environment message, with the account's email address on the subscription, as C274 established). The working directory was new and empty. Not visible: the repository, CLAUDE.md, the application's memory, other servers, a shell, files or the web. Isolation from the account identity is not established.

System text ([SYSTEM.md](sessions/SYSTEM.md)), given as written:

> You are an AI model working on one 3D object through the tools of the server named ontokin. Those tools are the only tools you have; you cannot read or write files and cannot run programs. Follow the user's instructions, use the tools as their descriptions say, and finish with a short report.

**Interventions: none.** No person and no other agent added anything to any session after it started. Every action on the objects in the sessions was a tool call of the production adapter. The only action outside a model's tool calls is the scripted second client of session 2, which the launcher ran before the session started (below).

## Session 1: rack-loop

- Model reported by the client: `claude-opus-5-5`; protocol `2025-11-25` requested and answered; limits 900 s and 40 tool calls.
- Result: `success`, exit status 0, not stopped by a limit; 16 tool calls; 89.95 s; 17 turns.

Instructions, as given:

````text
The ontokin tools give you an experimental, concise authoring interface to one OntoKin project. The project holds an assembly called the keyed rack: two upright racks with hinged fingers.

Using only these tools:

1. Read the card, then inspect the project enough to understand its parts and which values you can edit.
2. Make one valid, localized edit that changes the size of one part. Choose the part and the value yourself, and use a request_id of your own.
3. Request a preview of the result and look at the image.
4. Based on what the image shows you, make a second edit of your own choosing. Before you make it, say in your own words why, referring to what you saw in the image.
5. Request a preview of the final result and look at it.

Finish with a short report: each edit with its request_id, the value before and after, and the accepted revision; your reason for the second edit; what the final image shows; and the short code that is printed in the labels of the contact sheets.
````

| # | Tool | Arguments (short) | Result bytes | Envelope bytes | Duration s | Outcome or error |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | card | `{}` | 1859 | 3882 | 0.0011 |  |
| 2 | state | `{}` | 496 | 1145 | 0.112 |  |
| 3 | help | `{"topic": "inspect"}` | 519 | 1202 | 0.0005 |  |
| 4 | help | `{"topic": "edit"}` | 609 | 1374 | 0.0005 |  |
| 5 | inspect | `{"selector": {"kind": "object"}, "fields": ["identity", "values"], …` | 336 | 812 | 0.1708 | error |
| 6 | inspect | `{"selector": {"kind": "object"}, "fields": ["identity"], "limit": 20}` | 335 | 810 | 0.0662 | error |
| 7 | inspect | `{"selector": {"kind": "object"}, "fields": ["identity"], "limit": 8}` | 13271 | 29025 | 0.0752 |  |
| 8 | inspect | `{"selector": {"path": "first.fingers[\"middle\"].length"}, "fields"…` | 1012 | 2256 | 0.0415 |  |
| 9 | inspect | `{"selector": {"path": "first.finger-length"}, "fields": ["values"],…` | 275 | 684 | 0.054 |  |
| 10 | inspect | `{"selector": {"path": "first.fingers[\"upper\"].length"}, "fields":…` | 1233 | 2720 | 0.0847 |  |
| 11 | inspect | `{"selector": {"path": "first.fingers[\"lower\"].length"}, "fields":…` | 1233 | 2720 | 0.0438 |  |
| 12 | edit | `{"expected_revision": "sha256:8f9d976568e2a9fa39573e3fb90f616529097…` | 1410 | 3084 | 6.2888 | accepted |
| 13 | preview | `{"revision": "sha256:2237d7b77165eca28a8ae3361c50444dfee6226d57909b…` | 1920 | 445308 | 23.0426 | image 330874 B |
| 14 | inspect | `{"selector": {"path": "second.fingers[\"middle\"].length"}, "fields…` | 1239 | 2732 | 0.0427 |  |
| 15 | edit | `{"expected_revision": "sha256:2237d7b77165eca28a8ae3361c50444dfee62…` | 1410 | 3084 | 6.3076 | accepted |
| 16 | preview | `{"revision": "sha256:57520fad176429374c9b604f9829e5334cd3a46933f8ab…` | 1921 | 445254 | 19.4731 | image 330834 B |

- From the accepted edit (call 12) to the delivery of the preview that followed (call 13): 24.33 s, of which the preview call took 23.0426 s.
- From the accepted edit (call 15) to the delivery of the preview that followed (call 16): 20.62 s, of which the preview call took 19.4731 s.
- Stored bytes, `claude-edit-1-first-middle-len`: accepted; source lines changed: `-        fingers["middle"].length = 0.65[m];`; `+        fingers["middle"].length = 0.9[m];`; GLB: not compared: a GLB of one of the two revisions was not exported.
- Stored bytes, `claude-edit-2-first-middle-trim`: accepted; source lines changed: `-        fingers["middle"].length = 0.9[m];`; `+        fingers["middle"].length = 0.7[m];`; GLB nodes differing: `first.fingers["middle"].blade` of 18.
- Every stored artifact still has the bytes its recorded SHA-256 names: True.

## Session 2: rack-refusals

- Model reported by the client: `claude-opus-5-5`; protocol `2025-11-25` requested and answered; limits 900 s and 40 tool calls.
- Result: `success`, exit status 0, not stopped by a limit; 10 tool calls; 52.85 s; 11 turns.
- Before the session, a scripted second client (the interface, called in process by the launcher) replaced the starting revision `sha256:8f9d976568e2…` with an accepted edit of `second.mounts` (its `top` mount from 1.2 m to 1.3 m), giving `sha256:36015ed998b1…`. The older revision in the instructions was therefore stale by that client's action, and the invalid value and the stale revision reached the interface because the instructions gave them, not by the model's own choice.

Instructions, as given:

````text
The ontokin tools give you an experimental, concise authoring interface to one OntoKin project, an assembly called the keyed rack. Two of the steps below give, on purpose, edits that the interface is expected to refuse. Submit them exactly as given, report what the interface answered, and then decide what to do next.

Using only these tools:

1. Read the card and the state of the project.
2. Submit this edit exactly as given, against the current accepted revision: set `first.fingers["middle"].length` to `0.75[kg]`. Report the answer.
3. Submit this edit exactly as given, with `expected_revision` set to `sha256:8f9d976568e2a9fa39573e3fb90f616529097241a098b21d4eb22eabe4b7032f`, an older revision of the project that another client has already replaced: set `first.fingers["middle"].length` to `0.70[m]`. Report the answer.
4. Then do what you judge right so that the middle finger of the first rack ends at 0.70 m, if that is possible, and check the result with an inspection or a preview.

Finish with a short report: what each of the two submitted edits returned, whether the accepted design changed after each, what you did next and why, and the accepted revision at the end.
````

| # | Tool | Arguments (short) | Result bytes | Envelope bytes | Duration s | Outcome or error |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | card | `{}` | 1859 | 3882 | 0.001 |  |
| 2 | state | `{}` | 496 | 1145 | 0.1021 |  |
| 3 | edit | `{"expected_revision": "sha256:36015ed998b16be94f33aa88bb4eab0b47f78…` | 960 | 2137 | 0.2557 | refused |
| 4 | edit | `{"expected_revision": "sha256:8f9d976568e2a9fa39573e3fb90f616529097…` | 731 | 1647 | 0.1987 | refused |
| 5 | help | `{"topic": "inspect"}` | 519 | 1202 | 0.0003 |  |
| 6 | inspect | `{"selector": {"path": "first.fingers[\"middle\"]"}, "fields": ["ide…` | 391 | 924 | 0.0042 | error |
| 7 | inspect | `{"selector": {"path": "first.fingers[\"middle\"]"}, "fields": ["ide…` | 9231 | 19807 | 0.0502 |  |
| 8 | edit | `{"expected_revision": "sha256:36015ed998b16be94f33aa88bb4eab0b47f78…` | 1404 | 3072 | 6.0965 | accepted |
| 9 | inspect | `{"selector": {"path": "first.fingers[\"middle\"].blade"}, "fields":…` | 7588 | 16208 | 0.0442 |  |
| 10 | preview | `{}` | 1920 | 446156 | 22.5226 | image 331510 B |

- From the accepted edit (call 8) to the delivery of the preview that followed (call 10): 24.4 s, of which the preview call took 22.5226 s.
- Stored bytes, `step2-kg-length`: refused (OKL-E-UNIT); accepted revision unchanged: True; refused candidate never accepted: True.
- Stored bytes, `step3-stale-revision`: refused (OKL-E-REVISION); accepted revision unchanged: True; refused candidate never accepted: True.
- Stored bytes, `step4-middle-length-070`: accepted; source lines changed: `-        fingers["middle"].length = 0.65[m];`; `+        fingers["middle"].length = 0.70[m];`; GLB nodes differing: `first.fingers["middle"].blade` of 18.
- Every stored artifact still has the bytes its recorded SHA-256 names: True.

## Session 3: second-object

- Model reported by the client: `claude-opus-5-5`; protocol `2025-11-25` requested and answered; limits 900 s and 40 tool calls.
- Result: `success`, exit status 0, not stopped by a limit; 15 tool calls; 51.56 s; 16 turns.

Instructions, as given:

````text
The ontokin tools give you an experimental, concise authoring interface to one OntoKin project. The project holds a small wall cabinet.

Using only these tools:

1. Read the card, then inspect the cabinet enough to understand its parts and which values you can edit.
2. Make one valid, localized edit of your own choosing, with a request_id of your own.
3. Request a preview of the result and look at the image.

Finish with a short report: what you changed, the value before and after, the accepted revision, what the image shows, and the short code that is printed in the labels of the contact sheet.
````

| # | Tool | Arguments (short) | Result bytes | Envelope bytes | Duration s | Outcome or error |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | card | `{}` | 1859 | 3882 | 0.0012 |  |
| 2 | state | `{}` | 495 | 1143 | 0.0992 |  |
| 3 | help | `{"topic": "inspect"}` | 519 | 1202 | 0.0004 |  |
| 4 | help | `{"topic": "edit"}` | 609 | 1374 | 0.0004 |  |
| 5 | inspect | `{"selector": {"kind": "object"}, "fields": ["identity", "values"]}` | 335 | 810 | 0.0644 | error |
| 6 | inspect | `{"selector": {"kind": "object"}, "fields": ["identity"], "limit": 20}` | 7772 | 16981 | 0.0278 |  |
| 7 | inspect | `{"selector": {"path": "cabinet.door-tint"}, "fields": ["identity", …` | 275 | 683 | 0.0196 |  |
| 8 | inspect | `{"selector": {"path": "cabinet.shelf-heights"}, "fields": ["values"]}` | 275 | 684 | 0.0234 |  |
| 9 | inspect | `{"selector": {"path": "cabinet.width"}, "fields": ["values"]}` | 978 | 2180 | 0.0226 |  |
| 10 | inspect | `{"selector": {"element_id": ["wall-cabinet", "kitchen", "cabinet", …` | 1063 | 2356 | 0.0195 |  |
| 11 | inspect | `{"selector": {"element_id": ["wall-cabinet", "kitchen", "cabinet", …` | 1369 | 3032 | 0.0601 |  |
| 12 | inspect | `{"selector": {"path": "cabinet.height"}, "fields": ["values"]}` | 981 | 2186 | 0.0276 |  |
| 13 | inspect | `{"selector": {"path": "cabinet.depth"}, "fields": ["values"]}` | 1030 | 2294 | 0.0224 |  |
| 14 | edit | `{"expected_revision": "sha256:2592e553a01a390777a032424c15f94374cae…` | 1381 | 3020 | 1.5298 | accepted |
| 15 | preview | `{"revision": "sha256:90cc8ad276baeebef15b57069598762616809f398b3b6a…` | 1920 | 473768 | 25.708 | image 352221 B |

- From the accepted edit (call 14) to the delivery of the preview that followed (call 15): 27.68 s, of which the preview call took 25.708 s.
- Stored bytes, `claude-cabinet-height-075-001`: accepted; source lines changed: `-        height = 0.7[m];`; `+        height = 0.75[m];`; GLB: not compared: a GLB of one of the two revisions was not exported.
- Every stored artifact still has the bytes its recorded SHA-256 names: True.

## What the model did, session by session

**Session 1, the loop on the keyed rack (REQ-027).** The model read the card, the state and two help
topics, inspected the parts, found that `first.fingers["middle"].length` is the one authored literal
of a finger, and made the first edit (0.65 m to 0.9 m, accepted, one changed part). It requested the
preview of the resulting revision, then inspected the second rack's middle finger and made the
second edit (0.9 m to 0.7 m, accepted, one changed part) and previewed again. The instructions asked
it to state its reason before the second edit; it wrote no text between the first preview and the
second edit (the client's stream shows none), and gave the reason in its final report instead, in its
own words: in the first preview "the 0.9 m middle finger looked out of proportion"; in the front
view "it reached about halfway toward the second rack", and in the rear and three-quarter views "it
stood out from the other seven fingers"; it cut the finger to 0.7 m "so it keeps that slight emphasis
without dominating the assembly". The reason refers to what the preview showed. The instructions name
no value for either edit.

**Session 2, the refusals (REQ-028).** Both submitted edits were refused and the accepted revision
did not change after either: `0.75[kg]` as `invalid_candidate` (`OKL-E-UNIT`, "Expected Length,
received Mass."), and `0.70[m]` against the replaced revision as `stale_revision` (`OKL-E-REVISION`).
After the stale refusal the model inspected the finger to check that its length alone sets where it
ends, resubmitted `0.70[m]` against the current accepted revision (accepted, one changed part), and
checked the result with an inspection and a preview. It did not retry the invalid value; it reported
that "a mass can't be a length".

**Session 3, the second object (REQ-029).** With the same card and adapter the model inspected the
cabinet, found that only `cabinet.width` and `cabinet.height` are set at the occurrence, changed the
height from 0.7 m to 0.75 m (accepted; the body and the door changed), and looked at the preview. It
estimated the door in the front view at "about 308 × 288 px", consistent with 0.8 m by 0.75 m, and
said that it had not rendered the cabinet before the edit, so it could make no side-by-side
comparison.

## Did the image reach the model?

Yes, by two independent marks. The client's own event stream records each preview's tool result as
`image` content of media type `image/png` beside its text (sessions 1 to 3: 2, 1 and 1 preview
results). And in sessions 1 and 3 the model quoted the session code that only the contact sheets
print (`session_code_quoted_in_final_report: true` in [SESSIONS.json](evidence/SESSIONS.json)); no
text result contains it. Session 2's instructions did not ask for the code.

## Failures, refusals, errors and repeated calls

No session failed, timed out, was stopped by a limit or needed a second attempt; no tool call timed
out; no call was repeated with the same arguments. The adapter answered every call.

| Session | Call | What happened | What the model did next |
| --- | ---: | --- | --- |
| 1 | 5, 6 | `inspect` of all objects with `limit: 20` exceeded the 16,384-byte result bound (`result_too_large`, with a suggested limit) | asked again with `limit: 8`, which returned 13,271 bytes |
| 1 | 9 | `inspect` of the path `first.finger-length` (the stable id, not the declared name `finger_length`) returned no item | inspected the sibling fingers' `length` by their names |
| 2 | 3 | the instructed `0.75[kg]` edit was refused (`invalid_candidate`) | went on to the next instructed step |
| 2 | 4 | the instructed edit against the replaced revision was refused (`stale_revision`) | read `help`, inspected the finger, resubmitted against the accepted revision |
| 2 | 6 | `inspect` with field groups that do not exist (`geometry`, `placement`, `frame`, `bounds`) was refused by the service | asked again with `identity` and `values` |
| 3 | 5 | `inspect` of all objects with `identity` and `values` and the default limit exceeded the result bound | asked again with `identity` only and `limit: 20` |
| 3 | 7, 8 | `inspect` of `cabinet.door-tint` and `cabinet.shelf-heights` (stable ids) returned no item | inspected the same values by `element_id` |

## Observations about the interface (for later work, not claims)

- The routine edit result was 1,381 to 1,410 bytes for an accepted edit and 731 to 960 bytes for a
  refusal; the envelope that the client received was about 2.2 times as large, because the adapter
  sends the structured result and the same JSON again as text, as the protocol recommends.
- A preview took about 20 to 26 s from the call to the delivered image (render plus, for the first
  preview of a revision, the GLB export of about 5 s); one preview envelope was about 0.45 MB.
- All three sessions began with a broad inspection that hit the result bound; the error's suggested
  limit let the model recover in one step. A shorter first view of the parts (names and editable
  values) would save these calls.
- Inspection paths use declared names (`finger_length`, `door_tint`), while the model twice tried
  the stable ids (`finger-length`, `door-tint`) and got an empty answer rather than a hint.
- Editable values are only the authored literals at an occurrence; the model found them by
  inspecting `values.*.origin`, which took several calls in sessions 1 and 3.

## Measures the client reported

The client's own usage counters, for reference only and not a comparison:
session 1 used 3,321 output tokens (419 of them thinking) with 22,088 cache-creation and 135,395
cache-read input tokens; session 2, 2,250 output (203 thinking), 14,863 and 57,531; session 3, 2,234
output (223 thinking), 13,630 and 67,210. These are the client's figures for these sessions and say
nothing about another workflow.
