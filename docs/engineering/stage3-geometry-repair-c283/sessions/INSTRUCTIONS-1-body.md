This session offers one MCP server, `car`. It gives you the experimental, concise authoring interface to one OntoKin project with curved geometry: the prepared starting project of the complete static exterior of an original compact passenger car. It is an original design, not a production vehicle.

The project's object `car` holds the car's named dimensions and its paint: wheelbase 2,600 mm, front and rear overhang 850 mm each, body width 1,800 mm, overall height 1,450 mm, front and rear track 1,550 mm, ground clearance 140 mm, the tire 205/55 R16, and an arch crown clearance of 45 mm. It also holds dimensions derived from them, such as the axle stations, the half width, the roof height, the tire radius and the wheel arch's radius. It holds no component yet. The project declares reusable components that the interface can add to `car`: body panels, glazing, lamps and wheel sets. This session builds the body; a later session adds the rest.

You have at most 80 tool calls for the whole session. Using only the tools of `car` (each tool result has a size bound, so inspect a few items or field groups at a time):

1. Read the card and the help topics about construction, parametric geometry and inspection.
2. Find the reusable body panel components, and inspect their parameters and the dimensions of `car`.
3. Build the car's body from the body panels through the interface's construction action, every panel the body needs and nothing else yet. The body must follow the car: when you add a panel, give each of its dimension parameters the matching dimension of `car`, and its paint the paint of `car`, so that a later change of `car` changes the body.
4. Inspect the result, then request a preview and look at the image.
5. If the image shows a problem that an ordinary edit can correct, make that one correction and preview again. Otherwise say why no correction is needed.

Finish with a short report: the components you added with their names and paths, how each takes its dimensions and paint from `car`, what the preview showed, the correction you made and your reason (or why none), the accepted revisions, and the short code that is printed in the labels of the contact sheet.
