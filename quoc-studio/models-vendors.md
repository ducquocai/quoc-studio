# Models beyond the anthropic defaults

Read from [models.md](./models.md), whose rules apply here.

**Skill change** roles:

| Role in a skill change | anthropic | google | openai | cognition | xai | meta |
|---|---|---|---|---|---|---|
| Author (`budget` work row) | `sonnet`, medium | `gemini-4-hydrogen`, medium | `terra`, medium | `swe-2.1`, medium | `grok-4.7`, medium | `muse-spark-1.3` |
| Tester (`cheap` work) | `haiku`, xhigh | `gemini-4-hydrogen`, medium | `luna`, xhigh | `swe-2.1`, low | `grok-4.7`, low | `muse-ember-1.0` |
| Grader (`cheap` grade) | `sonnet`, high | `gemini-4-hydrogen`, high | `sol`, high | `swe-2.1`, high | `grok-4.7`, high | `muse-spark-1.3` |
| Reviewer, risky change (`cheap` review); else the grader row | `opus`, medium | `gemini-4-neon`, medium | `sol`, medium | `swe-2.1`, high | `grok-4.7`, high | `muse-wonder-1.0` |

The `xai` and `meta` order is a default until the user sets it; skip a vendor with no launch method and say so. In Codex these rows configure child agents only; use `/model <model> --reasoning=<level>` for the current chat. Honor a full custom model ID.

## Rows

| Mode | Role | anthropic | google | openai |
|---|---|---|---|---|
| budget | work | `sonnet`, medium | `gemini-4-hydrogen`, medium | `terra`, medium |
| budget | review | `opus`, medium | `gemini-4-neon`, medium | `sol`, medium |
| cheap | work | `haiku`, xhigh | `gemini-4-hydrogen`, medium | `luna`, xhigh |
| cheap | review | `opus`, medium | `gemini-4-neon`, medium | `sol`, medium |
| heavy | work | `opus`, medium | `gemini-4-neon`, medium | `sol`, medium |
| heavy | review | `fable`, xhigh | `gemini-4-carbon`, high | `astra`, xhigh |
| budget, heavy | grade | `sonnet`, high | `gemini-4-hydrogen`, high | `terra`, high |
| cheap | grade | `sonnet`, high | `gemini-4-hydrogen`, high | `sol`, high |
| custom | each | the user names vendor, model and effort per role | same | same |

| Mode | Role | cognition | xai | meta |
|---|---|---|---|---|
| budget | work | `swe-2.1`, medium | `grok-4.7`, medium | `muse-spark-1.3` |
| budget, cheap | review | `swe-2.1`, high | `grok-4.7`, high | `muse-wonder-1.0` |
| cheap | work | `swe-2.1`, low | `grok-4.7`, low | `muse-ember-1.0` |
| heavy | work | `swe-2.1`, high | `grok-4.7`, high | `muse-wonder-1.0` |
| heavy | review | `swe-2.1`, max | `grok-4.7`, xhigh | `muse-wonder-1.0` |
| any | grade | `swe-2.1`, high | `grok-4.7`, high | `muse-spark-1.3` |

`cognition` and `xai` have one model, so only effort changes; outside the merge gate, prefer another vendor for an independent review. `meta` sets no effort.

If no grade pair resolves on any vendor, report grading blocked.

## Escalation pairs

| Mode | anthropic | google | openai |
|---|---|---|---|
| budget, cheap | `fable`, medium | `gemini-4-carbon`, medium | `astra`, medium |
| heavy | `fable`, max | `gemini-4-carbon`, high | `astra`, max |

For `cognition`, `xai`, and `meta` in any mode, and `google` in `heavy`, there is no stronger pair than the heavy review row; if the failed stage already used it, follow the rule above (one different route, then report escalation unavailable).

## Pstack and launching

Pstack roles: map `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb`, `judgment and prose`, `arena runners`, `swarm workers` to **work**; `arena cross-judge pool` and `interrogate reviewers` to **review**; a real-test grader to **grade**. Under Quoc studio this mapping overrides the Pstack settings file; keep each panel's seat count. Arena's cross-judge needs a verified parent vendor and a different verified candidate vendor, the next one in the order that can launch; otherwise skip it and say why.

Under Quoc studio these rows govern every started agent. A fresh Claude Code `Agent` takes `model` (alias) and `effort`; a same-family alias can inherit the parent's version, so verify the resolved model, or use a full ID via `claude -p --model <full-id> --effort <level>`. `CLAUDE_CODE_EFFORT_LEVEL` overrides effort; if it conflicts, launch a separate CLI with it unset. openai (Codex): `codex exec -m <model> -c model_reasoning_effort=<level>`, or `spawn_agent` with `fork_turns: "none"`; list slugs with `jq -r '.models[].slug' ~/.codex/models_cache.json`. google: Gemini 4 Neon runs in Antigravity, not Gemini CLI (per Google's docs); no launch command is verified here, so skip google until one resolves. cognition: Devin CLI or Desktop, no standalone API. xai and meta: the vendor's own CLI or API. Slugs and launch methods for `google`, `cognition`, `xai`, and `meta` are unverified web results (aistudio.google.com/docs/models, docs.windsurf.com/windsurf/models, docs.grok.com/developers/grok-4-7, promptfoo.dev/docs/providers/meta); verify each before the first launch. Never use a stronger model than the work row (except Hard work, `deep-question`, and the escalation step above), nor, for a reviewer, a weaker tier than the review row.
