#!/usr/bin/env bash
# UI gate. Usage: gate.sh <base-ref> <head-ref> <pr-body-file>, run inside the repo.
# When the diff holds a rendered file, the PR body must carry the `ui` step 7 report block with every line filled.
set -eu
[ "$#" -eq 3 ] || { echo "usage: gate.sh <base-ref> <head-ref> <pr-body-file>" >&2; exit 2; }
base="$1" head="$2" body="$3"
[ -f "$body" ] || { echo "FAIL: no PR body file $body" >&2; exit 2; }
git rev-parse --verify -q "$base^{commit}" >/dev/null && git rev-parse --verify -q "$head^{commit}" >/dev/null || { echo "FAIL: base or head ref not found: $base $head" >&2; exit 2; }

visible='\.(tsx|jsx|vue|svelte|astro|css|scss|sass|less|html|svg|hbs|ejs|erb|jinja2?|slint|qml|swift|kt|dart|xaml|storyboard|xib|po|arb|strings)$|(^|/)(locales?|i18n|lang|messages|translations?|strings?|values)/'
files="$(git diff --name-only "$base...$head" | grep -E "$visible" || true)"
if [ -z "$files" ]; then
  echo "ui gate: n/a, no rendered file in the diff"
  exit 0
fi

fail=0
for label in Inventory screen/state Keyboard Backend Measure Flicker Skeleton Screenshots Fixed Proposed; do
  value="$(sed -nE "s#^[[:space:]>*-]*${label}:[[:space:]]*(.*)\$#\\1#p" "$body" | head -1)"
  case "$value" in
    '' | '<'*) echo "FAIL: the ui report block has no filled \`$label:\` line"; fail=1 ;;
  esac
done
if grep -qiE '^[[:space:]>*-]*screen/state:.*(:|[[:space:]])fail([:[:space:]]|$)' "$body"; then
  echo "FAIL: a screen/state line is marked fail"
  fail=1
fi
if [ "$fail" -ne 0 ]; then
  printf 'rendered files in the diff:\n%s\n' "$files"
  exit 1
fi
echo "ui gate: ok, the report block is complete for $(printf '%s\n' "$files" | wc -l | tr -d ' ') rendered file(s)"
