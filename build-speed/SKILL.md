---
name: build-speed
description: Use when builds, installs, or cold starts are slow across git worktrees, before the first cargo build or npm install in one, or when disk, caches, or merged worktrees need cleaning.
---

# Build speed across worktrees

Find and safely share repeated work across worktrees; prove the gain. Cleanup only → `reclaim.md`.

## Steps

1. **Baseline.** Record the operation and correctness gate. Use that operation throughout. Time a new worktree with existing shared caches, then repeat without changes. Follow `../optimize-performance/SKILL.md` for timing, comparison, and keep rule. Keep cache states consistent; measure cold runs separately. Done when the gate passes and a table shows first and warm seconds, local disk per worktree, and shared disk counted once.
2. **Find duplicates.** List checkout sizes, including hidden entries (`find . -mindepth 1 -maxdepth 1 -exec du -sh -- {} +`). Include outputs and stores outside the checkout. Classify each large item as build output, dependency store, environment, or data, and per-worktree or shared. Record class, scope, and size.
3. **Share per class.** Pick the row below. Prefer content-keyed caches over shared outputs. Share each item or record why not.
4. **Guard against corruption.** Do not share mutable paths without concurrency-safe tool support. Share read-only stores or writable stores with documented concurrent-writer support; content addressing alone is insufficient. Give each worktree its own mutable outputs. Use hardlinks or reflinks on one filesystem; never edit linked files. Run the operation and gate in two worktrees in parallel; compare each output with its expected output. If the candidate writes a shared cache, run both concurrently against the same absent key in an empty isolated cache with matching inputs and settings and separate outputs. Verify a cache hit from a fresh output directory. All checks must pass.
5. **Remeasure.** Repeat step 1 with caches populated as before a typical new worktree. Report both cache states. Compare equal worktree counts, with physical disk (hardlinks counted once). The table must show before and after times and local, shared, and total disk; the gate must pass.

## Toolchain rows

| Toolchain | Duplicate | Share with | Hazard |
|---|---|---|---|
| Rust | `target/` | `sccache` as `RUSTC_WRAPPER`; shared `CARGO_HOME` | One `CARGO_TARGET_DIR` for all worktrees makes builds block on its lock and rebuild on flag changes |
| C, C++ | object files | `ccache` (set `CCACHE_DIR`), `ccache -s` for hit rate | Prefer relative paths. `CCACHE_BASEDIR` rewrites paths and can break Make or Ninja dependency detection; check incremental rebuilds if used ([manual](https://ccache.dev/manual/latest.html#config_base_dir)) |
| Node | `node_modules` | pnpm content store (hardlinks), or yarn/npm global cache | Install inside each worktree; hardlink copies follow `machine-setup.md`; never symlink `node_modules` (versions differ by branch) |
| Python | virtualenv, wheels | `uv` cache (reflink or hardlink), shared pip cache | Editable installs point at one worktree; install per worktree |
| Go | build and module cache | default `GOCACHE` and `GOMODCACHE` are already shared | Safe by design; check they are not set per worktree |
| Nix | `/nix/store` | already shared; use a binary cache | Per-worktree `result` links only |
| Data, models | large downloads | symlink to one read-only copy, or reflink copy | Writers must copy first; symlink only read-only data |
| Env files | `.env`, secrets | read-only shared inputs and generated local files or overrides | Never commit secrets; keep writable files and ports per worktree |

## This machine

Before the first `cargo build` or `npm ci` in a worktree, run the checks in `machine-setup.md` that fit the repo. Done when each passes.

## Output

Report the operation and correctness gate, plus a table of first and warm times, local and shared disk, and total disk before and after. State the initial cache conditions, shared items, worktree count, and parallel check.
