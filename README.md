# quoc-studio

**English** | [Tiếng Việt](README.vi.md)

**Skills that make your AI test and review its code before you merge it.** For Claude Code, Codex and OpenCode.

![quoc-studio in 3 steps](docs/quoc-studio-quick.png)

<a href="https://raw.githubusercontent.com/ducquocai/quoc-studio/main/docs/quoc-studio-intro.mp4"><img src="docs/quoc-studio-intro-thumb.png" alt="Watch the 2-minute intro video" width="320"></a>

Watch the intro (English, 2 minutes): the five pains of shipping AI-written code and the skill that fixes each one.

## Why

AI says “done”, often with nobody checking. Here a separate agent runs the change, and another one reviews it.

## Need something? Type this

| You need to | Type |
|---|---|
| Build or fix something | `/quoc-studio` + the task |
| Plan before any code | `/quoc-studio Plan <feature>, no code yet` |
| Review a branch or PR | `/quoc-studio Review branch <name>` |
| Know how code works | `/how` |
| Know why it is this way | `/why` |
| Chase a hard bug | `/diagnosing-bugs` |
| Prove it really works | `/real-test` |
| See what you missed | `/foresee` |
| See what could break | `/blast-radius` |
| Check security | `/security-check` |
| Make it faster | `/optimize-performance` |
| Design or check a UI | `/ui` |
| Choose between options | `/deep-question` |
| Write docs or a PR | `/write-for-human` |
| Catch up on your work | `/recall` |

48 skills in all, one folder each. In Codex, type `$` instead of `/`. A code change gets a tester, a grader and a reviewer, so it takes minutes.

## Install

Pick one. Two installs show every skill twice.

Claude Code:

```sh
claude plugin marketplace add ducquocai/quoc-studio && claude plugin install quoc-studio@quoc-studio
```

Codex and other agents:

```sh
npx skills@latest add ducquocai/quoc-studio
```

Claude app: **Customize > Plugins > Add > Add marketplace**, enter `ducquocai/quoc-studio`, then add the `quoc-studio` plugin.

Claude Code reads `.claude/skills`, not `.agents/skills`. If your project keeps skills in `.agents/skills` and has no `.claude/skills` yet (macOS, Linux, WSL): `mkdir -p .claude && ln -s ../.agents/skills .claude/skills`.

Then start a new session.

## Models

Each cell is **build · review · grade**, with reasoning effort.

| Mode | Anthropic | OpenAI | Google |
|---|---|---|---|
| `budget` (default) | Sonnet medium · Opus medium · Sonnet high | Terra medium · Sol medium · Terra high | Gemini 4 Hydrogen medium · Neon medium · Hydrogen high |
| `cheap` | Haiku xhigh · Opus medium · Sonnet high | Luna xhigh · Sol medium · Sol high | Gemini 4 Hydrogen medium · Neon medium · Hydrogen high |
| `heavy` | Opus medium · Fable xhigh · Sonnet high | Sol medium · Astra xhigh · Terra high | Gemini 4 Neon medium · Carbon high · Hydrogen high |

Switch with `/setup-quoc-studio cheap` or `heavy`. Google is skipped until a launch path is verified. Other vendors and `custom`: [models.md](quoc-studio/models.md).

## Proof

| Task | Time | Cost | Result |
|---|---|---|---|
| Fix a lost cent (100 split 3 ways) | 7 min | $0.79 | 1,400 test cases: old code 1,105 wrong, new code 0 |
| Plan a tip feature | under 1 min | $0.10 | A plan and 3 questions |
| Review a new branch | under 1 min | $0.14 | 3 blockers found |

One run each on a small demo app, Sonnet 5.5, list prices. [Prompts and answers](docs/demo.md).

## More

| Want | Do |
|---|---|
| Load it on every prompt | `hooks/install.sh` from a clone, undo with `--remove` (not for plugin installs) |
| Update | `claude plugin marketplace update quoc-studio && claude plugin update quoc-studio@quoc-studio` or `npx skills@latest update`. App: **Check for updates** |

Built on [pstack](https://github.com/backnotprop/pstack) (Lauren Tan), [mattpocock/skills](https://github.com/mattpocock/skills) (Matt Pocock), [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) (Tobi Lutke, David Cortés; inspired by [karpathy/autoresearch](https://github.com/karpathy/autoresearch)), [show-me](https://github.com/humanlayer/skills) (Dex Horthy). MIT. [Licenses](THIRD-PARTY-NOTICES.md).
