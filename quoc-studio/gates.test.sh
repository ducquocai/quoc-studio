#!/usr/bin/env bash
# Self-test for gates.sh, in a throwaway repo.
set -eu
gates="$(cd -- "$(dirname -- "$0")" && pwd)/gates.sh"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
git init -q . && git config user.email t@t && git config user.name t
echo base > README.md && git add . && git commit -qm base && base="$(git rev-parse HEAD)"

body() { # body <fix rounds> <before> <after>
  cat <<B
## Verification
| Measure | Before | After | Unit |
|---|---|---|---|
| miss latency | $2 | $3 | ms |

| PR | head | fix rounds | reviews | tests |
|---|---|---|---|---|
| this | abc | $1 | 1 | PASS abc |

## Gates
foresee: ran https://example.test/foresee
production-gaps: ran notes.md
fix-loop: ran notes.md
architect: n/a no new function boundary
code-literature-review: ran notes.md
decision-gate: n/a no design choice
probe-issue: ran notes.md
sense-check: n/a no anomaly
escalate: ran notes.md
security-check: n/a no external input
blast-radius: n/a one module
flow-diagram: n/a no flow change
session-retro: ran Retro line
real-test: ran PASS abc
B
}
expect() { want="$1"; label="$2"; shift 2
  set +e; "$gates" "$@" >/dev/null 2>&1; got=$?; set -e
  [ "$got" -eq "$want" ] || { echo "FAIL: $label (exit $got, wanted $want)"; exit 1; }
}

echo doc > notes.md && git add . && git commit -qm docs
: > empty.md
expect 0 "a documentation-only diff is exempt" "$base" HEAD empty.md

echo 'fn main() {}' > lib.rs && git add . && git commit -qm code
expect 1 "source code with an empty body fails" "$base" HEAD empty.md
body 1 3.2 4.8 > ok.md
expect 0 "a full ledger with measures passes" "$base" HEAD ok.md
sed '/^probe-issue:/d' ok.md > missing.md
expect 1 "a missing gate fails" "$base" HEAD missing.md
sed 's#^sense-check: n/a .*#sense-check: n/a skip#' ok.md > skip.md
expect 1 "n/a without a reason fails" "$base" HEAD skip.md
sed 's#^sense-check: n/a .*#sense-check: n/a not run, no time#' ok.md > notrun.md
expect 1 "n/a that says not run fails" "$base" HEAD notrun.md
sed 's#^sense-check: n/a .*#sense-check: gap not run, owner must accept#' ok.md > gap.md
expect 0 "a gap passes the script" "$base" HEAD gap.md
set +e; out="$("$gates" "$base" HEAD gap.md)"; set -e
case "$out" in *"GAPS: sense-check"*) ;; *) echo "FAIL: a gap must be listed in the output"; exit 1 ;; esac
body 1 n/a n/a > nonum.md
expect 1 "a measure table without numbers fails" "$base" HEAD nonum.md
body 2 3.2 4.8 | sed 's#^escalate: ran .*#escalate: n/a one fix is enough#' > noesc.md
expect 1 "two fix rounds need escalate ran" "$base" HEAD noesc.md
body 2 3.2 4.8 > esc.md
expect 0 "two fix rounds with escalate ran pass" "$base" HEAD esc.md
printf '## Verification\n**Before:** failing test x\n**After:** passing test x\n\n| PR | head | fix rounds | reviews | tests |\n|---|---|---|---|---|\n| this | abc | 1 | 1 | PASS abc |\n\n## Gates\n' > fb.md
sed -n '/^## Gates/,$p' ok.md | tail -n +2 >> fb.md
expect 0 "the Before/After fallback passes" "$base" HEAD fb.md
printf '## Verification\n- When there is no number: **Before:** failing test x and **After:** passing test x\n\n| PR | head | fix rounds | reviews | tests |\n|---|---|---|---|---|\n| this | abc | 1 | 1 | PASS abc |\n\n## Gates\n' > fb1.md
sed -n '/^## Gates/,$p' ok.md | tail -n +2 >> fb1.md
expect 0 "a Before and After pair on one line passes" "$base" HEAD fb1.md
expect 2 "an unknown base ref is an error, not a pass" nosuchref HEAD ok.md
awk '/^\| PR \|/ {skip=3} skip>0 {skip--; next} {print}' ok.md > noround.md
expect 1 "a body with no Rounds table fails" "$base" HEAD noround.md
printf '## Verification\n- When there is no number: **Before:** <screenshot, output, or failing test> and **After:** <screenshot, output, or passing test>\n\n| PR | head | fix rounds | reviews | tests |\n|---|---|---|---|---|\n| this | abc | 1 | 1 | PASS abc |\n\n## Gates\n' > tmpl.md
sed -n '/^## Gates/,$p' ok.md | tail -n +2 >> tmpl.md
expect 1 "an unfilled Before/After template fails" "$base" HEAD tmpl.md
{ echo 'We had two fix rounds on this.'; echo; body 3 3.2 4.8 | sed 's#^escalate: ran .*#escalate: n/a one fix is enough#'; } > prose.md
expect 1 "prose that says fix rounds does not hide the table" "$base" HEAD prose.md
expect 2 "missing arguments are a usage error" "$base"
echo "ok - gates ledger"
