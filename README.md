# quoc-studio

![quoc-studio in 3 steps](docs/quoc-studio-quick.png)

Agent skills that take a code change from idea to merged pull request. They work in any harness that loads `SKILL.md` folders, such as Claude Code, Codex, or OpenCode.

## Install

Pick one way. Two ways together show every skill twice.

**Claude desktop app or claude.ai, no terminal**

1. Open **Customize > Plugins** (or **Plugins** in the sidebar).
2. Select **Add > Add marketplace** and enter `ducquocai/quoc-studio`.
3. Add the `quoc-studio` plugin.

It is saved to your account, so Cowork and Claude Code signed in to the same account get it too.

**Claude Code in a terminal**

```sh
claude plugin marketplace add ducquocai/quoc-studio && claude plugin install quoc-studio@quoc-studio
```

**Codex and other agents**

```sh
npx skills@latest add ducquocai/quoc-studio
```

For Codex use this command. Its plugin install shows no skills.

Then start a new session and type `/setup-quoc-studio`.

You can also copy or symlink the skill folders into `~/.claude/skills/` or `~/.agents/skills/`, side by side. `core.txt` lists the core set.

**Update:** in the app, select **Check for updates** on the marketplace. In a terminal, run `claude plugin marketplace update quoc-studio && claude plugin update quoc-studio@quoc-studio`, or `npx skills@latest update`.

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

`hooks/install.sh` makes the agent load `quoc-studio` on every prompt, for a few hundred tokens each. Undo it with `hooks/install.sh --remove`. Run it from a clone of this repo. It finds skills installed by `npx`, copy or symlink, not by the plugin.

## Credits

- [pstack](https://github.com/backnotprop/pstack) by Lauren Tan
- [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock
- [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) by Tobi Lutke and David Cortés, inspired by [karpathy/autoresearch](https://github.com/karpathy/autoresearch)
- [show-me](https://github.com/humanlayer/skills) by Dex Horthy

Which skills come from where, and the licenses: `THIRD-PARTY-NOTICES.md`. quoc-studio is MIT.
