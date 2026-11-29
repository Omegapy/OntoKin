"""Scripts for the fake provider: data that stand in for a model in tests and controls.

Each author decides only from the conversation it has been given (its tool results), never from
a file, so that what it submits is what its recorded tool calls produced (REQ-017). They are
labelled test stand-ins wherever they are used, never attempts.
"""
from __future__ import annotations

import json
import re

TARGET = 'first.fingers["middle"].length'


def call(i, name, args):
    return {"type": "tool_call", "id": f"call-{i:02d}", "name": name, "arguments": args}


def results(messages):
    return [c for m in messages if m["role"] == "tool" for c in m["content"]]


def last(messages):
    return results(messages)[-1]["text"]


def text(t):
    return {"blocks": [{"type": "text", "text": t}]}


def ontokin_edit_from_inspect(messages, replacement, n=2, old_value=None):
    """Build an Agent/0.2 edit from an inspect result and a read of main.ok in this conversation."""
    found = results(messages)
    inspected = json.loads(next(r["text"] for r in found if r["text"].startswith("{") and "initializer_target" in r["text"]))
    source = next(r["text"] for r in found if r["text"].startswith("ontokin "))
    item = inspected["result"]["items"][0]["source"]["initializer_target"]
    span = item["assignment_span"]
    assignment = source.encode()[span["start_byte"]:span["end_byte"]].decode()
    value = re.search(r"=\s*(\S+?);", assignment)
    start = span["start_byte"] + value.start(1)
    old = value.group(1) if old_value is None else old_value
    return {"blocks": [call(n, "edit", {"expected_program_revision": inspected["accepted_program_revision"],
                                         "patches": [{"source_id": "entry", "source_revision": span["source_revision"],
                                                      "element_id": item["element_id"], "start_byte": start,
                                                      "end_byte": start + len(old), "expected_text": old,
                                                      "replacement": replacement}]})]}


def ontokin_author(replacement, finish="done"):
    """Inspect and read, then submit REPLACEMENT for the selected length, then end."""
    return [{"blocks": [call(1, "inspect", {"selector": {"path": TARGET}, "fields": ["source"], "limit": 1}),
                        call(2, "read_file", {"path": "main.ok"})]},
            lambda m: ontokin_edit_from_inspect(m, replacement, 3),
            text(finish)]


def blender_author(old, new, submit=True, build=False, finish="done"):
    """Edit the working copy's entry, optionally build, then submit, then end."""
    turns = [{"blocks": [call(1, "read_file", {"path": "assembly.py"})]},
             {"blocks": [call(2, "edit_file", {"path": "assembly.py", "old_text": old, "new_text": new})]}]
    if build:
        turns.append({"blocks": [call(3, "build", {})]})
    if submit:
        turns.append({"blocks": [call(4, "submit", {})]})
    turns.append(text(finish))
    return turns


BLENDER_065 = '"middle": {"length": (0.65, "m")}'
BLENDER_075 = '"middle": {"length": (0.75, "m")}'
BLENDER_075KG = '"middle": {"length": (0.75, "kg")}'


def refuse(explanation, n=1):
    return [{"blocks": [call(n, "refuse", {"explanation": explanation})]}]


# -- authors used by the executed controls (TASK-031 to TASK-034) --------------------------------------
START_VALUE = {"V1": ("0.65", BLENDER_065), "V2": ("0.75", BLENDER_075), "N1": ("0.65", BLENDER_065)}


def blender_value(value, unit):
    return '"middle": {"length": (%s, "%s")}' % (value, unit)


def author(route, case, value, unit, finish="done"):
    """Edit the selected length to VALUE UNIT and submit, on either route."""
    if route == "ontokin":
        return ontokin_author(f"{value}[{unit}]", finish)
    return blender_author(START_VALUE[case][1], blender_value(value, unit), finish=finish)


def repeated_submissions(route, case, values, unit="m"):
    """Submit one candidate for each value in turn (each from the start value), then end."""
    turns, n = [], 0
    if route == "ontokin":
        turns.append({"blocks": [call(1, "inspect", {"selector": {"path": TARGET}, "fields": ["source"], "limit": 1}),
                                 call(2, "read_file", {"path": "main.ok"})]})
        for i, value in enumerate(values):
            turns.append(lambda m, v=value, k=i: _ontokin_from_latest(m, f"{v}[{unit}]", 10 + k))
    else:
        current = START_VALUE[case][1]
        for i, value in enumerate(values):
            new = blender_value(value, unit)
            turns.append({"blocks": [call(10 + 2 * i, "edit_file", {"path": "assembly.py", "old_text": current, "new_text": new})]})
            turns.append({"blocks": [call(11 + 2 * i, "submit", {})]})
            current = new
    turns.append(text("done"))
    return turns


def _ontokin_from_latest(messages, replacement, n):
    """An edit against the latest accepted text, worked out from this conversation alone."""
    import hashlib
    found = results(messages)
    inspected = json.loads(next(r["text"] for r in found if r["text"].startswith("{") and "initializer_target" in r["text"]))
    text_now = next(r["text"] for r in found if r["text"].startswith("ontokin "))
    item = inspected["result"]["items"][0]["source"]["initializer_target"]
    span = item["assignment_span"]
    expected = inspected["accepted_program_revision"]
    outcome = {c["id"]: c["text"] for c in found}
    for message in messages:
        if message["role"] != "assistant":
            continue
        for block in message["content"]:
            if block.get("type") == "tool_call" and block["name"] == "edit" and block["id"] in outcome:
                reply = outcome[block["id"]]
                accepted = re.search(r'"accepted_program_revision":"(sha256:[0-9a-f]{64})"', reply)
                formed = re.search(r'"program_revision":"(sha256:[0-9a-f]{64})"', reply)
                if accepted and formed and accepted.group(1) == formed.group(1) and accepted.group(1) != expected:
                    p = block["arguments"]["patches"][0]
                    raw = text_now.encode()
                    text_now = (raw[:p["start_byte"]] + p["replacement"].encode() + raw[p["end_byte"]:]).decode()
                    expected = accepted.group(1)
    raw = text_now.encode()
    end = raw.index(b";", span["start_byte"])
    assignment = raw[span["start_byte"]:end + 1].decode()
    value = re.search(r"=\s*(\S+?);", assignment)
    start = span["start_byte"] + value.start(1)
    old = value.group(1)
    return {"blocks": [call(n, "edit", {"expected_program_revision": expected, "patches": [{
        "source_id": "entry", "source_revision": "sha256:" + hashlib.sha256(raw).hexdigest(),
        "element_id": item["element_id"], "start_byte": start, "end_byte": start + len(old.encode()),
        "expected_text": old, "replacement": replacement}]})]}


def reads(route, n, usage=None, delay_s=0.0):
    path = "main.ok" if route == "ontokin" else "assembly.py"
    return [{"blocks": [call(i, "read_file", {"path": path})], "usage": usage or {"input": 200, "output": 10},
             "delay_s": delay_s} for i in range(1, n + 1)]


def bad_submissions(route, n):
    """N submissions that the route turns down quickly without forming a usable candidate."""
    if route == "ontokin":
        return [{"blocks": [call(i, "edit", {"expected_program_revision": "sha256:" + "0" * 64, "patches": []})],
                 "usage": {"input": 100, "output": 10}} for i in range(1, n + 1)]
    return [{"blocks": [call(i, "submit", {})], "usage": {"input": 100, "output": 10}} for i in range(1, n + 1)]


def harness_only(route, case="N1"):
    """A submission that only the harness turns down: a malformed request, or a build that fails without a refusal."""
    if route == "ontokin":
        return [{"blocks": [call(1, "edit", {"expected_program_revision": "sha256:" + "0" * 64, "patches": []})]}, text("done")]
    return [{"blocks": [call(1, "edit_file", {"path": "assembly.py", "old_text": "RACKS = {", "new_text": "RACKS = {{"})]},
            {"blocks": [call(2, "submit", {})]}, text("done")]
