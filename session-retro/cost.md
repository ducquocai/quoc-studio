# Session cost

Done when the owner has one table (cause, USD, fix, shipped or ask) and every fix is shipped or asked.

1. **Measure.** `python3 -I ../quoc-studio/token-report.py <session .jsonl>` prints USD per agent and per model. Pass the file path when the harness keeps sessions outside `~/.claude` or `~/.codex`. Count with a script; never read a transcript into context. Done when the total is known.
2. **Split by role.** Each subagent row ends with its task name. Sum main, author, test, grade and review. Done when the parts add up to the total.
3. **Find causes.** Check each row:

| Sign in the numbers | Fix |
|---|---|
| Main thread is near half, context over 200k | A new session per task, or an earlier compaction |
| Cache write costs more than cache read | An idle gap past the cache lifetime, or a model or effort switch, rewrites the whole context: start fresh after a break, set the model once |
| Test, grade and review outweigh authoring | Batch PRs and resume agents, as `../quoc-studio/workflow.md` says |
| Testers read many images | Screenshot only what a check names |
| The same skill or file loaded again and again | Sharpen the hook or the kickoff |

Done when each sign is marked present or absent with its number.
4. **Fix.** Order the savings as `../quoc-skill-creator/token-review.md` does, and pick the owner as Record step 2 does. A fix that drops or weakens a test, grade, review or merge gate: ask the owner first. Done when the table is complete.
