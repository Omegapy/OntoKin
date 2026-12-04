<!-- Generated from ontokin/authoring/registry.py. -->

# inspect

inspect takes the service's selector (for example {"path": "first.fingers[\"middle\"].length"} or {"kind": "object"}) and field groups (for example ["identity", "values"]). It returns at most 20 items and a cursor for the next page. Use a narrow selector; the full state is available page by page. discover lists the language catalog of the project's source profile with a text filter. fields ["parameters"] (alone or with "identity") lists each selected object's parameters, inherited ones too (inherited: true): name, type, value, unit, origin, source text, editable and depends_on, without geometry. If one object's answer passes the result bound, inspect one property's path with ["values"].

Operations: discover, inspect.
