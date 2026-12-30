---
name: real-test
description: Prove a change works by running the artifact the user actually runs, with a fresh tester and grader. Use before calling any change done, before opening or merging a PR, and for docs, skills, and config changes.
---

# Real test

## Terms

- **Real test**: run the changed app or process on the user's own machine, using the artifact the user actually runs. For skills and config, load the same files the agent or app loads. If they link to the main checkout, point the agent or app at the branch copy first. For docs, read the changed text where the user sees it, such as rendered Markdown.

## Steps

1. Write the acceptance checks. When the request has none, use the stated outcome. A check must be able to fail: run it on the baseline and see it fail, or show its input is not empty. A check with nothing to check (no assertions, an empty list) never gives `PASS`.
2. A fresh agent that did not write the change runs the real test. For a small change (`workflow.md`), one fresh verifier runs the artifact and judges it against the checks, skipping step 4; its verdict follows step 5. A risky change (`workflow.md` Scale to risk) or a larger one always uses a tester plus a second fresh grader, never one verifier. Use `delegate`; the author never tests or grades. Without it, best-effort.
   A single verifier uses the grade role in `../quoc-studio/models.md`.
   A repo whose product takes special steps to drive (app, device, login) keeps them as a skill or script in that repo; when missing, the first real test writes it.
3. Protect the user's real state. When the artifact under test reads or writes the user's credentials, config, or data, run it with `HOME` and every config and data path pointed at a fresh temp directory of fake data, and check before it starts that only fake data is visible. This covers the artifact, not the tester's own agent login. For the user's own config or skills, load them as Terms say, preferably in a build or temp `HOME`. If real files must change, back up and change only those under test, and restore them even when the test fails. If another session uses them, do not; the result is best-effort and the brief says so.
   Every tester brief says: never delete recursively on Windows, including `/mnt/<drive>`. Use a fresh folder per run and delete nothing; ask the owner about an unavoidable delete.
4. For a larger or risky change, a second fresh agent grades the result against the checks.
5. The grader's verdict starts with `PASS <tested head SHA>` or `FAIL <tested head SHA>`, then the evidence: commands, output, logs, and a screenshot for UI changes. The SHA is the committed head built; uncommitted is `FAIL`. A UI change's `PASS` must say it opened the PR's screenshots, plus the clip for a transition (`ui/testing.md` Evidence), and they match; none is `FAIL`. Post it unedited.
6. A verdict covers the SHA it names, plus later commits that only address review findings without changing behavior the test exercised (the new `REVIEW` says so), or only edit rows in `docs/agents/untested-platforms.md`. Any other commit needs a rerun, by giving the tester and grader the delta under the `delegate` resume limit and rerunning only the checks it touches.

Done when a `PASS` or `FAIL` verdict covering the current head is posted. Every change, even one line, gets one.

## When no real test can run

Agents, not the owner, run every real test. Before asking the owner for a hand test or written exception, try 3 different routes ([try-first.md](./try-first.md)). Until a check runs, say what was tested, what was not, and how to test the rest; the result is best-effort, not `PASS`.

For an app on several platforms (OS, CPU, GPU, mobile), or a machine with no display, read `cross-os.md`. Visible change: use the `ui` skill; the reviewer checks its step 7 block is in the PR body.
