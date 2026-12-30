---
name: session-retro
description: Use when the user, in any language, corrects you (wrong, too long, unclear, redo) or calls it, when a problem fails 3 or more review or fix rounds, at task start to look up fixes, and before a real test.
---

# Session retro

Turn a mistake or a hard-won fix into something the next fresh session gets for free. Notes live in the repo's `docs/agents/retro.md`, committed with the PR.

## Look up (start of a task)

If the file exists, `grep '^## ' docs/agents/retro.md`, then print only the matching section with `awk -v a='<area>' '/^## /{p=($0=="## "a)} p' docs/agents/retro.md`. No match means read nothing more. Look up again on the first environment error and after every context compaction. Run an entry's check only if it is read-only, and when it fails, drop the entry during Record.

## Record

Run when one of these happens. Otherwise drop any entry whose check failed at lookup, commit that deletion before the real test, report `Retro: none, <n> dropped` the way the last line says, and stop.

- **Correction.** The user says your output was wrong, too long, unclear, or missing something, or calls this skill. Fix the user's problem first, then record.
- **Failed rounds.** One problem took 3 or more failed review or fix rounds.

1. **Capture** from your own context, never whole session logs. For a correction: what you did, what the user said, what they wanted. For failed rounds: each attempt, its result, why it failed. Done when the cause and the working way are one line each.
2. **Find the owner.** Grep the skills folder for the area, then pick one row. Done when one row is named with its skill:

| Cause | Fix |
|---|---|
| A rule exists and was skipped | Sharpen its trigger or its pointer. Skipped before: a test, lint or hook that fails (3a) |
| A rule exists but is vague or wrong | Edit the rule |
| No rule, and a skill owns the area | Add one line to that skill |
| No skill owns the area | A new skill |
| A tool or environment cause | Structural fix (3a) |
| One-off taste | No change. Ask the user |

3. **Pick the cheapest durable fix**, first that applies. (a) Structural: a small change to code, script, or config in scope so it cannot recur. A check a script can make is a script, not more words. A change of behavior the user did not ask for goes through `escalate`. (b) A rule or skill from the table, shipped by `quoc-skill-creator`. Propose the patch to the user first when they corrected you. (c) An entry in `retro.md`. Done when one fix is chosen and, for a correction, the user has replied.
4. **Write the entry** for every correction, whatever the fix, and for failed rounds when the fix is (c). The area is a lowercase tool or kind of task. Reuse a matching heading and extend a matching entry. An entry is at most 5 lines: date, the right way, the wrong way and why it fails (for a correction, what you did and what the user wanted), the owner skill, and a read-only check command. Keep at most 8 per area, deleting the oldest. Create the file with `# Retro` if it is missing.
5. **Check recurrence.** If the owner skill has an entry dated before today and under 14 days old, the last fix did not work. Say so and open `../escalate/SKILL.md` with the question why the last fix failed. Done when escalate has answered.
6. **Prune** every entry you opened: delete it when its check fails or its cause is fixed structurally. Done when none is stale.

Done when the fix or entry is committed and the counts are reported as `Retro: <n> structural, <n> rule, <n> entry, <n> dropped`, in the PR body when a PR exists and to the user otherwise.
