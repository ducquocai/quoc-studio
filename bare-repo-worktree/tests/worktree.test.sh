#!/usr/bin/env bash
# Offline test for worktree.sh in a throwaway fixture. Prints "ok" on success.
set -eu  # no pipefail: grep -q closes pipes early
script="$(cd "$(dirname "$0")/.." && pwd)/worktree.sh"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export GIT_CONFIG_GLOBAL="$tmp/gitconfig" GIT_CONFIG_SYSTEM=/dev/null GH_TOKEN=none
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
git config --global protocol.file.allow always
git config --global init.defaultBranch main
# A fake gh prints $FAKE_GH ("STATE headRefOid") and fails when it is empty; a git wrapper fails "worktree add" on demand.
mkdir "$tmp/bin"; real_git="$(command -v git)"
printf '#!/bin/sh\n[ -n "$FAKE_GH" ] || exit 1\ncase " $* " in *" -R $FAKE_GH_REPO "*) ;; *) [ -z "$FAKE_GH_REPO" ] || exit 1 ;; esac\nprintf "%%s\\n" "$FAKE_GH"\n' > "$tmp/bin/gh"
printf '#!/bin/sh\nif [ "$1 $2" = "worktree add" ] && [ -n "$FAIL_WT_ADD" ]; then echo injected >&2; exit 1; fi\nexec "%s" "$@"\n' "$real_git" > "$tmp/bin/git"
chmod +x "$tmp/bin/gh" "$tmp/bin/git"; export PATH="$tmp/bin:$PATH" FAKE_GH= FAKE_GH_REPO= FAIL_WT_ADD=
fail() { echo "FAIL: $*" >&2; exit 1; }
wt() { bash "$script" "$@"; }
# Hash every file under $1 except git metadata, with paths relative to $1.
snap() { (cd "$1" && find . \( -name .git -o -name .bare \) -prune -o -type f -print0 | sort -z | xargs -0 sha256sum); }

# Fixture: origin with main and feat/a, a submodule, and a clone on feat/a with every kind of local state.
git init -q "$tmp/subsrc"; echo s > "$tmp/subsrc/s.txt"; git -C "$tmp/subsrc" add .; git -C "$tmp/subsrc" commit -qm s
git init -q "$tmp/seed"; cd "$tmp/seed"
echo a > a.txt; printf 'build\n' > .gitignore; git add .; git commit -qm base
git submodule add -q "$tmp/subsrc" sub; git commit -qm sub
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
wt convert >"$tmp/out" 2>"$tmp/err" || { cat "$tmp/err" >&2; fail "convert"; }
grep -q '^converted: ' "$tmp/out" || fail "convert"
! grep -q 'fatal' "$tmp/err" || fail "convert printed: $(grep fatal "$tmp/err")"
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
[ "$(wt remove remote-only | cut -d: -f1 | tr '\n' ,)" = 'removed,deleted branch,' ] || fail "remove output order"
[ ! -e "$tmp/proj/remote-only" ] || fail "folder left"

# A merged PR deletes the branch only when the tip is the PR head; a commit after the merge keeps it.
wt add feat/m main >/dev/null; git -C "$tmp/proj/feat-m" commit -q --allow-empty -m m; c1="$(git rev-parse feat/m)"
FAKE_GH="MERGED $c1" wt remove feat/m | grep -q '^deleted branch: feat/m' || fail "merged PR head not deleted"
wt add feat/n main >/dev/null; git -C "$tmp/proj/feat-n" commit -q --allow-empty -m n1; c1="$(git rev-parse feat/n)"
git -C "$tmp/proj/feat-n" commit -q --allow-empty -m n2; c2="$(git rev-parse feat/n)"
FAKE_GH="MERGED $c1" wt remove feat/n | grep -q '^kept branch: feat/n' || fail "commit after merge: branch not kept"
[ "$(git rev-parse feat/n)" = "$c2" ] || fail "commit after merge was deleted"

# gh cannot read an SSH host alias that ssh does not resolve, so remove names the repo.
url="$(git config remote.origin.url)"; git config remote.origin.url git@github-work:o/r.git
wt add feat/s main >/dev/null; git -C "$tmp/proj/feat-s" commit -q --allow-empty -m s; c1="$(git rev-parse feat/s)"
FAKE_GH="MERGED $c1" FAKE_GH_REPO=github.com/o/r wt remove feat/s | grep -q '^deleted branch: feat/s' || fail "SSH alias: merged PR not found"
git config remote.origin.url "$url"

# repair restores a lost pointer file.
rm "$tmp/proj/.git"; (cd "$tmp/proj" && wt repair >/dev/null)
[ "$(cat "$tmp/proj/.git")" = 'gitdir: ./.bare' ] || fail "repair pointer"

# convert refuses a merge in progress and a detached HEAD, and changes nothing.
git clone -q "$tmp/origin.git" "$tmp/busy"; cd "$tmp/busy"; touch .git/MERGE_HEAD
wt convert 2>&1 | grep -q 'MERGE_HEAD exists' || fail "merge in progress not refused"
rm .git/MERGE_HEAD; git checkout -q --detach
wt convert 2>&1 | grep -q 'detached HEAD' || fail "detached HEAD not refused"
[ -d .git ] && [ ! -e .bare ] || fail "refused convert changed the clone"

# A convert that stops halfway is refused on the next run, never reported as converted.
git clone -q "$tmp/origin.git" "$tmp/half"; cd "$tmp/half"; echo keep > keep.txt
FAIL_WT_ADD=1 wt convert >/dev/null 2>"$tmp/err" && fail "injected failure did not stop convert"
grep -q 'did not finish' "$tmp/err" || fail "no recovery message"
out="$(wt convert 2>&1)" && fail "second convert after a stop exited 0"
printf '%s' "$out" | grep -q 'holds files from a stopped conversion' || fail "leftover not named"
ls "$tmp/half"/.convert.*/keep.txt >/dev/null || fail "untracked file lost after a stop"

# A repo with no commits prints an ERROR line.
git init -q "$tmp/empty"; (cd "$tmp/empty" && wt convert 2>&1) | grep -q '^ERROR: no commits yet' || fail "no-commit repo"

# clone makes the layout with a main folder that tracks origin.
cd "$tmp"; wt clone "$tmp/origin.git" "$tmp/cl" >/dev/null
[ "$(git -C "$tmp/cl/main" rev-parse --abbrev-ref '@{upstream}')" = origin/main ] || fail "clone"
echo "ok - worktree.sh clone, convert, add, list, remove, repair"
