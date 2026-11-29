# C273 format validation and playback observation (TASK-027, REQ-019, DEC-010)

This is the Blender route's counterpart of C272's
[playback record](../../../localized-repair-c272/evidence/PLAYBACK.md). It uses the same
validator, the same offline viewer and C272's unchanged capture script.

## Tools

- The tools come from the `visual-verification` profile, prepared in the C273 worktree only,
  immediately before use, under DEC-010.
- The doctor shows the profile ready in that worktree at `156df75e`:
  [ENVIRONMENT.json](ENVIRONMENT.json) records its report, what the setup tool installed and how
  long each step took.
- Node.js 22.23.5 and npm 10.9.9. The setup tool installed the pinned packages of
  `tools/package-lock.json` into the worktree's `tools/node_modules`.
- Playwright's Chromium headless shell revision 1194 was already in Playwright's cache, so
  nothing was downloaded for it.

## Format validation

[VALIDATION.json](VALIDATION.json) is the report of
[`validate_glb.mjs`](../../harness/validate_glb.mjs). The script runs the committed Khronos
validator, `gltf-validator` 2.0.0-dev.3.10, on the bytes of each file. It was run at
2026-11-29T05:49Z on the two distinct GLB files that the Blender route delivered in the
package run at `2533f581`:

| File | State | Delivered as | Errors | Warnings | Infos | Hints |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `assembly-2570fd5d755a.glb`, 131,468 bytes | middle finger 0.65 m | the start of V1 and N1, the retained state of V2 and N1, the protocol exercise's start | 0 | 0 | 0 | 0 |
| `assembly-98aa6d82e04b.glb`, 131,428 bytes | middle finger 0.75 m | the retained state of V1 and of the protocol exercise's retry, the start of V2 | 0 | 0 | 0 | 0 |

Both files are in
[`package-run/2533f581/blender/deliveries/`](../package-run/2533f581/blender/deliveries/).
Every rebuild of the run reproduced its file byte for byte, so the rebuilt files have the same
two digests.

- The validator reports generator "Khronos glTF Blender I/O v4.3.47", glTF 2.0 and one
  animation for each file.
- No warning was reported, so none needs explaining.
- The report's `nodeCount` is null because the validator's information block has no node
  count. The reader of REQ-014 checks the nodes.

The script also gave the validator a copy of `assembly-2570fd5d755a.glb` cut to its first half
(65,734 bytes). It was refused with one error, `GLB_UNEXPECTED_END_OF_CHUNK_DATA`, which shows
that the validator reads the bytes it is given. Exit status 0 means both delivered files had
no error and the truncated copy was refused.

## The run at `3c59e828`

After review 1, the package ran again at `3c59e828`. Its Blender route delivered the same two
files byte for byte, `2570fd5d…` and `98aa6d82…` (the run's RESULTS.json and
[deliveries](../package-run/3c59e828/blender/deliveries/)). The validation and the playback
below therefore apply to that run's deliveries, which were not validated or played again.

## What was played

V1's edited delivery, the 0.75 m state: `assembly-98aa6d82e04b.glb`, SHA-256
`98aa6d82e04bdf3b8cfc8c0561546f65b2c85d74593980e0a61ac288e95700eb`, 131,428 bytes. It is the
retained artifact of case V1 in the package run at `2533f581`.

The viewer loaded the file from its actual bytes. [capture.json](capture.json) records the
digest of the file it loaded.

**Viewer configuration.**

- The project's offline viewer, `examples/visual/viewer.html` (SHA-256 `4ba8a020…`), with its
  committed bundle (SHA-256 `ced4c091…`). Both are unchanged since the scope's base `9b8a7427`.
- The file was loaded through the viewer's local-file input.
- Headless Chromium 141.0.7390.37 from Playwright 1.56.1, WebGL 2 on ANGLE/SwiftShader, at a
  viewport of 1440 × 1060.
- Joint markers, motion paths and the reference grid were on.
- Network requests were blocked. None was attempted, and no page or console error occurred.
- Driven by C272's unchanged
  [`inspect_playback.mjs`](../../../localized-repair-c272/inspect_playback.mjs) (SHA-256
  `ac7a5b0d…`) under Node.js 22.23.5 on the owner's Mac. The capture ran at
  2026-11-29T05:49Z, at revision `156df75e`.

**Times looked at.**

- Stepped frames at 0, 0.5, 1, 1.5 and 2 s.
- One frame after real playback: Play from 0 s, then Pause, which held at 0.633 s.

The six PNG frames are working evidence beside the clone (DEC-012). Their SHA-256 values are
in capture.json.

## What the requested motion is

C253's equations, not either route's output, define the motion:

- The first rack rises 0.2·t m along the viewer's vertical axis and stays at x = −1 m.
- Its middle blade turns about its pivot by θ(t) = (π/4)·min(t, 1).
- Its other blades move with it without turning.
- The second rack does not move.

At 0, 0.5, 1, 1.5 and 2 s the rack's height is 0, 0.1, 0.2, 0.3 and 0.4 m. The blade's angle at
those times is 0°, 22.5°, 45°, 45° and 45°. At 0.633 s they are about 0.127 m and 28.5°.

## What was seen

I looked at each of the six frames.

- **The scene.** The viewer shows the file as an imported scene: "Local GLB · numerical
  status unknown", and "No evaluator comparison is available for this file". Its
  export-evidence panel lists every tolerance as unknown. That is expected for a file without
  an OntoKin conformance report. At every stepped frame its object list holds 18 entries.
- **0 s.** Two grey racks stand upright on the grid. The left rack (`first`) carries three
  blue blades, all horizontal, and the middle one is visibly longer than the other two. The
  right rack (`second`) carries five horizontal blades. The inspector reads Y 0.000 for
  `first`.
- **0.5 s.** The left rack has risen; the inspector reads Y 0.100. Its middle blade has turned
  upward about its pivot, to roughly a quarter of a right angle. The upper and lower blades
  are still horizontal, and the right rack looks as it did at 0 s.
- **0.633 s, after Play and Pause.** The inspector reads (−1.000, 0.127, 0.000). The middle
  blade has turned further than at 0.5 s and less than at 1 s, and playback stopped where
  Pause was pressed.
- **1 s.** The middle blade points up and to the right at about 45°. The rack reads Y 0.200.
- **1.5 s.** The inspector reads (−1.000, 0.300, 0.000). The middle blade holds its 45° pose,
  and the arc of its motion path is drawn beside it. The right rack and its five blades are
  unchanged.
- **2 s.** The same 45° pose at Y 0.400, the end of the clip.

Throughout, only the left rack translates and only its middle blade rotates. The whole right
rack stays still. What was seen agrees with the requested motion at each time looked at.

## What this establishes and what it does not

This is one observation of recorded playback. It establishes that the Blender route's edited
V1 file loads and plays in the named viewer configuration, and that its motion looks as C253
requests at the times looked at. In OK-ENG-002 that is the meaning of actual playback.

It does not establish:

- **Numerical correctness.** The numbers come from the independent reader and the unchanged
  C255 checker in the case judgment of the package run. That judgment checks 126 poses of each
  start, retained and rebuilt delivery against the tolerances.
- **Continuous motion.** Only six frames were looked at.
- **Live behavior in any destination.** It shows no constraint solving, collision, physics or
  action execution anywhere. It is no statement about Blender's own viewport, Unreal, Godot or
  OpenUSD.

The GLB holds sampled motion only. The sites, relationships and actions of the assembly are
carried as `extras.assembly` producer claims, which the checks cross-check against the decoded
data.
