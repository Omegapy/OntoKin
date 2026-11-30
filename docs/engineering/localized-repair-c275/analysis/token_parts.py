"""The parts of token use of a C274 run, as ANALYSIS-SPEC.md section 3 fixes them (C275 TASK-018, TASK-020, DEC-010).

    token_parts.py RUN_DIR --out FILE

For an attempt with complete usage and N model calls (in_k = the input of call k with cached and cache-creation
input counted once, out_k = its output with reasoning once):

    T  = sum in_k + sum out_k                          measured (must equal the official total)
    O  = sum out_k                                     measured
    F0 = in_1                                          measured   (the fixed part, first sent)
    F1 = in_N - in_1                                   estimate   (content the thread's own steps added, first sent)
    H0 = (N - 1) * in_1                                estimate   (the fixed part sent again)
    H1 = sum_{k<N} in_k - H0                           estimate   (added content sent again)
    T  = F0 + F1 + H0 + H1 + O
    Rp = in_k + out_k over the calls after the call that carried the first submission that was not accepted
         (a second, overlapping cut; never added to the parts)

F0 is divided by bytes into instructions, reference material, tool definitions, the client's additions and the
first message; F1 and H1 by bytes into tool responses and the model's earlier output, call by call. Those
divisions are estimates. An attempt with a missing usage figure enters no sum. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runread as rr  # noqa: E402

SCHEMA = "ontokin.c275.token-parts/1"
WL = {"firstRequestTokensEstimate": {"ontokin": 7320, "blender_python": 6090}, "editResponseTokensMeasured": 7307,
      "responseBoundBytes": 12000, "assumedOutputPerCall": 300, "outputLimitPerAttempt": 8000,
      "source": "docs/engineering/localized-repair-c274/WORKLOAD.md"}
FIXED = ("instructions", "referenceMaterial", "toolDefinitions", "clientAdditions", "firstMessage")
ADDED = ("toolResponses", "earlierOutput")


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def pack_text(route: str) -> str | None:
    """The route's reference pack as the composer joins it (runner/composer.py), from the files INPUTS.json binds."""
    inputs = rr.load_json(rr.C274 / "inputs" / "INPUTS.json")
    binding = inputs["packs"][route]
    parts = []
    for entry in binding["files"]:
        raw = (rr.ROOT / binding["directory"] / entry["path"]).read_bytes()
        if rr.hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            return None
        parts.append(f"=== {Path(entry['path']).name} ===\n{raw.decode('utf-8').strip()}")
    return "\n\n".join(parts)


def client_additions(route: str) -> int | None:
    received = rr.load_json(rr.C274 / "evidence" / "received-information" / "RECEIVED.json")
    capture = next((c for c in received.get("captures", []) if c.get("route") == route), None)
    return sum(a["bytes"] for a in capture["additions"]) if capture else None


def fixed_bytes(first: dict | None, route: str) -> dict:
    if first is None or first.get("system") is None:
        return {"notSeparated": None, "note": "the first request's bytes were not found"}
    system = first["system"]
    pack = pack_text(route)
    out = {}
    if pack is not None and pack in system:
        out["referenceMaterial"] = len(pack.encode())
        out["instructions"] = len(system.encode()) - out["referenceMaterial"]
    else:
        out["instructions"], out["referenceMaterial"] = None, None
        out["notSeparated"] = len(system.encode())
    out["toolDefinitions"] = len(canonical(first.get("tools") or []))
    out["clientAdditions"] = client_additions(route)
    out["firstMessage"] = len((first.get("firstMessage") or "").encode())
    return out


def output_bytes(response: dict) -> int:
    total = 0
    for block in response["body"].get("blocks") or []:
        if block.get("type") == "text":
            total += len((block.get("text") or "").encode())
        elif block.get("type") == "tool_call":
            total += len(canonical({"name": block.get("name"), "arguments": block.get("arguments")}))
    return total


def first_rejected_call(record: list[dict]) -> int | None:
    """The call that carried the first submission that was not accepted, or None."""
    accepted = {e["body"].get("candidateId") for e in record if e["kind"] == "accepted"}
    submissions = [e for e in record if e["kind"] == "tool-call" and e["body"].get("kind") == "submission"
                   and e["body"].get("executed")]
    candidates = [e for e in record if e["kind"] == "candidate"]
    for sub, cand in zip(submissions, candidates):
        if cand["body"].get("candidateId") not in accepted:
            return sub["body"]["call"]
    return None


def attempt_parts(run: rr.Run, a: dict) -> dict:
    record = run.entries(a["opaqueId"])
    adir = run.attempt_dir(a["opaqueId"])
    calls = rr.calls(record)
    usages = [(c["response"]["body"].get("usage") or {}) for c in calls]
    ins, outs = [u.get("input") for u in usages], [u.get("output") for u in usages]
    row = {"n": a["n"], "routeId": a["routeId"], "caseId": a["caseId"], "repetition": a["repetition"],
           "opaqueId": a["opaqueId"], "calls": len(calls), "officialTotal": a.get("tokens")}
    if not calls or not all(rr.is_count(v) for v in ins + outs) or not rr.is_count(a.get("tokens")):
        row.update(complete=False, note="missing usage: this attempt enters no sum")
        return row
    n = len(calls)
    T, O = sum(ins) + sum(outs), sum(outs)
    F0, F1 = ins[0], ins[-1] - ins[0]
    H = sum(ins[:-1])
    H0 = (n - 1) * ins[0]
    H1 = H - H0
    seqs = [c["request"]["seq"] if c["request"] else c["response"]["seq"] for c in calls]
    tool_results = [e for e in record if e["kind"] == "tool-result"]
    responses = [c["response"] for c in calls]

    def split_at(k: int) -> tuple[float, float]:
        """Byte shares of tool responses and earlier output in the content added before call k (1-based)."""
        before = seqs[k - 1]
        tr = sum(len((e["body"].get("text") or "").encode()) for e in tool_results if e["seq"] < before)
        eo = sum(output_bytes(r) for r in responses[:k - 1])
        total = tr + eo
        return (tr / total, eo / total) if total else (0.0, 0.0)

    t_share, o_share = split_at(n)
    f1 = {"toolResponses": F1 * t_share, "earlierOutput": F1 * o_share}
    h1 = {"toolResponses": 0.0, "earlierOutput": 0.0}
    for k in range(2, n):                      # calls 2..N-1 are sent again in later calls
        added = ins[k - 1] - ins[0]
        ts, os_ = split_at(k)
        h1["toolResponses"] += added * ts
        h1["earlierOutput"] += added * os_
    fb = fixed_bytes(rr.first_request(adir, record), a["routeId"])
    known = {k: v for k, v in fb.items() if k in FIXED + ("notSeparated",) and isinstance(v, int)}
    total_fixed = sum(known.values())
    f0 = {k: F0 * v / total_fixed for k, v in known.items()} if total_fixed else {}
    rejected = first_rejected_call(record)
    rp = sum(ins[i] + outs[i] for i in range(n) if rejected is not None and calls[i]["call"] > rejected)
    row.update(complete=True, measured={"T": T, "O": O, "F": ins[-1], "F0": F0, "H": H,
                                        "inputPerCall": ins, "outputPerCall": outs,
                                        "reasoningPerCall": [u.get("reasoning") for u in usages],
                                        "cachedInputPerCall": [u.get("cachedInput") for u in usages],
                                        "cacheCreationInputPerCall": [u.get("cacheCreationInput") for u in usages]},
               estimate={"F1": F1, "H0": H0, "H1": H1, "F0byBytes": f0, "F1byBytes": f1, "H1byBytes": h1,
                         "fixedBytes": fb},
               repairs={"Rp": rp, "afterCall": rejected, "note": "overlapping cut; never added to the parts"},
               partitionHolds=(F0 + F1 + H0 + H1 + O == T), agreesWithOfficial=(T == a["tokens"]))
    return row


def summarize(rows: list[dict]) -> dict:
    out = {}
    for route in sorted({r["routeId"] for r in rows}):
        mine = [r for r in rows if r["routeId"] == route]
        done = [r for r in mine if r.get("complete")]
        T = sum(r["measured"]["T"] for r in done)
        parts = {"F0": sum(r["measured"]["F0"] for r in done), "F1": sum(r["estimate"]["F1"] for r in done),
                 "H0": sum(r["estimate"]["H0"] for r in done), "H1": sum(r["estimate"]["H1"] for r in done),
                 "O": sum(r["measured"]["O"] for r in done)}
        sub = {}
        for r in done:
            for k, v in r["estimate"]["F0byBytes"].items():
                sub[f"F0.{k}"] = sub.get(f"F0.{k}", 0.0) + v
            for k, v in r["estimate"]["F1byBytes"].items():
                sub[f"F1.{k}"] = sub.get(f"F1.{k}", 0.0) + v
            for k, v in r["estimate"]["H1byBytes"].items():
                sub[f"H1.{k}"] = sub.get(f"H1.{k}", 0.0) + v
        tool_first = sub.get("F1.toolResponses", 0.0)
        tool_again = sub.get("H1.toolResponses", 0.0)
        first_requests = [r["measured"]["F0"] for r in done]
        out_calls = [o for r in done for o in r["measured"]["outputPerCall"]]
        reasoning = [x for r in done for x in r["measured"]["reasoningPerCall"] if rr.is_count(x)]
        out[route] = {
            "attempts": len(mine), "attemptsWithCompleteUsage": len(done),
            "leftOutForMissingUsage": [r["n"] for r in mine if not r.get("complete")],
            "T": T, "parts": {k: round(v, 1) for k, v in parts.items()},
            "shares": {k: round(v / T, 4) if T else None for k, v in parts.items()},
            "largestPart": max(parts, key=parts.get) if T else None,
            "byBytes": {k: round(v, 1) for k, v in sorted(sub.items())},
            "byBytesShares": {k: round(v / T, 4) if T else None for k, v in sorted(sub.items())},
            "largestByBytes": max(sub, key=sub.get) if sub else None,
            "toolResponsesFirstPlusRepeated": {"tokens": round(tool_first + tool_again, 1),
                                               "share": round((tool_first + tool_again) / T, 4) if T else None,
                                               "kind": "estimate (byte division of F1 and H1)"},
            "repairs": {"Rp": sum(r["repairs"]["Rp"] for r in done), "attemptsWithRepairs": sum(1 for r in done if r["repairs"]["afterCall"] is not None)},
            "cached": {"cachedInput": sum(sum(x for x in r["measured"]["cachedInputPerCall"] if rr.is_count(x)) for r in done),
                       "cacheCreationInput": sum(sum(x for x in r["measured"]["cacheCreationInputPerCall"] if rr.is_count(x)) for r in done),
                       "kind": "measured, as the provider reports them; a subset of input"},
            "beside WORKLOAD.md": {
                "firstRequestTokens": {"median": statistics.median(first_requests) if first_requests else None,
                                       "min": min(first_requests, default=None), "max": max(first_requests, default=None),
                                       "kind": "measured", "workloadEstimate": WL["firstRequestTokensEstimate"].get(route)},
                "outputPerCall": {"median": statistics.median(out_calls) if out_calls else None, "max": max(out_calls, default=None),
                                  "kind": "measured", "workloadAssumed": WL["assumedOutputPerCall"]},
                "reasoningPerCall": {"median": statistics.median(reasoning) if reasoning else None, "max": max(reasoning, default=None),
                                     "callsReporting": len(reasoning), "kind": "measured (thinking tokens inside output)"},
                "outputPerAttempt": {"max": max((r["measured"]["O"] for r in done), default=None), "limit": WL["outputLimitPerAttempt"],
                                     "kind": "measured"}},
        }
    return out


def tool_responses(run: rr.Run) -> dict:
    """The measured size of each tool's responses on each route, against the 12,000-byte bound."""
    out = {}
    for a in run.attempts():
        record = run.entries(a["opaqueId"])
        names = {e["body"].get("toolCallId"): e["body"].get("name") for e in record if e["kind"] == "tool-call"}
        for e in record:
            if e["kind"] != "tool-result":
                continue
            b = e["body"]
            cell = out.setdefault(a["routeId"], {}).setdefault(names.get(b.get("toolCallId")) or "?", {"results": 0, "bytes": [], "unshortened": [], "shortened": 0})
            cell["results"] += 1
            cell["bytes"].append(len((b.get("text") or "").encode()))
            if rr.is_count(b.get("unshortenedBytes")):
                cell["unshortened"].append(b["unshortenedBytes"])
            cell["shortened"] += 1 if b.get("shortened") else 0
    for route in out.values():
        for cell in route.values():
            sent, raw = cell.pop("bytes"), cell.pop("unshortened")
            cell.update(sentBytes={"median": statistics.median(sent), "min": min(sent), "max": max(sent)},
                        unshortenedBytes={"median": statistics.median(raw), "max": max(raw)} if raw else None,
                        boundBytes=WL["responseBoundBytes"], kind="measured bytes of the text sent back")
    return out


def paired_part_differences(rows: list[dict]) -> dict:
    """Added after the results were seen (named in the report): OntoKin minus Blender, part by part, for each valid
    case and repetition where both attempts have complete usage. Measured parts stay measured; byte parts stay estimates."""
    def parts(r: dict) -> dict:
        e, m = r["estimate"], r["measured"]
        return {"F0": m["F0"], "F1.toolResponses": e["F1byBytes"].get("toolResponses", 0.0),
                "F1.earlierOutput": e["F1byBytes"].get("earlierOutput", 0.0), "H0": e["H0"],
                "H1.toolResponses": e["H1byBytes"].get("toolResponses", 0.0),
                "H1.earlierOutput": e["H1byBytes"].get("earlierOutput", 0.0), "O": m["O"], "T": m["T"]}
    index = {(r["routeId"], r["caseId"], r["repetition"]): r for r in rows if r.get("complete")}
    pairs = []
    for (route, case, rep), r in sorted(index.items()):
        if route != "ontokin" or case == "N1" or ("blender_python", case, rep) not in index:
            continue
        a, b = parts(r), parts(index[("blender_python", case, rep)])
        pairs.append({"caseId": case, "repetition": rep, "difference": {k: round(a[k] - b[k], 1) for k in a}})
    if not pairs:
        return {"pairs": 0}
    keys = list(pairs[0]["difference"])
    median = {k: round(statistics.median(p["difference"][k] for p in pairs), 1) for k in keys}
    tool = median["F1.toolResponses"] + median["H1.toolResponses"]
    tool_of = lambda p: p["difference"]["F1.toolResponses"] + p["difference"]["H1.toolResponses"]  # noqa: E731
    per_pair = [tool_of(p) / p["difference"]["T"] for p in pairs if p["difference"]["T"]]
    summed_t = sum(p["difference"]["T"] for p in pairs)
    return {"pairs": len(pairs), "medianDifferenceByPart": median,
            "toolResponsesShareOfMedianDifference": round(tool / median["T"], 4) if median["T"] else None,
            "toolResponsesShareOfMedianDifferenceNote": "a ratio of medians: the medians of the per-pair differences of the two tool-response parts over the median of the per-pair total differences; the part medians do not add up to the total's median",
            "toolResponsesShareOfSummedDifference": round(sum(tool_of(p) for p in pairs) / summed_t, 4) if summed_t else None,
            "toolResponsesSharePerPair": {"min": round(min(per_pair), 4), "max": round(max(per_pair), 4)} if per_pair else None,
            "kind": "F0, O and T are measured; H0 is an estimate (a difference between calls), corroborated by the provider's cache reads; the tool-response and earlier-output parts are estimates by bytes",
            "addedAfterResults": True, "rows": pairs}


def build(run_dir: Path) -> dict:
    run = rr.Run(run_dir)
    rows = [attempt_parts(run, a) for a in run.attempts()]
    problems = [f"slot {r['n']}: the parts do not add up" for r in rows if r.get("complete") and not r["partitionHolds"]]
    problems += [f"slot {r['n']}: the recorded usage does not equal the official total" for r in rows
                 if r.get("complete") and not r["agreesWithOfficial"]]
    doc = {"schema": SCHEMA, "resultsSha256": rr.sha256_file(run.dir / "results.json"),
           "definitions": {"T": "sum of in_k + out_k (measured)", "O": "sum of out_k (measured)", "F0": "in_1 (measured)",
                           "F1": "in_N - in_1 (estimate: difference between calls)", "H0": "(N-1) x in_1 (estimate)",
                           "H1": "sum_{k<N} in_k - H0 (estimate)", "Rp": "tokens of the calls after the first rejected submission (overlapping cut)",
                           "byBytes": "estimates: F0 divided by the bytes of its five parts; F1 and H1 by the bytes of tool responses and earlier output, call by call",
                           "clientAdditions": "bytes from C274's capture with client 2.1.332 (RECEIVED.json captures); the toy task's real subscription run showed more (subscriptionRun)",
                           "thinking": "the client clears earlier thinking from later requests; earlier output is measured in bytes of its text and tool-call arguments, not by its counted output"},
           "routes": summarize(rows), "toolResponses": tool_responses(run), "workload": WL,
           "pairedValidDifferences": paired_part_differences(rows), "attempts": rows,
           "crossChecks": {"problems": problems, "passed": not problems}}
    return rr.scrub(doc, rr.replacements(run.dir))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_dir")
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    doc = build(Path(args.run_dir))
    rr.write_json(Path(args.out), doc)
    print(json.dumps({r: {k: v[k] for k in ("T", "largestPart", "largestByBytes", "toolResponsesFirstPlusRepeated")}
                      for r, v in doc["routes"].items()}, indent=1))
    print(json.dumps(doc["crossChecks"]))
    return 0 if doc["crossChecks"]["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
