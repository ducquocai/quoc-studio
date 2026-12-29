#!/usr/bin/env python3
"""Print every message the user typed or answered in one agent session, oldest first, compactions included.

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
# Only known tags: a user may start a message with "<", such as "<div> is broken" or pasted text.
NOT_TYPED = (
    "<local-command-", "<bash-", "<task-notification", "<codex_internal_context", "<subagent_notification",
    "<environment_context", "<user_instructions", "<skill>\n<name", "<turn_aborted", "<goal_context",
    "Caveat: The messages below were generated", "[Request interrupted", "This session is being continued", "# AGENTS.md instructions",
)
REFUSED = re.compile(r"^The user doesn't want to .*?the user said:\n(.*?)(?:\n\nNote: |$)", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>.*?(?:<command-args>(.*?)</command-args>|$)", re.S)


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
    parts = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
    if any(b.get("type") == "tool_result" for b in parts):
        return ""
    return "\n".join(b["text"] if isinstance(b.get("text"), str) else f"[{b.get('type')}]" for b in parts)


def answered(record):
    """What the user chose in a question form, or typed when refusing a tool call (Claude Code)."""
    result = record.get("toolUseResult")
    if isinstance(result, dict) and isinstance(result.get("answers"), dict):
        notes = result.get("annotations") if isinstance(result.get("annotations"), dict) else {}
        lines = []
        for question, answer in result["answers"].items():
            note = notes.get(question)
            note = note.get("notes") if isinstance(note, dict) else None
            lines.append(f"[question] {question}\n[answer] {answer}" + (f"\n[note] {note}" if note else ""))
        return "\n".join(lines)
    content = (record.get("message") or {}).get("content")
    for block in content if isinstance(content, list) else []:
        if isinstance(block, dict) and block.get("type") == "tool_result" and block.get("is_error"):
            body = block.get("content")
            said = REFUSED.search(body if isinstance(body, str) else text_of(body))
            if said:
                return f"[refused a tool call] {said.group(1).strip()}"
    return ""


def loads(text):
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return {}
    return value if isinstance(value, dict) else {}


def codex(body, asked):
    """A typed message, or the answers to a request_user_input call. `asked` keeps the questions by call id."""
    kind, call = body.get("type"), body.get("call_id")
    if kind == "message" and body.get("role") == "user":
        return text_of(body.get("content"))
    if kind == "function_call" and body.get("name") == "request_user_input":
        questions = loads(body.get("arguments")).get("questions")
        asked[call] = {q.get("id"): q.get("question") for q in questions or [] if isinstance(q, dict)}
    if kind != "function_call_output" or call not in asked:
        return ""
    lines = []
    answers = loads(body.get("output")).get("answers")
    for key, value in answers.items() if isinstance(answers, dict) else []:
        chosen = value.get("answers") if isinstance(value, dict) else value
        chosen = ", ".join(map(str, chosen)) if isinstance(chosen, list) else str(chosen)
        lines.append(f"[question] {asked[call].get(key) or key}\n[answer] {chosen}")
    return "\n".join(lines)


def typed(record, asked):
    """The text of a message the user typed or an answer they gave, else an empty string."""
    kind = record.get("type")
    if kind == "response_item":
        body = record.get("payload")
        return codex(body, asked) if isinstance(body, dict) else ""
    if kind == "attachment":  # Claude Code: sent while the agent was working
        body = record.get("attachment") or {}
        if body.get("type") != "queued_command" or body.get("commandMode") != "prompt":
            return ""
        origin, content = body.get("origin"), body.get("prompt")
    elif kind == "user":
        if record.get("isMeta") or record.get("isCompactSummary") or record.get("isSidechain"):
            return ""
        if answered(record):
            return answered(record)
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
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to a code page
    seen, count, asked = set(), 0, {}
    with open(find(arg), encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if not isinstance(record, dict):
                continue
            text = INJECTED.sub("", typed(record, asked)).strip()
            command = COMMAND.search(text) if text.startswith("<command-") else None
            if command:
                text = f"{command.group(1)} {command.group(2) or ''}".strip()
            when = str(record.get("timestamp", ""))[:16]
            if not text or text.startswith(NOT_TYPED) or (when, text) in seen:
                continue
            seen.add((when, text))
            count += 1
            print(f"## {count}. {when}\n{text}\n")
    print(f"{count} messages")


if __name__ == "__main__":
    main(sys.argv[1:])
