#!/usr/bin/env bash
# Gates ledger. Usage: gates.sh <base-ref> <head-ref> <pr-body-file>, run inside the repo.
# A diff with a source file needs, in the PR body: a `## Gates` section naming every gate as
# `<gate>: ran <evidence>` or `<gate>: n/a <reason>`, and a `## Verification` measure table with numbers
# (Before and After) so `sense-check` has input. Documentation-only diffs are exempt.
set -eu
[ "$#" -eq 3 ] || { echo "usage: gates.sh <base-ref> <head-ref> <pr-body-file>" >&2; exit 2; }
base="$1" head="$2" body="$3"
[ -f "$body" ] || { echo "FAIL: no PR body file $body" >&2; exit 2; }

docs='\.(md|txt|png|jpe?g|gif|mp4|webm|svg)$|(^|/)(LICENSE|NOTICE)[^/]*$'
source="$(git diff --name-only "$base...$head" | grep -Ev "$docs" || true)"
if [ -z "$source" ]; then
  echo "gates: n/a, documentation-only diff"
  exit 0
fi

section() { awk -v h="## $1" '$0 ~ "^"h"([[:space:]]|$)" {f=1; next} /^## / {f=0} f' "$body"; }
gates="$(section Gates)"
fail=0

for gate in foresee production-gaps fix-loop architect code-literature-review decision-gate probe-issue sense-check escalate security-check blast-radius flow-diagram session-retro real-test; do
  line="$(printf '%s\n' "$gates" | sed -nE "s#^[[:space:]>*-]*\`?${gate}\`?:[[:space:]]*(ran|n/a)[[:space:]]+(.*[^[:space:]].*)\$#\\1 \\2#p" | head -1)"
  [ -n "$line" ] || { echo "FAIL: \`## Gates\` has no \`$gate: ran <evidence>\` or \`$gate: n/a <reason>\` line"; fail=1; continue; }
  case "$line" in
    "n/a n/a" | "n/a skip"* | "n/a none"* | "n/a -") echo "FAIL: \`$gate\` needs a real reason after n/a"; fail=1 ;;
  esac
done

# Two or more fix rounds need the escalate advisor to have run.
rounds="$(awk -F'|' '/fix rounds/ {for(i=1;i<=NF;i++) if ($i ~ /fix rounds/) c=i; getline; getline; gsub(/[^0-9]/,"",$c); print $c; exit}' "$body")"
if [ -n "${rounds:-}" ] && [ "$rounds" -ge 2 ] && ! printf '%s\n' "$gates" | grep -qE '^[[:space:]>*-]*`?escalate`?:[[:space:]]*ran[[:space:]]+[^[:space:]]'; then
  echo "FAIL: $rounds fix rounds, so \`escalate: ran <evidence>\` is required"
  fail=1
fi

# A measure table with numbers, or the pr-body.md fallback when there is no number.
verification="$(section Verification)"
numbers="$(printf '%s\n' "$verification" | awk -F'|' '
  /\|[[:space:]]*Measure[[:space:]]*\|[[:space:]]*Before[[:space:]]*\|[[:space:]]*After/ {t=1; next}
  t && /^[[:space:]]*\|[[:space:]]*-/ {next}
  t && /^[[:space:]]*\|/ {if ($3 ~ /[0-9]/ && $4 ~ /[0-9]/) n++; next}
  {t=0}
  END {print n+0}')"
fallback="$(printf '%s\n' "$verification" | grep -cE '^[[:space:]>*-]*(\*\*)?(Before|After):(\*\*)?[[:space:]]*[^[:space:]]' || true)"
if [ "$numbers" -lt 1 ] && [ "$fallback" -lt 2 ]; then
  echo "FAIL: \`## Verification\` has no measure table row with numbers in Before and After (and no Before:/After: pair)"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  printf 'source files in the diff:\n%s\n' "$source" | head -8
  exit 1
fi
echo "gates: ok, ledger and measures are complete for $(printf '%s\n' "$source" | wc -l | tr -d ' ') source file(s)"
