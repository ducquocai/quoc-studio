# Model modes

**Skill change** (applied first): tester and grader always use `cheap`, whatever mode is set; its reviewer uses `cheap` over `budget` or `heavy` unless the user names a mode for that task; `custom` review choices still apply. Outside `custom` the mode sets only the author (`budget` work row); the other three roles use `cheap`.

Otherwise the mode is: the latest valid user selection here, else the kickoff's, else `budget`. Do not ask. Keep inherited `custom` choices; ask only for missing roles (never a skill change's tester or grader). Each kickoff states the mode and every role's model and effort. A mode change applies to agents started later.

Roles: **work** (author, tester, research), **review** (independent and security reviewers, `escalate` advisor), **grade** (`real-test` grader).

| Mode | work | review (top) | review (other) | grade | escalation (work, review) |
|---|---|---|---|---|---|
| budget | `sonnet`, medium | `opus`, medium | `sonnet`, high | `sonnet`, high | `fable`, medium |
| cheap | `haiku`, xhigh | `opus`, medium | `sonnet`, high | `sonnet`, high | `fable`, medium |
| heavy | `opus`, medium | `fable`, xhigh | `fable`, xhigh | `sonnet`, high | `fable`, max |
| custom | the user names vendor, model and effort per role | same | same | same | never invented |

**Opus rule** (`budget`, `cheap`; Opus or higher costs the most). The top review row only for: the merge-gate review or security review of a **risky** change (`workflow.md` Scale to risk) or of a change to a skill, `AGENTS.md`, `CLAUDE.md` or a gate rule, a design choice among real options, and a bug after one failed fix. Every other review and advisor, review of small changes included, uses the other-review row (any vendor: its grade row). Implementation, tests, research, pin, packaging and ship work run on the work row. Where a skill says "review row", this rule picks which. In every mode but `custom`, a job that mostly waits (builds, downloads, long tests, CI) runs on the `cheap` work row, never Opus (testers, verifiers and graders keep their rows). A vendor whose grade row is above its top review row uses the top row for other reviews too. `heavy` and `custom` rows are the user's explicit choice. No gate is skipped. In Claude Code, an agent on Opus or Fable, or a fork, needs a brief line `Top row: <risky review | rule review | design choice | failed fix | hard | escalation | heavy | custom>`; `../hooks/guard.py` denies it otherwise, and any call with no model. Routine finishing, rebase and PR text have no such line.

**Vendors** in order: `anthropic` (above), `google`, `openai`, `cognition`, `xai`, `meta`. Once per task pick the first that can launch every role and keep it; a later launch failure ends that role `blocked` (no mid-task switch unless the user picks). Arena's cross-judge alone uses a second vendor (`custom`: only a named one). Another vendor, a full model ID, Codex, Pstack roles or a launch problem: read [models-vendors.md](./models-vendors.md). If no grade pair resolves on any vendor, grading is blocked.

**Routine pin and packaging work** (version or hash bumps, packaging with no behavior change) uses the `cheap` work row in every mode but `custom`. It skips no gate.

Claude Code `Agent` takes `model` and `effort`; verify the resolved model (`claude -p --model <full-id> --effort <level>` for a full ID). `CLAUDE_CODE_EFFORT_LEVEL` overrides effort; if it conflicts, launch a separate CLI with it unset. Never use a stronger model than the work row (except Hard work, `deep-question`, escalation), nor, for a reviewer, a weaker tier than the review row that applies.

`deep-question`: worker and advisor use the `budget` work row and the review row the Opus rule picks in `budget` and `cheap`, the mode's own in `heavy` and `custom`, even above the `cheap` work row.

## Hard work

The parent marks a task `hard` at kickoff and names the hard pair: the vendor's `budget` top review row (`opus` medium) in `budget` and `cheap`, the work row in `heavy`, the user's review pair in `custom`. A work agent never upgrades itself. Applies to skill changes too; grade is unchanged.

| Hard work | Stays on the work row |
|---|---|
| A design choice among real options (interface and naming included) | Edits that follow an agreed design |
| A choice `decision-gate` covers | Tests, builds, waits, fixes with a known cause |
| | Research, file reads, a delegated `production-gaps` plan |
| A bug diagnosis after one failed fix (load `diagnosing-bugs` if installed) | |
| Re-checking a non-hard agent's design choice among real options before building on it (read-only, `escalate` steps; this is the advisor call, not a second check). Other re-checks use the other-review row | |

Only the design, interface or naming trigger of `escalate` skips a hard agent.

## Escalation

Work and review only. After 3 failed attempts at one task, the next runs on the escalation pair, resuming when the harness and `delegate` limit allow, else a new agent with the brief, a short summary and log paths (the model step of the `workflow.md` 3-attempt cap). If it fails too, or the pair equals the failed one, take the one different route, then report escalation unavailable. The merge-gate reviewer never escalates; if its pair cannot launch, the merge is blocked.

## Custom

Honor the user's exact model and effort per role (not a skill change's tester and grader). Report an unavailable or unlaunchable choice; never substitute. The merge-gate reviewer uses the exact review pair; if it cannot launch, do not merge.
