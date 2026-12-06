# Blender/Python design tools

One design of one assembly, an ordinary Python file (`assembly.py`) that the build turns into a GLB in Blender 5.2.5.
The accepted design is the one that the last successful `submit` accepted; your edits change only the working copy
until you submit it.

| tool | purpose | required arguments |
| --- | --- | --- |
| card | This card: the tools and the help topics. | none |
| help | Read one help topic. | topic |
| state | The accepted design: its revision, its parts (key, class, bounds), and whether the working copy differs from it. | none |
| read | Read a file of the design: `assembly.py`, `route/parts.py`, `route/common.py` or `route/build.py`. | path |
| write | Replace the whole working copy of `assembly.py`. | path, text |
| edit | Replace one exact occurrence of a text in the working copy of `assembly.py`. | path, old_text, new_text |
| build | Build the working copy in Blender and report its parts or its refusal; accepts nothing. | none |
| preview | Render the last successful build to a four-view sheet; the image is returned. | none |
| submit | Build the working copy and, if the build succeeds, accept it as the new accepted design. | none |

Supported: editing the design file (named dimensions, derived values, the list of parts); the supplied part functions
of `route/parts.py`; builds and submissions in the pinned Blender 5.2.5; four-view previews in the same Blender.

Limits: Only `assembly.py` can be written; `route/` is supplied and read-only. 16,384 bytes per result; 60 s per build
or submit, 180 s per preview, 30 s per other call.

Help topics: build, design, overview, parts, preview, refusals, submit. Call help with one topic.
