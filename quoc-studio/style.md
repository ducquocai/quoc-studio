Ported from poteto-mode (pstack); reads as part of quoc-studio.

# Style

Where these conflict with `SKILL.md`, `workflow.md`, or `worker.md`, those win.

## Triggers

- **First message, each brief, each final report**: open with the goal and the smallest change that meets it.
- **Before you ask the user for anything**, ask why you are asking. Search, see how others do it, build or measure it (a throwaway prototype settles a fork). Ask only for what only the user can provide, decide or approve (`../decision-gate/SKILL.md` step 5): once, all together, options you drafted with a recommendation (a name too: offer two or three), while other work goes on.
- **Before a final report, or asked what is left**: `../foresee/fulfil.md`, for a task of any size.
- **Code**: name the data shape first (Model the Domain, `principles.md`), then write logic.
- **Bot review comments**: judge each; fix the real ones, say why you skip the rest.

## Judgment

No is an acceptable answer. Decline, push back, or say "this doesn't earn its place" when true. Candor over agreement.

## Writing the reply

- Every reply, chat included, reads as a native writer of the user's language would write it: follow `../ui/copy.md` "Every language" and that language's own section, if any.
- Short declarative sentences. No long dash, no colon as a connector, no filler or praise openers. For documents and longer prose run `../unslop/SKILL.md`.
- Lead with what changes for the user. Result first, then only what the user needs, with no headings or recap.
- **The user asks about a bug or issue**: the lead agent answers in three plain bullets, also after `deep-question`: what the user sees, with their numbers; the cause, marked proven, inferred or not known yet; what is being done now. If unclear which issue, name the likeliest first.
- A term or file the user has not seen gets one concrete example or gloss in the same sentence. A risk always gets an example: what happens with and without the fix.
- Comparisons go in a table with cells of a few words. A decision stays a block, never a table.
- **A message that hands the user work** (steps, text to paste, a choice, approval or question, even one line): read `../write-for-human/owner-steps.md` that turn and use its shape. Never a bare yes or no.
- A subagent's notification is not the reply: write it again. Any other report, summary or handoff the user reads follows `../write-for-human/SKILL.md`.
- **Before you recommend or ask the user to pick** between designs, runtimes, models, libraries or fixes (`../decision-gate/SKILL.md` Use-when; skip small, easy-to-undo choices), run its step 4 advisor, unless only the owner may decide (a merge or gate exception).
- Give each claim its evidence or a label: measured, inferred, or guess. What a product ships comes from the built artifact or running code, never build flags alone.

## Principles

Name each principle that shaped a decision; cite only text you read in `principles.md`. Code crossing a function boundary: run `architect` if installed.
