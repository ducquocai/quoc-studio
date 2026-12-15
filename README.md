# quoc-studio

**English** | [Tiếng Việt](README.vi.md)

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

## Usage

Start your message with `/quoc-studio`, then say what you want in plain words. Without it, a plugin install may handle a small task as plain Claude, with no separate tester or reviewer. In Codex, type `$quoc-studio` and `$setup-quoc-studio` instead of the `/` forms.

| You want to | Type this first |
|---|---|
| Change models (optional, default `budget`) | `/setup-quoc-studio` |
| Fix a bug | `/quoc-studio <what you did, what you saw, what you expected>. Fix it.` |
| Add a feature | `/quoc-studio I want <feature>. Plan it first, do not write code yet.` |
| Check a branch before merging | `/quoc-studio Review the branch <name> against main. Do not change the code.` |

A code change gets the full check (a separate tester, grader and reviewer), so it takes minutes, not seconds. It fits work you would not merge unchecked. For a quick question or a throwaway script, plain Claude is enough.

## Demo

Real runs in Claude Code on a small bill-splitting app made for this demo, with Sonnet 5.5 as the main model. Times and list-price costs are from one run each, so yours will differ.

### Fix a bug: 7 minutes, $0.79

```
/quoc-studio python -m splitbill 100 an binh chi prints 33.33 three times,
so we collect 99.99 and someone is always a cent short. Fix it.
```

It reproduced the bug, fixed it on a task branch, then started three more agents:

| Agent | What it reported |
|---|---|
| Tester | Ran the fix against `main` and passed its results on |
| Grader | In 1,400 command-line cases, `main` got 1,105 sums wrong and the fix got 0 |
| Reviewer (Opus) | No blockers, 6 minor points |

```
$ python -m splitbill 100 an binh chi
an: 33.34
binh: 33.33
chi: 33.33
```

It also listed one problem it left alone (a repeated name still loses money) and one side effect of the fix (`nan` as the total now ends in a Python error instead of printing `nan`). The demo repo had no GitHub remote, so it stopped before merge and said so.

### Plan a feature: under 1 minute, $0.10

```
/quoc-studio I want to add tips to splitbill, for example --tip 10%.
Plan it first, do not write code yet.
```

No code changed. The plan found that `--tip 10%` was being counted as two extra people, listed edge cases, and ended with three questions, each with a recommendation. One of them:

> Fix rounding without a tip too? Today 100 split three ways totals 99.99. I recommend yes, though one person's share changes to 33.34.

### Review a branch: under 1 minute, $0.14

```
/quoc-studio Review the branch feature/saved-groups against main. Do not change the code.
```

The branch added saved groups with no tests for them. The 2 existing tests passed. The answer started with "Don't merge `feature/saved-groups` yet" and gave three blockers, each with what it measured:

| Blocker | What it saw |
|---|---|
| A group name can point outside `data/` | `"../escaped"` wrote a file outside `data/` |
| Adding the same person twice makes the bill come up short | Splitting 90 collected 67.50 |
| You cannot create a group with `add_person` | A new group name raised `FileNotFoundError` |

The diff was one small file, so it reviewed it without starting other agents, and it said so.

### On real pull requests

This repository is built with these skills. In [PR #47](https://github.com/ducquocai/quoc-studio/pull/47) the comments show a review with 2 blockers, the fixes, a failed test, and the final `PASS`.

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
