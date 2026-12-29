# Where 10x hides

A few percent comes from tuning. A 10x or 100x gain comes from work that should not run, or should not run there, then, or that often. Ask these before any tuning.

## Waste questions

Ask each about the top step from the profile. Write an idea or `none: <reason>` for each.

1. **Skip**: does the work need to run at all? Remove it, cache it behind a trusted stamp, or do it lazily on first use.
2. **Off the critical path**: does it block what the user waits for? Defer it, run it in parallel, or move it to the background at low priority.
3. **Once, not per call**: is it repeated per call, launch, or item when one run would do? Hoist it, batch it, or persist it.
4. **Algorithm and data layout**: is the order of growth or the layout wrong? Use an index instead of a scan, a better structure, or contiguous data.
5. **Starved under load**: does it wait on CPU, disk, a lock, or a queue when the machine is busy? Fix priority, scheduling, or contention.
6. **Bad conditions**: was it measured only on an idle, warm machine? Add the bad conditions from `SKILL.md` step 2 and the row below.

A trusted stamp covers every input and changes whenever any of them changes: a version plus a content hash, or size and modified time only where the source guarantees both change on every edit. A cache with a weaker stamp fails the correctness gate.

An app that loads local models or large data verifies once. Its stamp ties the expected hash to each file's size, identity and change time, and sits in the app's private cache folder, not beside installed files. Verify again if it is missing or different. A higher-rights process must not trust a stamp that a less trusted user can write.

## Areas

Rows are kinds of cost, not the product areas of `areas.md`: a task in any `areas.md` area reads every row its metrics touch, such as Throughput and Latency under load for a backend. A new kind of cost is a new row here; a new product area is a new row in `areas.md`.

| Area | Measure under | Where 10x usually hides | Example |
|---|---|---|---|
| Startup | Idle and loaded machine, cold and warm launch, relaunch | Checks and loads that could be skipped, stamped, or deferred until after the first screen | A launch-time dictionary re-verification cost 38 s of CPU; a saved stamp made it 1.1 s (35x) |
| Throughput | Full realistic batch, not one item | Per-item setup, wrong algorithm, one item at a time where a batch works | n/a |
| Memory | Peak and steady, repeated runs, largest input | Whole-file loads where streaming works, copies, duplicated caches, a layout with large overhead | n/a |
| Latency under load | Heavy CPU or disk load, contention, p95 and p99 | Priority, scheduling, locks, and blocking work on the critical path | At 100% CPU a window took 37 s; one WebView2 launch flag made it 1.4 s (27x), while idle it gave only 1.5x |
| Build time | Cold and warm, local and CI | Rebuilding unchanged work, missing or untrusted caches, serial steps that could run in parallel | Shared caches across worktrees: `build-speed` |

## Claim

State each gain as `<factor>x median (<before> to <after>), <condition>, <n> runs`, with the run count and comparison of `details.md`, where the condition is idle, loaded, or cold. Report idle and bad-condition factors separately, because a fix can be 1.5x idle and 27x loaded.

## Under 10x

When the best kept gain on the end-to-end metric is under 10x, the report names what blocked going further, such as a hardware limit, a fixed external call, or a met user target, and the next structural idea with its expected factor. Never report it as done without both.
