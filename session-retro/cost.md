# Session cost

A question about what a session cost ends after step 2. Steps 3 and 4 run only when asked to spend less. Claude Code transcripts only: Codex rows carry no task name, and an unpriced model prints `?`.

1. **Measure.** `python3 -I ../quoc-studio/token-report.py <session .jsonl>` prints USD per agent and per model. Pass the file path when the harness keeps sessions outside `~/.claude`. Count with a script; never read a transcript into context. Done when the total is known.
2. **Split by role.** Each subagent row ends with its task name. Sum main (the row with no task name), test, grade, review, and author (every other subagent: build, fix, research). Done when the parts add up to the total and the owner has them.
3. **Find causes.** The report gives calls and tokens; average context of a row is (cached + new input) / calls. For idle gaps, model switches, repeated loads and images, count with a short script over each record (count each `message.id`'s usage once), reading `timestamp`, `message.model`, `message.usage.cache_creation_input_tokens`, `Skill` or `Read` calls, and `tool_result` image blocks. Check each row:

| Sign in the numbers | Fix |
|---|---|
| Main thread is near half, average context over 200k | A new session per task, or an earlier compaction |
| A large cache write right after an idle gap past the cache lifetime, or after a model or effort switch | Start fresh after a break, set the model once |
| Test, grade and review outweigh authoring | Batch PRs and resume agents, as `../quoc-studio/workflow.md` says |
| Test and grade read more images than author | Screenshot only what a check names |
| One skill or file loaded more than 3 times in one thread between compactions | Sharpen the hook or the kickoff |

Done when each sign is marked present or absent with its number.
4. **Fix.** Order the savings as `../quoc-skill-creator/token-review.md` does, and pick the owner as Record step 2 does. Reject a saving that drops or weakens a test, grade, review or merge gate; only the owner changes a gate. Done when the owner has one table (cause, USD, fix, kept or rejected) and every kept fix is shipped or asked.
