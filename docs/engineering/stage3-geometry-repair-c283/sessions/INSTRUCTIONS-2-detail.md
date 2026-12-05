This session offers one MCP server, `car`. It gives you the experimental, concise authoring interface to one OntoKin project: the complete static exterior of an original compact passenger car, exterior only. In an earlier session its body was built from reusable body panels that take their dimensions and paint from the named dimensions of the object `car`. The project also declares reusable components for the glazing, the lamps and the wheel sets, and none of them is placed yet.

You have at most 80 tool calls for the whole session. Using only the tools of `car` (each tool result has a size bound, so inspect a few items or field groups at a time):

1. Read the card, then inspect what `car` holds and its dimensions. Note the accepted revision.
2. Find the reusable glazing, lamp and wheel set components, and inspect their parameters.
3. Add the glazing over the body's window openings, the front and rear lamps, and a wheel set at each of the four wheels, through the interface's construction action. Each must follow the car: give each of its dimension parameters the matching dimension of `car`, so that a later change of `car` moves or reshapes it with the body.
4. Inspect the result, then request a preview and look at the image: the glazing should cover each window opening, each lamp should sit in its panel, and each wheel should sit in its arch.
5. If the image shows a problem that an ordinary edit can correct, make that one correction and preview again. Otherwise say why no correction is needed.

Finish with a short report: the components you added with their names and paths, how each takes its dimensions from `car`, what the preview showed, the correction you made and your reason (or why none), the accepted revisions, and the short code that is printed in the labels of the contact sheet.
