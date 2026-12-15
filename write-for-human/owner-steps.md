# A message that asks the user to act

Use it when a message hands the user work: steps to run, text to paste. It governs the steps in a final message too. A report that asks for action keeps `report.md` for the rest, and the steps are the one place where commands and absolute paths belong. A choice the user must make is a decision, not a step (rule 6). The user reads only this message and will not scroll up. Write the labels in the user's language, never a mix.

## Rules

1. **Open with the result, then the user's work.** Line one is the result and its state (the goal in `../quoc-studio/style.md`). The next heading counts the user's steps ("Việc của bạn: 3 bước", "Your part: 3 steps"). What you did comes after, in a short section of its own.
2. **One step, one place, one action, at most 5 steps.** Each step has:
   - **Where**: terminal, the name of a web page, or an app.
   - The command or the click path. A command sits in its own code block, one line.
   - **Done when**: the result the user can see.
   - **If it fails**: one line, when the step has failed before in this task or a failure is a known outcome.

   A step left to the user says why in one clause: a policy blocks you, or only the user's account can do it. Fold repeated steps into a script.
3. **Long or fragile commands become scripts.** A command over 80 characters, with several lines, or with nested quotes breaks when copied. Put it in a script you ran against a test, and the step runs `bash <absolute path>`.
4. **Stand alone.** Never write "as above", "the earlier command", or "như trên". Repeat the command.
5. **Show prompts.** A command that waits for input prints a line saying what to type, and the step says what that is. A hidden secret prompt says that the text will not show.
6. **A decision is not a step.** Give every decision, in one batch, its own heading after the steps, with no place label and no count. It follows `../decision-gate/SKILL.md` step 5: at most 3 options, each with result, cost and risk, then your recommendation. End with the one word the user can answer with.
7. **Close, then stop.** After the decision and the short "done by me" section: what you do after the user finishes (at most 3 lines, dropped if empty), then the `Caveats` line from `../quoc-studio/SKILL.md`. Nothing follows: no rule-by-rule note, no recap.

## Labels

| English | Vietnamese |
|---|---|
| Your part: N steps | Việc của bạn: N bước |
| Where | Nơi làm |
| Done when | Xong khi |
| If it fails | Nếu lỗi |
| Your decision | Việc bạn quyết |
| Done by me | Mình đã làm |
| I do next, after you finish | Mình làm tiếp khi bạn xong |
| Caveats | Caveats |

## Shape

```markdown
<one line: the result and its state>

## Your part: 2 steps

### Step 1. <what this achieves>
**Where:** terminal

<one-line command in a code block>

**Done when:** <what the user sees>
**If it fails:** <one line>

### Step 2. <what this achieves>
**Where:** <web page name>

<click path in one or two lines>

**Done when:** <what the user sees>

## Your decision
<options table, then your recommendation and the one word to answer>

## Done by me
- <one to three lines>

## I do next, after you finish
- <one line>

Caveats: <what was not measured or not done>
```
