#!/usr/bin/env bash
# Self-test for gate.sh, in a throwaway repo.
set -eu
gate="$(cd -- "$(dirname -- "$0")" && pwd)/gate.sh"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
git init -q . && git config user.email t@t && git config user.name t
echo base > README.md && git add . && git commit -qm base && base="$(git rev-parse HEAD)"

block() { cat <<'B'
Inventory: src/card.test.tsx, 12 screen/state lines
screen/state: popup/phrases: pass
Keyboard: popup tabbed through, focus order ok
Backend: n/a, browser preview only
Measure: findings before 2 spacing, after 0
Flicker: filter on and off: none
Skeleton: n/a
Screenshots: n/a, none yet
Fixed: heading margin
Proposed: none
B
}
expect() { # expect <code> <label> <gate args...>
  want="$1"; label="$2"; shift 2
  set +e; "$gate" "$@" >/dev/null 2>&1; got=$?; set -e
  [ "$got" -eq "$want" ] || { echo "FAIL: $label (exit $got, wanted $want)"; exit 1; }
}

echo doc > notes.md && git add . && git commit -qm docs
: > body.md
expect 0 "a diff with no rendered file needs no block" "$base" HEAD body.md

echo '.a{}' > card.css && git add . && git commit -qm css
expect 1 "a rendered file with an empty body fails" "$base" HEAD body.md
block > body.md
expect 0 "a rendered file with a full block passes" "$base" HEAD body.md
sed '/^Measure:/d' body.md > partial.md
expect 1 "a missing line fails" "$base" HEAD partial.md
sed 's#^Keyboard: .*#Keyboard: <screens tabbed through>#' body.md > placeholder.md
expect 1 "an unfilled placeholder fails" "$base" HEAD placeholder.md
{ block; echo 'screen/state: page/narrow: fail'; } > failing.md
expect 1 "a failing screen/state line fails" "$base" HEAD failing.md
{ block; echo 'screen/state: page/narrow: FAIL'; } > upper.md
expect 1 "an upper-case FAIL line fails" "$base" HEAD upper.md
empty="$(mktemp)"
for f in messages/en.json lang/vi.po app.svg; do
  git reset -q --hard "$base"; mkdir -p "$(dirname "$f")"; echo x > "$f"; git add . && git commit -qm "str $f"
  expect 1 "$f counts as a rendered file" "$base" HEAD "$empty"
done
{ block; echo 'screen/state: fail: overflow'; } > failfirst.md
expect 1 "a screen/state: fail: line fails" "$base" HEAD failfirst.md
{ block; echo 'screen/state: pass | fail: <reason>'; } > tmplline.md
expect 1 "the unfilled pass | fail line fails" "$base" HEAD tmplline.md
expect 2 "an unknown base ref is an error, not a pass" nosuchref HEAD "$empty"
expect 2 "missing arguments are a usage error" "$base"
echo "ok - ui gate"
