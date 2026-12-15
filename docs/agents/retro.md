# Retro

Entries by area. Format and rules: the `session-retro` skill.

## replies

- 2026-12-14: give a term the user has not seen one concrete example. Saying skills get renamed to `plugin:skill` without one made the user ask again. A note kept in another repo did not stop it, so the rule now sits in `style.md`. Owner: quoc-studio. Check: `grep -q "concrete example" quoc-studio/style.md`

## asking

- 2026-12-15: before asking the user to pick between options, run `decision-gate` (research, then a read-only advisor on the review row) and ask only if it says to. I asked a design question straight away because foresee's Ask bucket said to ask whenever a change picks a direction, and `decision-gate` was only reachable through `more-skills.md`. Owner: foresee, decision-gate. Check: `git grep -n 'decision-gate/SKILL.md. steps 1-4' foresee/SKILL.md`
