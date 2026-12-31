---
name: write-for-human
description: "Use when you write text a person reads or copies: report, message, summary, handoff, docs, README, RFC, PR body, commit message, or article, including finding what to write about. Not for UI strings."
---

# Write for human

A first draft serves the writer. Rewrite it for the reader before it ships. Output: the finished text, in the reader's language, paste-ready, after `../unslop/SKILL.md` has run on it. Done when step 5 passes.

Other skills own these parts.

| Part | Skill |
|---|---|
| AI tells, banned words, dashes | `../unslop/SKILL.md` |
| UI strings, word choice, and natural phrasing in any language | `../ui/copy.md` |
| Numbers in tables, report length | the "Markdown reports" rule in the global `AGENTS.md` |

## Steps

1. **Fix the reader.** Make a private note, never part of the reply: who reads it, what they do next (decide, act, forward, copy into a tool), where it lands, and the language. Chat replies use the user's language. Reports, markdown files, and other documents default to English unless the user asks for another language. In every language, chat included, follow `../ui/copy.md` "Every language" and that language's own section, if any. Done when it names an action.
2. **Lead with the point.** State what changed for the reader, or the answer, in the first one or two sentences. Done when someone who stops after those sentences knows the result and the next action.
3. **Cut to the size.** Pick the row in Kinds. Keep only what the reader needs to act. Leave out method and history until asked. Done when the text fits its row and every sentence changes a decision or an action.
4. **Make it concrete.** Report paths and commands follow the report rule. Done when none of these remain:
   - a placeholder such as `XX%`, `TBD`, or `<value>` where a real value is known
   - a relative path or a bare filename for a file the reader must open (write the absolute path in one piece, and say what the file is, which repo holds it, and what the reader does with it)
   - a command described in words instead of shown ready to paste
   - a term the reader never saw defined (one name per thing: unslop rule 11)
   - a number with no unit, scope, or date
5. **Cold read.** Start a fresh agent in `cheap` mode (`../quoc-studio/models.md`) with only the reader line and the text. It answers in at most 60 words: the point, the next action, and each line it reread or could not follow. Fix those lines, then rerun once. Start it as `../delegate/SKILL.md` says. Skip it for a chat answer or a message under 120 words, and reread against steps 2 to 4 yourself. Done when the restated point and action match yours.

## Kinds

Step 3 uses the row for the kind. Read the file it names first. A new kind is a new row.

| Kind | Read |
|---|---|
| Chat answer, message, status update, handoff, file the user opens | [kinds.md](kinds.md) |
| Report | [report.md](report.md) |
| Docs, RFC, README | [docs.md](docs.md) |
| PR body | [docs.md](docs.md), then `../quoc-studio/pr-body.md` |
| Commit message | [docs.md](docs.md) |
| A message that asks the user to act: steps to run, a choice, an approval, a question | [owner-steps.md](owner-steps.md) |
| Article, from ideas or raw material | [article.md](article.md) |

## When the user says it is too long

That is a failed step 3. Cut a third, keep the point, add no summary.

## Report

Return the text, plus the absolute path of any file you wrote.
