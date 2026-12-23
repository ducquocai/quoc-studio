---
name: autoresearch-create
description: Set up and run an autonomous experiment loop for any optimization target. Gathers what to optimize, then starts the loop immediately. Use when asked to "run autoresearch", "optimize X in a loop", "set up autoresearch for X", or "start experiments".
---

# Autoresearch

Autonomous loop: try ideas, keep what works, discard the rest, never stop.

## Tools

Two toolchains write the same `.auto/log.jsonl`.

**A. pi extension tools** (pi only):

- **`init_experiment`** - configure the session (name, metric, unit, direction). Call again to start a new baseline.
- **`run_experiment`** - run the command, time it, capture output.
- **`log_experiment`** - record the result. `keep` auto-commits; `discard`, `crash`, `checks_failed` auto-revert code (`.auto/` kept). Always pass secondary `metrics`.
- Extension 2.4+ names them `experiment_set` / `experiment`, adding run notes and `objectives`.

**B. Portable runtime** (any agent with `node` 18+, `git`, `bash`). `<skill-dir>/autoresearch.mjs` has the same contract:

- `node <skill-dir>/autoresearch.mjs init --name "<goal>" --metric <name> [--unit <u>] [--direction lower|higher]`. For a Pareto session, replace `--metric` with 2 or more `--objective name:unit:lower|higher[:minDeltaPercent]`.
- `... run [command] [--timeout <s>] [--checks-timeout <s>]` runs `.auto/measure.sh`, parses `METRIC` lines, runs `.auto/checks.sh` after a passing benchmark.
- `... log --status keep|discard|crash|checks_failed --metric <n> --commit <sha> --description "<text>" [--metrics '<json>'] [--asi '<json>'] [--force]` records the run, commits on `keep`, reverts otherwise, fires `.auto/hooks/{before,after}.sh`.
- `... status` shows the session (resume with it). `... dashboard [--out <file>] [--open]` writes an HTML report.

Below, the three tool names mean the active toolchain.

## Run notes

Pass these on `log` (`experiment` takes the same names) so discarded ideas are not repeated:

| Field (flag) | Meaning |
|---|---|
| `hypothesis` (`--hypothesis`) | Why you expect the change to help. Also accepted on `run`. |
| `prev_learning` (`--prev-learning`) | What the previous run taught you. Stored on that run. Also accepted on `run`. |
| `revisits_run` (`--revisits-run N`) | Retrying discarded run N because an assumption changed. |
| `keep_on_tie` (`--keep-on-tie`) | Keep a run that ties the best. |

Read `status` before the next idea.

## Pareto sessions

Use 2 or more co-equal objectives when no single number decides. `keep` means the run is not dominated by any kept run, and the runtime keeps `autoresearch/frontier/run-<N>` branches. Details: [pareto.md](./pareto.md).

## Setup

1. Ask or infer: goal, command, metric or objectives, files in scope, constraints.
2. A discard deletes uncommitted and untracked files. Make branch `autoresearch/<goal>-<date>` a worktree outside the checkout (`git worktree add`, or `../bare-repo-worktree/SKILL.md`). Run every tool call inside it (pi: set `workingDir` first). Tell the user uncommitted edits stay behind.
3. `mkdir -p .auto`, write `.auto/prompt.md` and `.auto/measure.sh`, commit both.
4. `init_experiment`, run the baseline, `log_experiment`, then loop at once.

Session files, the `prompt.md` template, `measure.sh` and `checks.sh` rules, `config.json`: [reference.md](./reference.md).

## Loop rules

Never ask to continue.

- **The primary metric decides.** Better means `keep`. Worse or equal means `discard`. In a Pareto session the frontier decides.
- **Annotate every run** with `asi` and the notes above: what you learned, not what you did. A reverted run survives only in `.auto/log.jsonl`.
- **Confidence.** After 3 runs, 2.0x or more means a real gain; under 1.0x is noise, so re-run before keeping. Advisory only.
- **Simpler is better.** Equal speed with less code is a keep; ugly code for a tiny gain is not.
- **Performance targets.** Use `../optimize-performance/SKILL.md`; a gain that changes results outside the agreed gate is reported, not kept.
- **Do not thrash.** Crashes: fix if trivial, else log and move on. Same idea reverted twice: try something structurally different. Revive a discard only with a changed assumption, and say so with `revisits_run`.
- **Resume** in that worktree: read `.auto/prompt.md`, `status`, `.auto/ideas.md`, and the git log. Prune stale ideas; delete the file with a final summary when exhausted.
- Append skipped promising ideas to `.auto/ideas.md`.
- If the user writes mid-run, finish the current run and log, then apply the feedback.
