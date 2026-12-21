# When a check looks impossible

Agents, not the owner, run every real test (a fresh tester as `SKILL.md` step 2 says, never the author grading), and the PR merges through the gate in `../quoc-studio/workflow.md`. A check that is slow, awkward, or needs a long build is not impossible; run it. The author or tester makes the check runnable with the steps below.

## Steps

1. **Try 3 ways.** Before asking the owner, try at least 3 genuinely different routes from the table below, each a different mechanism (input path, UI surface, build switch, OS API, fixture), never the same route retried. A test-only switch or build is off by default and never ships in a release; a fixture is throwaway; real user state follows `SKILL.md` step 3. Done when one route runs the check, or the attempts table holds 3 failed rows.
2. **Ask once.** Send the owner one message shaped by `../write-for-human/owner-steps.md`, with every such check of the task in it: what each check proves, its attempts table, then either a hand test (numbered actions, each with its expected result) or a request for a written exception on the PR. Done when the message is sent.
3. **Never wait while a route remains.** While the request is out, keep trying any safe automated route left untried, and keep doing work that does not depend on the answer; a route that runs the check replaces the request. A permission the owner gave for an action (such as clicking the MavosLing tray icon) holds for the rest of the task; use it without asking again. Done when the owner answered or a route ran the check.
4. **Use the answer.** The owner's hand-test results go to the grader as evidence; the author never grades. A written exception is valid only when the check cannot run at all, as Verify and ship in `../quoc-studio/workflow.md` says. The real test is never waived, and the PR says what was not tested.

Output: the attempts table, one row per try.

| Check | Route | What ran | Why it failed |
|---|---|---|---|

## Looks impossible, ways to try first

A new case is a new row.

| Looks impossible | Ways to try first |
|---|---|
| The test tool sends only synthetic input the app ignores | An OS input API (`SendInput` from PowerShell, `xdotool`, `ydotool`); a test-only build or env switch, off by default, that accepts the event or calls the same handler; another input path to the same action (CLI flag, IPC, menu, URL scheme) |
| The UI is outside the window (tray icon, OS notification, system dialog) | An OS automation API (Windows UI Automation from PowerShell, AT-SPI, AppleScript); a full-desktop screenshot and a click at its coordinates; a test-only switch that opens the same menu in the window; the app's log or state for the effect |
| Needs admin rights | A throwaway VM, container, or Windows Sandbox where the agent is admin; root inside WSL for Linux-side steps; a test-only setting that points the code at a user-writable path |
| Needs hardware (GPU, microphone, camera, hardware key) | Another machine on hand that has it; a virtual device (virtual audio cable, `v4l2loopback`, the Chrome DevTools virtual WebAuthn authenticator); recorded input files fed through the same code path |
| Needs a long build | Not impossible. Run it once as `../long-task/SKILL.md` says, share caches with `../build-speed/SKILL.md`, and build only the changed target in debug |
| No machine for that OS | The tiers in `cross-os.md` in this folder |
