# Model modes

**Skill change** (applied first): tester and grader always use `cheap`, whatever mode is set; its reviewer uses `cheap` over `budget` or `heavy` unless the user names a mode for that task; `custom` review choices still apply. Outside `custom` the mode sets only the author (`budget` work row); the other three roles use `cheap`.

Otherwise the mode is: the latest valid user selection here, else the kickoff's, else `budget`. Do not ask. Keep inherited `custom` choices; ask only for missing roles (never a skill change's tester or grader). Each kickoff states the mode and every role's model and effort. A mode change applies to agents started later.

Roles: **work** (author, tester, research), **review** (independent and security reviewers, `escalate` advisor), **grade** (`real-test` grader).

| Mode | work | review | grade | escalation (work, review) |
|---|---|---|---|---|
| budget | `sonnet`, medium | `opus`, medium | `sonnet`, high | `fable`, medium |
| cheap | `haiku`, xhigh | `opus`, medium | `sonnet`, high | `fable`, medium |
| heavy | `opus`, medium | `fable`, xhigh | `sonnet`, high | `fable`, max |
| custom | the user names vendor, model and effort per role | same | same | never invented |

**Vendors** in order: `anthropic` (above), `google`, `openai`, `cognition`, `xai`, `meta`. Once per task pick the first that can launch every role and keep it; a later launch failure ends that role `blocked` (no mid-task switch unless the user picks). Arena's cross-judge alone uses a second vendor (`custom`: only a named one). Another vendor, a full model ID, Codex, Pstack roles or a launch problem: read [models-vendors.md](./models-vendors.md). If no grade pair resolves on any vendor, grading is blocked.

**Routine pin and packaging work** (version or hash bumps, packaging with no behavior change) uses the `cheap` work row in every mode but `custom`. It skips no gate.

Claude Code `Agent` takes `model` and `effort`; verify the resolved model (`claude -p --model <full-id> --effort <level>` for a full ID). `CLAUDE_CODE_EFFORT_LEVEL` overrides effort; if it conflicts, launch a separate CLI with it unset. Never use a stronger model than the work row (except Hard work, `deep-question`, escalation), nor, for a reviewer, a weaker tier than the review row.

`deep-question`: worker and advisor use the `budget` work and review rows in `budget` and `cheap`, the mode's own in `heavy` and `custom`, even above the `cheap` work row.

## Hard work

The parent marks a task `hard` at kickoff and names the hard pair: the vendor's `budget` review row (`opus` medium) in `budget` and `cheap`, the work row in `heavy`, the user's review pair in `custom`. A work agent never upgrades itself. Applies to skill changes too; grade is unchanged.

| Hard work | Stays on the work row |
|---|---|
| A design, interface or naming | Edits that follow an agreed design |
| A choice `decision-gate` covers | Tests, builds, fixes with a known cause |
| A delegated `production-gaps` plan | Research and file reads |
| A bug diagnosis after one failed fix (load `diagnosing-bugs` if installed) | |
| Re-checking a non-hard agent's proposal before building on it (read-only, `escalate` steps; this is the advisor call, not a second check) | |

Only the design, interface or naming trigger of `escalate` skips a hard agent.

## Escalation

Work and review only. After 3 failed attempts at one task, the next runs on the escalation pair, resuming when the harness and `delegate` limit allow, else a new agent with the brief, a short summary and log paths (the model step of the `workflow.md` 3-attempt cap). If it fails too, or the pair equals the failed one, take the one different route, then report escalation unavailable. The merge-gate reviewer never escalates; if its pair cannot launch, the merge is blocked.

## Custom

Honor the user's exact model and effort per role (not a skill change's tester and grader). Report an unavailable or unlaunchable choice; never substitute. The merge-gate reviewer uses the exact review pair; if it cannot launch, do not merge.
