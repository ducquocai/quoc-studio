# Retro

Entries by area. Format and rules: the `session-retro` skill.

## replies

- 2026-12-14: give a term the user has not seen one concrete example. Saying skills get renamed to `plugin:skill` without one made the user ask again. A note kept in another repo did not stop it, so the rule now sits in `style.md`. Owner: quoc-studio. Check: `grep -q "concrete example" quoc-studio/style.md`
- 2026-12-16 (extends the entry above): a progress reply to the owner follows `write-for-human/owner-steps.md`: result line, Done by me, I do next, Caveats, then one Your part section with steps and decisions last.
  Wrong: ad hoc tables, questions in the middle, `0 steps` and `Your decision` as two headings, decisions in a wide table that wraps in a terminal. The owner asked for each fix in turn.
  Right: one Your part section; each decision a bold question line plus one short line per option, recommended first; the Vietnamese label for Caveats is `Lưu ý`.
  Owner: quoc-studio, write-for-human. Check: `grep -q 'owner-steps.md' quoc-studio/style.md && ! grep -q 'N steps' write-for-human/owner-steps.md && grep -q 'Lưu ý' write-for-human/owner-steps.md`
- 2026-12-17 (extends the entries above): a session ran for hours with tables and long cells and no advisor because the per-prompt hook reads only `style.md`, whose bullet said "follows write-for-human" one hop away and was skipped. Right: `style.md` Writing the reply fires on every reply, reads `owner-steps.md` once per session, and runs decision-gate step 4 before any choice, AskUserQuestion included. Wrong: a pointer to a skill the agent can skip. Owner: quoc-studio. Check: `grep -c 'decision-gate' quoc-studio/style.md`

## docs

- 2026-12-15: a README answers, in this order: what it is, why you need it, "need X, type Y", install, proof. Use as few everyday words as possible and move long demos to their own page. Adding long Usage and Demo sections was sent back: the reader still could not tell what is in the repo. Owner: write-for-human. Check: `grep -q "Need something" README.md`

## asking

- 2026-12-15: before asking the user to pick between options, run `decision-gate` (research, then a read-only advisor on the review row) and ask only if it says to. I asked a design question straight away because foresee's Ask bucket said to ask whenever a change picks a direction, and `decision-gate` was only reachable through `more-skills.md`. Owner: foresee, decision-gate. Check: `git grep -n 'decision-gate/SKILL.md. steps 1-4' foresee/SKILL.md`
- 2026-12-16 (extends the entry above): the fix lived only in foresee, but progress replies reach a decision through `owner-steps.md` rule 5, which named only decision-gate step 5 (the form). I asked the owner to pick the scope of review nits with no advisor. Right: rule 5 runs the advisor of decision-gate step 4 first. Owner: write-for-human. Check: `git grep -n 'decision-gate/SKILL.md. step 4' write-for-human/owner-steps.md`

## ui

- 2026-12-16: for any change a user sees, run all 7 `ui` steps (inventory, frame, rules review, build, measure, whole-UI test, report) and put the step 7 block in the PR body. I only read `ui/SKILL.md`, screenshotted by hand, and the user asked whether I had used the skill; the page-layout spacing bug only showed up by luck. `workflow.md` now has a UI gate and `ui/gate.sh` fails a PR without the block. Owner: ui, quoc-studio. Check: `test -x ui/gate.sh && grep -q 'UI gate' quoc-studio/workflow.md`
