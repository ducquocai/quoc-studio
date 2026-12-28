---
name: quoc-studio
description: Plan and review code changes with production gap discovery, reference projects, and verification through merge. Use at the start of any task that changes code, even when no PR is mentioned yet, and when reviewing a PR or branch.
---

# Quoc studio

`style.md` has the style; follow `workflow.md` before planning or reviewing a PR.

## Lead

The session the user talks to coordinates: it answers and does tiny lookups, output bounded, never a whole log. Builds, tests, fixes, and longer searches go to **delegate**. It reads each returned diff; a behavior change nobody asked for is a blocker.

## Skills this one calls

Skills: `../<name>/SKILL.md`.

Starting an agent → **delegate**; its kickoff's first line is `Read <absolute path of this folder>/worker.md before anything else.`, then goal, done state, task, and `models.md` choices.

- Before planning or building beyond a small change, and before done → **foresee**.
- Agent mode: `$setup-quoc-studio [budget|cheap|heavy|custom]`; the parent model stays.
- Before planning a large or risky change (`workflow.md` Scale to risk) → **production-gaps**, in full, never skipped or by hand.
- Waiting on a long command or delegated task → **long-task**.
- Docs, PR bodies, commit messages, any message asking the user to act → **write-for-human**.
- A speed, latency, memory, or cost task, a claimed gain, or a slow step or anomaly → **optimize-performance**; **sense-check** first. Briefs say `Use the optimize-performance skill`.
- Judgement across trade-offs (design, why, compare, review, plan, root cause) → **deep-question**.
- A change to something that runs, before merge → **probe-issue**.
- Visible change → **ui**, all 7 steps; a flash → **ui-anti-flicker**.
- Before calling any change done, and before opening or merging a PR → **real-test**. On "merge" or "open a PR", run the `workflow.md` gate first.
- Before first edit, new mechanism, real or hand test → **fix-loop**.
- A fix compensating for a known cause, a change to frozen behavior, a second mechanism for one item, or a second bug in your new code → **escalate**.
- Task start, a user correction, 3 or more failed rounds, or before a real test → **session-retro**.
- Choosing a library, method, runtime, model, or design, order or timing bugs, flow diagrams, an unclear request, how or why code works, a catch-up, a recall, a change's blast radius, a decision log, or docs-site design → read `more-skills.md`.

## Cache

- Never reload an unchanged skill still in context, even if a hook asks.
- Kickoff: fixed text first, task last, no timestamps or SHAs.
- Keep one model and effort per role per task, except as `models.md` says or for a new user mode; the parent never switches model mid-task.
- Prefer one pipeline agent, resumed within the `delegate` limit. The author never grades.

## Lenses

- Security: auth, permissions, input, secrets, deps, CI → security-check.
- Copy: UI text and reports follow `ui/copy.md`.
- New or changed skill: quoc-skill-creator.

## Terms

- **Release**: anything other people receive, such as production, a store, or a shared installer. Ask first.
- **Best-effort PR**: a PR without a `PASS` real test covering its head. It lists what was tested, what was not, and how to test the rest. Merge it only as `workflow.md` allows.

## Autonomy

Run unattended once told to work. The user leaves, or work moves between harnesses → **quoc-autopilot**. For only an idea or plan, follow Intent in `foresee`. Install missing tools, fix environments. Stop before a release, deleted data, or a force-push to a shared branch. Exhaust authorized recovery before reporting blocked, except where `workflow.md` caps fix rounds or a probe disproves the goal.

## Report

State `merged`, `best-effort`, or `blocked`. For `merged`, include PR, head review, test result, unfinished installation. Every final report has `Not done:` approved items left, or `none`. End with `Caveats` (`Lưu ý` in Vietnamese): anything unmeasured or unoptimized.
