Ported from poteto-mode (pstack); reads as part of quoc-studio.

# Multi-phase or multi-PR plan

You own the plan, not the code. The plan is a checklist an owner runs and the operator audits. Do not implement.

1. If the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Settle open questions with a throwaway prototype before writing. Ask the operator only about a product or preference call no run can settle.
3. Write the plan file. Open with what changes, the PR ids in landing order, and the dependency graph: which PRs branch from trunk, which wait for which, and the files each may touch. Then one section per PR. One PR is one change with its own evidence (Sequence Verifiable Units in `../principles.md`). Each section has checkboxes for its dependencies, the files it edits, the one change, the visible result, and its verification.
4. Tests alone do not verify a PR. It needs its unit, live, and perf boxes checked. A live box drives the real surface with a concrete scenario and a pass predicate (`real-test`). A perf box names the metric, the probe, the trunk baseline measured first, and the failing number (`optimize-performance`). Each PR merges through the gates in `../workflow.md`.
5. Hand back the plan path. Stop for a plan-only request; otherwise start phase 1, with an agent only for phases that run in parallel.

**Done when** the reply gives the plan path, the PR ids with their dependencies, and what stays unproven.
