# C277 account of the model sessions

REQ-024, REQ-021 to REQ-023, TASK-043. Engineering evidence about one model working on these objects
through the concise interface on one host. It is not a benchmark and supports no statement about
other models, other objects or an advantage over another workflow.

## Who, how and under what authorization

- **Model:** `claude-opus-5-5` at effort medium, as the client reports it, through Claude Code 2.1.332
  on the owner's subscription; the owner chose the model and the client on 2026-11-30 and authorized
  at most eight sessions, each capped at 900 s and 40 tool calls ([OWNER-DECISIONS](OWNER-DECISIONS.md),
  [MODEL-SESSIONS](MODEL-SESSIONS.md)). Four sessions were run; none was stopped by a limit.
- **How a session starts:** `sessions/launch_session.py` creates fresh stores from committed bundles
  and starts the client headless with the production adapter (`python -m ontokin.authoring serve`)
  as its only tool source, its built-in tools removed, a new empty working directory, and the committed
  system text and instructions below as its only input. Nothing was added to any session: there were
  **no interventions**. The Director's session wrote no tool call of the model.
- **Objects:** the wheel and tire, the curved panel and the instrument housing (session 1); the wheel
  and tire (sessions 2 and 3); the instrument housing (session 4).
- **Raw records:** outside Git under `OntoKin-local/c277/sessions/`, archived with a second copy on the
  Mac's internal disk (OUTPUTS.json and SESSIONS.json give names and SHA-256).

## The system text, as given

```text
You are an AI model working on OntoKin 3D objects through the tools of the MCP servers that this session offers. Those tools are the only tools you have; you cannot read or write files and cannot run programs. Follow the user's instructions, use the tools as their descriptions say, and finish with a short report.
```

## Session 1: `checkpoint-specimens` (checkpoint (TASK-028))

Started 2026-12-01T04:20:10Z at repository revision `89518b3d`; 101.98 s, 26 tool calls, 27 turns, result `success`, exit status 0. Interventions: none. Session code `8MZG`, quoted in the final report: yes.

**Instructions, as given:**

```text
This session offers three MCP servers. Each gives you the same experimental, concise authoring interface to one OntoKin project with curved geometry:

- `wheel` holds a wheel and a tire;
- `panel` holds a curved panel with a window opening on each side;
- `housing` holds a small instrument housing with a display window and a bezel.

Using only these tools:

1. Read the card of one server; the three cards are the same.
2. For each of the three projects, inspect it enough to understand its parts and which values you can edit, then make one valid, localized edit of your own choosing, each with a request_id of your own:
   - in `wheel`, change one dimension of the wheel or of the tire;
   - in `panel`, change one dimension of a window opening;
   - in `housing`, change one dimension of the housing.
3. Request a preview of each result and look at the image.

Finish with a short report: for each project, what you changed, the value before and after, the accepted revision, what the image shows, and the short code that is printed in the labels of its contact sheet.
```

**Tool calls** (result and envelope in bytes, duration in seconds; an image's bytes where one was returned):

| # | Tool | Result | Envelope | Duration | Image | Error |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `wheel.card` | 2754 | 5686 | 0.0007 |  |  |
| 2 | `wheel.help` | 531 | 1226 | 0.0005 |  |  |
| 3 | `wheel.help` | 609 | 1374 | 0.0004 |  |  |
| 4 | `wheel.state` | 563 | 1287 | 0.276 |  |  |
| 5 | `wheel.inspect` | 7820 | 16801 | 0.1757 |  |  |
| 6 | `wheel.inspect` | 275 | 683 | 0.1674 |  |  |
| 7 | `wheel.inspect` | 1265 | 2777 | 0.1715 |  |  |
| 8 | `wheel.inspect` | 1008 | 2240 | 0.1698 |  |  |
| 9 | `wheel.edit` | 1467 | 3188 | 1.6681 |  |  |
| 10 | `wheel.preview` | 1970 | 488972 | 23.2498 | 363547 |  |
| 11 | `panel.state` | 563 | 1287 | 0.1995 |  |  |
| 12 | `panel.inspect` | 3308 | 7143 | 0.124 |  |  |
| 13 | `panel.inspect` | 275 | 683 | 0.122 |  |  |
| 14 | `panel.inspect` | 1004 | 2231 | 0.1213 |  |  |
| 15 | `panel.inspect` | 1013 | 2249 | 0.1245 |  |  |
| 16 | `panel.inspect` | 1010 | 2243 | 0.1219 |  |  |
| 17 | `panel.inspect` | 1006 | 2235 | 0.1193 |  |  |
| 18 | `panel.edit` | 1449 | 3152 | 1.1113 |  |  |
| 19 | `panel.preview` | 1970 | 444032 | 18.9877 | 329842 |  |
| 20 | `housing.state` | 565 | 1291 | 0.1434 |  |  |
| 21 | `housing.inspect` | 6896 | 14749 | 0.0821 |  |  |
| 22 | `housing.inspect` | 1380 | 3023 | 0.0782 |  |  |
| 23 | `housing.inspect` | 1026 | 2275 | 0.0766 |  |  |
| 24 | `housing.inspect` | 1023 | 2269 | 0.0763 |  |  |
| 25 | `housing.edit` | 1502 | 3265 | 0.6682 |  |  |
| 26 | `housing.preview` | 1978 | 492031 | 20.5187 | 365830 |  |

**Edits and refusals, as the stores show them:**

- `wheel-rimwidth-0p19-001`: accepted; source: `-        rim_width = 165[mm];`; `+        rim_width = 0.19[m];`
- `panel-windowtop-0p30-001`: accepted; source: `-        window_top = 330[mm];`; `+        window_top = 0.30[m];`
- `housing-depth-0p18-001`: accepted; source: `-        depth = 150[mm];`; `+        depth = 0.18[m];`

**The model's final report, as given:**

```text
I made one edit in each project and all three were accepted. Each one changes a single authored value and passed all checks with no diagnostics. All three previews rendered and I looked at each image. The short code printed in the labels is **8MZG** on all three contact sheets.

**Wheel** (request_id `wheel-rimwidth-0p19-001`)
- **Change:** rim width `wheel_tire.rim_width`, from 165 mm to 190 mm (0.19 m). The wheel takes its own rim width from this value.
- **Accepted revision:** `sha256:293c1372583fec94438514dfbc8ef8ac68667e7020499d65a9ffec7e4ecf204d`
- **Image:** a black tire around a silver dished rim with a centre bore, shown from front, side, rear and three-quarter. Only the wheel's geometry changed. The tire's own widths didn't follow the new rim width, and I can't tell from the image whether the wider rim still fits the tire's bead correctly.
- **Labels:** `rev 293c1372583f  code 8MZG`

**Panel** (request_id `panel-windowtop-0p30-001`)
- **Change:** top edge of the window opening `panel.window_top`, from 330 mm to 300 mm (0.30 m). The window is now 0.07–0.30 m high instead of 0.07–0.33 m, so it's shorter.
- **Accepted revision:** `sha256:26e109018978f88f1f1b4b7c20dfc7f661357c4d84eb881d989962dbea2e8912`
- **Image:** a red curved panel with a crowned top. The side view shows one rectangular window, and the three-quarter view shows the opening in the side wall, now with a wider strip of panel above it.
- **Labels:** `rev 26e109018978  code 8MZG`

**Housing** (request_id `housing-depth-0p18-001`)
- **Change:** housing depth `housing.depth`, from 150 mm to 180 mm (0.18 m). The window positions (0.04–0.11 m) still fit inside the deeper shell.
- **Accepted revision:** `sha256:cb565098ba3f3ce08e538889bccaff283b58baece2862170e12e31489afdba9d`
- **Image:** a blue-grey housing with rounded corners. The front view shows a silver ring-shaped bezel, the three-quarter view shows the display window as a large opening in the top face, and the side view shows the longer body with a curved underside. The shell's shape changed and the bezel moved to stay at the front.
- **Labels:** `rev cb565098ba3f  code 8MZG`
```

## Session 2: `material-preview` (completion (TASK-042))

Started 2026-12-01T07:58:17Z at repository revision `269d8649`; 75.18 s, 18 tool calls, 19 turns, result `success`, exit status 0. Interventions: none. Session code `W7SK`, quoted in the final report: yes.

**Instructions, as given:**

```text
This session offers one MCP server, `wheel`. It gives you the experimental, concise authoring interface to one OntoKin project with curved geometry: a wheel and a tire, with two basic materials, chrome on the wheel and rubber on the tire.

Using only its tools:

1. Read the card and the help topic about materials.
2. Inspect the project enough to find the wheel's and the tire's material values.
3. Change one factor of one of the two materials to a value of your own choosing, with a request_id of your own.
4. Request a preview of the result and look at the image.
5. From what the image shows, decide on one more edit of your own choosing that would improve the object's appearance or proportions. State your reason in one or two sentences before you make it, then make it, and request a preview again.

Finish with a short report: the material change with the value before and after, what the first image shows, your second edit and its reason in your own words, the accepted revisions, and the short code that is printed in the labels of the contact sheets.
```

**Tool calls** (result and envelope in bytes, duration in seconds; an image's bytes where one was returned):

| # | Tool | Result | Envelope | Duration | Image | Error |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `wheel.card` | 2996 | 6171 | 0.0013 |  |  |
| 2 | `wheel.help` | 672 | 1490 | 0.001 |  |  |
| 3 | `wheel.state` | 563 | 1287 | 0.2389 |  |  |
| 4 | `wheel.help` | 531 | 1226 | 0.0002 |  |  |
| 5 | `wheel.inspect` | 8215 | 17639 | 0.1897 |  |  |
| 6 | `wheel.inspect` | 1028 | 2275 | 0.1686 |  |  |
| 7 | `wheel.inspect` | 1021 | 2261 | 0.1865 |  |  |
| 8 | `wheel.inspect` | 1025 | 2270 | 0.1856 |  |  |
| 9 | `wheel.inspect` | 1027 | 2274 | 0.1894 |  |  |
| 10 | `wheel.inspect` | 1018 | 2256 | 0.1889 |  |  |
| 11 | `wheel.inspect` | 1021 | 2262 | 0.1842 |  |  |
| 12 | `wheel.edit` | 1471 | 3196 | 1.6466 |  |  |
| 13 | `wheel.preview` | 1962 | 484124 | 22.1784 | 359924 |  |
| 14 | `wheel.inspect` | 1031 | 2282 | 0.185 |  |  |
| 15 | `wheel.inspect` | 1037 | 2294 | 0.1858 |  |  |
| 16 | `wheel.inspect` | 1035 | 2294 | 0.188 |  |  |
| 17 | `wheel.edit` | 1548 | 3362 | 1.6157 |  |  |
| 18 | `wheel.preview` | 2095 | 485542 | 18.1345 | 360786 |  |

**Edits and refusals, as the stores show them:**

- `satin-chrome-roughness-01`: accepted; source: `-        wheel_roughness = 0.15;`; `+        wheel_roughness = 0.35;`
- `rim-18in-proportions-02`: accepted; source: `-        rim_diameter_inches = 16;`; `+        rim_diameter_inches = 18;`

**What it shows and what the model did next:**

- REQ-021 completion lines: a change of one basic material (the chrome's roughness 0.15 to 0.35), a preview delivered as an image (the code W7SK, printed only on the sheets, is quoted in the report), and a second accepted edit (rim 16 to 18 inches) whose reason the model states in its own words and which refers to the preview (the thick sidewall overpowered the small wheel).
- After the material edit the store read shows the tire unchanged in identity, geometry, materials and placement. The second edit changes the rim diameter, which couples the wheel and the tire by design; no unrelated sibling exists for it.
- Model's finding: The edit result listed the wheel's changed field as 'geometry' for a material-only change: for a parametric part the material is part of the geometry recipe, so changed_parts does not separate them.
- Model's finding: The preview re-framed for the grown object, as the framing rule discloses, which makes the two images harder to compare.

**The model's final report, as given:**

```text
I made both edits and both were accepted. The second one made only a small visible difference.

**Material values found**
- **Wheel (chrome):** colour rgba(0.9, 0.9, 0.92, 1), metallic 1, roughness 0.15.
- **Tire (rubber):** colour rgba(0.05, 0.05, 0.05, 1), metallic 0, roughness 0.9.

**Material change** (request `satin-chrome-roughness-01`)
- `wheel_tire.wheel_roughness` went from **0.15 to 0.35**, turning mirror chrome into a softer satin chrome.
- The edit result listed the wheel's changed field as "geometry" even though only the material changed. That is probably how the service labels changes, but it looked odd.

**What the first image showed:** a silver dished wheel with a small centre bore inside a matte black tire. The chrome had soft, wide highlights rather than sharp reflections. The tire's sidewall looked tall and heavy: the rim filled only about two-thirds of the tire's diameter in the side view. The front and rear views showed a plain tire band with rounded shoulders.

**Second edit** (request `rim-18in-proportions-02`)
- `wheel_tire.rim_diameter_inches` went from **16 to 18**.
- **Reason:** the thick black sidewall overpowered the small wheel, and a larger rim should look better balanced.
- **Result:** the change is real but small. The sidewall height comes from section width × aspect ratio and stays the same, so the whole wheel and tire grew together. The rim went from about 64% to about 67% of the overall diameter. The preview also re-framed itself because the larger object no longer fit the old framing, which makes the two images harder to compare side by side.
- Lowering `tire_aspect_ratio` (now 0.55) would thin the sidewall more noticeably.

**Accepted revisions**
1. Start: `sha256:1c3c52f9a764bb8fff89b32d74f3e7a4fa7c8e841010eba66932b3de08c505e2`
2. After the roughness edit: `sha256:c62fa0177f0c4a961f00d8ddcfca9974dc17405d6df8df95581e00721a73daf7`
3. After the rim edit (current): `sha256:9085e67d83c46ad15a909b4e0c01412e708e3a5f07cf27f5f977c8eb42ee70c3`

**Code in the contact-sheet labels:** **W7SK**, the same on both sheets. The `rev` part of the labels changed from `c62fa0177f0c` to `9085e67d83c4`.
```

## Session 3: `refusals` (completion (TASK-042))

Started 2026-12-01T07:59:57Z at repository revision `269d8649`; 27.9 s, 7 tool calls, 8 turns, result `success`, exit status 0. Interventions: none. Session code `3ECF`, quoted in the final report: no.

Before the model started, the launcher as the scripted second client set `wheel_tire.flange_height` to `13[mm]` (`1c3c52f9a764…` to `10bf4bfce775…`).

**Instructions, as given:**

```text
This session offers one MCP server, `wheel`. It gives you the experimental, concise authoring interface to one OntoKin project with curved geometry: a wheel and a tire. Another client has already changed this project after it was created.

Using only its tools:

1. Read the card.
2. Submit this edit exactly as given, against the accepted revision: set the tire's aspect ratio, whose path is `wheel_tire.tire_aspect_ratio`, to `0`. Report the answer. Then make a valid change of the same parameter, to a value of your own choosing, and report that answer.
3. Submit this edit exactly as given: set `wheel_tire.rim_width` to `170[mm]`, with `sha256:1c3c52f9a764bb8fff89b32d74f3e7a4fa7c8e841010eba66932b3de08c505e2` as the expected revision; that is the revision the project started with. Report the answer, then do what the answer tells you so that the rim width becomes 170 mm.

Finish with a short report: each answer as the interface gave it, what you did next after each, and the accepted revisions.
```

**Tool calls** (result and envelope in bytes, duration in seconds; an image's bytes where one was returned):

| # | Tool | Result | Envelope | Duration | Image | Error |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `wheel.card` | 2996 | 6171 | 0.0016 |  |  |
| 2 | `wheel.state` | 563 | 1287 | 0.2394 |  |  |
| 3 | `wheel.edit` | 1090 | 2391 | 0.5768 |  |  |
| 4 | `wheel.edit` | 1517 | 3297 | 1.652 |  |  |
| 5 | `wheel.edit` | 714 | 1609 | 0.356 |  |  |
| 6 | `wheel.inspect` | 1008 | 2239 | 0.1877 |  |  |
| 7 | `wheel.edit` | 1449 | 3151 | 1.6205 |  |  |

**Edits and refusals, as the stores show them:**

- `aspect-zero-1`: refused; diagnostics OKL-E-PARAMETRIC-VALIDITY; accepted revision unchanged: True; candidate never accepted: True
- `aspect-050-1`: accepted; source: `-        tire_aspect_ratio = 0.55;`; `+        tire_aspect_ratio = 0.5;`
- `rim-170-stale-1`: refused; diagnostics OKL-E-REVISION; accepted revision unchanged: True; candidate never accepted: True
- `rim-170-current-1`: accepted; source: `-        rim_width = 165[mm];`; `+        rim_width = 170[mm];`

**What it shows and what the model did next:**

- REQ-022: an invalid dimension (the tire's aspect ratio 0) and an edit against a replaced revision, both given by the instructions to be submitted as given (DEC-013); the stale revision was replaced by the launcher as the scripted second client before the model started.
- `aspect-zero-1`: refused, invalid_candidate, OKL-E-PARAMETRIC-VALIDITY ('Winding is inconsistent: an edge is used twice in the same direction', at the tire's geometry); the model then set 0.5, accepted. The diagnostic says what is wrong with the geometry and where, but names no source parameter (review 1, O8).
- `rim-170-stale-1`: refused, stale_revision, OKL-E-REVISION, naming the accepted revision; the model inspected and resubmitted against it, accepted.
- After each refusal the store read shows the accepted revision unchanged and the candidate never accepted; every artifact keeps the bytes its recorded SHA-256 names.
- both by the instructions; the replaced revision by the scripted second client

**The model's final report, as given:**

```text
Both edits are in: the tire's aspect ratio is now 0.5 and the rim width is now 170 mm. The two edits you gave exactly were refused first, as described below.

**1. Card:** I read it. The project uses the `parametric-0.1` profile on `ontokin.agent/0.2`. At the start, the accepted revision was `sha256:10bf4bfc…41583` with 3 parts. That differs from the starting revision you gave, because another client had already changed the project.

**2. Aspect ratio set to `0`** (against `sha256:10bf4bfc…41583`)
- **Answer:** `refused`, reason `invalid_candidate`. Diagnostic `OKL-E-PARAMETRIC-VALIDITY`: "Winding is inconsistent: an edge is used twice in the same direction." It was raised on `wheel_tire.tire` at `components.ok:3718-4851`. A ratio of 0 gives the tire no height, so its surface folds onto itself. The value would have gone from `0.55` to `0`. "The accepted revision is unchanged."
- **Next:** I set the same parameter to `0.5`, against the same revision.
- **Answer:** `accepted`, with validation `evaluated` and all stages valid. The value went from `0.55` to `0.5`. Changed parts: `wheel_tire.tire` (geometry and position) and `wheel_tire.wheel` (position).
- **New accepted revision:** `sha256:60dc39c9e389c823850ae53bd77f62e46e3906a3f6ee6fb39c9e1c0af51f4079`

**3. Rim width set to `170[mm]`, expecting the starting revision `sha256:1c3c52f9…c505e2`**
- **Answer:** `refused`, reason `stale_revision`. Diagnostic `OKL-E-REVISION`: "The edit's expected revision is stale." Next step given: "Inspect the accepted revision and edit against accepted_revision." Nothing was changed.
- **Next:** I inspected `wheel_tire.rim_width` on the accepted revision `…51f4079`. It was still 165 mm (0.165 m), as set in the source, so I resubmitted the same edit against that revision.
- **Answer:** `accepted`, with validation `evaluated` and all stages valid. The value went from `165[mm]` to `170[mm]`. The only changed part was `wheel_tire.wheel` (geometry).
- **Final accepted revision:** `sha256:9fc11b0073452a587099e25b7a9cc374ec81c76684b609b3453840ea510580a3`

**Accepted revisions, in order:**
1. `sha256:10bf4bfce77539fcba70de9a21f1e65d024d9be2d38f43c262209642beb41583` (the revision I found, after the other client's change)
2. `sha256:60dc39c9e389c823850ae53bd77f62e46e3906a3f6ee6fb39c9e1c0af51f4079` (aspect ratio 0.5)
3. `sha256:9fc11b0073452a587099e25b7a9cc374ec81c76684b609b3453840ea510580a3` (rim width 170 mm; current)

I didn't render a preview of the result.
```

## Session 4: `construction` (completion (TASK-042))

Started 2026-12-01T08:00:41Z at repository revision `269d8649`; 62.28 s, 19 tool calls, 20 turns, result `success`, exit status 0. Interventions: none. Session code `CJFD`, quoted in the final report: yes.

**Instructions, as given:**

```text
This session offers one MCP server, `housing`. It gives you the experimental, concise authoring interface to one OntoKin project with curved geometry: a small instrument housing with a display window on top and a chrome bezel ring on its front face.

Using only its tools:

1. Read the card and the help topic about construction.
2. Add a second, smaller chrome ring as a new part of the housing through the interface's construction action: on the front face, beside the existing bezel and clear of it, with a name, a position and a size of your own choosing.
3. Inspect the new part, then change one of its dimensions with an ordinary edit.
4. Request a preview and look at the image.

Finish with a short report: the new part's name and path, its identity as inspection reports it, its position and size, the dimension you changed with its value before and after, what the image shows, the accepted revisions, and the short code that is printed in the labels of the contact sheet.
```

**Tool calls** (result and envelope in bytes, duration in seconds; an image's bytes where one was returned):

| # | Tool | Result | Envelope | Duration | Image | Error |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `housing.card` | 2996 | 6171 | 0.0008 |  |  |
| 2 | `housing.help` | 946 | 2076 | 0.0004 |  |  |
| 3 | `housing.state` | 565 | 1291 | 0.141 |  |  |
| 4 | `housing.inspect` | 391 | 924 | 0.0054 |  | yes |
| 5 | `housing.help` | 531 | 1226 | 0.0005 |  |  |
| 6 | `housing.inspect` | 7372 | 15749 | 0.0832 |  |  |
| 7 | `housing.inspect` | 14884 | 31537 | 0.088 |  |  |
| 8 | `housing.inspect` | 1020 | 2264 | 0.0747 |  |  |
| 9 | `housing.inspect` | 1023 | 2270 | 0.0791 |  |  |
| 10 | `housing.instantiate` | 946 | 2104 | 0.1936 |  |  |
| 11 | `housing.help` | 609 | 1375 | 0.0004 |  |  |
| 12 | `housing.instantiate` | 1458 | 3168 | 0.6647 |  |  |
| 13 | `housing.inspect` | 2563 | 5544 | 0.0863 |  |  |
| 14 | `housing.inspect` | 1047 | 2320 | 0.0903 |  |  |
| 15 | `housing.inspect` | 1124 | 2492 | 0.0886 |  |  |
| 16 | `housing.inspect` | 1092 | 2416 | 0.0885 |  |  |
| 17 | `housing.inspect` | 1096 | 2424 | 0.0891 |  |  |
| 18 | `housing.edit` | 1465 | 3184 | 0.7885 |  |  |
| 19 | `housing.preview` | 1962 | 496480 | 18.5358 | 369191 |  |

**Edits and refusals, as the stores show them:**

- `add-aux-ring-1`: refused; diagnostics OKL-E-SYNTAX; accepted revision unchanged: True; candidate never accepted: True
- `add-aux-ring-2`: accepted; source: `+    public part aux_ring @ "aux-ring": Bezel {`; `+        parent_frame = self.frame;`; `+    }`; `+        aux_ring.offset = vec3(0.042[m], 0.0[m], 0.15[m]);` …
- `aux-ring-height-1`: accepted; source: `-        aux_ring.height = 0.004[m];`; `+        aux_ring.height = 0.006[m];`

**What it shows and what the model did next:**

- REQ-023: a construction through instantiate (a second chrome ring 'aux_ring' of class Bezel on the housing's front face), the new part's stable identity, an accepted edit of its height, and a preview (code CJFD quoted).
- add-aux-ring-1 was refused (OKL-E-SYNTAX) because the model wrote '8 mm' instead of '0.008[m]'; nothing changed; its retry was accepted. This invalid request is the model's own.
- After the construction and after the edit the store read shows the shell, the bezel and the housing unchanged in identity, geometry, materials and placement.
- The GLB of the resulting revision passes tools/verify_parametric_glb.py (mesh and normals) and the deviation-bound checker (at most 0.702 mm); the preview frames the complete object.

**The model's final report, as given:**

```text
I added a second, smaller chrome ring on the front face beside the existing bezel without touching it, then raised its height with an ordinary edit. The preview confirms the result.

**New part**
- **Name and path:** `aux_ring`, at `housing.aux_ring`. It's a new part of the `Bezel` class, added with the construction action (`instantiate`).
- **Identity as inspection reports it:**
  - element_id `["instrument-housing","instrument-housing-specimen","housing","aux-ring"]`
  - class_name `entry/instrument-housing/definitions/bezel`
  - role `aux-ring`
  - owner `["instrument-housing","instrument-housing-specimen","housing"]`
- **Position:** offset (0.042, 0, 0.15) m in the housing's frame.
  - z = 0.15 m is the front face, the same plane as the existing bezel.
  - The existing bezel is centred at the origin with an outer radius of 26 mm. The new ring spans x = 30–54 mm, so it leaves a 4 mm gap to the bezel and stays inside the 60 mm half-width.
- **Size:** inner radius 8 mm, outer radius 12 mm, height 6 mm (after the edit). Its material is chrome by default (metallic 1, color 0.9/0.9/0.92).

**Dimension changed:** I set `housing.aux_ring.height` from `0.004[m]` to `0.006[m]`, the same height as the main bezel.

**What the image shows:** The contact sheet has front, side, rear and three-quarter views of revision 5f368233f4a0. The front and three-quarter views show the large chrome bezel and, to its right, the smaller chrome ring. The two are clearly separate and both sit on the front face; the open display window is visible on top. The side view shows the rings sticking out from the front edge, and the rear view shows no rings. The service's import check passed.

**Accepted revisions:**
1. Starting point: `sha256:4271b7df4085073d799d33b5eaa3e806e5fdbf9e045758975429b37266a54821`
2. After adding the ring: `sha256:035889028ae5791f44b9c8b5dfcf459c92d6b05988df6aecd0f3a3b98a01bfba`
3. After the height edit (the one in the preview): `sha256:5f368233f4a0fda77b7c98455aae8c073de2b0e5a4db35229e6095f7fff8a175`

My first attempt to add the ring (`add-aux-ring-1`) was refused because I wrote the size as `8 mm` instead of `0.008[m]`. Nothing was changed, and the retry with the correct format was accepted.

**Code printed in the contact-sheet labels:** `CJFD`
```

## What these sessions show, within their limits

- On prepared specimens (session 1) and on the corrected specimens (sessions 2 to 4) the model made
  useful, localized edits through the public interface only, received previews as images, refused
  inputs were reported to it with the accepted revision named, and it recovered from each refusal.
- It changed a basic material and made a second edit justified by the preview (session 2), and it
  constructed a new component with the public construction action and edited it (session 4).
- Findings carried forward: a material-only change of a parametric part is listed as `geometry`
  among the changed parts; a validity refusal names the geometry and where, not the source
  parameter; values must be written in the source's unit syntax (`0.008[m]`), which the model
  learned from a refusal.
- Four sessions of one model on four small objects on one host. Nothing here measures speed, cost
  or quality against another model or workflow.- `model_refused_inspection`: Call 4, an inspect, was refused by the service ('fields requires distinct supported field groups', OKA-E-REQUEST); the model read the help next and inspected with valid field groups (call 6). It is the model's own invalid request.

