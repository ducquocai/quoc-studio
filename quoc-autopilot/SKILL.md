---
name: quoc-autopilot
description: Use when the user leaves ("going to sleep", "work until merged", "autopilot"), when a run must finish unattended, or when moving unfinished work between agent harnesses.
---

# Quoc autopilot

Finish the user's work while they are away, asking once and never stalling on a prompt. Handoff between harnesses is a step here and its detail is in `handoff.md`.

## Steps

1. **Goal.** Restate the goal and the done state: every named PR merged through the `quoc-studio` gate, or blocked with evidence. Done when both are written in the first reply.
2. **Approvals, once.** Before the user leaves, list every approval the run needs in one `AskUserQuestion`, like one OS permission prompt: merging the named PRs, pushing task branches, installing tools, cleaning disk (step 4), test machines. Release, deleted data and force-push stay excluded unless listed. Done when answered; never ask again for a listed item.
3. **Questions, once.** Do not ask while running. When blocked on a design or taste call, run the `../decision-gate/SKILL.md` advisor step for the option with the fewest changes and the best UX, take it, and log it as `../show-me-your-work/SKILL.md` says. Hold only what no advisor or run can settle, and ask it as one batch at the end or when the run stops. Done when the batch is one message with a recommendation per question.
4. **Disk.** At the start, before a big build and about hourly, run `df -h /` and `/mnt/d` or the drive in use. At 90% used or more, clean in this order: worktrees whose PR merged and that are clean (`git worktree remove`, delete the branch), leftover `target` folders of removed worktrees, then package and build caches that rebuild. Never remove an unmerged or dirty worktree, user data, or a model download. Done when the drive is under 90% or the blocker is named. A WSL disk image file does not shrink until compacted on Windows; name that as an owner step.
5. **Run to merge.** Per PR, follow `../quoc-studio/workflow.md`: review, real test, merge. When a reviewer hits a usage limit, start a detached script that sleeps to the reset time and then runs that reviewer; never poll. Meanwhile do independent work. Done when each PR is merged or blocked.
6. **Hand off.** To move work across harnesses or resume from a source session, follow `handoff.md`. Done when the receiver owns each task.

Output shape: a table of PRs with state and evidence, the freed disk, the decision log, and the one batched question.
