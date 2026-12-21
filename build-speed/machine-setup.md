# Machine setup for shared build caches

Run each check that applies to the repo (Rust, Node) before the first build or install in a worktree. Fix a failing check with its recipe, then continue.

## Rust: sccache for every worktree

Check: `command -v sccache` finds the binary, `grep -h '^rustc-wrapper' ~/.cargo/config.toml .cargo/config.toml` prints `sccache` or `RUSTC_WRAPPER` is `sccache`, and `sccache --show-stats` shows a cache location.

Recipe: install `sccache` first, because a wrapper that points at a missing binary breaks every cargo build. Then add `rustc-wrapper = "sccache"` and `incremental = false` to the `[build]` table of `~/.cargo/config.toml`, keeping every other setting in the file. Each worktree keeps its own `target/`. Never point worktrees at one `CARGO_TARGET_DIR`. After a build in a second worktree, `sccache --show-stats` should show hits (a two-crate probe hit 426 of 464 requests).

Deleting `target/` is safe. sccache skips binaries, proc-macros and linking, and build scripts rerun, so the next build is faster, not instant.

## Node: hardlink `node_modules` between worktrees

This is the one exception to "install inside each worktree", and only for `npm ci` trees.

Check: `sha256sum package-lock.json` matches the donor worktree (usually `main`), and `stat -c %h node_modules/.package-lock.json` is above 1. If the lockfiles differ, run `npm ci` in the worktree and stop.

Recipe, only when the lockfiles match:

1. `cp -al <donor>/node_modules node_modules.new`
2. `rm -rf node_modules.new/.cache node_modules.new/.vite node_modules.new/.prisma` so tool caches and generated clients stay per worktree. If the repo generates other files inside `node_modules`, remove those too.
3. `rm -rf node_modules && mv node_modules.new node_modules`

Tools rewrite files in place, and every linked worktree sees that. Run `npm ci` (not `npm install`) in a linked worktree, since it deletes the directory first. Run the parallel check from step 4 of `SKILL.md` before trusting a new repo.
