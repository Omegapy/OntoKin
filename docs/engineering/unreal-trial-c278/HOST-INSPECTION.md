# C278 host inspection before the installation

REQ-004, TASK-007. The inspection was observed at 2026-12-01T02:52:39Z (2026-11-30 19:52 MST),
before any download. Evidence: [HOST-INSPECTION.json](evidence/HOST-INSPECTION.json). This
inspection opens the preparation tally of the [task record](../../workflow/tasks/C278/task.json).
The requirements document's own observations of 2026-11-30 were not used in its place.

## The host as observed

| Item | Observed |
| --- | --- |
| Operating system | macOS 26.6.2, build 25G83, arm64 |
| Processor | Apple M3 Ultra, 28 cores (20 performance, 8 efficiency) |
| Graphics | Apple M3 Ultra, 60 cores, Metal 4 |
| Memory | 96 GiB |
| Clone's volume (engine, project, caches, captures, renders) | External solid-state APFS volume; about 2.54 TiB free |
| Internal disk (launcher and its support files; the second copy of the captures, as the owner chose) | APFS; about 489 GiB free |
| Xcode | Not installed. Active developer directory `/Library/Developer/CommandLineTools`; `xcodebuild` "requires Xcode" |
| Command line tools | 26.6.0 |
| Metal shader compiler | Not found: `xcrun --find metal` reports "unable to find utility" |
| Existing Unreal Engine or Epic Games Launcher | None found in `/Applications`, the shared Epic directories, the user's Epic application support, by Spotlight or among the processes |
| Load at inspection | Load average 3.3, 5.6 and 5.8 on 28 cores, 22 GB of memory unused. C277 works on the same host |

## Epic's requirements for the 5.8 line, as read then

Epic's [macOS development requirements, 5.8](https://dev.epicgames.com/documentation/en-us/unreal-engine/macos-development-requirements-for-unreal-engine?application_version=5.8)
were read on 2026-12-01 at about 02:54Z in the desktop application's built-in browser. A
page-fetching subagent returned the same 5.8 row. The page's header names the 5.8
documentation; the same page without the version query names 5.9.

| Requirement | Epic | Host | Verdict |
| --- | --- | --- | --- |
| Minimum operating system for running the engine or editor | Sonoma 14.5 | macOS 26.6.2 | Meets |
| Recommended operating system | "Latest macOS Sequoia 15" in the version row, "Latest macOS Sequoia 14" in the hardware table (the page is inconsistent) | macOS 26.6.2, newer than both | **Page does not say.** The first start tests it |
| Processor | Recommended Apple Silicon M3 | M3 Ultra | Meets |
| Memory | Recommended 32 GB or more | 96 GiB | Meets |
| Video card | Metal 1.2 compatible | Metal 4 | Meets |
| Disk space | Not stated. The installer's options dialog shows the space that the selected components need | 2.54 TiB and 489 GiB free | **Page does not say.** The installer's sizes are added before the download starts |
| Xcode (under "Developing with the Engine") | Minimum 26.0, recommended 26.1.1; "Xcode 26.4 is not compatible with Unreal Engine." | No Xcode, no Metal compiler | **Not met for development; page does not say for running.** The first start tests it |
| UE5 rendering features | Nanite and Virtual Shadow Maps on M2 or later (beta); Lumen hardware ray tracing and MegaLights on M2 or later (experimental) | M3 Ultra | Meets. The trial needs none of them |

**Two points stay open:**

- whether Unreal Engine 5.8.4 runs on macOS 26.6.2;
- whether the launcher-installed editor runs without Xcode and without an offline Metal shader
  compiler.

The "Running the Engine" table lists only the minimum operating system. Xcode stands under the
requirements for programmers. No page read says whether a project without C++ code needs Xcode.
The first start of the installed editor (TASK-009) is the test of both points.

- **Xcode:** a confirmed need for Xcode is reported to the owner as a blocker, with the versions
  above. Xcode is not installed under the approval (REQ-006).
- **macOS:** a confirmed incompatibility with macOS 26 is also reported to the owner as a blocker.

## The installation route, as Epic describes it

Source: [Install Unreal Engine, 5.8](https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine?application_version=5.8)
and [Download Unreal Engine](https://www.unrealengine.com/en-US/download), read on 2026-12-01
at about 02:53Z.

- **Launcher.** "To install Unreal Engine, you only need the Epic Games Launcher." Epic's
  download page links the macOS launcher installer at
  `https://launcher-public-service-prod06.ol.epicgames.com/launcher/api/installer/download/EpicGamesLauncher.dmg?productName=unrealEngine`.
  The launcher is part of the approved installation (REQ-006).
- **Sign-in.** "You must be signed in to download Unreal Engine." Signing in is the owner's step
  in person.
- **Agreements.** Installing an engine version asks the user to accept the Unreal Engine pricing
  options and the End User License Agreement: "You must accept both agreements in order to
  download Unreal Engine." Accepting them is the owner's step in person.
- **Install location.** It is chosen with "Browse" in the "Choose install location" dialog.
- **Components.** "Options" lists Core Components (Required), Starter Content, Templates and
  Feature Packs, Engine Source, Editor symbols for debugging, and Target Platform. The dialog
  "displays the storage space required for the components you select".

The trial requires the core components only. The project is written by a committed script, so
it needs no template. The trial uses no starter content. The engine is not rebuilt, so its source
is not needed. The editor's own log serves for crashes, so debugging symbols are not needed. The
trial targets no platform other than the macOS editor. TASK-008 records the sizes that the dialog
shows for each component.

The installer also places files outside `../OntoKin-local/`: the launcher application in
`/Applications`, and the launcher's support files and caches in the user's Library. TASK-008
lists each with its location.
