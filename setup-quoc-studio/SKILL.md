---
name: setup-quoc-studio
description: Set the model mode for this conversation, or turn on the prompt hook that loads quoc-studio. Arguments are budget, cheap, heavy, custom, or hook. With none, it asks the setup questions once with defaults.
disable-model-invocation: true
---

# Set this conversation's Quoc studio

If the argument is `hook` (optionally followed by `claude`, `codex`, `all`, or `remove`), follow `hook.md` and skip the rest of this file.

Otherwise read `../quoc-studio/models.md` and use it as the single source for role models.

1. Resolve the requested mode as `budget`, `cheap`, `heavy`, or `custom`. With no argument, ask every setup question in one message, each with its default first and marked recommended: the mode (`budget`), the prompt hook (skip, or install for this harness), and, when `python3 <this skill's folder>/../quoc-studio/claude-settings.py check --again` prints a question, the Claude Code settings in it (skip, or turn on). With no question tool, print them with the defaults and use the defaults if the user does not answer. A yes to the hook follows `hook.md` after step 4. Answer the settings question with that script's `apply` or `decline`, as it prints, and pass on what `apply` prints. Apply the defaults now; a later answer replaces them. The "do not ask" rule in `models.md` is for other skills, not for this one. Any other word after `hook` is unsupported: report it and install nothing. Done when the mode and hook choice are set. For an unsupported value, report the supported modes and leave the current selection unchanged.
2. Set the selected mode for this conversation only. Do not rewrite shared settings or change another session. A later explicit mode replaces the current one for future agent launches. Existing agents keep their assigned models. A new conversation starts in `budget` unless the user selects another mode there.
3. For every Quoc or Pstack agent started after this setup, resolve its role through `models.md` and include the model and effort in its kickoff. Carry the selected mode and resolved model and effort for every role into continuation summaries so they survive compaction, including the user's exact `custom` choices.
4. Report the selected mode, its work/review/grade mapping, and the parent model and effort as exposed by the harness. If the parent is Auto or either value is unknown, report that state without guessing. Use the selected mode's work row as the parent recommendation, label it as a recommendation, and give the harness control to switch it. Never claim this skill changed the active parent.

## Output

Report the selected mode, that it applies to this conversation's future agents, and the observed or unknown parent model and effort. If the mode is `custom` and required role choices are missing, ask only for those choices. Add the hook result if the hook was installed.
