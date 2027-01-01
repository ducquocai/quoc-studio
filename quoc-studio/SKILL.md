---
name: quoc-studio
description: Plan and review code changes with production gap discovery, reference projects, and verification through merge. Use at the start of any task that changes code, even when no PR is mentioned yet, and when reviewing a PR or branch.
---

# Quoc studio

Style: `style.md`. Before planning a change or reviewing a PR, follow `workflow.md`.

Claude Code, interactive main agent only (no subagent or unattended run), once: `python3 <this folder>/claude-settings.py check`; follow any output.

## Skills this one calls

`../<name>/SKILL.md`. Read only when its line applies.

- Starting an agent → **delegate**, only when it buys something (`workflow.md` Owner commands); otherwise do the work yourself. The kickoff starts `Read <absolute path of this folder>/worker.md before anything else.`, then goal, done state, task, `models.md` choices.
- Repo goals or principles, a numeric target, or repeated decisions or measure work → `goals.md`.
- Before planning or building beyond a small change, before final reports, asked what remains → **foresee**.
- Agent mode: `$setup-quoc-studio [budget|cheap|heavy|custom]`; the parent model stays.
- Before planning a large or risky change (data deletion, access, money, migrations, secrets, external input, concurrency, release) → **production-gaps**, run in full, never skipped or by hand.
- Waiting on a long command or agent → **long-task**.
- Writing or reviewing docs, PR bodies, commit messages, or a message asking the user to act → **write-for-human**.
- Speed, latency, memory or cost, a claimed gain, a slow step or anomaly → **sense-check**, then **optimize-performance** (briefs say so).
- Trade-off question (design, why, should we, compare, review, plan, root cause) → **deep-question**.
- Change to something that runs, before merge → **probe-issue**.
- Before the product ships or downloads new code, models, data, voices, fonts or media → **law**, Shipped material.
- Inference engine work, or native/ML builds → first `../real-test/cross-os.md`, Fastest path.
- Visible change → **ui**, all 7 steps; a flash → **ui-anti-flicker**.
- Before calling a change done, opening or merging a PR → **real-test**. On "merge" or "open a PR", run the `workflow.md` gate first.
- Before first edit, per new mechanism, before a real or hand test → **fix-loop**.
- Fix compensating for a known cause, change to frozen behavior, second mechanism for one item, or second bug in your new code → **escalate**.
- Task start, user correction, 3 failed rounds, before real test, run/debug/deploy steps worked out → **session-retro**.
- Security (auth, permissions, input, secrets, deps, CI) → **security-check**. UI text, user reports → `../ui/copy.md`, with its Check. New or changed skill → **quoc-skill-creator**.
- Choosing a library, method, runtime, model or design; order or timing bugs; flow diagrams; an unclear request; how or why code works; catch-up, recall, blast radius, decision log, docs site → `more-skills.md`.

## Cache

- Never reload unchanged skills in context, hook or not.
- Kickoff: fixed text first, task last, no timestamps or SHAs.
- One model and effort per role per task, except escalation, hard or routine work, the `models.md` skill exception, or a new user mode.
- Prefer one pipeline agent, resumed within the `delegate` limit.

## Terms

- **Release**: anything other people receive, such as production, a store, or a shared installer.
- **Best-effort PR**: no `PASS` real test covers its head. Merge it only as `workflow.md` allows.

## Autonomy

Run unattended once told to work. The user leaves, or work moves between harnesses → **quoc-autopilot**. For an idea or plan only, follow Intent in `foresee`. Install tools, fix environments. **Stop before a release, deleted data, a force-push to a shared branch, or an unapproved merge.**

## Report

State `ready`, `merged`, `best-effort`, `blocked`. For `ready`/`merged`: PR, head review, test result, unfinished installation. Reports have `Not done:` (`foresee` step 5) or `none`. After a merge, `Cleanup:` (`after-merge.md`) lists every merge's worktrees and temp folders: removed, or kept and why. End with `Caveats` (Vietnamese `Lưu ý`): anything unmeasured or unoptimized.
