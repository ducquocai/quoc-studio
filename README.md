# quoc-studio

**English** | [Tiếng Việt](README.vi.md)

**Skills that make your AI test and review its code before you merge it.** For Claude Code, Codex and OpenCode.

![quoc-studio in 3 steps](docs/quoc-studio-quick.png)

https://github.com/user-attachments/assets/b64fe7db-7f90-40fe-8c63-0c3ad38f56f7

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
| Judge numbers that look off | `/sense-check` |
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

The review model shown is for risky changes, design choices and a bug after one failed fix. In `budget` and `cheap`, every other review uses the grade model.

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
| Remind the agent to use it on code tasks | `hooks/install.sh` from a clone, undo with `--remove` (not for plugin installs) |
| Stop costly slips in Claude Code (late agent resumes, unexplained Opus agents, a merged `main` left behind) | Add `python3 <clone>/hooks/guard.py` as a `PreToolUse` hook (matcher `Agent\|SendMessage`) and a `Stop` hook |
| Keep the subagent cache longer in Claude Code | Say yes when quoc-studio asks, or run `/setup-quoc-studio`: 1-hour subagent cache and at most 4 subagents at once. The 1-hour cache costs more to write, so it saves money only when agents pause over 5 minutes (not measured). Undo by removing `subagentPromptCacheTtl` and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` from `settings.json` |
| Update | `claude plugin marketplace update quoc-studio && claude plugin update quoc-studio@quoc-studio` or `npx skills@latest update`. App: **Check for updates** |

Built on [pstack](https://github.com/backnotprop/pstack) (Lauren Tan), [mattpocock/skills](https://github.com/mattpocock/skills) (Matt Pocock), [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) (Tobi Lutke, David Cortés; inspired by [karpathy/autoresearch](https://github.com/karpathy/autoresearch)), [show-me](https://github.com/humanlayer/skills) (Dex Horthy). MIT. [Licenses](THIRD-PARTY-NOTICES.md).
