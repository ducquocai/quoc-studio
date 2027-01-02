---
name: delegate
description: Hand work to a subagent or a fresh headless agent and get a finished result back. Use before spawning any subagent, when a subagent stops or fails, and when the harness has no subagent tool.
---

# Delegate

A delegated agent knows only its brief and you see only its report, so write for a peer and check the result.

## When

Delegate only when it buys something: an independent check or advice, parallel items, a stronger or cheaper model row, a side task that should not block you, or a many-file read where you need only the conclusion. Otherwise do it yourself, a single-change owner command included. Never also run a delegated task yourself.

## Brief

1. Start with `Read <absolute path>/worker.md before anything else.` when the skill you run under has a `worker.md`, for example `quoc-studio`. Otherwise start with `Read <absolute path of the skill or doc the agent must follow>`. Top-row job only (`../quoc-studio/models.md`): mark Opus, Fable or fork briefs `Top row:`.
2. State the goal and the **done state** that ends the agent's work. Give the whole path to done, not one step of it. List every approved plan item it owns. For a plan or build brief that is not small (`../quoc-studio/workflow.md` Scale to risk), require the Foresee block from `../foresee/SKILL.md` as the report's first section; review, test and grade briefs are exempt.
3. Say what you ruled out, which files and docs to read, and the scope limit. Do not hand over your hypothesis as fact.
4. Tell the agent to message you only at its done state or when blocked, never for progress, because each message wakes you and costs a turn.
5. When the brief holds a long build, test, or run, tell the agent to read the absolute path of `../long-task/SKILL.md` and follow the Long commands rule in `worker.md`. State your own check interval: no shorter than 25 to 30 minutes, and prefer the agent-completion notification.
6. Name the output you want: a branch, a commit, a report, or a verdict, and its length limit. List the paths to read, and never paste file contents into the brief.

Done when the brief names the done state, the report rule, the long-task rule where a long run exists, and the output.

## Fresh agent without a subagent tool

Run a headless CLI in the worktree: `codex exec`, `claude -p`, `copilot -p`, or `opencode run`. Pass the brief on stdin or as the prompt.

## Check the result

- A report is only an input. Read the diff and run the check yourself before you accept it.
- A plan or build report that the brief required to open with the Foresee block, and lacks it, goes back to the agent, within the resume limit below.
- Never let an agent grade its own work. Use a fresh agent that did not write the change.
- **Resume limit.** Prefer a fresh narrow agent that gets the previous agent's report file over resuming. Resume the same agent at most twice, and never once its context is large (about 200k tokens). Exception: `../deep-question/SKILL.md` keeps one worker and one advisor per topic and resumes each at most 4 times while context is under 150k tokens and the cache lifetime has not passed. Hand results over through report files, not messages. Check both before you send (your resume count, its last notice's tokens). `../hooks/guard.py` enforces this.
- A subagent that stops, crashes, or leaves uncommitted work: commit its work as WIP, then give a fresh agent the original brief, the branch, and its report path, or finish it yourself.
- A re-check (reviewer, tester, grader, advisor) takes the delta, the original brief, and the earlier report path; resume only within the limit above. Fresh means not the author, not new on every round.
