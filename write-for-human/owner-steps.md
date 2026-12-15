# A message that needs the user to act

Use it when the final message of a task, or any message, hands the user work: steps to run, text to paste, a choice to make. The user reads only this message and will not scroll up. Write the labels in the user's language.

## Rules

1. **The user's work comes first.** Open with a heading that counts it ("Việc của bạn: 3 bước", "Your part: 3 steps"). What you did and what you do next come after, in short sections of their own.
2. **One step, one place, one action.** Each step has:
   - **Where**: terminal, the name of a web page, or an app.
   - The command or the click path. A command sits in its own code block, one short line.
   - **Done when**: the result the user can see.
   - **If it fails**: one line, only when a failure is likely.
3. **Long or fragile commands become scripts.** A command that wraps, has several lines, or has nested quotes breaks when copied. Put it in a script you ran against a test, and the step runs `bash <absolute path>`.
4. **Stand alone.** Never write "as above", "the earlier command", or "như trên". Repeat the command.
5. **Show prompts.** A command that waits for input prints a line saying what to type, and the step says what that is. A hidden secret prompt says that the text will not show.
6. **Never give a step you can run yourself.** If you cannot, say why in one clause: a policy blocks it, or only the user's account can do it.
7. **A decision is a table with your recommendation first.** The user answers with one word.
8. **Close with two short lists** of at most 3 lines each: what you do after the user finishes, and what waits for the user to decide.

## Shape

```markdown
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

## I do next, after you finish
- <one line>

## Waiting for your decision
- <one line>
```
