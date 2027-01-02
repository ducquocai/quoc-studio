# Quoc studio workflow

## Owner commands

For the agent the owner talks to, on every command to do work (a question is only answered):

- Start it at once unless an agent limit below is reached; then queue it and say so. Use a subagent only when it buys something: an independent view (real test, review, grade, advisor; above all for risky work), independent items in parallel, or another model row (hard work, routine pin and packaging work; `models.md`). Otherwise do the work yourself: a single change, a lookup, a few commands, a follow-up on context you hold. The fresh agent's real run and review still apply.
- Never ask before delegating, opening the PR, or testing (except the combined PR in Batches and spend). A repo change ends in a PR with a real test.
- The owner's requests run in parallel, each agent in its own worktree, at most three agents at once (subagents of subagents count; an agent only waiting for its own subagent does not); queue the rest in order and start each as one finishes, unless the owner names another number. Before starting an agent that builds, check free disk on the drive it builds on (`df -h <path>`): under 10 GB, only one building agent at a time; agents that build nothing still start, within the same limit. Do not pause or stop running ones. An agent stops only when done or the owner says stop.
- A step needing the owner (merge approval, release, deleted data, force-push) waits; other work goes on. A busy resource (build slot, lock, the one phone) holds only the step that uses it.

## Run to the end

- **Done** is one of: `ready` (PR open, posted review, `PASS` covering its head, lacks Merge approval); `merged` (merged with both, After merge and Cleanup done and reported); `best-effort` (PR open and says why no `PASS` exists); `blocked` (needs a release, irreversible action, user-only merge, or an external constraint no authorized recovery resolves).
- Never end a turn before done, except when a `foresee` Idea awaits confirmation. A subagent report, green test or open PR is only an input.
- Several items: each finished item gets its own PR, taken to `merged` or `ready` as soon as its gates pass. Never pile items into one PR (except the combined PR in Batches and spend) or hold a finished one for others. An item needing an unmerged one stacks on it; only work needing the merge waits.
- Task start: the owner works from several sessions and machines, so fast-forward the main worktree ([after-merge.md](./after-merge.md) step 1; on any refusal leave it) and branch from `origin/main`.
- Caps: after 3 failed attempts under unchanged conditions, a work or review agent (not the merge-gate reviewer) takes the `models.md` escalation once, tries one different route, then `blocked`. After 2 fix rounds the `escalate` advisor runs before the next tester or reviewer; failure after a third round is `blocked`, with evidence and a recommendation. Never claim an unproven `PASS`.
- Loop with the harness's own (`/goal`, `--autopilot`) with a turn or cost limit.
- Before `merged`, `gh pr view <n> --json state,headRefOid,comments`: `MERGED`, the latest `REVIEW` and the latest verdict, which must be `PASS`, name the head or one covered (`real-test` step 6).

## Scale to risk

- **Small**: docs, typos, one-line fixes and config, both without behavior change. Never skills, `AGENTS.md`, gate rules. A change that is also risky is risky.
- **Risky**: data deletion, access, money, migrations, secrets, external input, concurrency, release. Run `production-gaps` in full.
- Other behavior changes keep the full process.
- Never scaled down: task branch, PR merge, no self-grading, a fresh agent's real run, a fresh review, protected user state, stops before release, deleted data or force-push.

**Small path**: branch, edit, local checks, `session-retro`, ONE fresh verifier's real run (no separate grader), PR, review, Merge approval. No `foresee` steps 1-4, `production-gaps`, or `## Plan` (a multi-target project still writes `targets:`). Its PR body is one line on what and for whom, `## Verification` with the `Retro:` line, and `## Caveats`; skip `pr-body.md`. Its `PASS` covers later docs or wording commits; each needs a `REVIEW`. Visible change and code `Before:`/`After:` rules still apply.

## Smallest part first

Any work, for the fastest feedback: change and check the smallest part that shows the change (a function or kernel, a module, a small model, a few inputs), then run the whole build and the full test suite (the repo's own tests, not extra real-test cases) once, at the end; if that fails, bisect. Where the full build is slow, keep one committed quick-check command: about 10 fixed inputs (on a small model, where the work has one), saved reference outputs and timings, minutes not hours. Create it if missing; run it before any full build. Before the first edit: `../fix-loop/SKILL.md`. Speed loops: `../optimize-performance/SKILL.md`.

## Plan the steps

Not for small changes. The author reads the diff and picks the steps (the skills in `SKILL.md`, the checks under Gate order); no script picks them. PR body `## Plan`, one line per step run, `<step>: ran <link to its output>`, or missed, `<step>: gap <what was missed>`. Steps that do not apply are not listed. Never skipped: local checks, a fresh agent's real run, a review. Run a step's skill before you write its link; never link a skill you only read.

The reviewer judges the Plan against the diff: a step the diff needs and the Plan lacks (money logic with no `production-gaps`) is a `blocker`; one run without need is a `nit`.

**Several targets.** A project with several OSes, CPU architectures or GPU types, or desktop and mobile: read [cross-os.md](../real-test/cross-os.md), All platforms together, before planning, and follow it to the final message. Inference engine work and native or ML builds, on any number of targets, also follow its Fastest path on each machine, serving plan first. Each feature gets working code for every target in this PR, platform parts such as a sandbox included; "not supported there yet" is unfinished work. The PR body always carries `targets: <each OS, CPU, GPU>: run, untested, or not built <reason>`.

## Batches and spend

- Related changes ready together (a stack, or sibling PRs of one task) are a batch: one author, one tester (and one grader where one is needed), one reviewer, resumed within the `delegate` limit. Every PR head is run, directly or inside a tested head that contains it, the `PASS` names each, and each PR gets its own `REVIEW`. A combined head covers a PR only if every PR in it merges; otherwise run that head alone first. A small change needs no separate grader. Never hold a finished PR to fill a batch.
- **Combined PR**: as soon as two or more stacked or conflicting PRs will wait for the same device or manual real test, before gating the first, propose to the owner one combined PR that replaces them (one review, one test; close the old PRs once it merges). Until they answer, hold only that test and those reviews. Owner away (`quoc-autopilot`): do not ask or hold; gate them as they are and name the option in the final report.
- PRs that depend on each other (one branches from or consumes another: pin, package, schema) form a stack: read [stacks.md](./stacks.md).
- At most 2 agents at once per batch. Fan-outs a skill defines (`design-vocab.md`, `review-axes.md`) are exceptions, started once.
- Routine pin and packaging work runs on the cheaper row (`models.md`).
- Asked to merge or ship: add related open work the request needs, or that completes it (other targets, say), and that can pass the gate, without asking; it counts as asked for, but Merge approval still asks first for a large or risky one. Never add one the owner said to hold or only to open. The final report lists what was added, and what was left out and why.
- Put the lines a worker needs in its kickoff, not orders to re-read every skill. Agents return short reports and file paths.
- A head change that only fixes findings resumes the same reviewer; rerun the test only if the fix changed what it exercised.
- Cost is USD, not tokens. Set a USD budget first; at the budget, tell the owner and keep going. At the end, run `./token-report.py <session>` and put its USD-by-model table in the final report, not the PR.
- Asked how long PRs take, gate rounds or escaped fixes: `./pr-report.py OWNER/REPO`.

## Gate order

Cheapest first. **The owner is waiting to try it on their device**: build, compile-check and install first, and say what is not tested yet; long simulator or full test rounds run after. Every gate still holds before merge.

1. **Probe**: a claimed outcome gets the cheapest real-target experiment that could disprove it; if it does, `blocked` with numbers.
2. **Local checks**: build, lint, tests.
   **UI gate**: a diff with a rendered file (page, component, style, locale or string file) runs `../ui/SKILL.md` steps 1-7 after reading `rules.md`, `laws-of-ux.md`, `testing.md`, `copy.md`; the step 7 block goes under `## Verification`. Small changes are not exempt; a missing block is a `blocker`.
3. **Probe issue** (`probe-issue`) for a change to something that runs, baseline against changed. Every code PR has a measured Before and After row, or `Before:` and `After:` (`pr-body.md`). An anomaly goes to `sense-check` before the real test.
4. **Real test** on a committed head, after `session-retro`.
5. **Review**: the whole diff once, then only the delta.

## Fix rounds

A fix round is one fix commit after a failed check, failed test or blocker review; a nit-only fix is not one. Fix every blocker of a review in that one commit, check each delta, and rerun only the touched checks, in one tester and grader pass (`real-test` step 6). Count rounds (an uncounted cap never fires) and, after the first, write `Fix rounds: <n>` in the PR body for handoffs. When a second fix fails the same gate, the premise both shared is the cause (`escalate` step 2): write it and one observation that would disprove it ([principles.md](./principles.md), Attack the Premise), run it, and give the advisor the result before round three (resume it, or start a new one with the brief plus result; separate from the `escalate` disagreement resume).

## Shipped names

Small changes included: when code adds or renames anything a user can see or find in the shipped product (file, executable, library, folder, process or service name, UI text), name it by the feature (`speech-to-text`), never by the model, engine, implementation or CPU extension (a vendor model name, `avx2`). Where the project has a build or release check, make it fail on a breach. Published package ids and third-party file names may stay: list them for the owner. A name a licence term requires stays where the term requires it (`../law/rules.md`, Shipped material).

## Brief

Read the files, logs and docs the task names first and put their paths in the kickoff. A design choice among real options goes to a `hard` agent (`models.md`); a non-hard agent's proposal follows the `escalate` triggers.
- A code-writing brief quotes the file-size rule from `CLAUDE.md` or `AGENTS.md` (split a source file over 800 lines) and lists the full check commands, generated files and licence lists included.
- Acceptance bounds carry a sign: "no more than 1% slower", never "within 1%".
- A check over many items names the inputs per item (short, ordinary, long) and the raw outcome to record.

## Review

- Cover design, correctness, security (`security-check`; `security-review` agent for access, secrets, untrusted input) and regression (a test for a problem that survived two fixes).
- **Blocker**: wrong behavior, lost or leaked data, a failed acceptance check, a contradiction, or an unproven security, access or data-loss risk. All else is a `nit`.
- The reviewer lists every finding in one pass, `blocker` or `nit` with its fix, and whether the fix changes tested behavior. Re-check a fix with the delta under the `delegate` resume limit.

## Verify and ship

- A step that applied and was not run is a `gap` (the real test is never one); a PR with a `gap` merges only after the owner accepts it. The grader and reviewer open each link in `## Plan` and `## Verification`; a made-up link is a blocker.
- No CI. Open the PR after `real-test`, post the grader's verdict unedited as a comment, and copy its result tables under `## Verification`. The PR carries the `Retro:` line, before and after screenshots of visible changes (`ui/testing.md` Evidence) and a `flow-diagram` diagram for flow changes.
- **Review gate**: a non-author reviewer (resumed counts) on the `models.md` review model posts `REVIEW <head SHA> <model>`. Fix every blocker; nits go under Caveats. No matching review blocks the merge; only the user can approve an exception.
- **Test gate**: a `PASS` real test covering the head is required and no one can waive it, not the user and not a request to merge. Only when the test cannot run at all (`real-test/cross-os.md` tier 3) and the 3 routes in [try-first.md](../real-test/try-first.md) failed may the user approve; the PR then says what was not tested. Never for a runnable real test.
- A request to merge starts the gate and is that PR's approval; merge once the head has `PASS` and `REVIEW`. A request to open a PR still needs `real-test` first. If the gate cannot pass, report `best-effort` or `blocked`; never merge to satisfy a request.
- **Merge approval.** A low-risk PR for work the owner asked for is approved by that request: merge once it passes the merge gate, then After merge. This includes changes to skills, `AGENTS.md`, `CLAUDE.md` and gate rules, and a rule fix after the owner's correction; a gate loosened beyond the request is risky. **Ask the owner first**, when in doubt or when the PR:
  - is large, risky, or touches data, money, access or a release, including a merge that triggers one;
  - has a `gap` line or a gate exception, already accepted or not;
  - is work the owner did not ask for, or said to hold or only to open.

  A general "work until merged" approves none of these. Stop that PR at `ready` and continue independent work; when none remains, ask once for all such PRs with links, options and a recommendation (`../write-for-human/owner-steps.md`). A subagent reports the links to its parent, which asks. Approval never replaces the gate.
- **Chat is enough.** Never ask the owner to post an approval, exception or `gap` acceptance on the PR. Record what they gave in chat there as relayed from chat, never as their own words.
- **Merge** only with that approval, the latest `REVIEW` and the latest verdict, which must be `PASS`, on the current head (or covered, or the untestable case), every covered platform run by the `PASS` or listed (`real-test/cross-os.md`; a row is never a `PASS`), no Plan blocker, and for a rendered file the `ui` block plus before and after screenshots from `pr-assets` (clip for a transition). No visible effect: `n/a` with the reason, checked against the diff, where any rendered file counts as visible.

## After merge

Mandatory after every merge: read [after-merge.md](./after-merge.md) and follow it, Cleanup included.

## Read only when needed

| When | File |
|---|---|
| About to merge, or just merged (update `main`, remove worktrees and temp folders) | [after-merge.md](./after-merge.md) |
| PRs depend on each other | [stacks.md](./stacks.md) |
| Writing a PR body | [pr-body.md](./pr-body.md) |
| Merge or rebase conflicts | [merge-conflicts.md](./merge-conflicts.md) |
| Reviewing against a spec or standards | [review-axes.md](./review-axes.md) |
| Designing a module or placing a seam | [design-vocab.md](./design-vocab.md) |
| Glossary term or ADR | [domain-docs.md](./domain-docs.md) |
| Adding a feature, refactoring, planning several PRs | `playbooks/` [feature.md](./playbooks/feature.md), [refactoring.md](./playbooks/refactoring.md), [multi-phase-plan.md](./playbooks/multi-phase-plan.md) |
| Naming a principle | [principles.md](./principles.md) |
| Writing a skill, `AGENTS.md`, `CLAUDE.md` | [writing-for-agents.md](./writing-for-agents.md) |
