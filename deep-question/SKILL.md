---
name: deep-question
description: Use when a question needs judgement across trade-offs, such as design, why, should we, compare, review, plan, or root cause, and not a lookup or small edit. The main thread gathers with a worker, then an advisor concludes.
---

# Deep question

A shallow answer is a draft that rests on guesses. For a high-load question, gather first with a cheap worker, then let a stronger advisor judge the evidence. Output: an answer that follows the advisor and labels each claim measured, inferred, or guess. Done when step 6 is sent.

Run this only in the main thread. A subagent never starts it.

## Steps

1. **Triage.** Say `deep` when any of these holds, else `light` and answer directly:
   - the answer depends on trade-offs between options
   - the cause is unknown across more than 2 files
   - the choice is costly to reverse
   - your first draft rests on guesses

   `quick` from the user means `light`. Done when one line names the verdict and the signal.
2. **Plan.** List the questions to answer, the paths or sources for each, and when each is answered. Done when it fits 8 lines.
3. **Worker.** Start a worker through `../delegate/SKILL.md` on the work row that `../quoc-studio/models.md` names for `deep-question` (`sonnet` for Anthropic in `budget` and `cheap`). It gathers and never concludes. It writes a report file with one row per question: answer, evidence as `file:line`, status measured, inferred, or unknown. Limits: 30 tool calls and 500 words, both rounded down from the 75th percentile. Done when the report path exists and every row has a status.
4. **Coverage.** Compare the report with the plan. For each gap, resume the same worker once with the list of gaps. Mark what stays open as unknown. Done when every question is answered or unknown.
5. **Advisor.** Start a read-only advisor on the review row named there (the Opus rule in `../quoc-studio/models.md` picks which), using the Advisor rules in `../escalate/SKILL.md`. Give the question, the plan, the report path, and the constraints. Give no hypothesis of your own. The advisor may open up to 5 files to check claims and answers in 350 words: recommendation, why, what would change it, what is missing. If something is missing, resume the worker once, then the same advisor once. Done when it names a recommendation.
6. **Answer.** Follow the advisor. Where you disagree, say so with evidence. Write it by `../write-for-human/SKILL.md`. Done when each claim carries its label.

## Cache and cost

With Anthropic models a cache read costs a tenth of a fresh input token or less, so reuse beats a new agent. Other vendors charge differently.

- Keep one worker and one advisor per topic. Continue them with the harness's continue tool (`SendMessage` in Claude Code) for follow-ups on the same topic, at most 4 resumes each.
- Resume only while the agent's context is under 150k tokens and the cache lifetime has not passed (5 minutes by default, 1 hour when the harness uses the long setting). Otherwise start a fresh agent and give it the earlier report path.
- Brief with fixed text first, the question last. Pass paths, never file contents.
- One deep run per question. Do not re-run it to double check.

## Limits

Measured over 943 subagent runs in 30 days: median 12 tool calls, 75th percentile 32; median final report 272 words, 75th percentile 512; median peak context 58k tokens, 90th percentile 176k. The worker limits above are rounded down from the 75th percentile. The advisor limit sits between the median and the 75th percentile, because its four labelled parts need room: in a real run it wrote 333 words against a first limit of 250. Re-measure with `measure.py` in this folder when the defaults feel wrong.
