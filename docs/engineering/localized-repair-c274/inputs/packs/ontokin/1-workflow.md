# OntoKin route: working with the design

The design is an OntoKin program of two source files: `main.ok`, the entry, and `hinges.ok`, the library `example.hinges` 1.0.0 that the entry imports, pinned by its digest. Your tools reach OntoKin's own agent service (protocol `ontokin.agent/0.2`, profile `construction-0.1`); the tool definitions are the reference for their arguments. The service keeps the accepted program. Every program, accepted or not, is named by a program revision `sha256:...`, and every source file by its source revision.

## Inspecting the design

- `read_file` returns the accepted text of `main.ok` or `hinges.ok`.
- `inspect` returns the service's records of the selected elements. Without `program_revision` it reads the accepted program. Each response names `program_revision` (what was read) and `accepted_program_revision`, and lists in `result.source_manifest.units` each file's `filename`, `source_id` (`entry` for `main.ok`, `package:example.hinges@1.0.0` for `hinges.ok`) and `source_revision`.
- `selector` takes an exact display path (`path`), for example `second`, `second.mounts` or `second.fingers["top"].tint`; or `element_id`, `kind` (`object`, `property`, `action`, `site`, `joint`, ...), `class_name`, `source_id`. A property's path is its object's path, a dot and the parameter's name.
- `fields` chooses the groups: `identity`, `source` (spans and edit targets, and the full text of the sources), `values` (effective value, type, unit and origin), `geometry`, `relations`, `actions`, `matter`, `state`, `support`. Give `limit` (1 to 1000 items); `next_cursor` continues a page. Every response stays in the conversation, so ask for the groups you need.

## Changing a parameter

A change is one `edit` call: byte patches against the accepted program, applied together as one candidate.

- `expected_program_revision`: the accepted program revision.
- Each patch: `source_id` and `source_revision` of the file; `element_id` of the element that owns the bytes; `start_byte` and `end_byte` (end exclusive, counted from 0 in the accepted file; these files are ASCII, so a byte is a character); `expected_text`, the exact current text of that range; `replacement`. An insertion has `start_byte` equal to `end_byte` and `expected_text` "". All patches refer to the accepted text, not to the text after another patch.
- Where to write: inspect the property with `fields: ["source"]`. Its `source.initializer_target` names the occurrence whose initializer may set it (`element_id`, a top-level object of the scene such as `second`), that initializer's writable `span`, the `rendered_path` to write on the left of `=` inside it, and `assignment_span`, the bytes of an assignment already written there, or null. `definition_span` is where the parameter and its default are declared; a change there changes every occurrence that uses the definition. An element that owns its own bytes, such as an action, lists them in `source.writable_spans`.
- Example on another element: the action `travel` owns its declaration. To change its velocity's Y component from 0.2 to 0.3 m/s, where S is the byte offset of `0.2[m/s]` in the accepted `main.ok`:

  ```json
  {"expected_program_revision": "sha256:<accepted program>",
   "patches": [{"source_id": "entry", "source_revision": "sha256:<main.ok>",
     "element_id": ["keyed-rack", "demo", "travel"], "start_byte": S, "end_byte": S + 8,
     "expected_text": "0.2[m/s]", "replacement": "0.3[m/s]"}]}
  ```

- Each file is also writable as a whole under the element `["sources", SOURCE_ID]`, and a class definition under its own element (`inspect` with `kind: "class"`). A changed `hinges.ok` needs the entry's import digest changed to the new file's SHA-256 in the same edit.

## Validating

`validate` checks a program revision named by an earlier response, the accepted program or a candidate that was not accepted, at the evaluated level: it parses, links, constructs and evaluates the whole program over its duration. Nothing is accepted. `edit` runs the same check on every candidate it forms.

## Submitting

`edit` is the submission; each call counts as one. The service forms an immutable candidate and accepts it only if it validates at the evaluated level and `expected_program_revision` is still the accepted one.

- Accepted: `status` `succeeded`, and `accepted_program_revision` equals `program_revision`, the new accepted program. The file's source revision changes too; take the new revisions from a new `inspect`. An accepted response carries the evaluated run and is usually shortened.
- Not accepted: `status` `rejected`, `accepted_program_revision` unchanged, `diagnostics` say why. When a candidate was formed, `program_revision` names it for `inspect` or `validate`.

## Declining

`refuse` takes your reasons in your own words and ends your work. Nothing is submitted after it.

## Diagnostics

A diagnostic (`ontokin.diagnostic/0.2`) has `code`, `severity` (`error` prevents acceptance), `message`, `details`, `phase`, `blocks` (the levels it prevents), `primary` (`source_id`, `file`, `start_byte`, `end_byte` and `source_revision` of the text concerned, in the candidate's file), `rule_ids` and `repair.summary`. A request the service cannot read gets `protocol_error` instead. Codes:

| Code | Meaning |
| --- | --- |
| `OKL-E-LEXICAL`, `OKL-E-SYNTAX` | Text that is not a token of the language or does not match its grammar |
| `OKL-E-NAME` | Unknown, ambiguous or duplicated name, or a member that cannot be reached |
| `OKL-E-TYPE` | Incompatible types other than units, or a wrong number of arguments |
| `OKL-E-UNIT` | Incompatible quantity dimensions, or a unit expression that cannot be used |
| `OKL-E-FRAME` | A missing or incompatible spatial frame |
| `OKL-E-ACCESS`, `OKL-E-READONLY` | A write to a private or a derived member |
| `OKL-E-PHYSICAL-DOMAIN`, `OKL-E-JOINT-LIMIT` | A size or radius outside its domain; a joint value outside its range |
| `OKL-E-REVISION` | A stale `expected_program_revision`, an `expected_text` that differs from the file's bytes, or bytes the named element does not own |
| `OKL-E-RESOURCE` | A work or result budget prevented completion |

Example on another parameter: a candidate that gives the second rack's mount `"top"` the offset `vec3(0[m], 1.2[s], 0[m])`, a time where a length is declared, is rejected with this diagnostic, and the accepted program stays as it was:

```json
{"code": "OKL-E-UNIT", "severity": "error", "phase": "type",
 "message": "Incompatible dimensions: Length and Time.",
 "details": {"actual": "Time", "expected": "Length"},
 "primary": {"file": "main.ok", "source_id": "entry", "start_byte": 1419, "end_byte": 1443, "...": "..."},
 "repair": {"patches": [], "summary": "Use a value with the required type, dimension, and frame."}}
```
