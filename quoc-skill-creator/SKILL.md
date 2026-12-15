---
name: quoc-skill-creator
description: Use when adding, splitting, renaming, or editing an agent skill.
---

# Quoc skill creator

A skill is a general framework: steps that fit any area, with the area-specific parts kept in a table or in a domain skill.

## Steps

1. **Check overlap.** List the skills folder that holds this skill. If a rule already lives in another skill, point to that skill and do not copy the rule. Done when no rule appears in two skills.
2. **Write the framework.** Follow `../quoc-studio/writing-for-agents.md`. Give each step a done condition and name the output shape. Put area-specific parts in a table where each area is one row (probe, tolerance, hand-off skill), so a new area is a new row and not a rewrite. Keep domain details in the domain skill, such as a speed skill for one runtime. Create `<name>/SKILL.md` in that skills folder with `name` and `description` frontmatter, standalone in its own folder. Done when every step has a done condition and the area-specific parts are rows.
3. **Link it.** Add a "situation → **name**" line to the router, `quoc-studio`. Point to sibling skills at `../<name>/SKILL.md`. A skill that starts agents ships a short `worker.md` with the rules every agent follows, and each brief opens with `Read <path>/worker.md before anything else.`. Done when the router line and every `../<name>/SKILL.md` link resolve.
4. **Register it.** Install it by copying or symlinking its folder into each harness's skills folder (such as `~/.claude/skills`), and add the name to any skill list the repo tests. If the repo's `AGENTS.md` names its own registration steps, follow them. Done when each harness lists the skill and the repo's skill tests print `ok`.
5. **Check the budget.** Run it after step 4. A simple check of words and lines only.
   - **Load cost.** The description says when to use the skill and nothing else, in at most 40 words (`sed -n 's/^description: //p' SKILL.md | wc -w`). The body has at most 600 words and 80 lines (`awk '/^---$/{f++; next} f>=2' SKILL.md | wc -w`, and the same `awk` piped into `wc -l` for lines). Move rare detail to a side file. Cut duplicated rules and restating examples.
   - **Run cost.** Design for the fewest tokens that still pass the real test: the cheapest model row and effort that passes within `models.md` (never lower the reviewer, grader, or merge gate), no agent where a script or a read does it, and a packet of needed facts, never whole logs. No benchmark runs. Cut duplicated rules, restating examples, and steps that never change the result.

   Done when both word counts and the line count are within budget and the body names its output shape.
6. **Ship it** under `quoc-studio`, with the tester and grader always in `cheap` mode (`../quoc-studio/models.md`), whatever mode is set. The reviewer uses `cheap` over a `budget` or `heavy` mode, unless the user names a mode for this skill task; `custom` review choices still apply. The author keeps the resolved work role. Brief the reviewer to stay read-only and answer in at most 250 words. Write the description and body word counts in the PR. Done when the review and `real-test` pass and the PR shows them.

7. **Token review.** After the first real run, read the session with `token-review.md` and keep each saving that still passes the real test. Done when the PR shows the savings table; a changed head needs a fresh `REVIEW`, and a `PASS` as `real-test` step 6 says.

## Report

Report what changed, which skills point to it, both word counts, and the review and test results, in a few lines.
