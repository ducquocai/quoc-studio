# Reclaim disk

Use after a PR merges, when the user asks to free disk, or when a cache outgrows its worth.

1. **Measure.** `du -sh` each worktree and cache root, including shared ones outside the repo, and `df -h`. Done when each candidate has a row and a size.
2. **Classify and check.** Delete only when the row's condition holds now, read by command, not memory. Done when each candidate is `delete` or `keep: <why>`.

| What | Delete when | Keep when | Delete with |
|---|---|---|---|
| Task worktree | Its PR is `MERGED` and the merged head contains the local `HEAD`, or `HEAD` is in the default branch and the folder is no task in progress | PR open or closed unmerged, uncommitted or untracked work, local commits past the merged head, recent activity with no PR | `../bare-repo-worktree/SKILL.md` `remove`; else `git worktree remove` |
| Worktree record with a missing folder | `git worktree list` says `prunable` | The folder is on an unmounted drive | `git worktree prune -v` |
| Build output, shared or per worktree | No build tool or built program is writing to it or running from it (on a VM or WSL, check both sides); an unrelated process you cannot inspect does not block | A pending test or hand test uses a built artifact | The tool's clean command, else remove that folder |
| Dependency store, compiler cache | It is over its size limit or the user asked | Other projects rely on it and the network is slow or offline | The tool's own prune command |
| Downloads, models, data | The source and checksum to fetch it again are known | Made or edited locally | Remove the named files |

Ignored files (`.env`, local databases) go with a worktree and `git status` hides them: list them with `git status --ignored` and keep the worktree if any cannot be regenerated. Never force a removal to pass a refusal you have not read.

3. **Report.** A table of what was deleted and the size before and after, then what was kept and why.
