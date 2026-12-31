#!/usr/bin/env python3
"""Claude Code hook that stops three costly slips. Reads the hook JSON on stdin.

PreToolUse Agent: a call with no model is denied (it inherits the lead's). Opus, Fable or a fork
  needs a brief line "Top row: <reason>" (quoc-studio/models.md, Opus rule).
PreToolUse SendMessage: resuming a finished subagent past the delegate resume limit is denied.
Stop: after `gh pr merge` in this session, the local default branch of that repo must hold a commit at least
  as new as the merge. Local only, no network. Each merge is reported once; scan progress is kept in
  <session>/guard-stop.json so a turn reads only new transcript lines.

QUOC_GUARD=off turns it off. Any error inside the guard lets the call through.
"""
import glob
import json
import os
import re
import subprocess
import sys
from datetime import datetime

TOP_ROW = re.compile(r"^Top row: (risky review|rule review|design choice|failed fix|hard|escalation|heavy|custom)\b", re.M)
MAX_CONTEXT = 200_000


def records(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def subagent_dir(transcript):
    return transcript[: -len(".jsonl")] + "/subagents"


def check_agent(data):
    args = data.get("tool_input", {})
    with open(data["transcript_path"], encoding="utf-8") as f:
        if not any("quoc-studio" in line for line in f):
            return None
    model = str(args.get("model") or "")
    fork = args.get("subagent_type") == "fork"
    if not model and not fork:
        return "Pass model explicitly (and effort, quoc-studio/models.md): an omitted model inherits yours."
    if (fork or re.search("opus|fable|mythos", model)) and not TOP_ROW.search(args.get("prompt", "")):
        return (
            "Opus rule (quoc-studio/models.md): routine work, finishing, rebase, PR text and waits run on the work row. "
            "If this is a top-row job, add a brief line 'Top row: <risky review | rule review | design choice | "
            "failed fix | hard | escalation | heavy | custom>'."
        )
    return None


def check_send(data):
    args = data.get("tool_input", {})
    target = str(args.get("to") or args.get("recipient") or "")
    folder = subagent_dir(data["transcript_path"])
    meta = None
    for path in glob.glob(glob.escape(folder) + "/**/*.meta.json", recursive=True):
        with open(path, encoding="utf-8") as f:
            info = json.load(f)
        if os.path.basename(path) == f"agent-{target}.meta.json" or info.get("name") == target:
            meta, log = info, path[: -len(".meta.json")] + ".jsonl"
            break
    if meta is None:
        return None
    resumes, context, finished = 0, 0, False
    for r in records(log):
        if r.get("type") == "assistant":
            m = r.get("message", {})
            u = m.get("usage") or {}
            size = sum(u.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
            context = size or context
            finished = m.get("stop_reason") == "end_turn"
        elif r.get("type") == "user":
            if finished and (r.get("origin") or {}).get("kind") in ("coordinator", "peer"):
                resumes += 1
            finished = False
    if not finished:  # still running: a course correction, not a resume
        return None
    limit = 2
    if re.search("deep.question|advisor", meta.get("description", ""), re.I) and context < 150_000:
        limit = 4
    if context <= MAX_CONTEXT and resumes < limit:
        return None
    return (
        f"Resume limit (delegate): this agent was resumed {resumes} times (limit {limit}) and holds "
        f"{context // 1000}k tokens (limit {MAX_CONTEXT // 1000}k). Start a fresh narrow agent and give it the report file."
    )


def git(folder, *args):
    try:
        r = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def slug(url):
    m = re.search(r"github\.com[:/]([\w.-]+/[\w.-]+?)(\.git)?/?$", url or "")
    return m.group(1).lower() if m else None


def origin_slug(folder):
    # get-url applies url.insteadOf rewrites, the config value does not; either may name GitHub.
    return slug(git(folder, "remote", "get-url", "origin")) or slug(git(folder, "config", "remote.origin.url"))


def scan(path, state):
    """Add the folders and `gh pr merge` calls found in the lines not read before."""
    offset = state["offsets"].get(path, 0)
    calls = {}  # tool use id -> (slugs, cwd, time) of a merge command
    with open(path, "rb") as f:
        f.seek(offset)
        for line in f:
            if not line.endswith(b"\n"):  # still being written: read it next time
                break
            offset += len(line)
            if b'"Bash"' not in line and not (calls and b'"tool_result"' in line):
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("type") not in ("assistant", "user"):  # other records repeat old calls
                continue
            content = r.get("message", {}).get("content")
            for c in content if isinstance(content, list) else []:
                if not isinstance(c, dict):
                    continue
                if c.get("type") == "tool_result" and c.get("is_error"):
                    calls.pop(c.get("tool_use_id"), None)  # the command failed: nothing was merged
                if c.get("name") != "Bash":
                    continue
                cmd = c.get("input", {}).get("command", "")
                cwd = r.get("cwd") or ""
                state["folders"][cwd] = 1
                for found in re.findall(r"(?:\bcd|\bgit -C)\s+[\"']?(/[^\s\"';&|)]+|~/[^\s\"';&|)]+)", cmd):
                    state["folders"][found] = 1
                # --auto only queues the merge.
                if re.search(r"^[^#\n]*\bgh pr merge\b(?![^\n;&|]*--auto\b)", cmd, re.M) and r.get("timestamp"):
                    named = re.findall(r"(?:(?:-R|--repo)[ =]|\bR=|github\.com/)[\"']?([\w.-]+/[\w.-]+)", cmd)
                    when = datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).timestamp()
                    calls[c.get("id")] = (named, cwd, when)
    state["offsets"][path] = offset
    for named, cwd, when in calls.values():
        here = [] if named else [origin_slug(cwd)]
        for name in [n.lower().removesuffix(".git").rstrip(".") for n in named] + [h for h in here if h]:
            state["merges"][name] = max(when, state["merges"].get(name, 0))


def checkout(folder):
    """The folder of the checkout that holds this one, or None. No subprocess: sessions name many folders."""
    while folder != os.path.dirname(folder):
        if os.path.exists(os.path.join(folder, ".git")):
            return folder
        folder = os.path.dirname(folder)
    return None


def behind(folder, merged_at):
    """A finding when the default branch of this checkout is older than the merge."""
    head = git(folder, "symbolic-ref", "refs/remotes/origin/HEAD") or ""
    names = [head.rsplit("/", 1)[-1]] if head else ["main", "master"]
    for block in (git(folder, "worktree", "list", "--porcelain") or "").split("\n\n"):
        lines = block.splitlines()
        for branch in names:
            if f"branch refs/heads/{branch}" not in lines:
                continue
            tip = git(folder, "log", "-1", "--format=%ct", f"refs/heads/{branch}")
            # A GitHub merge commit is dated at the merge; 120 s covers clock skew.
            if tip and int(tip) < merged_at - 120:
                return f"{lines[0].split(' ', 1)[1]}: local {branch} has nothing as new as the merge"
    return None  # not checked out (a detached submodule or pinned clone), or current


def check_stop(data):
    if data.get("stop_hook_active"):
        return None
    transcript = data["transcript_path"]
    store = os.path.join(transcript[: -len(".jsonl")], "guard-stop.json")
    state = {"offsets": {}, "folders": {}, "merges": {}, "done": {}}
    if os.path.exists(store):
        with open(store, encoding="utf-8") as f:
            state = json.load(f)
    for path in [transcript] + glob.glob(glob.escape(subagent_dir(transcript)) + "/**/*.jsonl", recursive=True):
        scan(path, state)
    pending = {n: t for n, t in state["merges"].items() if t > state["done"].get(n, 0)}
    found = []
    if pending:
        seen = set()
        folders = map(os.path.expanduser, filter(None, state["folders"]))
        for folder in sorted({c for c in map(checkout, folders) if c}):
            name = origin_slug(folder)
            common = name in pending and git(folder, "rev-parse", "--path-format=absolute", "--git-common-dir")
            if not common or common in seen:
                continue
            seen.add(common)
            found.append(behind(folder, pending[name]))
        state["done"].update(pending)
    os.makedirs(os.path.dirname(store), exist_ok=True)
    with open(store, "w", encoding="utf-8") as f:
        json.dump(state, f)
    found = [f for f in found if f]
    if not found:
        return None
    return (
        "After merge (quoc-studio/after-merge.md) is not done:\n" + "\n".join(found)
        + "\nFast-forward it as that file says. If it cannot (diverged, offline), say so in the final report."
    )


def main():
    if os.environ.get("QUOC_GUARD") == "off":
        return
    try:
        data = json.load(sys.stdin)
        if data.get("hook_event_name") == "Stop":
            reason = check_stop(data)
            if reason:
                print(json.dumps({"decision": "block", "reason": reason}))
            return
        check = {"Agent": check_agent, "SendMessage": check_send}.get(data.get("tool_name"))
        reason = check and check(data)
        if reason:
            out = {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}
            print(json.dumps({"hookSpecificOutput": out}))
    except Exception as e:  # a broken guard must never stop work
        print(f"guard.py: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
