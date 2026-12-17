Ported from mattpocock/skills pr and poteto-mode (pstack); reads as part of quoc-studio. The headings and rules are adapted from poteto-mode's, Caveats is added by quoc-studio, and the visuals are from pr.

<!-- Summary visuals adapted from Dex Horthy's show-me skill: https://github.com/humanlayer/skills (plugins/show-me) -->

# PR body

Title: `type(scope): subject`. Open every PR ready for review, never as a draft. Write the body with real newlines, 40 lines at most, not counting the flowchart block, the `## Gates` block and the `ui` report block, and use the terms in `CONTEXT.md`. Skip preambles. Put evidence logs and run histories in a file or a PR comment and link to them. Measured results never live only in a comment: the result tables from `probe-issue` and the grader go in the body under `## Verification`, updated for each head. Only the full grader verdict and the `REVIEW <head SHA> <model>` line go in PR comments.

Open with one line, before any heading: what this PR does and for whom. A reader who stops there knows what the PR is.

Use these `##` headings in this order and drop the empty ones:

```markdown
## Issue
<what was wrong, who it hurts, and the evidence, in one or two sentences>

## Approach
<a flowchart of the flow with failure paths; when the diff changes an existing flow, one before and after flowchart of the changed region (`flow-diagram`)>
| Option | Verdict | Reason in one line |
|---|---|---|
| <A> | chosen | <why> |
| <B> | rejected | <why not> |

## Scope
<what is in and what is out>

## Blast Radius
**Door:** <one-way or two-way>, <optional reason>
**Radius:** <one word>, <optional ramifications>

## Verification
| Measure | Before | After | Unit |
|---|---|---|---|
<one row per probe from `probe-issue`; one row per model for a model change>

- When there is no number: **Before:** <screenshot, output, or failing test> and **After:** <screenshot, output, or passing test>

| PR | head | fix rounds | reviews | tests |
|---|---|---|---|---|

Retro: <the line `session-retro` gives>

## Gates
<one line per gate: `gate: ran <link, path, or SHA>`, `gate: n/a <why it does not apply>`, or `gate: gap <what was missed>`. `flow-diagram: n/a` only when the diff adds, changes or removes no branch, state, failure path, or call order of a program. Gates: foresee, production-gaps, fix-loop, architect, code-literature-review, decision-gate, probe-issue, sense-check, escalate, security-check, blast-radius, flow-diagram, session-retro, real-test>

## Caveats
- <each review nit, and anything not measured>
```

## Approach

Default to the `flow-diagram` mermaid block. The other visuals below are fallbacks for a change with no flow, such as a file move or a wording change. List every workable option the author weighed, at most 4 rows, so the reader sees how many ways there were. Mark one chosen. Each reason is one line with a number or a fact where one exists. Mark a reason you did not measure or read in the code as inferred. Skip an option nobody would try. Use the flowchart alone, or a fallback instead of it, and place it beside the sentence it supports. Keep only the calls, files, states, and boundaries the reader needs.

- Logic as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
```

- Runtime control flow as a call tree; UI structure as a component tree in the same shape, with the owning file in parentheses:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
```

- File roles or a broad refactor as a shallow file tree:

```text
src/
├── commands/   # parses user actions
└── sessions/   # owns session state
```

- What changes inside a shape that already exists, as a `diff` of any of the forms above:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
```

- Mostly new code, or a copyable target shape: the whole block.

## Blast Radius

- **Door**: a two-way door is cheap to roll back. A one-way door destroys data or locks in a hard-to-reverse choice, such as a migration, a deletion, a release, or a public interface.
- **Radius**: who or what breaks if this is wrong, such as consumers, layout, mobile, installed config, or every agent run.

## Verification

Show before and after, in the table when a number exists, one row per measure. For a change to code that runs, an app, or a model, use the probes `probe-issue` requires for the change type, including a basic load test for a new API. Show the baseline (base branch) and the changed value side by side. A new feature has no baseline: show the changed value against the spec or limit, or `n/a: no baseline`. After each table, one sentence says what it means. Say which numbers were not measured. If a probe found an anomaly, show the value before and after the `optimize-performance` or review fix. For a visual change, screenshots linked from `pr-assets` come first. Otherwise show execution: the exact test that failed and now passes, or command output. For a skill change, add the description and body word counts. A change to docs or wording only needs the counts and the execution. Keep the Rounds table current as `workflow.md` defines it.

## Caveats

Every review nit goes here, plus anything not measured or not optimized.
