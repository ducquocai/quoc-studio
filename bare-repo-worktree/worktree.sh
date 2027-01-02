#!/usr/bin/env bash
# Hidden-bare worktree layout: project/.bare (the repo), project/.git ("gitdir: ./.bare"),
# and one folder per branch inside the project: project/main, project/<branch>.
# A "/" in a branch name becomes "-" in its folder name.
# Usage: worktree.sh [--dry-run] detect|convert|clone <url> [dir]|add <branch> [base]|list|remove <branch> [--force]|repair
set -Eeuo pipefail

dry=0
die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }
say() { printf '%s\n' "$*"; }
run() {
  if [ "$dry" = 1 ]; then printf 'would run:'; printf ' %q' "$@"; printf '\n'; else "$@"; fi
}
folder_of() { printf '%s' "$1" | tr / -; }

# Sets kind (bare or ordinary) and ctl (the project folder) from the current directory.
layout() {
  local common
  common="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" ||
    die "not inside a git repository: $(pwd)"
  case "$(basename "$common")" in
    .bare) kind=bare ;;
    .git) kind=ordinary ;;
    *) die "unsupported layout: git dir is $common (a submodule or a plain bare clone?)" ;;
  esac
  ctl="$(dirname "$common")"
  if [ "$kind" = bare ] && ! grep -qx 'gitdir: ./.bare' "$ctl/.git" 2>/dev/null; then
    die "$ctl/.git is not the pointer file 'gitdir: ./.bare'; run: worktree.sh repair"
  fi
}
need_bare() { layout; [ "$kind" = bare ] || die "$ctl is an ordinary clone; run: worktree.sh convert"; }

# The default branch: origin/HEAD, else the remote's HEAD, else (no origin) the HEAD of .bare.
default_branch() {
  local d
  d="$(git -C "$ctl" symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null || true)"
  if [ -n "$d" ]; then printf '%s' "${d#origin/}"; return; fi
  if git -C "$ctl" remote | grep -qx origin; then
    git -C "$ctl" ls-remote --symref origin HEAD 2>/dev/null | sed -n 's|^ref: refs/heads/\(.*\)\tHEAD$|\1|p' | head -1
  else
    git -C "$ctl" symbolic-ref -q --short HEAD || true
  fi
}

# A .convert.* folder means an earlier convert stopped halfway.
recovery() {
  printf '%s\n' "ERROR: conversion of $1 did not finish. Recover by hand, then run convert again:" \
    "  1. If $1/.bare exists: delete the $1/.git file, rename .bare to .git, run git config core.bare false." \
    "  2. If .git/worktrees/<folder>/index exists, move it to .git/index." \
    "  3. Move every file from $1/.convert.* and from the new branch folder (not its .git file) back into $1." \
    "  4. Run git worktree prune." >&2
}
no_leftover() {
  local d
  for d in "$1"/.convert.*; do
    [ -e "$d" ] || continue
    recovery "$1"; die "$d holds files from a stopped conversion"
  done
}

# Prints the worktree path that has refs/heads/$1 checked out, if any.
path_of() {
  git -C "$ctl" worktree list --porcelain |
    awk -v ref="refs/heads/$1" '/^worktree /{p=substr($0,10)} $0=="branch " ref {print p}'
}

cmd_detect() {
  layout
  say "layout: $kind"
  say "project: $ctl"
  if [ "$kind" = ordinary ]; then
    say "branch: $(git -C "$ctl" branch --show-current)"
    say "next: worktree.sh convert"
  fi
  git -C "$ctl" worktree list
}

cmd_list() { layout; git -C "$ctl" worktree list; }

cmd_convert() {
  no_leftover "$PWD"
  layout
  no_leftover "$ctl"
  if [ "$kind" = bare ]; then say "already converted: $ctl"; git -C "$ctl" worktree list; return; fi
  cd "$ctl"
  local branch folder f name p key head before after tmp
  branch="$(git branch --show-current)"
  [ -n "$branch" ] || die "detached HEAD; check out a branch first"
  folder="$(folder_of "$branch")"
  [ ! -e .bare ] || die "$ctl/.bare already exists"
  for f in MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD BISECT_LOG rebase-merge rebase-apply sequencer index.lock; do
    [ ! -e ".git/$f" ] || die ".git/$f exists; finish or abort that git operation first"
  done
  [ -z "$(git config core.worktree || true)" ] || die "core.worktree is set; unset it first"
  [ "$(git config --bool core.sparseCheckout || echo false)" = false ] || die "sparse checkout is on; disable it first"

  # Submodules whose git dir lives in .git/modules; nested ones cannot move safely.
  local subs=()
  while read -r key p; do
    [ -n "$key" ] || continue
    name="${key#submodule.}"; name="${name%.path}"
    if [ -f "$p/.git" ] && [ -d ".git/modules/$name" ]; then
      [ ! -d ".git/modules/$name/modules" ] || die "submodule $p has its own submodules; not supported"
      subs+=("$name=$p")
    fi
  done < <(git config -f .gitmodules --get-regexp '^submodule\..*\.path$' 2>/dev/null || true)

  # Linked worktrees: top-level folders of the project stay as siblings; others are repaired.
  local keep=() others=()
  while read -r p; do
    [ "$p" = "$ctl" ] && continue
    if [ "$(dirname "$p")" = "$ctl" ]; then keep+=("$(basename "$p")")
    else case "$p" in "$ctl"/*) die "linked worktree $p is nested in the checkout; move it first" ;; esac
      others+=("$p"); fi
  done < <(git worktree list --porcelain | sed -n 's/^worktree //p')
  for p in "${keep[@]+"${keep[@]}"}"; do [ "$p" != "$folder" ] || die "a linked worktree already uses folder $folder"; done

  head="$(git rev-parse -q --verify HEAD)" || die "no commits yet; commit once before converting"
  local filter='^(\?\?|!!) ('"$(printf '%s/|' "${keep[@]+"${keep[@]}"}")"'\.convert\.)'
  before="$(git status --porcelain --ignored | grep -Ev "$filter" || true)"
  say "project: $ctl"
  say "branch: $branch -> folder $ctl/$folder"
  say "submodules: ${subs[*]:-none}"
  say "linked worktrees kept: ${keep[*]:-none}; repaired: ${others[*]:-none}"
  say "changes carried over: $(printf '%s' "$before" | grep -c . || true) status lines"
  if [ "$dry" = 1 ]; then say "dry run: nothing changed"; return; fi

  tmp="$(mktemp -d "$ctl/.convert.XXXXXX")"
  trap 'recovery "$ctl"' ERR
  trap 'recovery "$ctl"; exit 130' INT TERM
  # 1. Give each submodule its own .git folder so it moves with the files.
  for f in "${subs[@]+"${subs[@]}"}"; do
    name="${f%%=*}"; p="${f#*=}"
    mv ".git/modules/$name" "$p/.git.convert"; rm "$p/.git"; mv "$p/.git.convert" "$p/.git"
    git config -f "$p/.git/config" --unset core.worktree || true
  done
  # 2. Move the checkout aside, turn .git into .bare, register the branch folder, move files in.
  find . -mindepth 1 -maxdepth 1 ! -name .git ! -name "$(basename "$tmp")" -print0 |
    while IFS= read -r -d '' p; do
      for f in "${keep[@]+"${keep[@]}"}"; do [ "$p" != "./$f" ] || continue 2; done
      mv -- "$p" "$tmp/"
    done
  mv .git .bare
  git --git-dir=.bare config core.bare true
  printf 'gitdir: ./.bare\n' > .git
  git worktree add -q --no-checkout "$folder" "$branch"
  [ ! -f .bare/index ] || mv .bare/index ".bare/worktrees/$folder/index"
  find "$tmp" -mindepth 1 -maxdepth 1 -exec mv -- {} "$folder/" \;
  rmdir "$tmp"
  git -C "$folder" update-index -q --refresh || true
  [ "${#subs[@]}" = 0 ] || git -C "$folder" submodule absorbgitdirs
  for p in "${keep[@]+"${keep[@]}"}"; do others+=("$ctl/$p"); done
  [ "${#others[@]}" = 0 ] || git worktree repair "${others[@]}" 2>&1 | grep -v '^repair: .git file broken' || true
  trap - ERR INT TERM
  # 3. Verify: same commit, same status lines.
  after="$(git -C "$folder" status --porcelain --ignored)"
  [ "$(git -C "$folder" rev-parse HEAD)" = "$head" ] || die "HEAD changed; inspect $ctl/$folder"
  [ "$before" = "$after" ] || die "status differs after conversion:
before:
$before
after:
$after"
  say "converted: $ctl/$folder on $branch (status unchanged)"
  say "next: cd $ctl/$folder"
}

cmd_clone() {
  local url="${1:-}" dir="${2:-}" def
  [ -n "$url" ] || die "usage: worktree.sh clone <url> [dir]"
  [ -n "$dir" ] || dir="$(basename "${url%/}" .git)"
  if [ -e "$dir" ] && [ -n "$(find "$dir" -mindepth 1 -maxdepth 1 -print -quit)" ]; then die "$dir exists and is not empty"; fi
  run git clone -q --bare "$url" "$dir/.bare"
  if [ "$dry" = 1 ]; then say "would write $dir/.git, fetch, and add the default branch folder"; return; fi
  printf 'gitdir: ./.bare\n' > "$dir/.git"
  git -C "$dir" config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'
  git -C "$dir" fetch -q origin --prune
  def="$(git -C "$dir" symbolic-ref --short HEAD)"
  git -C "$dir" worktree add -q "$(folder_of "$def")" "$def"
  git -C "$dir" branch -q --set-upstream-to="origin/$def" "$def"
  git -C "$dir" remote set-head origin "$def" >/dev/null
  cd "$dir" && cmd_list
}

cmd_add() {
  local branch="${1:-}" base="${2:-}" path have
  [ -n "$branch" ] || die "usage: worktree.sh add <branch> [base]"
  git check-ref-format --branch "$branch" >/dev/null || die "bad branch name: $branch"
  need_bare
  have="$(path_of "$branch")"
  if [ -n "$have" ]; then say "exists: $have on $branch"; say "next: cd $have"; return; fi
  path="$ctl/$(folder_of "$branch")"
  [ ! -e "$path" ] || die "$path already exists and is not the worktree of $branch"
  if git -C "$ctl" show-ref -q --verify "refs/heads/$branch"; then
    run git -C "$ctl" worktree add -q "$path" "$branch"
  elif git -C "$ctl" show-ref -q --verify "refs/remotes/origin/$branch"; then
    run git -C "$ctl" worktree add -q --track -b "$branch" "$path" "origin/$branch"
  else
    if [ -z "$base" ] && [ "$(git rev-parse --is-bare-repository)" = false ]; then base="$(git branch --show-current)"; fi
    [ -n "$base" ] || base="$(default_branch)"
    [ -n "$base" ] || die "no base: pass one, for example: worktree.sh add $branch main"
    run git -C "$ctl" worktree add -q -b "$branch" "$path" "$base"
  fi
  if [ "$dry" = 0 ] && [ -f "$path/.gitmodules" ]; then git -C "$path" submodule update -q --init --recursive; fi
  [ "$dry" = 1 ] || [ ! -f "$ctl/.shared/links.txt" ] || link_shared "$path"
  say "added: $path on $branch${base:+ from $base}"
  say "next: cd $path"
}

# Links each path in .shared/links.txt into the worktree; never overwrites (see shared-data.md).
link_shared() {
  local w="$1" p up n
  while IFS= read -r p || [ -n "$p" ]; do
    p="${p#"${p%%[![:space:]]*}"}"; p="${p%"${p##*[![:space:]]}"}"; p="${p%/}"; p="${p#./}"
    case "$p" in ''|'#'*) continue ;; /*|..|../*|*/..|*/../*) say "skip, bad path: $p"; continue ;; esac
    if [ -e "$w/$p" ] || [ -L "$w/$p" ]; then say "skip, exists: $p"; continue; fi
    mkdir -p -- "$(dirname -- "$w/$p")"
    up=""; n="$(printf '%s' "$p" | awk -F/ '{print NF}')"
    while [ "$n" -gt 0 ]; do up="../$up"; n=$((n - 1)); done
    ln -sn -- "${up}.shared/$p" "$w/$p"
  done < "$ctl/.shared/links.txt"
}

cmd_remove() {
  local branch="${1:-}" force=0 path dirty def merged=0 safe=0 pr slug tip r subs
  [ "${2:-}" = --force ] && force=1
  [ -n "$branch" ] || die "usage: worktree.sh remove <branch> [--force]"
  need_bare
  path="$(path_of "$branch")"
  [ -n "$path" ] || die "no worktree has $branch checked out"
  def="$(default_branch)"
  [ "$branch" != "$def" ] || [ "$force" = 1 ] || die "$branch is the default branch; pass --force to remove its folder"
  dirty="$(git -C "$path" status --porcelain --ignored)"
  [ -z "$dirty" ] || die "$path has changes or ignored files; commit, move or delete them first:
$dirty"
  subs="$(git -C "$path" submodule status --recursive 2>/dev/null | grep -v '^-' || true)"
  if [ -n "$subs" ]; then
    printf '%s\n' "$subs" | grep -q '^+' && die "a submodule in $path is not at its recorded commit"
    dirty="$(git -C "$path" submodule foreach -q --recursive 'git status --porcelain --ignored; git rev-list --all --not --remotes')"
    [ -z "$dirty" ] || die "a submodule in $path has changes, stashes or unpushed commits"
  fi
  # merged: the PR merged or the tip is in origin/<default>. safe: the tip also exists remotely, so -D loses nothing.
  tip="$(git -C "$ctl" rev-parse "refs/heads/$branch")"
  pr="$(cd "$path" && gh pr view "$branch" --json state,headRefOid -q '.state+" "+.headRefOid' 2>/dev/null || true)"
  if [ -z "$pr" ]; then
    # gh cannot read an SSH host alias (git@github-work:owner/repo) that ssh does not resolve: name the repo.
    slug="$(git -C "$ctl" config remote.origin.url | sed -nE 's#^(ssh://)?([^@/]+@)?github-[^:/.]+[:/]([^/]+/[^/]+)$#\3#p' || true)"
    [ -z "$slug" ] || pr="$(gh pr view "$branch" -R "github.com/${slug%.git}" --json state,headRefOid -q '.state+" "+.headRefOid' 2>/dev/null || true)"
  fi
  [ "${pr%% *}" = MERGED ] && merged=1
  [ "$pr" = "MERGED $tip" ] && safe=1
  for r in "refs/remotes/origin/$branch" ${def:+"refs/remotes/origin/$def"}; do
    if git -C "$ctl" merge-base --is-ancestor "$tip" "$r" 2>/dev/null; then
      safe=1; [ "$r" != "refs/remotes/origin/$def" ] || merged=1
    fi
  done
  [ "$merged" = 1 ] || [ "$force" = 1 ] || die "$branch is not merged (no merged PR found by gh pr view, not in origin/$def); pass --force to remove its folder and keep the branch"
  if [ -n "$subs" ]; then
    run git -C "$path" submodule deinit -q --all
    run git -C "$ctl" worktree remove --force "$path"
  else
    run git -C "$ctl" worktree remove "$path"
  fi
  say "removed: $path"
  if [ "$merged" = 1 ] && [ "$safe" = 1 ] && [ "$branch" != "$def" ]; then
    run git -C "$ctl" branch -q -D "$branch"; say "deleted branch: $branch"
  elif [ "$merged" = 1 ]; then
    say "kept branch: $branch (its tip $tip is not in origin/$branch, origin/$def, or the merged PR's head)"
  fi
}

cmd_repair() {
  local dirs=() d
  if [ -d .bare ] && [ ! -e .git ]; then run sh -c "printf 'gitdir: ./.bare\n' > .git"; fi
  need_bare
  [ "$(git -C "$ctl" config --bool core.bare)" = true ] || run git -C "$ctl" config core.bare true
  if git -C "$ctl" remote | grep -qx origin && [ -z "$(git -C "$ctl" config remote.origin.fetch || true)" ]; then
    run git -C "$ctl" config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'
  fi
  for d in "$ctl"/*/; do [ -f "$d.git" ] && dirs+=("${d%/}"); done
  [ "${#dirs[@]}" = 0 ] || run git -C "$ctl" worktree repair "${dirs[@]}"
  git -C "$ctl" worktree prune -n -v
  run git -C "$ctl" worktree prune
  git -C "$ctl" worktree list
}

[ "${1:-}" = --dry-run ] && { dry=1; shift; }
cmd="${1:-}"; shift || true
case "$cmd" in
  detect|convert|clone|add|list|remove|repair) "cmd_$cmd" "$@" ;;
  *) die "usage: worktree.sh [--dry-run] detect|convert|clone <url> [dir]|add <branch> [base]|list|remove <branch> [--force]|repair" ;;
esac
