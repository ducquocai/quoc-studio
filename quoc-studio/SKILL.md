---
name: quoc-studio
description: Plan and review code changes with production gap discovery, reference projects, and verification through merge. Use at the start of any task that changes code, even when no PR is mentioned yet, and when reviewing a PR or branch.
---

# Quoc studio

`style.md` has the style; `workflow.md` has the Plan and the gates.

## Skills this one calls

Skills: `../<name>/SKILL.md`.

Starting an agent → its kickoff's first line is `Read <absolute path of this folder>/worker.md before anything else.`, then goal, done state, task, and `models.md` choices.

- Before planning or building anything beyond a small change (`workflow.md`), and before calling it done → **foresee**.
- The user sets future Quoc and Pstack agent mode with `$setup-quoc-studio [budget|cheap|heavy|custom]`; the parent model stays.
- Before planning a large or risky change (data deletion, access, money, migrations, secrets, external input, concurrency, release) → **production-gaps**, run in full, never skipped or by hand.
- Waiting on a long command or delegated task → **long-task**.
- Writing or reviewing docs, PR bodies, commit messages, or any message asking the user to act → **write-for-human**.
- A speed, latency, memory, or cost task, a claimed gain, or a slow step or anomaly (build, CI, API, page, UI, model) → **optimize-performance**; **sense-check** first. Briefs say `Use the optimize-performance skill`.
- Handing work to another agent → **delegate**.
- The user leaves, wants it finished unattended, or work moves between harnesses → **quoc-autopilot**.
- A question that needs judgement across trade-offs (design, why, should we, compare, review, plan, root cause) → **deep-question**.
- A change to something that runs, before merge → **probe-issue**.
- Visible change → **ui**, all 7 steps; a flash → **ui-anti-flicker**.
- Before calling any change done, and before opening or merging a PR → **real-test**. When the user says "merge" or "open a PR", run the gate in `workflow.md` first; the words alone never waive it.
- Before first edit, per new mechanism, before real or hand test → **fix-loop**.
- A fix compensating for a known cause, a change to frozen behavior, a second mechanism for one item, or a second bug in your new code → **escalate**.
- Task start, a user correction, 3 or more failed rounds, or before a real test → **session-retro**.
- Choosing a library, method, runtime, model, or design, order or timing bugs, flow diagrams, an unclear request, how or why code works, a catch-up, a recall, a change's blast radius, a decision log, or docs-site design → read `more-skills.md`.

## Cache

Agents and idle gaps start cold:

- Kickoff: fixed text first, task last, no timestamps or SHAs.
- Keep one model and effort per role per task, except escalation, hard work, the `models.md` skill exception, or a new user mode; the parent never switches model mid-task.
- Prefer one pipeline agent, resumed within the `delegate` limit. The author never grades.

## Lenses

- Security: auth, permissions, input, secrets, deps, CI → security-check.
- Copy: UI text and reports follow `ui/copy.md` and its Check.
- New or changed skill: quoc-skill-creator.

## Terms

- **Release**: anything other people receive, such as production, a store, or a shared installer. Ask first.
- **Best-effort PR**: a PR without a `PASS` real test covering its head. It lists what was tested, what was not, and how to test the rest. Never merge it.

## Autonomy

Run unattended once told to work. For only an idea or plan, follow Intent in `foresee`. Install missing tools, fix environments. Stop before a release, deleted data, or a force-push to a shared branch. Exhaust authorized recovery before reporting blocked, except where `workflow.md` caps fix rounds or a probe disproves the goal.

## Workflow

Before planning a change or reviewing a PR, follow `workflow.md`.

## Report

State `merged`, `best-effort`, or `blocked`. For `merged`, include the PR, current-head review, test result, and any unfinished installation step. End with a `Caveats` line (`Lưu ý` in Vietnamese) for anything not measured or not optimized.
