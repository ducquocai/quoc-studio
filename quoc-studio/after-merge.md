# After merge

Make the main worktree identical to upstream `main` (except re-applied pins). Do it only there: never in a bare-repo control dir, a task branch, or a worktree with local commits.

1. `git fetch origin`, then `git merge --ff-only origin/main`. Unrelated dirty files do not block it.
2. If git refuses because local changes or untracked files overlap the incoming commits, run `git diff --stat`. If it says "Not possible to fast-forward" (local `main` diverged), report and stop.
3. Save the changes with `git stash push -u -m <unique-tag>` (never the bare form, `--autostash`, or `rebase.autoStash`: the stash stack is shared). Merge, then `git stash apply <sha>`, finding the sha with `git stash list --format='%gd %H %gs'`. On success, drop the entry by re-finding its tag.
4. If the apply conflicts, upstream wins: `git reset --hard origin/main`, keep the stash entry, and report its tag and the stash `<sha>`, and any untracked files left behind (report them, do not delete). If a version pin file (such as a lock file) was in the `git diff --stat`, name the tool versions the reset downgrades and restore those pins with `git checkout <sha> -- <file>`.

Report the local `main` SHA in the final report. In Claude Code, `../hooks/guard.py` blocks the end of a turn while a repo merged this session is behind.

Then confirm the installed skill or config path holds the change.

## Cleanup

Mandatory after every merge, at any disk use. It needs no approval question: the one in `../quoc-autopilot/SKILL.md` step 3 covers only that skill's step 5. Remove a worktree only when all three hold; in any doubt, keep it and report it.

- **Merged**: it passes the `state` and `headRefOid` test in that step 5. Always keep a detached (pinned) checkout and report its path, commit and size; remove it only when the user names it. The only exception is step 2.
- **Unused**: no process has its working directory or an open file inside (`lsof +D <path>` lists no process; ignore its exit code, which is 1 even on a match; a missing `lsof`, an unreadable path, or a warning about this path means keep), and it is not `locked` in `git worktree list`. Unless this task created it, also no file changed in the last 24 hours, and `gh pr list --state open --head <branch>` is empty. Keep it if a handoff or session you already know of names it.
- **Clean**: `git status --porcelain --ignored` lists only output you know can be rebuilt, such as `target` or `node_modules`. A `.env`, a local database or an unknown file means keep.

1. Test this PR's worktree, then every other one in `git worktree list`. For each that passes, delete its rebuildable output, then remove it: `../bare-repo-worktree/SKILL.md` `remove` for a branch in a bare layout, otherwise `git worktree remove <path>`. In an ordinary clone, then run `git branch -D` only if the tip equals the merged `headRefOid`.
2. Delete a temporary build or test folder at an exact path this session or its agents created only when everything in it can be rebuilt or is already saved elsewhere, no running or pending step needs it, and `lsof +D <path>` lists no process. Keep and report it if it holds a commit, stash or change that is not on a remote, the only copy of a test result or log, or a file you do not recognize, if a handoff or another session names it, or if `lsof` is missing or cannot read the path. In any doubt, keep it. A detached checkout keeps a stricter rule on purpose: it counts only if this task ran the command that created it, only for its own build or test, and it passes Unused and Clean with its HEAD in `origin/main`; use `git worktree remove`. A folder or PR name is not proof. Never delete a shared cache here.
3. Report free disk space before and after (`df -h`), what was removed (path, branch and commit, so it can be recreated), and what was kept and why, naming each local commit not in `main`.

Always keep the default branch's folder (even when detached), user data, downloaded models, and `prunable` records (the drive may be unmounted). Never use `--force`. Never delete recursively on Windows, including `/mnt/<drive>`, and that covers `git worktree remove`. Done when every worktree and folder is removed or reported as kept with its reason.

