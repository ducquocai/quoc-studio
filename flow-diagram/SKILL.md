---
name: flow-diagram
description: Draw the flow of a code, architecture, or process change as a mermaid diagram derived from the code, with failure paths. Use for a code, architecture, or flow change, such as a login with 2FA or an inference pipeline.
---

# Flow diagram

A diagram is evidence only when it comes from the code and shows every exit. Output a mermaid block, which GitHub renders.

## Pick the diagram by the question

| Question | Diagram |
|---|---|
| Who talks to whom over time (login, 2FA, API calls) | Sequence |
| States and transitions (session, order, job) | State machine |
| How data moves end to end (inference: input, preprocess, model, postprocess, output, plus cache, batch, fallback) | Pipeline DAG or data flow |
| Who owns each step | Swimlane (flowchart with subgraphs) |
| System boundaries | C4 context or container |
| Decisions and branches | Flowchart |

## Steps

1. **Name the actors** and the start and end states.
2. **Draw the happy path** unbroken from start to success.
3. **Add every failure path**: denied, expired, wrong code, timeout, retry, rate limit, partial failure, cancel, and in code the `Err`, cancelled and early-return exits. Each branch ends in an end state.
4. **Map nodes to code.** Read the code first, never draw from memory. Add a legend naming the file or function of each node, and for a change, the side it comes from.
5. **Show the change.** If the flow is new at head, draw it as is. Otherwise read `git show <base>:<file>` and the head, and draw only the changed region with its entry and exits, about 15 nodes at most; fold each untouched stretch into one grey node. Use one flowchart with classes `added` (green), `removed` (red, dashed edges), `changed` (amber, same node with new logic) and `same` (grey), and tag the node text `(new)`, `(removed)` or `(changed)`. A sequence diagram has no classes: tag each message and wrap added and removed ones in `rect` blocks. Use two blocks, Before and After, only when over half the nodes change.
6. **Check it.** No dead ends, and it renders (mmdc or GitHub preview).
7. **Place it** in the PR body. If a diagram for this area already exists (for example under `docs/`), update and link it instead.

The grader gets the diagram and checks it against the code: each removed node exists at base and not at head, each added node the reverse, each grey node on both sides with the same logic, each amber node on both sides with different logic, and every failure exit of either side is drawn. The grader also checks any `flow-diagram: n/a` against the diff.

An example of a payment flow, before and after, is in `example.md` in this folder.

## Output

One mermaid block (two when step 5 says so), the legend, and the question it answers in one line.
