<!-- Generated from ontokin/authoring/registry.py. Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for names of the open project, which the served card and help give (section D9). -->

# inspect

inspect takes the service's selector (for example {"path": "‹object›.‹parameter›"} or {"kind": "object"}) and field groups (for example ["identity", "values"]). It returns the largest page of whole items that fits the result bound, at most limit (10 unless given, at most 20), with total and a short next_cursor: send it with the same arguments for the next page. Use a narrow selector; the full state is available page by page. components lists what instantiate can place (hosts: discover lists the language catalog). fields ["parameters"] (alone or with "identity") lists each selected object's parameters, inherited ones too (inherited: true): name, type, value, unit, origin, source text, editable and depends_on, without geometry. If one object's answer passes the result bound, inspect one property's path with ["values"].

Operations: inspect.
