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
