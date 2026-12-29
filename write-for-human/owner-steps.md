# A message that asks the user to act

Use it when a message hands the user work: steps to run, text to paste, a choice, an approval or a question, even in a one-line reply. A reply that only asks one thing is just its decision block, plus Caveats if any. It does not cover a research report: that keeps `report.md` and its own structure. In a message, the steps are the one place where commands and absolute paths belong. The user reads the end of the message first and will not scroll up, so the user's part comes last. Write the labels in the user's language, never a mix.

## Order

1. One line: the result and its state (the goal, stated as its result, per `../quoc-studio/style.md`).
2. **Done by me**: what you did. At most 3 lines.
3. **I do next**: what you do now or after the user finishes. At most 3 lines, dropped if empty.
4. **Caveats**: one line, as `../quoc-studio/SKILL.md` asks. In this kind it comes before the user's part, so the user's part is last.
5. **Your part**: one section, the end of the message. Its steps come first, if any, then its decisions. With neither, the message does not need this kind: drop the section. Nothing follows: no rule-by-rule note, no recap.

## Rules for the user's part

1. **One step, one place, one action, at most 5 steps.** Each step has:
   - **Where**: terminal, the name of a web page, or an app.
   - The command or the click path. A command sits in its own code block, one line.
   - **Done when**: the result the user can see.
   - **If it fails**: one line, when the step has failed before in this task or a failure is a known outcome. If the fix is a command, put it in its own code block under that line.

   A step left to the user says why in one clause: a policy blocks you, or only the user's account can do it. Fold repeated steps into a script.
2. **Long or fragile commands become scripts.** A command over 80 characters, with several lines, or with nested quotes breaks when copied. Put it in a script you ran against a test, and the step runs `bash <absolute path>`.
3. **Stand alone.** Never write "as above", "the earlier command", or "như trên". Repeat the command.
4. **Show prompts.** A command that waits for input prints a line saying what to type, and the step says what that is. A hidden secret prompt says that the text will not show.
5. **A decision is not a step, and never a table.** Accepting or approving anything (a licence, a download, an install) is a decision, never a step: you run the command after the yes. A table with sentences in its cells wraps in a terminal and cannot be skimmed. Put every decision, in one batch, in the same Your part section, after the steps, with no place label and no count. With steps, put them under the `Your decision` sub-heading. With no steps, the decisions are the whole section: write no `0 steps` line and no empty steps heading. Write each decision as a short block: a bold line with its number and the question (at most 12 words), then the three explanation lines (one or two short sentences each, at most 30 words), then the options (at most 3). No block with options ships without all three: `What it is` (the change itself and what it does for the user, not only the tool that carries it, such as a pull request; every tool, product, licence and in-house name in plain words, and whether a yes checks or protects little), `How it is now` (the current way and its problem, with a number if one was measured, or `nothing yet` for something new) and `Why now` (the problem the change would solve and what waits on the answer; reasons against it are a con). An option is the letter, a bold name (`Yes` and `No` for an approval) and what happens if it is picked in at most 12 words, then a `Pros` line and a `Cons` line of at most 15 words each. Say each fact once: the option line holds no gain, cost or risk, and `Why now` does not repeat `How it is now`. Keeping the current way is one of the options, with its own pros and cons. Name the real con of every option, the recommended one too (cost, risk, or what is lost), and write `none found` instead of inventing one. A question that only needs a fact from the user, such as which account to use, has no options: it needs only `What it is` and `Why now`. A name or a wording is a choice, not a fact: draft the options. The recommended option comes first and its name ends with `(khuyên)` or `(recommended)`. Before writing a decision, run the advisor of `../decision-gate/SKILL.md` step 4, unless only the owner may decide it, such as a merge or a gate exception. The block follows step 5 for the form. A question sent through a question tool carries the same lines, because the user may see only that form. No answer line: the user replies with the number and letter. Number decisions from 1, separately from the steps, which are `Step N`.

## Labels

| English | Vietnamese |
|---|---|
| Done by me | Mình đã làm |
| I do next | Mình làm tiếp |
| Caveats | Lưu ý |
| Step | Bước |
| Your part | Việc của bạn |
| Where | Nơi làm |
| Done when | Xong khi |
| If it fails | Nếu lỗi |
| Your decision | Bạn cần quyết |
| What it is | Đây là gì |
| How it is now | Cách hiện tại |
| Why now | Sao cần lúc này |
| Yes, No | Đồng ý, Không |
| leads to | dẫn đến |
| Pros, Cons | Được, Mất |
| recommended | khuyên |

## Shape

```markdown
<one line: the result and its state>

## Done by me
- <one to three lines>

## I do next
- <one line>

Caveats: <what was not measured or not done>

## Your part

### Step 1. <what this achieves>
**Where:** terminal

<one-line command in a code block>

**Done when:** <what the user sees>
**If it fails:** <one line>

### Step 2. <what this achieves>
**Where:** <web page name>

<click path in one or two lines>

**Done when:** <what the user sees>

### Your decision
**1. <question, at most 12 words>**
What it is: <the change and what it does, each name in plain words>
How it is now: <the current way and its problem>
Why now: <the problem it would solve, and what waits on this>
- **a <Yes, or a name> (recommended)**: leads to <what happens>
  Pros: <what the user gains>
  Cons: <cost, risk, or what is lost>
- **b <No, or a name>**: leads to <what happens>
  Pros: <what the user gains>
  Cons: <cost, risk, or what is lost>
```
