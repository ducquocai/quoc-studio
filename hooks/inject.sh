#!/usr/bin/env bash
# UserPromptSubmit hook: tell the agent to use quoc-studio, loading it once per context.
# Usage: inject.sh claude|codex
# QUOC_STUDIO_DIR: skills folder that holds quoc-studio. Default: first of ~/.claude/skills, ~/.agents/skills that has it.
# QUOC_STUDIO_HOOK=off: print nothing for this session.
set -eu
[ "${QUOC_STUDIO_HOOK:-on}" = off ] && exit 0
harness="${1:-claude}"
case "$harness" in claude|codex) ;; *) echo "inject.sh: harness must be claude or codex" >&2; exit 2 ;; esac
# A background task notification is not a new request: add nothing.
input=""; [ -t 0 ] || input="$(cat)"
case "$input" in *'"prompt":"<task-notification'*) exit 0 ;; esac
dir="${QUOC_STUDIO_DIR:-}"
if [ -z "$dir" ]; then
  for d in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
    [ -f "$d/quoc-studio/SKILL.md" ] && { dir="$d"; break; }
  done
fi
[ -f "$dir/quoc-studio/SKILL.md" ] || { echo "inject.sh: quoc-studio not found; set QUOC_STUDIO_DIR" >&2; exit 0; }
case "$dir" in *[[:cntrl:]]*) echo "inject.sh: skills path has control characters" >&2; exit 0 ;; esac
dir="${dir//\\/\\\\}"; dir="${dir//\"/\\\"}"
once="only if it is not already in context (first prompt, or after compaction)"
fix="If this prompt says, in any language, that your last output was wrong, too long, unclear, or missing something, fix it, then apply session-retro"
case "$harness" in
  claude) msg="For a task that changes files in a repo, releases, or deletes data, and for a PR review, merge or open-PR request, use the quoc-studio skill. Load it with the Skill tool, and read $dir/quoc-studio/style.md, $once. $fix, loaded the same way." ;;
  codex)  msg="For a task that changes files in a repo, releases, or deletes data, and for a PR review, merge or open-PR request, follow $dir/quoc-studio/SKILL.md. Read it and $dir/quoc-studio/style.md $once. $fix from $dir/session-retro/SKILL.md, read the same way." ;;
esac
printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"%s"}}' "$msg"
