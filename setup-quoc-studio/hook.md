# Prompt hook

The hook adds a short reminder to each prompt (not task notifications) so the agent uses `quoc-studio` for changes to repo files, releases, data deletion, PR reviews and merges, loaded once per context. It costs a few hundred tokens per prompt, including small questions. The user asking for it is the consent; install nothing otherwise.

## Claude Code and Codex

1. Find `hooks/install.sh` in the repo root, one level above this skill's real folder (`git -C <this folder> rev-parse --show-toplevel`). If the skills were copied one folder at a time, it is missing: tell the user to run `git clone https://github.com/ducquocai/quoc-studio` somewhere that will stay put (the hook points at it) and use the script from that clone. First check this folder's real path (`pwd -P`). If it is under `~/.claude/plugins/` (or `$CLAUDE_CONFIG_DIR/plugins/`), the skills came from a plugin, which the hook does not support (its folder changes on every update): say so and install nothing. Done when the script path exists, the user has that instruction, or the plugin case is reported.
2. Pick the harness from the argument (`claude` or `codex`). With none, use the harness you run in. The script alone with no argument does `all`; this skill never does unless the user says `all`.
3. Run the script with `<harness> --dry-run`, show the user its `would ...` line (or `already installed`), then run it without `--dry-run`. For `remove`, add `--remove` to both runs: `<harness> --remove --dry-run`, then `<harness> --remove`. The script takes `--remove` as a flag, never as a word.
4. A symlinked settings file (home-manager, dotfiles) is refused, and the script prints the command to add. Pass that command on to the user. Do not edit the link target on your own.
5. Codex asks the user to approve the new hook on its next start. Say so.

Done when the script reports `done`, `already installed`, or `not installed` (for `remove`), or the refusal text is relayed.

## Any other harness (Hermes, Devin, and so on)

There is no installer. Read that harness's own docs for two facts: where it loads skills, and whether it has a prompt-submit hook. Do not guess either. Then test it yourself.

Before each write below, show the user the change, copy the file to `<file>.quoc-bak` if no backup exists yet, and say how to undo it (delete the added folder, entry, or line). Do not write without the user's yes.

| Step | How | Pass when |
|---|---|---|
| Discover | Copy the core set from `core.txt` (skills link to each other as `../<name>/SKILL.md`) to where the harness loads skills. Start a fresh session and ask it to list its skills | `quoc-studio` is listed |
| Load | In a fresh session, ask for a one-line code change with no mention of Quoc | The transcript shows `quoc-studio/SKILL.md` read before the change |
| Hook | If it has a prompt hook, add it in the format its docs give, with the one-line text `Load quoc-studio before a task that changes repo files, releases, deletes data, or reviews or merges a PR.` The `inject.sh` output is Claude and Codex format, so do not reuse it | The Load row passes without any extra instruction |
| Fallback | With no hook, add that same line to its always-loaded instruction file | The Load row passes |

Run each row in a fresh session and in a temp project, so the result does not depend on earlier chats. Report one line per row: pass, fail, or not supported, with the transcript line that proves it. Never report a pass from a session that already had the skill loaded.
