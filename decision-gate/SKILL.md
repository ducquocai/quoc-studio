---
name: decision-gate
description: Decide big choices without babysitting. Use when choosing a design, runtime, model, or library, or fixing a platform bug with several fixes. Skip for small changes.
---

# Decision gate

The agent decides by default.

## Steps

1. **Research.** Use `../code-literature-review/SKILL.md`. Spike the top 2 or 3 options in a scratch worktree, never the task branch.
2. **Cheap fix first.** If a cheap, easy-to-undo workaround exists, apply it now. Rewrite only if it is not enough.
3. **Decide.** If one option is clearly better, and the call is not a product or preference or a change to frozen behavior (those go to step 4), choose it and report `Decision: <choice> because <evidence>`. Do not ask.
4. **Gate.** First run a read-only advisor on the review row (`../escalate/SKILL.md` Advisor) with the options, the facts, and the question whether the Gate holds or it is a product call. Stop and ask only when it agrees and all three hold, or the call is a product or preference no run can settle, or it changes frozen behavior (`../escalate/SKILL.md`; list it under **Proposed**):
   - Hard to reverse or costly if wrong (runtime, model, data format, architecture).
   - Options differ in outcome, not just as variants of one approach.
   - Research and spikes still leave the evidence insufficient.

   Otherwise pick the best-supported option, log the `Decision:` line, continue.
5. **Ask once.** At most 1 stop per task. Batch every question into it and keep doing independent work. Give at most 3 options, each with spike result, long-term cost, and risk, and a recommendation. When the question goes to the owner, write it as the decision block in `../write-for-human/owner-steps.md` (recommended option first, no table).

## Optimization runs

Quantization, benchmarks, tuning, perf sweeps: do not ask first. Run to completion, report before and after numbers under the same conditions, and let the user pick. Never overwrite the original model, config, or data; write results elsewhere. Respect the user's time or cost limit, or state the limit used. If the run costs real money or changes data that cannot be restored, the Gate applies.

## Report

One `Decision:` line per choice, plus the question if the Gate fired. Changing frozen behavior follows `../escalate/SKILL.md`.
