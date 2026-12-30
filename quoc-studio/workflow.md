# Quoc studio workflow

## Owner commands

For the agent the owner talks to, on every command to do work (a question is only answered):

- Start it at once on an agent (`../delegate/SKILL.md`), never only queue it. Never ask before delegating, opening the PR, or testing. A repo change ends in a PR with a real test.
- Agents for the owner's requests run in parallel, each in its own worktree, however many there are. Do not pause, stop, or run them one at a time on your own. An agent stops only when it reaches Done (below) or the owner says stop.
- A step that needs the owner (merge approval, release, deleted data, force-push) waits for the owner; all other work goes on.
- A busy resource (build slot, lock, the one phone) holds only the step that uses it. That agent waits its turn there; do not hold it or others back for it.

## Run to the end

- **Done** is one of four states. `ready`: the PR is open with a posted review and a `PASS` covering its head, and lacks the owner's approval (Merge approval). `merged`: the PR merged with a posted review and a `PASS` covering its head, and After merge finished, with its Cleanup done and reported. `best-effort`: the PR is open and says why no `PASS` exists. `blocked`: progress needs a release, an irreversible action, a user-only merge, or an external constraint no authorized recovery resolves.
- Never end a turn before done, except when `foresee` Idea awaits confirmation. A subagent report, green test, or open PR is only an input.
- A task with several items: each finished item gets its own PR, taken to `merged` (or `ready` when Merge approval needs the owner) as soon as its gates pass. Never pile items into one open PR or hold a finished one for unfinished ones. A later item that needs an unmerged one stacks on its branch (Stacks, below); only work that needs the merge itself waits.
- Two caps. After 3 failed attempts under unchanged conditions (same brief, inputs, and environment), a work or review agent (not the merge-gate reviewer) takes the `models.md` escalation step once, resumed if possible, tries one different route; if that fails, end `blocked`. After 2 fix rounds the `escalate` advisor runs before the next tester or reviewer; a failure after a third round ends `blocked`, with evidence and a recommendation. Never claim an unproven `PASS`.
- Loop with the harness's own (`/goal <task>`, Copilot `--autopilot`); set its turn or cost limit.
- Before `merged`, run `gh pr view <n> --json state,headRefOid,comments`: require `MERGED`, and the last `REVIEW` and last verdict (`PASS`) naming the head, or a head `real-test` step 6 covers.

## Scale to risk

Small changes (docs, typos, one-line fixes and config, both without behavior change; never skills, AGENTS.md, gate rules) skip `foresee` steps 1-4 and `production-gaps` and use ONE fresh verifier. Its `PASS` covers later docs or wording commits; each needs a `REVIEW`. Risky changes (data deletion, access, money, migrations, secrets, external input, concurrency, release) run `production-gaps` in full; other behavior changes keep the full process. Never scaled down: task branch, PR merge, no self-grading, a fresh verifier's real run, protected user state, stops before release, deleted data, or force-push.

## Plan the steps

The author reads the diff and picks the steps. No script picks them. Write a `## Plan` in the PR body, one line per step: `<step>: ran <link to its output>`, `<step>: skip <why it does not apply>`, or `<step>: gap <what was missed>`. A step is a skill (`foresee`, `production-gaps`, `security-check`, `blast-radius`, `flow-diagram`, `sense-check` and the rest of `SKILL.md`) or one of the checks under Gate order. Never skipped: local checks, a fresh verifier's real run, and a review. Run a step's skill before you write its link; never write a link for a skill you only read.

The reviewer judges the Plan against the diff. A step the diff needs and the Plan skips (for example money logic with no `production-gaps`) is a `blocker`. A step the Plan runs and the diff does not need is a `nit`. Both go in the review comment.

**Several targets.** A project that supports several OSes, CPU architectures, or GPU types, or both desktop and mobile (README, build targets, or per-OS folders show it): read [cross-os.md](../real-test/cross-os.md), All platforms together, before you plan, and follow it to the final message. Each feature gets working code for every one of them in this PR, platform-specific parts such as a sandbox included. "Not supported there yet" is unfinished work, even when it fails safely and nothing here can run it. The Plan carries a line that is never skipped: `targets: <each OS, CPU, GPU>: run, untested, or not built <reason>`.

## Stacks

PRs that depend on each other form a stack: one branch is based on another, or one consumes what another produces (a pin, a package, a schema). Prefer a stack to separate PRs when they depend on each other.

- One Plan for the stack, in the top PR. Each lower PR links to it.
- One real test, on the top head built with every PR below it. Its `PASS` names each head it covers, and counts for each of them. A head the build did not contain is not covered.
- One review per PR, on that PR's own diff against its parent.
- Merge from the bottom up, after every PR has its `REVIEW`, a covering `PASS`, and approval. A lower PR's `PASS` covers it only if every PR above it also merges; if one above is dropped, blocked, or not approved, rerun the test on the lower head alone first.
- A fix to a lower PR: rebase the PRs above it and rerun the one test.
- The top PR holds the stack's Plan, Foresee block and Rounds table (one row per PR). Each lower PR still carries its own `## Verification` numbers, or `n/a: no baseline` with the spec or limit it meets.
- One reviewer may review every PR in the stack, resumed between them. Each review comment names that PR's head.
- After a lower PR merges, retarget the PR above it to `main`. Reuse the earlier `PASS` only when `git diff <tested head> <new head>` is empty; otherwise rerun the one test.
- `ready`, `merged`, `best-effort` and `blocked` are per PR. A PR above an unmerged one cannot be `merged`.
- PRs that do not depend on each other are not stacked, so one failure never blocks the rest.

## Spend

- One author and one verifier per stack, resumed across its PRs within the `delegate` limit, so their cache stays warm. Each role keeps one model and effort.
- Each stack runs at most 2 agents at once (author and verifier, or two reviewers). Fan-outs a skill defines (`design-vocab.md`, `review-axes.md`) are exceptions, started once.
- Read a skill once. Put the lines a worker needs in its kickoff; do not send workers to re-read every skill.
- A head change that only fixes review findings resumes the same reviewer. Rerun the test only if the fix changed what the test exercised.
- Before starting, set a token budget for the stack. At the budget, tell the owner and keep going.
- At the end, run `./token-report.py <session file or id>` and put its table in the final report, not the PR body.
- Asked how long PRs take, how many gate rounds they need, or what escaped to a later fix: run `./pr-report.py OWNER/REPO` (read-only; `--help` has the definitions and limits).

## Gate order

Cheapest first.

1. **Probe**: if the goal claims an outcome, run the cheapest real-target experiment that could disprove it; if it does, end `blocked` with the numbers.
2. **Local checks**: build, lint, tests.
   **UI gate** (`ui`): when the diff holds a rendered file (page, component, style, locale or string file), the author runs `../ui/SKILL.md` steps 1 to 7 in order, having read its `rules.md`, `laws-of-ux.md`, `testing.md` and `copy.md` first, and puts the step 7 report block in the PR body under `## Verification`. A small visible change is not exempt. A missing block is a `blocker` at Review.
3. **Probe issue** (`probe-issue`) for a change to something that runs: the required probes for the change type, baseline against changed. Every code PR carries at least one measured Before and After row with numbers in `## Verification`, or the `Before:` and `After:` pair of `pr-body.md` when no number exists; `sense-check` reads the numbers. An anomaly goes to `sense-check`, which hands it off as `probe-issue` lists, before the real test; its tables go in the PR body under `## Verification`.
4. **Real test** on a committed head, after `session-retro` (it commits only when it records or drops an entry).
5. **Review**: the whole diff once, then only the delta.

## Rounds

Keep this table in the PR description, so a handoff keeps it, one row per PR:

| PR | head | fix rounds | reviews | tests |
|---|---|---|---|---|

A fix round is one fix commit after a failed check, a failed test, or a review with a blocker; a nit-only fix is not a round. Fix every blocker of one review in that one commit (nits go to Caveats), check each blocker's delta, and if the fix changed behavior the real test exercised, rerun the touched checks in one tester and grader pass (`real-test` step 6). Count it here; an uncounted cap never fires. When a second fix fails the same gate, the cause in `escalate` step 2 is the premise both fixes shared: write it and one observation that would disprove it (Attack the Premise in [principles.md](./principles.md)), run that observation, and resume the same advisor with the result before the third round (if it cannot be resumed, start a new advisor with the earlier brief plus the result; this resume is separate from the disagreement resume in `escalate`).

## Brief

Before any kickoff, read the files, logs, and docs the task names and put their paths in it. A design, interface, or naming goes to a `hard` agent (`models.md`); a non-hard agent's proposal follows the `escalate` triggers.
- A brief for a code-writing agent quotes the owner's file-size rule from `CLAUDE.md` or `AGENTS.md` (split a source file over 800 lines) and lists the repo's full check commands, including generated files and licence lists.
- Write each acceptance bound with a sign: "no more than 1% slower", never "within 1%".
- A check over many items names the inputs per item (short, ordinary, long) and the raw outcome to record for each.

## Review

- Cover design, correctness, security (`security-check`; `security-review` agent for access, secrets, untrusted input), and regression (a test for a problem that survived two fixes) where they apply.
- **Blocker**: wrong behavior, lost or leaked data, a failed acceptance check, a contradiction, or an unproven security, access, or data-loss risk. Everything else is a `nit`.
- The reviewer lists every finding in one pass, marked `blocker` or `nit` with its fix, and says whether the fix changes behavior the test exercised. Re-check a fix with the delta under the `delegate` resume limit.

## Verify and ship

- The grader and the reviewer open each link in the PR body `## Plan` and `## Verification`; a made-up link is a blocker. A step that applied and was not run is a `gap`, never `skip` (the real test is never a `gap`); a PR with a `gap` line merges only after the owner accepts it in writing on the PR.
- No CI. Open the PR after `real-test`, then post the grader's verdict unedited as a comment, and copy its result tables into the PR body under `## Verification`. The PR carries the `Retro:` line, before and after screenshots of visible changes (`ui/testing.md` Evidence), and a `flow-diagram` diagram for flow changes.
- Before merge, a non-author reviewer (resumed counts) on the `models.md` review model posts a comment starting `REVIEW <head SHA> <model>`. Fix every blocker; list nits under Caveats. After a findings-only fix, re-check with the same reviewer if the `delegate` resume limit allows; rerun the real test only if the fix changed behavior it exercised. No matching review blocks the merge; only the user can approve an exception in writing on the PR, never for a runnable real test. A `PASS` real test on the head is required and no one can waive it, not the user and not a request to merge. Only when the real test cannot run at all (`real-test/cross-os.md` tier 3, no machine for that OS), after the 3 routes in [try-first.md](../real-test/try-first.md) failed, may the user approve the merge in writing on the PR, and the PR then says what was not tested.
- A request to merge is not an exception: it starts the gate above, and merge follows once the current head has both a `PASS` and a `REVIEW` (the request is that PR's approval). A request to open a PR still needs `real-test` first (see the PR bullet above). If the gate still fails after the fix-round caps, or cannot run, report `best-effort` or `blocked`; never merge to satisfy the request, except as the bullet above allows.
- **Merge approval.** A low-risk PR for work the owner asked for is approved by that request: once a `REVIEW` and a `PASS` cover its head and it passes the merge gate, merge it without asking, then run After merge, Cleanup included. Any other PR needs the owner's approval first. A PR is not low-risk, so ask, when in doubt or when it:
  - is large, is a risky change (Scale to risk), or touches data, money, access or a release, including a merge that itself triggers a release;
  - changes a skill, `AGENTS.md`, `CLAUDE.md` or a gate rule;
  - has a `gap` line in its Plan, or an exception to the gate, already accepted or not.

  Also ask for work the owner did not ask for (your own idea or an extra fix), and for a PR the owner said to hold or only to open. A general "work until merged" approves none of these. Without approval, stop that PR at `ready` and go on with all work that does not depend on its merge. When no independent work remains, ask once for all such PRs, in one message with their links, options and a recommendation (`../write-for-human/owner-steps.md`). A subagent reports their links to the parent, which asks. Approval never replaces the gate.
- Merge only when the PR has that approval, the latest `REVIEW` and the latest `PASS` both name the current head (or a covered one, or the untestable case above), every platform the change covers was run by that `PASS` or has a row for this change (`real-test/cross-os.md`; a row is never a `PASS`), the Plan has no blocker finding, a PR whose diff holds a rendered file has the `ui` step 7 block under `## Verification`, and a PR for a visible change links before and after screenshots from `pr-assets`, plus the clip for a transition, per `ui/testing.md` Evidence. A change with no visible effect states `n/a` with the reason; the grader or reviewer checks it against the diff, and any rendered file (page, component, style) in the diff counts as visible.

## After merge

Make the main worktree identical to upstream `main` (except re-applied pins). Do it only there: never in a bare-repo control dir, a task branch, or a worktree with local commits.

1. `git fetch origin`, then `git merge --ff-only origin/main`. Unrelated dirty files do not block it.
2. If git refuses because local changes or untracked files overlap the incoming commits, run `git diff --stat`. If it says "Not possible to fast-forward" (local `main` diverged), report and stop.
3. Save the changes with `git stash push -u -m <unique-tag>` (never the bare form, `--autostash`, or `rebase.autoStash`: the stash stack is shared). Merge, then `git stash apply <sha>`, finding the sha with `git stash list --format='%gd %H %gs'`. On success, drop the entry by re-finding its tag.
4. If the apply conflicts, upstream wins: `git reset --hard origin/main`, keep the stash entry, and report its tag and the stash `<sha>`, and any untracked files left behind (report them, do not delete). If a version pin file (such as a lock file) was in the `git diff --stat`, name the tool versions the reset downgrades and restore those pins with `git checkout <sha> -- <file>`.

Report the local `main` SHA in the final report.

Then confirm the installed skill or config path holds the change.

### Cleanup

Mandatory after every merge, at any disk use. It needs no approval question: the one in `../quoc-autopilot/SKILL.md` step 3 covers only that skill's step 5. Remove a worktree only when all three hold; in any doubt, keep it and report it.

- **Merged**: it passes the `state` and `headRefOid` test in that step 5. Always keep a detached (pinned) checkout and report its path, commit and size; remove it only when the user names it. The only exception is step 2.
- **Unused**: no process has its working directory or an open file inside (`lsof +D <path>` lists no process; ignore its exit code, which is 1 even on a match; a missing `lsof`, an unreadable path, or a warning about this path means keep), and it is not `locked` in `git worktree list`. Unless this task created it, also no file changed in the last 24 hours, and `gh pr list --state open --head <branch>` is empty. Keep it if a handoff or session you already know of names it.
- **Clean**: `git status --porcelain --ignored` lists only output you know can be rebuilt, such as `target` or `node_modules`. A `.env`, a local database or an unknown file means keep.

1. Test this PR's worktree, then every other one in `git worktree list`. For each that passes, delete its rebuildable output, then remove it: `../bare-repo-worktree/SKILL.md` `remove` for a branch in a bare layout, otherwise `git worktree remove <path>`. In an ordinary clone, then run `git branch -D` only if the tip equals the merged `headRefOid`.
2. Delete a temporary build or test folder at an exact path this session or its agents created only when everything in it can be rebuilt or is already saved elsewhere, no running or pending step needs it, and `lsof +D <path>` lists no process. Keep and report it if it holds a commit, stash or change that is not on a remote, the only copy of a test result or log, or a file you do not recognize, if a handoff or another session names it, or if `lsof` is missing or cannot read the path. In any doubt, keep it. A detached checkout keeps a stricter rule on purpose: it counts only if this task ran the command that created it, only for its own build or test, and it passes Unused and Clean with its HEAD in `origin/main`; use `git worktree remove`. A folder or PR name is not proof. Never delete a shared cache here.
3. Report free disk space before and after (`df -h`), what was removed (path, branch and commit, so it can be recreated), and what was kept and why, naming each local commit not in `main`.

Always keep the default branch's folder (even when detached), user data, downloaded models, and `prunable` records (the drive may be unmounted). Never use `--force`. Never delete recursively on Windows, including `/mnt/<drive>`, and that covers `git worktree remove`. Done when every worktree and folder is removed or reported as kept with its reason.

## Reference

- A merge or rebase is stopped on conflicts: [merge-conflicts.md](./merge-conflicts.md).
- Reviewing a diff against a spec or coding standards: [review-axes.md](./review-axes.md).
- Designing a module, deepening one, or placing a seam: [design-vocab.md](./design-vocab.md).
- Recording a glossary term in `CONTEXT.md` or an ADR: [domain-docs.md](./domain-docs.md).
- Every reply, brief, and judgment call: [style.md](./style.md).
- Naming a principle behind a decision: [principles.md](./principles.md).
- Adding a feature, refactoring without behavior change, or planning several PRs: `playbooks/` [feature.md](./playbooks/feature.md), [refactoring.md](./playbooks/refactoring.md), [multi-phase-plan.md](./playbooks/multi-phase-plan.md).
- Writing a PR body: [pr-body.md](./pr-body.md).
- Writing or editing a skill, `AGENTS.md`, or `CLAUDE.md`: [writing-for-agents.md](./writing-for-agents.md).
