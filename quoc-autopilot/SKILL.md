---
name: quoc-autopilot
description: Use when the user leaves ("going to sleep", "work until merged", "autopilot"), when a run must finish unattended, or when moving unfinished work between agent harnesses.
---

# Quoc autopilot

Finish the user's work while they are away, ask for approvals once and for decisions once, and never stall on a prompt.

## Steps

1. **Route.** A request to transfer, capture or resume work across harnesses goes straight to `handoff.md`. A capture-only request ends after the capture. Otherwise resume verifies ownership before any other step here. Stop handoff.md after its ownership check, before it continues the task. Done when the capture is delivered, or the receiver owns each task and steps 2 and 3 run before any further work, then continue handoff.md from Resume step 2 so a live child is collected, not duplicated.
2. **Goal.** Restate the goal and the done state: each named PR merged through the gate in `../quoc-studio/workflow.md`, or blocked with evidence. Done when both are in the first reply.
3. **Approvals, once.** Reuse approvals already given in the chat. Before the user leaves, ask only for the missing ones in one `AskUserQuestion`, like one OS permission prompt: merging the named PRs, pushing task branches, installing tools, disk cleanup (step 5), test machines. Release, deleted data and force-push stay excluded unless listed. Done when answered; never ask again for a listed item, and if it stays unanswered pause only the work that needs it.
4. **Questions, once.** Do not ask while running. Settle a design call with `../decision-gate/SKILL.md` and log it as `../show-me-your-work/SKILL.md` says. Owner-only decisions it leaves go in one batch as its step 5 says, sent at the end or when the run stops; pause only their dependent work. Done when the run finished with no question, or the batch is one message.
5. **Disk.** At the start, before a big build and about hourly, run `df -h /` and the drive in use (`/mnt/d` on WSL). At 90% used or more, clean in this order. First, a worktree that is not active, is clean, and whose PR has `state` MERGED and `headRefOid` equal to the local branch tip (`gh pr view <n> --json state,headRefOid`); let `../bare-repo-worktree/SKILL.md` remove it and its branch. Then leftover `target` folders of removed worktrees, then rebuildable package and build caches. Never remove user data or a model download. Done when the drive is under 90% or the blocker is named. A WSL disk image file shrinks only when compacted on Windows; name that as an owner step.
6. **Run to merge.** Per PR, follow `../quoc-studio/workflow.md` for review, real test and merge, and do nothing it does not allow. If a reviewer hits a usage limit, start a detached script in a fresh `mktemp -d` directory per attempt that sleeps to the reset time, runs that reviewer with stdin closed, writes the verdict to a file, and only after the reviewer exits writes its exit code to a `.done` file. Wait with one background loop that ends when `.done` exists or the script's process is gone (the script runs the reviewer in the foreground, so it ends only after the reviewer) (`until [ -e .done ] || ! kill -0 <pid>; do sleep 60; done`), as `../long-task/SKILL.md` says, never by polling in the chat. Read the verdict only then, and only if its first line names the current head SHA; a missing `.done`, a nonzero code, or a verdict with no PASS or FAIL is a failure to rerun or report. Meanwhile do independent work. Done when each PR is merged or blocked.

Output shape: a table of PRs with state and evidence, the freed disk, the decision log, and the one batched question.
