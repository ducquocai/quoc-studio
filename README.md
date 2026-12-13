# quoc-studio

![quoc-studio in 3 steps](docs/quoc-studio-quick.png)

Agent skills that take a code change from idea to merged pull request. They work in any harness that loads `SKILL.md` folders, such as Claude Code, Codex, or OpenCode.

## Install

Copy or symlink the skill folders into `~/.claude/skills/` or `~/.agents/skills/`, side by side. `core.txt` lists the core set. Then type `/setup-quoc-studio`.

## Budget

| Mode | Use it for | Work | Review | Grade |
|---|---|---|---|---|
| `budget` (default) | Most work | Sonnet | Opus | Sonnet |
| `cheap` | Small edits | Haiku | Opus | Sonnet |
| `heavy` | Complex work | Opus | Fable | Sonnet |

Pick one with `/setup-quoc-studio cheap` or `heavy`. Other vendors and `custom`: see `quoc-studio/models.md`.

## Skills

![Core skills of quoc-studio](docs/quoc-studio-skills.png)

The full list is in `core.txt`.

## Optional hook

`hooks/install.sh` makes the agent load `quoc-studio` on every prompt, for a few hundred tokens each. Undo it with `hooks/install.sh --remove`.

## Credits

- [pstack](https://github.com/backnotprop/pstack) by Lauren Tan
- [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock
- [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) by Tobi Lutke and David Cortés, inspired by [karpathy/autoresearch](https://github.com/karpathy/autoresearch)
- [show-me](https://github.com/humanlayer/skills) by Dex Horthy

Which skills come from where, and the licenses: `THIRD-PARTY-NOTICES.md`. quoc-studio is MIT.
