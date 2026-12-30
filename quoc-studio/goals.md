# Goals and design principles

Two short files in the repo let an agent decide without asking and see early that a target is out of reach: `docs/agents/goals.md` and `docs/agents/design-principles.md`.

## Use

- Read both at task start when they exist. Settle a fork with them before asking the owner, and name the line used.
- A change that misses a pass line, or makes a measure worse beyond its limit, is a `blocker`.
- When no tried route reaches a target, say so with the numbers before spending more rounds.

## Write

When the files are missing and the task improves a measured result (accuracy, speed, size, cost), or the owner repeats a decision, draft them from what the owner has said and what was measured. Never invent a pass line: mark yours `proposed`. The owner approves the files.

- **Goals**, half a page: what matters, in order; per measure its value today, pass line and who set it; what must not get worse; what is not a goal.
- **Design principles**, at most 10 lines: one lasting decision each, and which wins when two clash.

Done when the file has no value without a source or a `proposed` mark.
