#!/usr/bin/env python3
"""Token table for agent sessions. Usage: token-report.py <session.jsonl>...

A Claude Code transcript also pulls in its subagent files (<session>/subagents/*.jsonl).
A bare session id is looked up under ~/.claude/projects and ~/.codex/sessions.
Reads Codex rollouts (token_usage_record) and Claude Code transcripts (message.usage).
Prints one row per file and model: calls, cached input, new input, output.
Claude records are deduplicated by message id. A Claude subagent file counts as its own row.
"""
import glob
import json
import os
import sys
from collections import defaultdict


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def tally(path):
    t = defaultdict(lambda: [0, 0, 0, 0])  # calls, cached, new input, output
    seen = set()
    for r in rows(path):
        if r.get("type") == "token_usage_record":
            p = r["payload"]
            u = p["usage"]
            x = t[p.get("model", "?")]
            x[0] += 1
            x[1] += u["cached_input_tokens"]
            x[2] += u["input_tokens"] - u["cached_input_tokens"]
            x[3] += u["output_tokens"]
        elif r.get("type") == "assistant":
            m = r.get("message", {})
            u = m.get("usage")
            if not u or m.get("id") in seen:
                continue
            seen.add(m.get("id"))
            x = t[m.get("model", "?")]
            x[0] += 1
            x[1] += u.get("cache_read_input_tokens", 0)
            x[2] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
            x[3] += u.get("output_tokens", 0)
    return t


def expand(arg):
    if not os.path.exists(arg):
        home = os.path.expanduser("~")
        found = glob.glob(f"{home}/.claude/projects/*/{arg}.jsonl") + glob.glob(f"{home}/.codex/sessions/*/*/*/*{arg}*.jsonl")
        if not found:
            sys.exit(f"no session file for {arg}")
        arg = found[0]
    out = [arg]
    if arg.endswith(".jsonl"):
        out += sorted(glob.glob(arg[: -len(".jsonl")] + "/subagents/*.jsonl"))
    return out


def main(args):
    if not args:
        sys.exit(__doc__)
    paths = [q for a in args for q in expand(a)]
    print("| Session | Model | Calls | Cached input | New input | Output |")
    print("|---|---|---:|---:|---:|---:|")
    tot = [0, 0, 0, 0]
    for p in paths:
        for model, v in sorted(tally(p).items()):
            if model == "<synthetic>":
                continue
            name = p.rsplit("/", 1)[-1].replace(".jsonl", "")[-24:]
            print(f"| {name} | {model} | {v[0]:,} | {v[1]:,} | {v[2]:,} | {v[3]:,} |")
            tot = [a + b for a, b in zip(tot, v)]
    print(f"| Total | | {tot[0]:,} | {tot[1]:,} | {tot[2]:,} | {tot[3]:,} |")


if __name__ == "__main__":
    main(sys.argv[1:])
