---
name: escalate
description: Keep fixes at the cause via a fresh read-only advisor. Use before changing frozen behavior, compensating for a known cause, or adding a second mechanism, and when new code shows a second bug or a fixed bug comes back.
---

# Escalate

Long runs fail in one shape: the cause is found early, then each fix adds **compensation** around it instead of removing it, and the next fix compensates again.

## Terms

- **Frozen**: every behavior the user did not ask to change (what users see, flows, defaults, timing, APIs, data formats, config). Changing it needs user approval.
- **Compensation**: a change downstream of a known cause, such as a placeholder state, overlay, retry, timeout, fallback, flag, handshake, cache, or guard. Legitimate only when the cause is outside your control.
- **Mechanism**: new state, ids, tokens, handshakes, queues, timers, lifecycles, windows, processes, or layers.

## Triggers

Only these and `decision-gate` call the advisor. A /goal or a multi-item task is not a trigger by itself. When one fires, the advisor call is your next action, before more code or diagnosis:

- The plan changes frozen behavior.
- The cause is named and the plan is compensation.
- The plan adds a second mechanism for the same item.
- A review or test found a second bug in your code this session, or a fixed bug came back ([shift-left](../fix-loop/shift-left.md) first).
- One item has had two continuations without a `PASS`.
- A PR reached two fix rounds, or a non-hard agent proposed a design, interface, or naming.

## Steps

1. **Pin the ask.** Quote the user's words and list the behaviors they asked to change. Everything else is frozen.
2. **State the cause.** One sentence naming the first place the system goes wrong, plus evidence, or `unknown` with the evidence you have.
3. **List fixes at the cause**, smallest first, with files and lines. Try first: revert the change that introduced it, reorder so the bad state never happens, defer the step until its dependency is ready, reuse an existing signal or API, narrow to the reported case. Pick the smallest that removes the cause, or give one sentence of evidence why it fails.
4. **Ask the advisor** when a trigger fires. Brief it with the goal, the quoted ask, the frozen list, the cause, every mechanism already added, your next step, the candidates, and file pointers. Ask: is there a smaller fix that removes the cause, does the plan change frozen behavior or add compensation, and what would you delete? Run it as in **Advisor** this turn and wait.
5. **Act on the verdict.** Take the smaller fix and delete the mechanism it replaces. To keep your plan, write one sentence of evidence why the smaller fix fails. List frozen-behavior changes under **Proposed** in your report until the user approves.

For a task with several items, keep a short table of each item and its status (`open`, `PASS`, `blocked`, `proposed`), and move to the oldest `open` item after two continuations without progress.

## Advisor

A fresh, read-only subagent from the harness's own subagent tool (`spawn_agent` in Codex with `fork_turns: "none"`, `Agent` in Claude Code, `task` in Copilot CLI), started without your history on its first call, so it judges the brief and not your reasoning. Give file pointers. Under `quoc-studio`, use the review row of its `models.md`, including effort. Otherwise leave the model unset and set effort by difficulty: `medium` for UI, copy, config, or a small fix; `high` for backend, data, concurrency, security, or math; `xhigh` for research or a cause still `unknown` after two attempts.

If the advisor and your plan still disagree after one round, resume the same advisor with your evidence once, and, if it still disagrees, ask one second opinion from a new advisor (independent, not a re-check). Follow the advisor when the two agree.
