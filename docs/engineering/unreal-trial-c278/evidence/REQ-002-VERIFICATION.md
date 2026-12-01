# C278: verification of the shared REQ-002 record

TASK-005, DEC-005. C277 started first and wrote the record, so C278 writes no second one. This
file cites that record and checks it against the REQ-002 acceptance lines of C278's own
requirements document,
[TRD-20261130-E9091DAD](../../../../TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md).

## The record cited

| Field | Value |
| --- | --- |
| Path | [docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md](../../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md) |
| Written in | C277, commit `1b6d7ae67d56e9e4bd33e60ed65694aee54a9803`, revised after its independent review in `5bfb182ffe27e64403d7794ea0799fbdbe9edf41` |
| On main | Since the merge of PR300 at `d9b167fad654cf0a381e4970f193adda1cbaaf97`, read from main at `209d56bb676fe78d691939b6ca98c25cb2432321` on 2026-12-01 between 03:06:36Z (that commit) and 03:10:40Z (its merge into this scope's branch) |
| Blob | `f4e90cb694e90c75ca47865ad8ebc0b9689c08cf`; SHA-256 of its bytes `18fc5a8ee0ad13479a4c47fc885bdb2a3853aefdab867aa6d44e5db0897259a4` |
| Link from the direction record | `DECISION.md` gains exactly two added lines between `95892ba5` and main: the link and a blank line. No other line changes |

## The quotation check

[`checks/verify_req002_record.py`](../checks/verify_req002_record.py) found all 28 of the
record's quotations, with none missing. These are the counts of its revision after review 0 (findings O7 and N1): sections are searched without their heading line, and only the quoted name of the TRD's own section counts apart.

| Where found | Count |
| --- | --- |
| This scope's TRD, "Captured user intent" | 11, among them the approval sentence, the question 1 row, "This permission is settled. …" and RH2's heading "Installation approval to record" |
| The name of the TRD's own section ("Captured user intent") | 1 |
| The sibling TRD only | 15: questions 2 to 4 and the car's design targets, which only the sibling document reproduces |
| `DECISION.md` | 1 |

It has two controls. The first alters the approval sentence (5.8.4 to 5.8.3) and finds that the
altered sentence is not in this TRD. The second executes 28 alterations, one per quotation
with the section name included, each by one character in a copy of the record, and the extractor
reports a missing quotation for each: 28 of 28.

## REQ-002 acceptance lines

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| One new dated file. `DECISION.md` keeps its text, and the link is the only change in it | Met | The record is dated 2026-11-30 in its first lines. `git diff 95892ba5 origin/main -- DECISION.md` adds only the link and a blank line |
| Quotes the approval sentence exactly, and names where it comes from, with the date | Met | The block quote equals this TRD's quotation byte for byte. The record names the source: "the owner's statement in the conversation that requested RH2, as RH2 reports it, in a document that the owner supplied to the requirements capture on 2026-11-30". It says the approval stands on that statement and that nothing further is asked of the owner |
| Carries the four answers with RH2's decisions and boundaries, says who decided what, and keeps the car's targets as proposals | Met | Its table of the four answers reproduces RH2's table, and its "Who decided what" table names the owner (installation, question 1) and the reviewer at the owner's delegation (questions 2 to 4). It says: "These targets stay proposals for an original design" |
| No sentence of the record, STATUS or CURRENT presents the approval or an answer as awaiting the owner | Met | The record says "None of the four is an open question". STATUS and CURRENT on main say the approval "is settled and not asked again", and CURRENT's C278 entry says the download waits only for the record on main, which "is there from d9b167fa" |
| One record satisfies both scopes; the first scope writes it; the other takes it from main; it is on main before the download | Met | C278 has written no second record. The record reached main at `d9b167fa` before any download by C278 began: no download had begun when this file was written |

The record also states that the approval covers the installer or launcher that Epic's
distribution requires, and that other software, such as Xcode, is not installed under it. This
matches REQ-006 of this scope's TRD.
