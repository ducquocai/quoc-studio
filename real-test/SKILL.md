---
name: real-test
description: Prove a change works by running the artifact the user actually runs, with a fresh tester and grader. Use before calling any change done, before opening or merging a PR, and for docs, skills, and config changes.
---

# Real test

## Terms

- **Real test**: run the changed app or process on the user's own machine, using the artifact the user actually runs. For skills and config, load the same files the agent or app loads. If they link to the main checkout, point the agent or app at the branch copy first. For docs, read the changed text where the user sees it, such as rendered Markdown.

## Steps

1. Write the acceptance checks. When the request has none, use the stated outcome. A check must be able to fail: run it on the baseline and see it fail, or show its input is not empty. A check that passes because there is nothing to check (no assertions, an empty list) is vacuously true and proves nothing, so never give `PASS` on it.
2. A fresh agent that did not write the change runs the real test. For a small change as `workflow.md` defines it, one fresh verifier both runs the artifact and judges it against the checks, so step 4 is skipped; its verdict follows step 5. A risky change (the list in `workflow.md` Scale to risk) or a larger one always uses a tester plus a second fresh grader, never one verifier. Use the `delegate` skill; the author never tests or grades. Without a subagent tool, use a headless CLI as `delegate` describes; with neither, the result is best-effort.
   A single verifier uses the grade role in `../quoc-studio/models.md`.
3. Protect the user's real state. When the artifact under test reads or writes the user's credentials, config, or data, run it with `HOME` and every config and data path pointed at a fresh temp directory of fake data, and check before it starts that only fake data is visible. This covers the artifact, not the tester's own agent login. When the subject is the user's own config or skill files, load them as the Terms say, and prefer a build or a temp `HOME` run. If the test must change real files, back them up first, change only the ones under test, and restore them in a cleanup that runs even when the test fails. Do not do this while another session uses those files; otherwise the result is best-effort, and the brief says so.
4. For a larger or risky change, a second fresh agent grades the result against the acceptance checks.
5. The grader's verdict starts with `PASS <tested head SHA>` or `FAIL <tested head SHA>`, then the evidence: commands, output, logs, and a screenshot for UI changes. The SHA is the committed head built; an uncommitted run is `FAIL`. For a UI change the `PASS` also says it opened the PR's before and after screenshot links (`ui/testing.md` Evidence) and that they match the claims; no links is `FAIL`. Post it unedited.
6. A verdict covers the SHA it names, plus later commits that only address review findings without changing behavior the test exercised (the new `REVIEW` says so). Any other commit needs a rerun, by giving the tester and grader the delta under the `delegate` resume limit and rerunning only the checks it touches.

Done when a `PASS` or `FAIL` verdict covering the current head is posted.

Every change gets a real test by a fresh verifier before you call it done, with or without a PR. This covers docs, skills, config, and one-line changes.

## When no real test can run

Say what was tested, what was not, and how to test the rest. The result is best-effort, not `PASS`.

For a cross-OS app (Tauri, Electron, Flutter), or a machine with no display, read `cross-os.md` in this folder. For any change a user can see, also use the `ui` skill if installed.
