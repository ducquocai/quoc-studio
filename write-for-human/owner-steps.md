# A message that asks the user to act

Use it when a message hands the user work: steps to run, text to paste, a choice to make. It governs the steps in a final message too. A report that asks for action keeps `report.md` for the rest and uses this file for the steps. The user reads only this message and will not scroll up. Write the labels in the user's language.

## Rules

1. **Open with the result, then the user's work.** Line one is the result and its state (the goal in `../quoc-studio/style.md`). The next heading counts the user's work ("Việc của bạn: 3 bước", "Your part: 3 steps"). What you did and what you do next come after, in short sections of their own.
2. **One step, one place, one action, at most 5 steps.** Each step has:
   - **Where**: terminal, the name of a web page, or an app.
   - The command or the click path. A command sits in its own code block, one line.
   - **Done when**: the result the user can see.
   - **If it fails**: one line, when the step has failed before in this task or a failure is a known outcome.
3. **Long or fragile commands become scripts.** A command over 80 characters, with several lines, or with nested quotes breaks when copied. Put it in a script you ran against a test, and the step runs `bash <absolute path>`. More than 5 steps means folding the repeated ones into a script.
4. **Stand alone.** Never write "as above", "the earlier command", or "như trên". Repeat the command.
5. **Show prompts.** A command that waits for input prints a line saying what to type, and the step says what that is. A hidden secret prompt says that the text will not show.
6. **Run what you can run.** `../quoc-studio/style.md` already bans handing over a check you could run. If a step stays with the user, say why in one clause: a policy blocks you, or only the user's account can do it.
7. **A decision is not a step.** Give it its own heading after the steps, with no place label and no count. It follows `../decision-gate/SKILL.md` step 5: at most 3 options, each with result, cost and risk, then your recommendation. End with the one word the user can answer with.
8. **Close with up to two lists**, at most 3 lines each: what you do after the user finishes, and what else waits for the user to decide. Drop an empty list. The decision in rule 7 is not repeated in the list.
9. **Send only the message.** Do not add a rule-by-rule note or a recap of this file after it.

## Labels

Use the user's language for every label, never a mix.

| English | Vietnamese |
|---|---|
| Your part: N steps | Việc của bạn: N bước |
| Where | Nơi làm |
| Done when | Xong khi |
| If it fails | Nếu lỗi |
| Your decision | Việc bạn quyết |
| Done by me | Mình đã làm |
| I do next, after you finish | Mình làm tiếp khi bạn xong |
| Waiting for your decision | Chờ bạn quyết |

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

## Waiting for your decision
- <one line>
```
