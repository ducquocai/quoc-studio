---
name: quoc-self-improve
description: Use when the user asks which skills get used, which ones users correct, or to audit and improve skills from recent sessions. Reads sessions with a script, never by hand.
---

# Quoc self-improve

Find where skills fail from what users corrected, and fix the cause once. Output: a table of skills, corrections, themes, and proposed fixes, then the fixes. Done when each theme has a fix or a reason to leave it.

Never read transcripts into context. Reading sessions costs tens of thousands of tokens each. `skill_usage.py` reads them outside the model and prints about 2,000 tokens.

## Steps

1. **Run it.** `python3 -I <this folder>/skill_usage.py --days 7 --corrections`. Use `--days 30` to confirm an unused skill, and `--json` for another tool. Done when the table is printed. A repeat run reads only new files, so it takes about a second.
2. **Pick candidates.** A candidate is a skill with 2 or more corrections that share a theme, or a skill unused over 30 days. A theme that repeats is evidence that a rule is missing or skipped. Done when the candidate list is written.
3. **Look across skills.** One theme under 2 or more skills (for example `path` under unslop, technical-writing, and recall) means a shared rule is missing. Fix it once in the framework that owns the work, such as `../write-for-human/SKILL.md`, or in a check, not in each skill. Done when every shared theme names one owner.
4. **Classify and propose.** For each candidate use the owner table in `../session-retro/SKILL.md`: rule skipped, rule vague, no rule, no skill, tool cause, or one-off taste. Done when each row has a proposed patch. If the user asked to improve skills, go on to step 5. For a usage or audit question, send the table and wait.
5. **Ship.** Edit through `../quoc-skill-creator/SKILL.md`. Done when its gate passes.
6. **Verify later.** Re-run after 7 days. A theme that persists means the fix failed, so ask `../escalate/SKILL.md` why. Done when the theme count fell or escalate has answered.

When a printed snippet is unclear, grep that snippet in the session file and read 2 messages around it. Open nothing else.

## What the script counts

| Column | Meaning | Status |
|---|---|---|
| sessions | Top-level sessions that used the skill on a day inside the window (Claude and Codex). Uses are counted by UTC day, so the window starts at the beginning of the day `--days` ago. Codex threads spawned by an agent are counted apart as `subagt` | measured |
| calls | Skill tool calls, slash commands, and reads of `SKILL.md` | measured |
| 2d | Top-level sessions with a use today or yesterday (UTC). A big `sessions` with a small `2d` means the use is old | measured |
| in PR | Sessions that also ran `gh pr create` | measured |
| fixes | User messages that match a category right after a turn that used the skill (installed skills only) | inferred |
| `*` after a name | Used in the window but not installed now, so a stale reference to chase | measured |

Categories: too long, wrong, redo, language, format, path, missing, stop, in Vietnamese and English. A correction in another language or wording is not counted. The skill attributed is the one used in the turn before the message, so it can be the wrong one.

## Cost

Measured on 7 days: a first run reads about 1,300 files and takes 80 to 115 seconds. The cache in `~/.cache/quoc-self-improve/` makes a repeat run take under 1 second. The printed report is about 9,000 characters, roughly 2,200 tokens.

## Report

Return the table: skill, uses, corrections, theme, proposed fix, status. Add the absolute path of any file you changed.
