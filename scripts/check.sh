#!/usr/bin/env bash
# Check the skills in this repo.
# Every skill: front matter name and description, and relative links that resolve inside the repo.
# Size budgets (description 40 words, body 600 words and 80 lines) are enforced by the dotfiles test, not here.
set -eu
root="$(cd -- "$(dirname -- "$0")/.." && pwd)"
fail=0
for dir in "$root"/*/; do
  name="$(basename "$dir")"
  file="$dir/SKILL.md"
  [ -f "$file" ] || continue
  grep -q "^name: $name\$" "$file" || { echo "FAIL: $name has no matching name in front matter"; fail=1; }
  desc="$(sed -n 's/^description: //p' "$file" | head -1)"
  [ -n "$desc" ] || { echo "FAIL: $name has no description"; fail=1; }
  # GitHub and strict loaders reject an unquoted value that holds ": " or " #", or ends with ":".
  case "$desc" in
    \"*\" | \'*\') ;;
    *": "* | *" #"* | *:) echo "FAIL: $name description must be quoted to be valid YAML"; fail=1 ;;
  esac
  while IFS= read -r md; do
    while IFS= read -r link; do
      target="$(dirname "$md")/$link"
      [ -e "$target" ] || { echo "FAIL: $md links to missing $link"; fail=1; }
    done < <(grep -hoE '\]\((\.\./|\./)[^)#]+' "$md" | sed 's/^](//' || true)
  done < <(find "$dir" -name '*.md' -not -path '*/examples/*')
done
[ "$fail" -eq 0 ] && echo "ok - all skills pass" || exit 1
