#!/usr/bin/env python3
"""Claude Code hook that stops three costly slips. Reads the hook JSON on stdin.

PreToolUse Agent: a call with no model is denied (it inherits the lead's). Opus, Fable or a fork
  needs a brief line "Top row: <reason>" (quoc-studio/models.md, Opus rule).
PreToolUse SendMessage: resuming a finished subagent past the delegate resume limit is denied.
Stop: a repo merged with `gh pr merge` in this session must have the merge on its local default branch.

QUOC_GUARD=off turns it off. Any error inside the guard lets the call through.
"""
import glob
import json
import os
import re
import subprocess
import sys

TOP_ROW = re.compile(r"^Top row: (risky review|rule review|design choice|failed fix|hard|escalation|heavy|custom)\b", re.M)
MAX_CONTEXT = 200_000


def records(path, needle=""):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if needle not in line:  # skip the JSON parse of lines that cannot matter
                continue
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
        return "Pass model and effort explicitly (quoc-studio/models.md): an omitted model inherits yours."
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
            if finished and (r.get("origin") or {}).get("kind") == "coordinator":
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


def merges(transcript):
    """Repo slugs named by `gh pr merge` commands, and every folder the session worked in."""
    slugs, folders, here = set(), set(), []
    files = [transcript] + glob.glob(glob.escape(subagent_dir(transcript)) + "/**/*.jsonl", recursive=True)
    for path in files:
        for r in records(path, '"Bash"'):
            if r.get("type") != "assistant":
                continue
            for c in r.get("message", {}).get("content", []):
                if not isinstance(c, dict) or c.get("name") != "Bash":
                    continue
                cmd = c.get("input", {}).get("command", "")
                folders.add(r.get("cwd") or "")
                folders.update(re.findall(r"(?:\bcd|\bgit -C)\s+[\"']?(/[^\s\"';&|)]+|~/[^\s\"';&|)]+)", cmd))
                if not re.search(r"^[^#\n]*\bgh pr merge\b", cmd, re.M):
                    continue
                named = re.findall(r"(?:(?:-R|--repo)[ =]|\bR=|github\.com/)[\"']?([\w.-]+/[\w.-]+)", cmd)
                slugs.update(n.lower() for n in named)
                if not named:
                    here.append(r.get("cwd") or "")
    for folder in here:
        found = origin_slug(folder)
        if found:
            slugs.add(found)
    return slugs, {os.path.expanduser(f) for f in folders if f}


def checkout(folder):
    """The folder of the checkout that holds this one, or None. No subprocess: sessions name many folders."""
    while folder != os.path.dirname(folder):
        if os.path.exists(os.path.join(folder, ".git")):
            return folder
        folder = os.path.dirname(folder)
    return None


def behind(folder):
    """A finding when the default branch of this checkout lacks what origin has."""
    head = git(folder, "ls-remote", "--symref", "origin", "HEAD")
    m = re.search(r"ref: refs/heads/(\S+)\s+HEAD\n(\w+)", head or "")
    if not m:
        return None
    branch, sha = m.groups()
    if git(folder, "merge-base", "--is-ancestor", sha, f"refs/heads/{branch}") is not None:
        return None
    where = None
    for block in (git(folder, "worktree", "list", "--porcelain") or "").split("\n\n"):
        if f"branch refs/heads/{branch}" in block.splitlines():
            where = block.splitlines()[0].split(" ", 1)[1]
    if not where:  # not checked out (a detached submodule or pinned clone): no main worktree to update
        return None
    return f"{where}: local {branch} lacks origin {sha[:9]}"


def check_stop(data):
    if data.get("stop_hook_active"):
        return None
    transcript = data["transcript_path"]
    files = [transcript] + glob.glob(glob.escape(subagent_dir(transcript)) + "/**/*.jsonl", recursive=True)
    if not any("gh pr merge" in open(p, encoding="utf-8").read() for p in files):
        return None
    slugs, folders = merges(transcript)
    repos = {}
    for folder in sorted({c for c in map(checkout, folders) if c}):
        common = git(folder, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if common and origin_slug(folder) in slugs:
            repos.setdefault(common, folder)
    found = [f for f in map(behind, repos.values()) if f]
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
