#!/usr/bin/env python3
"""Token and USD tables for agent sessions. Usage: token-report.py <session.jsonl>...

A Claude Code transcript also pulls in its subagent files (<session>/subagents/*.jsonl).
A Codex rollout also pulls in its child rollouts (same session_id, later date folders included).
A Claude message id is counted once across all files, because forked subagents copy parent history.
A bare session id is looked up under ~/.claude/projects and ~/.codex/sessions.
Reads Codex rollouts (token_usage_record) and Claude Code transcripts (message.usage).
Prints one row per file and model: calls, cached input, new input, output, USD,
then USD per model split by cause (cache write, cache read, uncached input, output).
USD is API list price from PRICES below, not a bill. A model with no price shows "?" and is left out of USD totals. Fast mode is priced at the standard rate.
Claude records are deduplicated by message id. A Claude subagent file counts as its own row.
"""
import glob
import json
import os
import re
import sys
from collections import defaultdict

PRICE_DATE = "2026-12-31"
PRICE_SOURCE = "https://platform.claude.com/docs/en/about-claude/pricing"
# USD per million tokens: input, 5m cache write, 1h cache write, cache read, output.
PRICES = {
    "claude-fable-5-2": (8, 10, 16, 0.2, 40),
    "claude-fable-5-1": (10, 12.5, 20, 0.25, 50),
    "claude-fable-5": (10, 12.5, 20, 1, 50),
    "claude-opus-5-6": (4, 5, 8, 0.2, 20),
    "claude-opus-5-5": (4, 5, 8, 0.2, 20),
    "claude-opus-5": (5, 6.25, 10, 0.5, 25),
    "claude-opus-4-8": (5, 6.25, 10, 0.5, 25),
    "claude-opus-4-7": (5, 6.25, 10, 0.5, 25),
    "claude-opus-4-6": (5, 6.25, 10, 0.5, 25),
    "claude-opus-4-5": (5, 6.25, 10, 0.5, 25),
    "claude-sonnet-5-6": (2, 2.5, 4, 0.1, 10),
    "claude-sonnet-5-5": (2, 2.5, 4, 0.1, 10),
    "claude-sonnet-5": (2, 2.5, 4, 0.2, 10),
    "claude-sonnet-4-6": (3, 3.75, 6, 0.3, 15),
    "claude-haiku-5-5": (0.1, 0.125, 0.2, 0.01, 0.5),
    "claude-haiku-4-5": (1, 1.25, 2, 0.1, 5),
}
HAIKU_LONG = (0.5, 0.625, 1, 0.05, 2.5)  # claude-haiku-5-5, prompt over 100,000 tokens


def price(model, prompt_tokens):
    # A date or [1m] suffix is the same model; any other suffix is a model with no price here.
    name = re.sub(r"(-\d{8})?(\[1m\])?$", "", model)
    if name == "claude-haiku-5-5" and prompt_tokens > 100_000:
        return HAIKU_LONG
    return PRICES.get(name)


def cost(model, u):
    """USD as [cache write, cache read, uncached input, output], or None when unpriced."""
    new = u.get("input_tokens", 0)
    write = u.get("cache_creation_input_tokens", 0)
    read = u.get("cache_read_input_tokens", 0)
    p = price(model, new + write + read)
    if not p:
        return None
    split = u.get("cache_creation") or {}
    hour = split.get("ephemeral_1h_input_tokens", 0)
    five = split.get("ephemeral_5m_input_tokens", 0) or max(write - hour, 0)
    return [(five * p[1] + hour * p[2]) / 1e6, read * p[3] / 1e6, new * p[0] / 1e6, u.get("output_tokens", 0) * p[4] / 1e6]


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def tally(path, seen, causes):
    t = defaultdict(lambda: [0, 0, 0, 0])  # calls, cached, new input, output
    for r in rows(path):
        if r.get("type") == "token_usage_record":
            p = r["payload"]
            u = p["usage"]
            x = t[p.get("model", "?")]
            x[0] += 1
            x[1] += u.get("cached_input_tokens", 0)
            x[2] += u.get("input_tokens", 0) - u.get("cached_input_tokens", 0)
            x[3] += u.get("output_tokens", 0)
        elif r.get("type") == "assistant":
            m = r.get("message", {})
            u = m.get("usage")
            if not u or (m.get("id") and m["id"] in seen):
                continue
            seen.add(m.get("id"))
            x = t[m.get("model", "?")]
            x[0] += 1
            x[1] += u.get("cache_read_input_tokens", 0)
            x[2] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
            x[3] += u.get("output_tokens", 0)
            c = cost(m.get("model", "?"), u)
            if c:
                key = (path, m.get("model", "?"))
                causes[key] = [a + b for a, b in zip(causes.get(key, [0] * 4), c)]
    return t


def expand(arg):
    if not os.path.exists(arg):
        home = os.path.expanduser("~")
        claude = os.environ.get("CLAUDE_CONFIG_DIR") or f"{home}/.claude"
        found = glob.glob(f"{glob.escape(claude)}/projects/*/{arg}.jsonl") + glob.glob(f"{home}/.claude/projects/*/{arg}.jsonl") + glob.glob(f"{home}/.codex/sessions/*/*/*/*{arg}*.jsonl")
        if not found:
            sys.exit(f"no session file for {arg}")
        arg = found[0]
    out = [os.path.abspath(arg)]
    if arg.endswith(".jsonl"):
        out += sorted(glob.glob(glob.escape(arg[: -len(".jsonl")]) + "/subagents/**/*.jsonl", recursive=True))
        out += codex_children(arg)
    return out


def codex_children(path):
    """Rollouts whose session_meta session_id is this rollout's id, in this and later date folders."""
    root = os.path.expanduser("~/.codex/sessions")
    if not os.path.abspath(path).startswith(root):
        return []
    sid = os.path.basename(path)[:-len(".jsonl")][-36:]
    day = os.sep.join(os.path.abspath(path).split(os.sep)[-4:-1])
    kids = []
    for f in sorted(glob.glob(f"{root}/*/*/*/*.jsonl")):
        if os.path.dirname(f)[len(root) + 1:] < day or os.path.abspath(f) == os.path.abspath(path):
            continue
        try:
            with open(f, encoding="utf-8") as fh:
                meta = json.loads(fh.readline()).get("payload", {})
        except ValueError:
            continue
        if meta.get("session_id") == sid and meta.get("id") != sid:
            kids.append(f)
    return kids


def label(path):
    base = os.path.basename(path).replace(".jsonl", "")
    if base.startswith("rollout"):
        return base[-36:][:8] + "..."
    try:
        with open(path[: -len(".jsonl")] + ".meta.json", encoding="utf-8") as fh:
            desc = str(json.load(fh).get("description") or "")
    except (OSError, ValueError, AttributeError):
        desc = ""
    return f"{base[:14]} {' '.join(desc.replace('|', '/').split())}".rstrip()


def main(args):
    if not args:
        sys.exit(__doc__)
    paths = list(dict.fromkeys(q for a in args for q in expand(a)))
    seen = set()
    causes = {}
    print("| Session | Model | Calls | Cached input | New input | Output | USD |")
    print("|---|---|---:|---:|---:|---:|---:|")
    tot = [0, 0, 0, 0]
    unpriced = set()
    for p in paths:
        for model, v in sorted(tally(p, seen, causes).items()):
            if model == "<synthetic>":
                continue
            c = causes.get((p, model))
            if not c:
                unpriced.add(model)
            usd = f"{sum(c):,.2f}" if c else "?"
            print(f"| {label(p)} | {model} | {v[0]:,} | {v[1]:,} | {v[2]:,} | {v[3]:,} | {usd} |")
            tot = [a + b for a, b in zip(tot, v)]
    total = sum(sum(c) for c in causes.values())
    print(f"| Total | | {tot[0]:,} | {tot[1]:,} | {tot[2]:,} | {tot[3]:,} | {total:,.2f} |")

    by_model = defaultdict(lambda: [0, 0, 0, 0])
    for (_, model), c in causes.items():
        by_model[model] = [a + b for a, b in zip(by_model[model], c)]
    print("\n| USD by model | Cache write | Cache read | Input | Output | Total |")
    print("|---|---:|---:|---:|---:|---:|")
    rows_ = sorted(by_model.items(), key=lambda kv: -sum(kv[1]))
    rows_.append(("Total", [sum(c[i] for c in by_model.values()) for i in range(4)]))
    for model, c in rows_:
        print("| " + " | ".join([model] + [f"{x:,.2f}" for x in c] + [f"{sum(c):,.2f}"]) + " |")
    print(f"\nAPI list prices dated {PRICE_DATE}: {PRICE_SOURCE}")
    if unpriced:
        print(f"Not priced, left out of USD: {', '.join(sorted(unpriced))}")


if __name__ == "__main__":
    main(sys.argv[1:])
