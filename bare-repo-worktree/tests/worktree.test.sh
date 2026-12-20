#!/usr/bin/env bash
# Offline test for worktree.sh in a throwaway fixture. Prints "ok" on success.
set -eu  # no pipefail: grep -q closes pipes early
script="$(cd "$(dirname "$0")/.." && pwd)/worktree.sh"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export GIT_CONFIG_GLOBAL="$tmp/gitconfig" GIT_CONFIG_SYSTEM=/dev/null GH_TOKEN=none
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
git config --global protocol.file.allow always
git config --global init.defaultBranch main
fail() { echo "FAIL: $*" >&2; exit 1; }
wt() { bash "$script" "$@"; }
# Hash every file under $1 except git metadata, with paths relative to $1.
snap() { (cd "$1" && find . \( -name .git -o -name .bare \) -prune -o -type f -print0 | sort -z | xargs -0 sha256sum); }

# Fixture: origin with main and feat/a, a submodule, and a clone on feat/a with every kind of local state.
git init -q "$tmp/sub"; echo s > "$tmp/sub/s.txt"; git -C "$tmp/sub" add .; git -C "$tmp/sub" commit -qm s
git init -q "$tmp/seed"; cd "$tmp/seed"
echo a > a.txt; printf 'build\n' > .gitignore; git add .; git commit -qm base
git submodule add -q "$tmp/sub" sub; git commit -qm sub
git clone -q --bare "$tmp/seed" "$tmp/origin.git"
git clone -q --recurse-submodules "$tmp/origin.git" "$tmp/proj"; cd "$tmp/proj"
git checkout -q -b feat/a; git commit -q --allow-empty -m feat; git push -q -u origin feat/a
echo stashed >> a.txt; git stash push -q -m fixture-stash
echo staged > staged.txt; git add staged.txt
echo dirty >> a.txt; echo new > untracked.txt; mkdir build; echo o > build/out
echo local > sub/local.txt; git -C sub add local.txt; git -C sub commit -qm local; echo subdirty >> sub/s.txt
printf '#!/bin/sh\n' > .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
git worktree add -q "$tmp/outside" main
before_files="$(snap "$tmp/proj")"; before_status="$(git status --porcelain --ignored)"
before_head="$(git rev-parse HEAD)"; before_sub="$(git -C sub rev-parse HEAD)"
git worktree add -q -b inside "$tmp/proj/inside" main   # a linked worktree inside the project stays a sibling
before_all="$(cd "$tmp" && find proj | sort)"

# detect and dry run change nothing.
wt detect | grep -qx 'layout: ordinary' || fail "detect ordinary"
wt --dry-run convert | grep -q 'dry run: nothing changed' || fail "dry run message"
[ "$(cd "$tmp" && find proj | sort)" = "$before_all" ] || fail "dry run changed files"

# convert moves feat/a into proj/feat-a and keeps all state.
wt convert | grep -q '^converted: ' || fail "convert"
cd "$tmp/proj"
[ "$(cat .git)" = 'gitdir: ./.bare' ] && [ -d .bare ] || fail "pointer or .bare"
w="$tmp/proj/feat-a"
[ "$(snap "$w")" = "$before_files" ] || fail "file contents differ"
[ "$(git -C "$w" status --porcelain --ignored)" = "$before_status" ] || fail "status differs"
[ "$(git -C "$w" rev-parse HEAD)" = "$before_head" ] || fail "HEAD differs"
[ "$(git -C "$w" diff --cached --name-only)" = staged.txt ] || fail "staged change lost"
[ "$(git -C "$w" rev-parse --abbrev-ref '@{upstream}')" = origin/feat/a ] || fail "upstream lost"
[ "$(git remote get-url origin)" = "$tmp/origin.git" ] || fail "remote lost"
git -C "$w" stash list | grep -q fixture-stash || fail "stash lost"
[ -x .bare/hooks/pre-commit ] || fail "hook lost"
[ "$(git -C "$w/sub" rev-parse HEAD)" = "$before_sub" ] || fail "submodule commit lost"
git -C "$w/sub" status --porcelain | grep -q 's.txt' || fail "submodule change lost"
git -C "$tmp/outside" status --porcelain >/dev/null || fail "outside worktree broken"
[ "$(git -C "$tmp/proj/inside" branch --show-current)" = inside ] || fail "inside worktree broken"

# convert twice is a no-op.
wt convert | grep -q '^already converted' || fail "second convert"

# add: new branch from main, attach again, remote branch with tracking, dry run.
wt --dry-run add feat/b main | grep -q 'would run' || fail "add dry run"
[ ! -e "$tmp/proj/feat-b" ] || fail "add dry run created a folder"
wt add feat/b main | grep -q "^added: $tmp/proj/feat-b" || fail "add"
[ -f "$tmp/proj/feat-b/sub/s.txt" ] || fail "submodule not initialized in new worktree"
(cd "$tmp/proj/feat-b" && wt add feat/b) | grep -q '^exists: ' || fail "add twice"
git -C "$tmp/seed" checkout -q -b remote-only; git -C "$tmp/seed" push -q "$tmp/origin.git" remote-only; git fetch -q origin
wt add remote-only | grep -q '^added: ' || fail "add remote branch"
[ "$(git -C "$tmp/proj/remote-only" rev-parse --abbrev-ref '@{upstream}')" = origin/remote-only ] || fail "remote tracking"
(cd "$tmp/proj" && wt add feat/c) | grep -q 'from main$' || fail "default base from the project folder is not main"
mkdir "$tmp/proj/taken"; wt add taken 2>&1 | grep -q 'already exists' || fail "existing folder not refused"
wt list | grep -q "$tmp/proj/feat-b" || fail "list"

# remove: dirty refused, unmerged refused, --force keeps branch, merged deletes branch.
echo x > "$tmp/proj/feat-b/x"; wt remove feat/b 2>&1 | grep -q 'has changes' || fail "dirty remove not refused"
rm "$tmp/proj/feat-b/x"; git -C "$tmp/proj/feat-b" commit -q --allow-empty -m b
wt remove feat/b 2>&1 | grep -q 'is not merged' || fail "unmerged remove not refused"
wt remove feat/b --force | grep -q '^removed: ' || fail "force remove"
git show-ref -q --verify refs/heads/feat/b || fail "force remove deleted the branch"
wt remove remote-only | grep -q '^deleted branch: remote-only' || fail "merged remove"
[ ! -e "$tmp/proj/remote-only" ] || fail "folder left"

# repair restores a lost pointer file.
rm "$tmp/proj/.git"; (cd "$tmp/proj" && wt repair >/dev/null)
[ "$(cat "$tmp/proj/.git")" = 'gitdir: ./.bare' ] || fail "repair pointer"

# convert refuses a merge in progress and a detached HEAD, and changes nothing.
git clone -q "$tmp/origin.git" "$tmp/busy"; cd "$tmp/busy"; touch .git/MERGE_HEAD
wt convert 2>&1 | grep -q 'MERGE_HEAD exists' || fail "merge in progress not refused"
rm .git/MERGE_HEAD; git checkout -q --detach
wt convert 2>&1 | grep -q 'detached HEAD' || fail "detached HEAD not refused"
[ -d .git ] && [ ! -e .bare ] || fail "refused convert changed the clone"

# clone makes the layout with a main folder that tracks origin.
cd "$tmp"; wt clone "$tmp/origin.git" "$tmp/cl" >/dev/null
[ "$(git -C "$tmp/cl/main" rev-parse --abbrev-ref '@{upstream}')" = origin/main ] || fail "clone"
echo "ok - worktree.sh clone, convert, add, list, remove, repair"
