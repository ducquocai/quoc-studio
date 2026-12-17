#!/usr/bin/env bash
# Gates ledger. Usage: gates.sh <base-ref> <head-ref> <pr-body-file>, run inside the repo.
# A diff with a source file needs, in the PR body: a `## Gates` section naming every gate as
# `<gate>: ran <evidence>` or `<gate>: n/a <reason>`, and a `## Verification` measure table with numbers
# (Before and After) so `sense-check` has input. A gate that was required and not run is `gap <what was missed>`,
# never `n/a`; the owner must accept each gap in writing before merge. Documentation-only diffs are exempt.
set -eu
[ "$#" -eq 3 ] || { echo "usage: gates.sh <base-ref> <head-ref> <pr-body-file>" >&2; exit 2; }
base="$1" head="$2" body="$3"
[ -f "$body" ] || { echo "FAIL: no PR body file $body" >&2; exit 2; }
git rev-parse --verify -q "$base^{commit}" >/dev/null && git rev-parse --verify -q "$head^{commit}" >/dev/null || { echo "FAIL: base or head ref not found: $base $head" >&2; exit 2; }

docs='\.(md|txt|png|jpe?g|gif|mp4|webm|svg)$|(^|/)(LICENSE|NOTICE)[^/]*$'
source="$(git diff --name-only "$base...$head" | grep -Ev "$docs" || true)"
if [ -z "$source" ]; then
  echo "gates: n/a, documentation-only diff"
  exit 0
fi

section() { awk -v h="## $1" '$0 ~ "^"h"([[:space:]]|$)" {f=1; next} /^## / {f=0} f' "$body"; }
gates="$(section Gates)"
fail=0

gaps=""
for gate in foresee production-gaps fix-loop architect code-literature-review decision-gate probe-issue sense-check escalate security-check blast-radius flow-diagram session-retro real-test; do
  line="$(printf '%s\n' "$gates" | sed -nE "s#^[[:space:]>*-]*\`?${gate}\`?:[[:space:]]*(ran|n/a|gap)[[:space:]]+(.*[^[:space:]].*)\$#\1 \2#p" | head -1)"
  [ -n "$line" ] || { echo "FAIL: \`## Gates\` has no \`$gate: ran <evidence>\`, \`$gate: n/a <reason>\` or \`$gate: gap <what was missed>\` line"; fail=1; continue; }
  case "$line" in
    gap\ *) gaps="${gaps}${gate}, " ;;
    n/a\ *)
      # n/a means the gate does not apply to this change. "Not run" or "skipped" is a gap, not an n/a.
      # flow-diagram is n/a only when the diff changes no branch, state, failure path, or call order; the grader checks that against the diff.
      if printf '%s\n' "${line#n/a }" | grep -qiE '^(skip|not run|not done|did not|didn.t|no time|forgot|todo|tbd)|^(none|n/a|-)[[:space:]]*$'; then
        echo "FAIL: \`$gate\` says n/a but the reason says it was not run; write \`$gate: gap <what was missed>\` or run it"
        fail=1
      fi ;;
  esac
done

# Two or more fix rounds need the escalate advisor to have run.
rounds="$(awk -F'|' 'tolower($0) ~ /^[[:space:]]*\|.*fix rounds/ {for(i=1;i<=NF;i++) if (tolower($i) ~ /fix rounds/) c=i; getline; getline; if (match($c,/[0-9]+/)) print substr($c,RSTART,RLENGTH); exit}' "$body")"
if [ -z "${rounds:-}" ]; then
  echo "FAIL: the Rounds table (\`| PR | head | fix rounds | reviews | tests |\`) is missing or has no number in its fix rounds cell"
  fail=1
elif [ "$rounds" -ge 2 ] && ! printf '%s\n' "$gates" | grep -qE '^[[:space:]>*-]*`?escalate`?:[[:space:]]*ran[[:space:]]+[^[:space:]]'; then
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
has_before="$(printf '%s\n' "$verification" | grep -cE '(\*\*)?Before:(\*\*)?[[:space:]]+[^[:space:]<*]' || true)"
has_after="$(printf '%s\n' "$verification" | grep -cE '(\*\*)?After:(\*\*)?[[:space:]]+[^[:space:]<*]' || true)"
if [ "$numbers" -lt 1 ] && { [ "$has_before" -lt 1 ] || [ "$has_after" -lt 1 ]; }; then
  echo "FAIL: \`## Verification\` has no measure table row with numbers in Before and After (and no Before:/After: pair)"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  printf 'source files in the diff:\n%s\n' "$source" | head -8
  exit 1
fi
echo "gates: ok, ledger and measures are complete for $(printf '%s\n' "$source" | wc -l | tr -d ' ') source file(s)"
if [ -n "$gaps" ]; then
  echo "GAPS: ${gaps%, }. A gap blocks the merge until the owner accepts it in writing on the PR."
fi
