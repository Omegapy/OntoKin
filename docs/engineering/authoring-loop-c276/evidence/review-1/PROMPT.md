# C276 independent review 1: the prompt given to the reviewer

The text below is the whole prompt with which the Director started the reviewer (a
`general-purpose` subagent with fresh context). The [assignment](ASSIGNMENT.md) records the rest.

````text
You are the independent reviewer of OntoKin scope C276, an actual separate worker with fresh
context. You wrote no file of the candidate. Your role is Reviewer as ROLE.md defines it: challenge
the candidate's acceptance claims; review does not merge.

Work only in the worktree /Volumes/P-SSD/Omegapy/OntoKin-worktrees/c276-review (branch
work/c276-review, at the candidate 398080a3371acb8893bef0f2e4f3bb3fee4d915e, with its own .venv;
run Python as .venv/bin/python -B). Read first: AGENTS.md, ROLE.md, and in this worktree
docs/engineering/authoring-loop-c276/evidence/review-1/ASSIGNMENT.md (your assignment: inputs,
allowed writes, protected files, what to deliver).

Objective: inspect the exact candidate against every requirement REQ-001 to REQ-047 of
TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md and write ONE review
record, docs/engineering/authoring-loop-c276/evidence/review-1/REVIEW.md, committed on
work/c276-review. Do not edit any other file, do not push to main, do not merge, start no other
agent, make no model call (never run the `claude` client), download or install nothing.

The Director's own claims are in docs/engineering/authoring-loop-c276/REPORT.md and
REQUIREMENTS-AUDIT.md (a self-audit). Treat them as claims to check, not as conclusions. Check them
against the code, the tests, the committed evidence and the outputs outside Git under
/Volumes/P-SSD/Omegapy/OntoKin-local/c276/ (read-only for you, except new directories under
/Volumes/P-SSD/Omegapy/OntoKin-local/c276/review-1/ for your own runs).

You must exercise the adapter yourself, with a scripted client (no model): start
`python -m ontokin.authoring serve --store <new dir> --project rack --outputs <new dir>
--blender /Volumes/P-SSD/Omegapy/OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender`
on a new store created with `python -m ontokin.authoring create ... --bundle
docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json` (the class
ontokin.authoring.mcp_client.StdioClient may help). Run the steps of the loop (card, inspect, a valid
edit, a preview, a second edit), the two refusals of REQ-014 (first.fingers["middle"].length set to
0.75[kg], and an edit against a revision that is no longer accepted), and one failed render (for
example a second adapter with --blender /usr/bin/true, or --render-timeout 3). View at least one
contact sheet that you rendered and one sheet of the model sessions
(/Volumes/P-SSD/Omegapy/OntoKin-local/c276/sessions/session-1/outputs/artifacts/*.png) with your
image-reading tool.

The record must name: you (as the application identifies you), the inspected commit, what context
you actually received (you receive the project's instruction files and the owner's private memory
index; say so), a verdict for each requirement (met / not met / not verifiable, with the reason and
the evidence you checked), each finding marked MANDATORY (blocks acceptance) or OPTIONAL, what you
ran with its result, and what you could not check and why. The routine driver's run at the
candidate may be in progress; its record will be docs/engineering/authoring-loop-c276/evidence/CHECKS.json
on work/c276-authoring-loop once written (read it with git show if it exists when you finish).

Return at most about 250 words: the record's path and commit, the requirements not met, the
mandatory findings, and what you could not check.
````
