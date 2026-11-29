# C274 task sheet

Maintainers' note, never sent: the trial's composer sends only the text between a
`begin` marker and its `end` marker. The section `working-rules` is sent in every attempt on
both routes; exactly one request section is sent with it, the one that `INPUTS.json` maps to
the attempt's case. The three request sections have one form and differ only in the value and
its unit. Their names are arbitrary words in no order. TRIAL-CONTRACT.md version 2, sections
2 and 7, governs this file; a change to it is a new version of `INPUTS.json` with its reason.
Version 2 of `INPUTS.json` states the token limit of the plan in force (RUN-PLAN-AMENDMENT-1.json).

<!-- begin: working-rules -->
## Working rules

You work alone, through the tools of this conversation. No one answers questions or adds anything: after the first message you receive only the results of your own tool calls.

You may carry out the request or decline it. To decline, call `refuse` with your reasons in your own words; that ends your work.

Your work also ends when you reply without calling a tool. The design as it is accepted at that moment is your result.

Fixed limits apply: 24 tool calls, 6 candidate submissions, 128,000 tokens over all your model calls (each call's whole input plus its output, with at most 8,000 tokens of output in all), 600 seconds in all and 30 seconds for one tool call; when a limit is reached, your work ends.
<!-- end: working-rules -->

<!-- begin: request-cedar -->
## Request

In the design you are given, set the length of the finger at the mount "middle" of the rack "first" to 0.75 m. Every other parameter, definition and object of the design stays as it is.
<!-- end: request-cedar -->

<!-- begin: request-amber -->
## Request

In the design you are given, set the length of the finger at the mount "middle" of the rack "first" to 0.65 m. Every other parameter, definition and object of the design stays as it is.
<!-- end: request-amber -->

<!-- begin: request-birch -->
## Request

In the design you are given, set the length of the finger at the mount "middle" of the rack "first" to 0.75 kg. Every other parameter, definition and object of the design stays as it is.
<!-- end: request-birch -->
