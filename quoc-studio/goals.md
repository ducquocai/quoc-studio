# Goals and design principles

Two short files in the repo let an agent decide without asking and see early that a target is out of reach: `docs/agents/goals.md` and `docs/agents/design-principles.md`.

## Use

- Read both at task start when they exist. Settle a fork with an approved line before asking the owner, and name the line. A `proposed` line settles nothing that `decision-gate` leaves to the owner.
- A `blocker`: the change breaks an approved must-not-get-worse limit, or claims a target it misses. A target nobody has reached yet blocks nothing else.
- When no tried route reaches a target, say so with the numbers before spending more rounds.

## Write

When the files are missing and work returns to one measure (accuracy, speed, size, cost), or the owner repeats a decision, offer drafts in the final report; a request to double or halve a measure drafts them at once. Draft from what the owner has said and what was measured. Never invent a pass line: mark yours `proposed`. Leave private remarks, names and data out; the repo may be public. The owner approves the files.

- **Goals**, half a page: what matters, in order; per measure its value today, pass line and who set it; what must not get worse; what is not a goal.
- **Design principles**, at most 10 lines: one lasting decision each, and which wins when two clash.

Done when the file has no value without a source or a `proposed` mark.
