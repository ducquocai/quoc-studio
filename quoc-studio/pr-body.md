Ported from mattpocock/skills pr and poteto-mode (pstack); reads as part of quoc-studio. Caveats is added by quoc-studio.

# PR body

Title `type(scope): subject`. Ready for review, never a draft. Real newlines, at most 40 lines besides the flowchart, `## Plan` and `ui` blocks, in `CONTEXT.md` terms. No preamble. Evidence logs and run histories go in a file or comment, linked. Measured results (`probe-issue` and grader tables) live in the body under `## Verification`, updated per head; only the full grader verdict and the `REVIEW <head SHA> <model>` line are comments.

Line one, before any heading: what this PR does and for whom. Then these `##` headings in order, empty ones dropped (a small change needs only line one, Verification and Caveats):

```markdown
## Issue
<what was wrong, who it hurts, the evidence>

## Approach
<flowchart with failure paths; before and after of the changed region when changing an existing flow (`flow-diagram`)>
| Option | Verdict | Reason in one line |
|---|---|---|

## Scope
<in and out>

## Blast Radius
**Door:** <one-way or two-way>, <optional reason>
**Radius:** <one word>, <optional ramifications>

## Verification
| Measure | Before | After | Unit |
|---|---|---|---|

Retro: <the line `session-retro` gives>
Fix rounds: <n, after the first>
targets: <multi-target projects only>

## Plan
<`step: ran <link>` or `step: gap <what was missed>`, per `workflow.md`>

## Caveats
- <each review nit, and anything not measured or optimized>
```

- **Approach**: every workable option weighed, at most 4 rows, one chosen; each reason has a number or fact where one exists, else mark it inferred. No flow to draw (file move, wording): see [pr-visuals.md](./pr-visuals.md).
- **Door**: two-way is cheap to roll back; one-way destroys data or locks in a choice (migration, deletion, release, public interface). **Radius**: who or what breaks if this is wrong.
- **Verification**: one row per probe (per model for a model change), baseline beside changed; a new feature shows the value against its spec or limit, or `n/a: no baseline`. No number: **Before:** and **After:** with screenshot, output or test. One sentence after each table says what it means; say what was not measured. An anomaly shows the value before and after its fix. Visual change: `pr-assets` screenshots first. Skill change: description and body word counts. Docs or wording: counts and the execution.
