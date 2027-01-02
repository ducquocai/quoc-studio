# Retro

Entries by area. Format and rules: the `session-retro` skill.

## delegating

- 2026-12-30: agents for the owner's requests run in parallel; only the step that needs a busy build slot or phone waits; at most three agents work at once (owner, later the same day).
  Wrong: paused agents and ran them one at a time because the Mac has one build slot; the owner had to order everything restarted. Owner: quoc-studio. Check: `grep -q '^## Owner commands' quoc-studio/workflow.md`
- 2027-01-01 (extends the entry above): right: install on the waiting owner's device before long test rounds; propose one combined PR when several wait for the same device test; under 10 GB free, one building agent at a time.
  Wrong: ran simulator rounds before the install (over 6 hours), gated 8 PRs one by one until the owner asked, and ran three builds with under 5 GB free, so builds stopped.
  Owner: quoc-studio. Check: `grep -q 'waiting to try it on their device' quoc-studio/workflow.md && grep -q 'Combined PR' quoc-studio/workflow.md && grep -q 'under 10 GB' quoc-studio/workflow.md`

## replies

- 2026-12-14: give a term the user has not seen one concrete example. Saying skills get renamed to `plugin:skill` without one made the user ask again. A note kept in another repo did not stop it, so the rule now sits in `style.md`. Owner: quoc-studio. Check: `grep -q "concrete example" quoc-studio/style.md`
- 2026-12-16 (extends the entry above): a progress reply that asks the owner to act follows `write-for-human/owner-steps.md`: result line, Done by me, I do next, Caveats, then one Your part section with steps and decisions last.
  Wrong: ad hoc tables, questions in the middle, `0 steps` and `Your decision` as two headings, decisions in a wide table that wraps in a terminal. The owner asked for each fix in turn.
  Right: one Your part section; each decision a bold question line, the explanation, then one line per option, recommended first; the Vietnamese label for Caveats is `Lưu ý`.
  Owner: quoc-studio, write-for-human. Check: `grep -q 'owner-steps.md' quoc-studio/style.md && ! grep -q 'N steps' write-for-human/owner-steps.md && grep -q 'Lưu ý' write-for-human/owner-steps.md`
- 2026-12-22 (extends the entries above): every approval or question says first what the thing is, why it is needed now, and what yes and no lead to.
  Wrong: asked to accept a licence and download an SDK, naming both and explaining neither; the owner could not answer. The decision block had word caps and no line for an explanation, its trigger did not name approvals, and an accept written as a step skipped the decision rules.
  Owner: write-for-human. Check: `grep -q 'is a decision, never a step' write-for-human/owner-steps.md && grep -q '^What it is:' write-for-human/owner-steps.md`
- 2026-12-25 (extends the entry above): every question also says how it works now, why change, and the pros and cons of each option, keeping the current way included. This replaces "one line per option" above.
  Wrong: offered a "1/4 mode" as a yes or no at the end of a report; the owner had to ask what it was, then declined once the costs were listed.
  Owner: write-for-human. Check: `grep -q '^How it is now:' write-for-human/owner-steps.md && grep -q '^  Cons:' write-for-human/owner-steps.md`
- 2026-12-28: right: a risk shows one example with and without the fix; what a product ships is read from the built artifact or running code.
  Wrong: asked about a "sandbox" in jargon, and read build flags as the shipped feature list. Owner: quoc-studio. Check: `grep -q 'A risk always gets an example' quoc-studio/style.md`
- 2026-12-29: a question about a bug or issue gets three short bullets (what the user sees with their numbers; the cause, proven, inferred or not known yet; the work now and its state).
  Wrong: no shape was set for this answer, so the owner had to ask for one. Unclear which issue: pick the likeliest and name it first.
  Owner: quoc-studio. Check: `grep -q 'asks about a bug or issue' quoc-studio/style.md`

## docs

- 2026-12-15: a README answers, in this order: what it is, why you need it, "need X, type Y", install, proof. Use as few everyday words as possible and move long demos to their own page. Adding long Usage and Demo sections was sent back: the reader still could not tell what is in the repo. Owner: write-for-human. Check: `grep -q "Need something" README.md`

## asking

- 2026-12-15: before asking the user to pick between options, run `decision-gate` (research, then a read-only advisor on the review row) and ask only if it says to. I asked a design question straight away because foresee's Ask bucket said to ask whenever a change picks a direction, and `decision-gate` was only reachable through `more-skills.md`. Owner: foresee, decision-gate. Check: `git grep -n 'decision-gate/SKILL.md. steps 1-4' foresee/SKILL.md`
- 2026-12-16 (extends the entry above): the fix lived only in foresee, but progress replies reach a decision through `owner-steps.md` rule 5, which named only decision-gate step 5 (the form). I asked the owner to pick the scope of review nits with no advisor. Right: rule 5 runs the advisor of decision-gate step 4 first. Owner: write-for-human. Check: `git grep -n 'decision-gate/SKILL.md. step 4' write-for-human/owner-steps.md`
- 2026-12-28 (extends the entries above): before asking for anything, data and information included, ask why; search, build or measure it, then use an advisor; ask once, with options, while work goes on.
  Wrong: during research, asked the owner for sample files and term lists that could be found or built. Earlier fixes each covered one kind of ask. Owner: quoc-studio. Check: `grep -q 'ask why you are asking' quoc-studio/style.md`
- 2027-01-01: right: related open work a requested merge needs or that completes it joins the batch without asking, and an approval given in chat is enough; the report lists what was added and left out.
  Wrong: asked whether to add a related PR to a merge batch; the owner said to bundle it without asking, and refused to post a required PR comment. Owner: quoc-studio. Check: `grep -q 'Chat is enough' quoc-studio/workflow.md && grep -q 'Asked to merge or ship' quoc-studio/workflow.md`

## goals

- 2026-12-30: right: when the owner says to add a recommendation and carry on, ask which file it lands in by reading the recommendation: a working rule goes into the skills, a project fact into the project. I wrote two draft files for one project and left the skills unchanged. Owner: quoc-studio. Check: `grep -q 'goals.md' quoc-studio/SKILL.md`

## ui

- 2026-12-16: for any change a user sees, run all 7 `ui` steps (inventory, frame, rules review, build, measure, whole-UI test, report) and put the step 7 block in the PR body. I only read `ui/SKILL.md`, screenshotted by hand, and the user asked whether I had used the skill; the page-layout spacing bug only showed up by luck. `workflow.md` now has a UI gate and the reviewer treats a missing block as a blocker. Owner: ui, quoc-studio. Check: `grep -q 'UI gate' quoc-studio/workflow.md`
- 2026-12-29: a feature name is a word ordinary users already say; a word the user rejects goes on the rejected list.
  Wrong: shipped "bản chép lời" for "transcript", a translated word users do not say; the copy check let the author judge their own wording.
  Owner: ui. Check: `grep -q '^\*\*Term check' ui/copy.md`

## fixes

- 2026-12-21: right: for a decision from several inputs, or a bug that came back, write the decision table first, keep one decision function, test every row, and real-test the boundary rows. Wrong: envi language detection was patched many times; the label used confidence alone while the decision also needed 20 letters or digits, and each fix tested only long text. The owner asked to shift left. Owner: fix-loop (`shift-left.md`), escalate. Check: `grep -q 'shift-left.md' fix-loop/SKILL.md && grep -q 'shift-left' escalate/SKILL.md`

## licences

- 2026-12-28: before a product ships or downloads anything made by others, quote the terms that allow commercial use and redistribution, for the item and what it was made from, and meet every condition they set. Unread or unclear terms mean no until the owner decides. Licence and credit text goes in the installed notices file, not the UI, unless a term requires it on screen.
  Wrong: no rule covered this, so the owner had to ask for it.
  Owner: law, ui, quoc-studio. Check: `grep -q '^## Shipped material' law/rules.md && grep -q 'Shipped material' quoc-studio/SKILL.md && grep -q 'notices file' ui/rules.md`

## cleanup

- 2026-12-29: right: after any merge, the report lists every merge's worktrees and temp folders under `Cleanup:`; the rule sits in the Report section every agent reads.
  Wrong: cleaned only after the last merges and reported `Not done: none`. The end-of-session check was never opened, so a rule there or in the per-merge steps did not reach the report. Owner: quoc-studio. Check: `grep -q '`Cleanup:`' quoc-studio/SKILL.md`

## hand-over tests

- 2026-12-29: 3 failed rounds. Right: a test the owner must run is one committed script that prints PASS or FAIL, run here from the folder the step names, with and without the protection.
  Wrong: more prose asking agents to try the steps first. They tried a different command, wrote "tried", and handed over a check of `../outside.txt` from the wrong folder that could never fail.
  Also: a pointer to a rule is skipped; put the core of the rule in the file every agent reads. Owner: real-test, write-for-human. Check: `grep -q 'Hand over the tests' real-test/cross-os.md`

## performance

- 2027-01-01: in a speed loop, iterate on the smallest thing that shows the change (kernel bit check, small program, one module) and record its build time first; its results are provisional until one whole-app build at the end passes the comparison. Looping on whole-app builds turns the work into hours. Owner: `optimize-performance` step 5. Check: `grep -q 'smallest thing that shows the change' optimize-performance/SKILL.md`.

## shipping

- 2027-01-01: right: engine work starts with a serving plan (server or edge, targets, dispatch); an edge build picks the fastest path each machine supports through the project's runtime dispatch, proven on the built artifact with a release check.
  Wrong: agents shipped without the dispatch the project already had; the rule sat only in speed and project notes, which a build or release task did not load. Owner: quoc-studio, real-test. Check: `grep -q 'Fastest path on each machine' real-test/cross-os.md`

## blocked-commands

- 2027-01-01: right: write each shell command and agent brief so no check refuses it (`worker.md` shell lines, `delegate` Brief and resume limit). Wrong: removals on a bare variable, a globbed `cd` before a `cat`, unmatched zsh globs and top-row briefs without the `Top row:` line stopped agents mid-task. Owner: quoc-studio (`worker.md`). Check: `grep -q 'S:?' quoc-studio/worker.md`
