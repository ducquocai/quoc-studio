# Retro

Entries by area. Format and rules: the `session-retro` skill.

## replies

- 2026-12-14: give a term the user has not seen one concrete example. Saying skills get renamed to `plugin:skill` without one made the user ask again. A note kept in another repo did not stop it, so the rule now sits in `style.md`. Owner: quoc-studio. Check: `grep -q "concrete example" quoc-studio/style.md`

## asking

- 2026-12-15: before asking the user to pick between options, run `decision-gate` (research, then a read-only advisor on the review row) and ask only if it says to. I asked a design question straight away because foresee's Ask bucket said to ask whenever a change picks a direction, and `decision-gate` was only reachable through `more-skills.md`. Owner: foresee, decision-gate. Check: `git grep -n 'decision-gate/SKILL.md. steps 1-4' foresee/SKILL.md`

## ui

- 2026-12-15: anything a person looks at goes through the `ui` skill, including video frames and slides. I built video scenes with uneven boxes and never loaded `ui`, because `quoc-studio` listed only `ui-anti-flicker` and `ui` named apps only. The router now lists `ui` for anything visual. Owner: quoc-studio, ui. Check: `grep -q '\*\*ui\*\*' quoc-studio/SKILL.md`
