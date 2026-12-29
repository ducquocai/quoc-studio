# Fulfilment check

Nothing the user asked for may drop silently. Run it before every final report, and when the user asks what is left or missed, for a task of any size.

1. **List every request.** Go through all the user's messages of this session, not only the last task: requests added mid-task, small asides, and questions included. Memory loses them after a compaction, so print them: `python3 <this folder>/requests.py` (Claude Code and Codex; add the session id or file if it finds none). On another harness, use its transcript or the compaction summary, and say that the list may be incomplete. A subagent lists its kickoff items and later messages instead. Split a message that holds several requests. Done when every message is in the list or holds no request.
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
   | Leftovers | open PRs, unmerged branches, running jobs |

5. **Report it.** One line per request in the user's language: the request in a few of their words, its state, the evidence or reason. Open items come first. Then the step 4 findings. A final report for a single finished request needs only `Not done: none` and the findings. What the user must do or decide follows `../write-for-human/owner-steps.md`. Done when every request in the list is in the report, or was reported as dropped before.
