# Cross-OS apps

- Prefer code that works on every OS when the user experience stays the same. Keep OS-specific code in one small module.
- Run the real test on the current machine's OS. WSL counts as Windows.

## All platforms together

For a project with more than one **platform**: an OS or device type the code already builds for (Windows, macOS, Linux, Android, iOS, web), shown by a build target, a platform folder, or a release artifact.

1. **Build for all.** List the platforms the change covers in the plan. A new or changed feature covers all of them in the same PR, with the UI each device type needs. A fix covers the platforms that share the fixed code. A docs-only change covers none. Compile or type-check every platform the tools here can. Leave one out only when it lacks the capability or the owner agrees. Done when each covered platform has the code or a `not built` row.
2. **Record what is not tested.** Give each covered platform one state. `run`: it has the code and a machine, device, or emulator on hand can run it (WSL also runs Windows, and a web build runs anywhere); put it in the test brief. `untested`: it has the code but nothing on hand can run it. `not built`: left out in step 1. The last two each get a row. Before the real test, add the rows to the project's `docs/agents/untested-platforms.md`, in the same PR, and name them in the PR's Caveats. While another covered platform gets a `PASS`, an `untested` row needs no `try-first.md` attempts and no owner request. Done when each covered platform has one state.

   | Platform | Change | After version | Status | How to test |
   |---|---|---|---|---|
   | Android | Dark mode switch (settings) | v1.4.0 | untested: no device or emulator | Turn it on, restart: the app is still dark |
   | iOS | Dark mode switch (settings) | v1.4.0 | not built: <reason> | Same |

   `After version` is the last release before the change (tag, else version file, else base commit). Give each change a unique name. A build contains the change when its commit contains the row and the status is not `not built`: `git grep -F "<change>" <commit or tag> -- docs/agents/untested-platforms.md`. Once a `not built` platform gets the code, run it and delete the row, or, if nothing on hand can run it, set it to `untested` with a new `After version`.
3. **Gate.** The verdict names each platform it ran on. A covered platform with neither a run nor a row for this change is a review `blocker`. A row is never a `PASS` and does not replace the one the current machine must give. If no covered platform can run here, follow Verify and ship in `../quoc-studio/workflow.md`.
4. **Clear rows.** Read the file at task start. When a real test runs on a platform with `untested` or `failed` rows, the tester also runs those rows on that build, and the verdict lists each. Passed: delete the row in that PR. Failed: set `failed at <commit> (PR <number>): <what>` and tell the owner; it blocks this PR only if this PR caused it. Otherwise delete a row only in the PR that removes its feature or drops its platform.
5. **Release together.** Ship every platform from one commit and one version, never one ahead. The release question to the owner lists every open row. Done when the owner has seen them and answered.

## No display

| Tier | Linux server | Mac without a GUI login | Result |
|---|---|---|---|
| 1 | Xvfb with `tauri-driver` or Playwright, plus screenshots | Log in with auto-login or Screen Sharing, then use `screencapture` | Real test |
| 2 | Run the parts without a UI on realistic fake data | Same | Best-effort PR |
| 3 | Nothing runs | Same | Best-effort PR |

## Windows from WSL

- Call `/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe`, because Windows tools are not on PATH.
- Build in a copy on the Windows disk, such as `C:\dev\<repo>`, never from `\\wsl$`.
- Install missing toolchains with `winget`.
- Build only a debug build of the changed app, then launch it and collect logs and a screenshot.
