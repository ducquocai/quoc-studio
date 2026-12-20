---
name: bare-repo-worktree
description: "Use for a Git project with the hidden-bare layout (.bare and a .git pointer file), or to convert an ordinary clone to it, and to create, attach, list, remove, or repair its branch worktrees."
user-invocable: true
---

# Bare repository worktrees

Every branch gets its own folder inside the project folder, named after the branch (`/` becomes `-`):

```text
envi/
├── .bare/        # the shared Git repository
├── .git          # text file: gitdir: ./.bare
├── main/         # worktree of main
└── fix-login/    # worktree of fix/login
```

Never put a worktree outside the project folder, in `/tmp`, or next to the project. The project folder itself is never a checkout.

## The script

`worktree.sh` in this folder does all of it. Run it from the project folder or any worktree in it. Put `--dry-run` first to print the plan without changing anything.

| Command | When | Prints |
|---|---|---|
| `detect` | first, before any other step | `layout: bare` or `layout: ordinary`, the project folder, the worktrees |
| `convert` | an ordinary clone, and the user wants worktrees | the plan, then `converted: <project>/<branch>`; `already converted` the second time |
| `clone <url> [dir]` | a new project | the worktree list, with `<dir>/main` (the default branch) |
| `add <branch> [base]` | before the first edit of a task | `added: <path>` or `exists: <path>`, then `next: cd <path>` |
| `list` | to find a branch's folder | `git worktree list` |
| `remove <branch> [--force]` | after the branch's PR merged | `removed: <path>`, then `deleted branch: <branch>` or `kept branch: <why>` |
| `repair` | a lost `.git` pointer or a moved or deleted folder | the repaired worktree list |

Any `ERROR:` line means nothing changed, except a conversion that stopped halfway: it prints recovery steps, and every later `convert` refuses while a `.convert.*` folder is left. Report it and stop; never work around it with `--force` or by hand.

- **convert** moves the current branch's files, including uncommitted, staged, untracked, and ignored files, into `<project>/<branch>/`. Stashes, remotes, hooks, upstream tracking, submodules with their local commits, and linked worktrees all stay. It refuses a detached HEAD, a merge or rebase in progress, sparse checkout, and nested submodules. The code moves one level deeper, so relative symlinks that point outside the project and absolute paths in ignored files (a Python venv) break; recreate them. Convert only when the user asked for worktrees or this layout; if they only mentioned worktrees, ask first.
- **add** attaches a local branch, tracks `origin/<branch>` when only the remote has it, or creates the branch from `base` (default: the current branch, or the default branch from the project folder). It initializes submodules and links `.shared` data ([shared-data.md](shared-data.md)).
- **remove** refuses a folder with any change or ignored file, and a branch that has no merged PR and is not in `origin/<default>`. It deletes the branch only when its tip is in `origin/<branch>`, `origin/<default>`, or is the merged PR's head. `--force` removes an unmerged branch's folder and keeps the branch. It never removes uncommitted work.

## Work in the task folder

When asked to change code from `main`, run `add <task-branch>` first. Do every read, edit, test, commit, and PR step in the printed path, using it as the working directory or with absolute paths. Keep `main` clean for planning and status checks. Keep the task folder until its PR merges or the user approves cleanup, then run `remove`.

For a task that needs only a few paths, after `add` run `git -C <path> sparse-checkout set --no-cone <patterns>`; widen it before tests that need more.

## Report

Give the layout, the operation, the branch and base, the worktree's absolute path with `cd <path>`, and the result or why it stopped.
