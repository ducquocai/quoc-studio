# Stacks

PRs that depend on each other form a stack. Prefer a stack to separate PRs when they do; independent PRs are not stacked, so one failure never blocks the rest. Waiting for one device or manual test: first the Combined PR rule in [workflow.md](./workflow.md) Batches and spend.

- One Plan for the stack, in the top PR; each lower PR links to it. The top PR also holds the Foresee block. Each lower PR keeps its own `## Verification` numbers, or `n/a: no baseline` with the spec or limit it meets.
- One real test, on the top head built with every PR below. Its `PASS` names each head it covers and counts for each. A head the build did not contain is not covered.
- One review per PR, on its own diff against its parent. One reviewer may do all, resumed; each comment names that PR's head.
- Merge from the bottom up, after every PR has its `REVIEW`, a covering `PASS` and approval. A lower PR's `PASS` covers it only if every PR above also merges; if one above is dropped, blocked or not approved, rerun the test on the lower head alone first.
- A fix to a lower PR: rebase the PRs above and rerun the one test.
- After a lower PR merges, retarget the one above to `main`. Reuse the earlier `PASS` only when `git diff <tested head> <new head>` is empty; otherwise rerun.
- `ready`, `merged`, `best-effort`, `blocked` are per PR. A PR above an unmerged one cannot be `merged`.
