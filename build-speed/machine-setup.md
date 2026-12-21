# Machine setup for shared build caches

Run both checks before the first build or install in a worktree. Fix a failing check with its recipe, then continue.

## Rust: sccache for every worktree

Check: `grep rustc-wrapper ~/.cargo/config.toml` prints `sccache`, and `sccache --show-stats` shows a cache location.

Recipe: write `~/.cargo/config.toml` with a `[build]` table holding `rustc-wrapper = "sccache"` and `incremental = false`. Each worktree keeps its own `target/`. Never point worktrees at one `CARGO_TARGET_DIR`. After a build in a second worktree, `sccache --show-stats` should show cache hits (a probe with two crates hit 426 of 464 requests).

Deleting `target/` is safe. The next build refills it from sccache.

## Node: hardlink `node_modules` between worktrees

Check: `sha256sum package-lock.json` matches the donor worktree (usually `main`), and `stat -c %h node_modules/typescript/package.json` is above 1.

Recipe, only when both lockfiles match:

1. `cp -al <donor>/node_modules node_modules.new`
2. `rm -rf node_modules.new/.cache` so tool caches (`tsc`, vite) stay per worktree.
3. `rm -rf node_modules && mv node_modules.new node_modules`

When a branch changes its lockfile, run `npm ci` in that worktree. It deletes and rewrites the directory, so the other worktrees keep their files. Never edit a file inside a hardlinked `node_modules` by hand, because every linked worktree sees the edit.
