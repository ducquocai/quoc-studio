# Share data and LFS files across worktrees

Each worktree is a full checkout, so large files that are not code would be copied once per worktree. Keep one copy in the control directory and reuse it.

## Layout

```text
project/
├── .bare/
├── .git
├── .shared/            # one copy of data that is not code
│   ├── links.txt       # one worktree-relative path per line
│   └── datasets/
├── main/
└── new-feature/
    └── datasets  ->  ../.shared/datasets
```

## What goes in `.shared`

- Data that is not code and that Git does not track: datasets, model weights, large fixtures, downloaded assets. The path must be ignored in `.gitignore`, or a symlink shows up as a change.
- Not dependencies or build output (`node_modules`, `target`, virtual environments). They depend on the branch, so each worktree keeps its own.
- Not tracked files. A symlink in place of a tracked file looks like a change to Git.

## Link it

`worktree.sh add` links these paths into every new worktree. To link an existing worktree after adding a shared path, run this from the project folder. `C` is the control directory and `W` is the worktree, a direct child of `C` (a branch name with `/` becomes `-` in the folder name):

```sh
while IFS= read -r p || [ -n "$p" ]; do
  p="${p#"${p%%[![:space:]]*}"}"; p="${p%"${p##*[![:space:]]}"}"; p="${p%/}"; p="${p#./}"
  case "$p" in ''|'#'*) continue ;; /*|..|../*|*/..|*/../*) echo "skip, bad path: $p"; continue ;; esac
  target="$W/$p"
  if [ -e "$target" ] || [ -L "$target" ]; then printf 'skip, exists: %s\n' "$p"; continue; fi
  mkdir -p -- "$(dirname -- "$target")"
  up=""; n="$(printf '%s' "$p" | awk -F/ '{print NF}')"
  while [ "$n" -gt 0 ]; do up="../$up"; n=$((n - 1)); done
  ln -sn -- "${up}.shared/$p" "$target"
done < "$C/.shared/links.txt"
```

Blank lines and lines starting with `#` are ignored. A trailing `/` is removed, and absolute paths or paths with `..` are skipped. A path that already exists in the worktree is reported and skipped, never overwritten.

Ignore the link in Git without a trailing slash: write `datasets`, not `datasets/`, because a slash pattern matches only folders and a symlink is not one. Add the pattern to `.gitignore`, or to `.bare/info/exclude` to keep it local.

To add a shared path, move the existing folder into `.shared`, add its path to `links.txt`, and link it from every existing worktree.

## Git LFS

Git LFS already stores its objects once, in `.bare/lfs`, for all worktrees. What is copied per worktree is the checked-out file. To avoid that:

- Create the worktree with `GIT_LFS_SKIP_SMUDGE=1` so it holds pointer files.
- Fetch only the paths the task needs: `git -C <worktree> lfs pull --include "<paths>"`.
- For a task that needs no LFS paths, use a sparse worktree that leaves them out.

LFS files that Git tracks are never symlinked into `.shared`.
