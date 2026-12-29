# Fulfilment check

Nothing the user asked for may drop silently. Run it before every final report, and when the user asks what is left or missed, for a task of any size.

1. **List every request.** Go through all the user's messages and answers to your questions in this session, not only the last task: requests added mid-task, small asides, and questions included. Memory loses them after a compaction, so print them: `python3 <this folder>/requests.py` (Claude Code and Codex; add the session id or file if it finds none). On another harness, use its transcript or the compaction summary, and say that the list may be incomplete. A subagent lists its kickoff items and later messages instead. Split a message that holds several requests. Done when every message is in the list or holds no request.
2. **Give each one a state**, checked now, never from memory.
   - `done`: with evidence, such as the merged PR, the test verdict, or the answer given. A feature is `done` only when the user can reach it: find the menu, command, or call that leads to it. Not merged, not wired, or not installed where the user expected it is `not done`, and its evidence says what is missing.
   - `in progress`: what runs now and what comes next. Work that waits or is paused is `not done`.
   - `not done`: why, and what it needs.
   - `replaced`: the later message that changed it.
   - `dropped`: the user said to leave it, whether they asked for it or you raised it. Quote their words. Report it once as dropped, then never raise it again: no question, no finding, no reminder. This never hides a gate, a review `blocker`, or an untested row. Only the user reopens it. Stop work already running on it.

   Also reread the pieces from step 1 of `SKILL.md`, if it ran, and give each the same state. Done when each has one.
3. **Close the gaps.** Do every `not done` item you may do now, then update its state. Leave only what waits on the user or an outside limit. When the user only asked what is left, answer first, then do them: a request already made needs no second go-ahead, except an idea or plan awaiting confirmation, or a stop under Autonomy in `../quoc-studio/SKILL.md`. Done when each open item names what it waits on.
4. **Add what the user likely missed.** Check each row, leaving out what the user dropped. Done when each has a finding or `none`.

   | Look for | Where |
   |---|---|
   | Untested or not built platforms | `docs/agents/untested-platforms.md` in each repo touched |
   | Work merged but not released or installed | commits after the last tag, the installed version |
   | Follow-ups | Caveats of this session's PRs, the Note items, TODOs left in changed files |
   | Decisions waiting on the user | your questions that have no answer yet |
   | Leftovers | open PRs, unmerged branches, running jobs, `git worktree list` in every repo where a PR of this session is merged, temporary build or test folders this session or its agents created (paths from your transcript and each agent's transcript or report, not memory) |

   If any PR of this session is merged, whoever merged it, run `../quoc-studio/workflow.md` Cleanup now on the worktrees and folders left from every merge, not only the last. The final report carries a `Cleanup:` line naming each as removed, or kept and why, or `none found`, and `not checked` with why for a transcript or report you cannot read. Done when no worktree or folder is missing from that line.

5. **Report it.** Every request gets a state; how many you show depends on who asked.
   - **The user asked what is left or missed, or asks for the list**: one line per request in the user's language, open items first: the request in a few of their words, its state, the evidence or reason.
   - **Final report**: under `Not done:`, one line per request that is `not done` or `in progress`, each on its own line with why and what it waits on, or `none`; one line per request finished or dropped since your last report; then the count, such as `Checked 71 requests: 2 open, 3 finished now, 66 reported before`. The counts add up to the list.

   Both then give the step 4 findings, or `none`, and end with what waits on the user, even when an earlier message in this session already said it. What the user must do or decide follows `../write-for-human/owner-steps.md`. Done when no request is missing from both the lines and the count.
