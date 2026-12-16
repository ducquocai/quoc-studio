# Retro

Entries by area. Format and rules: the `session-retro` skill.

## replies

- 2026-12-14: give a term the user has not seen one concrete example. Saying skills get renamed to `plugin:skill` without one made the user ask again. A note kept in another repo did not stop it, so the rule now sits in `style.md`. Owner: quoc-studio. Check: `grep -q "concrete example" quoc-studio/style.md`
- 2026-12-16 (extends the entry above): a progress or status reply to the user follows `write-for-human/owner-steps.md` (result line, Done by me, I do next, Caveats, the user's part last, with the Vietnamese labels). I used ad hoc tables and put the user's questions in the middle, so the user had to ask where the format guide went. The rule existed in `style.md` as a general pointer and was skipped; it now names `owner-steps.md` for progress replies. The user then asked to merge `Việc của bạn: 0 bước` and `Bạn cần quyết` into one section: with no steps, show one `Your part` section holding only the decisions. Owner: quoc-studio, write-for-human. Check: `grep -q 'owner-steps.md' quoc-studio/style.md`

## docs

- 2026-12-15: a README answers, in this order: what it is, why you need it, "need X, type Y", install, proof. Use as few everyday words as possible and move long demos to their own page. Adding long Usage and Demo sections was sent back: the reader still could not tell what is in the repo. Owner: write-for-human. Check: `grep -q "Need something" README.md`

## asking

- 2026-12-15: before asking the user to pick between options, run `decision-gate` (research, then a read-only advisor on the review row) and ask only if it says to. I asked a design question straight away because foresee's Ask bucket said to ask whenever a change picks a direction, and `decision-gate` was only reachable through `more-skills.md`. Owner: foresee, decision-gate. Check: `git grep -n 'decision-gate/SKILL.md. steps 1-4' foresee/SKILL.md`

## ui

- 2026-12-16: for any change a user sees, run all 7 `ui` steps (inventory, frame, rules review, measure, whole-UI test, report) and put the step 7 block in the PR body. I only read `ui/SKILL.md`, screenshotted by hand, and the user asked whether I had used the skill; the page-layout spacing bug only showed up by luck. `workflow.md` now has a UI gate and `ui/gate.sh` fails a PR without the block. Owner: ui, quoc-studio. Check: `test -x ui/gate.sh && grep -q 'UI gate' quoc-studio/workflow.md`
