#!/usr/bin/env python3
"""Print every message the user typed in one agent session, oldest first, compactions included.

Usage: requests.py [session id or .jsonl file]
Without an argument it uses CLAUDE_CODE_SESSION_ID or CODEX_THREAD_ID.
Reads Claude Code transcripts and Codex rollouts. Prints text only, sends nothing anywhere.
"""
import glob
import json
import os
import re
import sys

HOME = os.path.expanduser("~")
INJECTED = re.compile(r"<system-reminder[^>]*>.*?</system-reminder[^>]*>", re.S)
NOT_TYPED = ("<", "Caveat:", "[Request interrupted", "This session is being continued", "# AGENTS.md")


def find(arg):
    if os.path.isfile(arg):
        return arg
    claude = os.environ.get("CLAUDE_CONFIG_DIR", f"{HOME}/.claude")
    codex = os.environ.get("CODEX_HOME", f"{HOME}/.codex")
    name = glob.escape(arg)
    found = glob.glob(f"{glob.escape(claude)}/projects/*/{name}.jsonl")
    found += glob.glob(f"{HOME}/.claude/projects/*/{name}.jsonl")
    found += glob.glob(f"{glob.escape(codex)}/sessions/*/*/*/*{name}.jsonl")
    if not found:
        sys.exit(f"no session file for {arg}")
    return max(found, key=os.path.getmtime)


def text_of(content):
    if isinstance(content, str):
        return content
    parts = [b for b in content or [] if isinstance(b, dict)]
    if any(b.get("type") == "tool_result" for b in parts):
        return ""
    return "\n".join(b["text"] if "text" in b else f"[{b.get('type')}]" for b in parts)


def typed(record):
    """The text of a message the user typed, else an empty string."""
    kind = record.get("type")
    if kind == "response_item":  # Codex
        body = record.get("payload") or {}
        return text_of(body.get("content")) if body.get("type") == "message" and body.get("role") == "user" else ""
    if kind == "attachment":  # Claude Code: sent while the agent was working
        body = record.get("attachment") or {}
        if body.get("type") != "queued_command" or body.get("commandMode") != "prompt":
            return ""
        origin, content = body.get("origin"), body.get("prompt")
    elif kind == "user":
        if record.get("isMeta") or record.get("isCompactSummary") or record.get("isSidechain"):
            return ""
        origin, content = record.get("origin"), (record.get("message") or {}).get("content")
    else:
        return ""
    if isinstance(origin, dict) and origin.get("kind") != "human":
        return ""
    return text_of(content)


def main(args):
    arg = args[0] if args else os.environ.get("CLAUDE_CODE_SESSION_ID") or os.environ.get("CODEX_THREAD_ID")
    if not arg or arg in ("-h", "--help"):
        sys.exit(__doc__)
    seen, count = set(), 0
    with open(find(arg), encoding="utf-8") as f:
        for line in f:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            command = re.search(r"<command-args>(.*?)</command-args>", typed(record), re.S)
            text = command.group(1).strip() if command else INJECTED.sub("", typed(record)).strip()
            when = str(record.get("timestamp", ""))[:16]
            if not text or text.startswith(NOT_TYPED) or (when, text) in seen:
                continue
            seen.add((when, text))
            count += 1
            print(f"## {count}. {when}\n{text}\n")
    print(f"{count} messages")


if __name__ == "__main__":
    main(sys.argv[1:])
