#!/usr/bin/env python3
"""Offer two Claude Code subagent settings, once. Usage: claude-settings.py check [--again] | apply | decline

check   prints what to ask, or nothing (not an interactive Claude Code session, already set, or already answered)
apply   adds the missing settings to the user settings.json; values already there are never changed
decline records the answer so check stays silent
--again asks even after an earlier answer, for setup-quoc-studio
"""
import json
import os
import shlex
import shutil
import sys
import tempfile

TTL_KEY = "subagentPromptCacheTtl"
CAP_ENV = "CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS"
TTL, CAP = "1h", "4"
# Any of these means the user already chose a cache lifetime.
TTL_ENVS = ("CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL", "ENABLE_PROMPT_CACHING_1H", "FORCE_PROMPT_CACHING_5M")

TTL_TEXT = (
    '{n}subagentPromptCacheTtl "1h" (needs Claude Code 2.1.242 or later): subagents and other background '
    "requests keep their prompt cache for 1 hour instead of 5 minutes. Writing to a 1-hour cache costs 2x "
    "the input price instead of 1.25x, so it saves money only when an agent pauses more than 5 minutes "
    "between requests, and costs more otherwise. On a subscription the main chat already gets 1 hour within "
    "plan usage, while subagents get 5 minutes; on usage credits past the plan limit you pay the higher "
    "write price."
)
CAP_TEXT = (
    '{n}CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS "4": at most 4 subagents run at once in a session, nested and '
    "waiting ones included (the default is 32 or 64). Another one is refused until one finishes."
)


def config_dir():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")


def settings_path():
    return os.path.join(config_dir(), "settings.json")


def marker_path():
    return os.path.join(config_dir(), "quoc-studio-settings-answered")


def interactive():
    env = os.environ
    if env.get("CLAUDECODE") != "1" or env.get("CLAUDE_CODE_REMOTE"):
        return False
    attended = env.get("CLAUDE_CODE_SESSION_ATTENDED")
    if attended is not None:
        return attended != "0"
    return not env.get("CLAUDE_CODE_ENTRYPOINT", "").startswith("sdk")


def load():
    """The settings object; ValueError when the file cannot be edited safely."""
    try:
        with open(settings_path(), encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict) or not isinstance(data.get("env", {}), dict):
        raise ValueError("unexpected shape")
    return data


def missing(data):
    env = data.get("env", {})
    out = []
    if TTL_KEY not in data and not any(k in env or os.environ.get(k) for k in TTL_ENVS):
        out.append("ttl")
    if CAP_ENV not in env and not os.environ.get(CAP_ENV):
        out.append("cap")
    return out


def lines(want):
    block = {}
    if "ttl" in want:
        block[TTL_KEY] = TTL
    if "cap" in want:
        block["env"] = {CAP_ENV: CAP}
    return json.dumps(block, indent=2)


def mark():
    os.makedirs(config_dir(), exist_ok=True)
    with open(marker_path(), "w") as f:
        f.write("answered\n")


def check(again):
    if not interactive() or (not again and os.path.exists(marker_path())):
        return
    try:
        want = missing(load())
    except (OSError, ValueError):
        if again:
            print("%s cannot be read as a settings object; nothing to offer until it is fixed." % settings_path())
        return
    if not want:
        return
    me = "python3 %s" % shlex.quote(os.path.abspath(__file__))
    link = os.path.islink(settings_path())
    print("Ask the user this one question now, in their language, with the question tool if you have one.")
    print("On a clear yes run `%s apply`; on anything else run `%s decline`. Then go on with the task." % (me, me))
    print()
    what = "this setting" if len(want) == 1 else "these two settings"
    print("Turn on %s for Claude Code in %s?" % (what, settings_path()))
    for i, key in enumerate(want):
        n = "(%d) " % (i + 1) if len(want) > 1 else ""
        print({"ttl": TTL_TEXT, "cap": CAP_TEXT}[key].format(n=n))
    if link:
        print("That file is a symlink, so yes prints the lines for you to add yourself.")


def write(data):
    path = settings_path()
    os.makedirs(config_dir(), exist_ok=True)
    exists = os.path.exists(path)
    if exists and not os.path.exists(path + ".quoc-bak"):
        shutil.copy2(path, path + ".quoc-bak")
    fd, tmp = tempfile.mkstemp(dir=config_dir(), prefix=".quoc-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        if exists:
            shutil.copymode(path, tmp)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def apply():
    path = settings_path()
    try:
        data = load()
    except (OSError, ValueError) as e:
        sys.exit("%s: %s; nothing changed" % (path, e))
    want = missing(data)
    if not want:
        print("already set; nothing changed")
    elif os.path.islink(path):
        print("%s is a symlink; nothing changed. Add these to the file it comes from:" % path)
        print(lines(want))
    else:
        if "ttl" in want:
            data[TTL_KEY] = TTL
        if "cap" in want:
            data.setdefault("env", {})[CAP_ENV] = CAP
        write(data)
        print("added to %s (takes full effect in a new session):" % path)
        print(lines(want))
    mark()


def main(argv):
    if argv[:1] == ["check"] and argv[1:] in ([], ["--again"]):
        check(bool(argv[1:]))
    elif argv == ["apply"]:
        apply()
    elif argv == ["decline"]:
        mark()
        print("recorded; will not ask again (setup-quoc-studio can still turn it on)")
    else:
        sys.exit(__doc__.splitlines()[0])


if __name__ == "__main__":
    main(sys.argv[1:])
