# design

`assembly.py` is ordinary Python run by the build. It must define `PARTS`, a list of parts, each made by a function
of `route/parts.py`. Each part's first argument is its key; keys must be unique. Change a dimension by changing its
variable; parts whose values are bound to it follow. Add a part by adding a call to `PARTS`; remove one by removing
its call; replace one by changing its function and keeping its place. `edit` replaces one exact occurrence of
`old_text`; it fails when the text occurs zero or several times. `write` replaces the whole file.
