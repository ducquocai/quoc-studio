# Reclaim disk

Use after a PR merges, when the user asks to free disk, or when a cache outgrows its worth.

1. **Measure.** `du -sh` each worktree and cache root, including shared ones outside the repo, and `df -h`. Done when each candidate has a row and a size.
2. **Classify and check.** Delete only when the row's condition holds now, read by command, not memory. Done when each candidate is `delete` or `keep: <why>`.

| What | Delete when | Keep when | Delete with |
|---|---|---|---|
| Task worktree | Its PR is `MERGED`, the merged head contains the local `HEAD`, and `git status --ignored` shows nothing that cannot be regenerated | PR open or closed unmerged, uncommitted or untracked work, local commits past the merged head, an ignored file that cannot be regenerated (`.env`, local database), or no merged PR unless the user confirms it (a new branch with no commits also sits in the default branch) | Bare layout: `../bare-repo-worktree/SKILL.md` `remove`; any other layout: `git worktree remove` |
| Worktree record with a missing folder | `git worktree list` says `prunable` | The folder is on an unmounted drive | `git worktree prune -v` |
| Build output, shared or per worktree | No build tool or built program is writing to it or running from it (on a VM or WSL, check both sides). A process you cannot inspect is unrelated only when its name, owner, or parent shows it cannot be using the folder | A pending test or hand test uses a built artifact | The tool's clean command, else remove that folder |
| Dependency store, compiler cache | It is over its size limit or the user asked | Other projects rely on it and the network is slow or offline | The tool's own prune command |
| Downloads, models, data | The user asked, nothing is using them, and the source and checksum to fetch them again are known | Made or edited locally | Remove the named files |

Removal deletes ignored files too. `remove` refuses a folder that has any: delete the ones that can be regenerated and run it again. Never force a removal.

3. **Report.** A table of what was deleted and the size before and after, then what was kept and why.
