# Cross-OS apps

- Prefer code that works on every OS when the user experience stays the same. Keep OS-specific code in one small module.
- Run the real test on the current machine's OS. WSL counts as Windows.

## All platforms together

For a project with more than one **platform**: an OS or device type the code already builds for (Windows, macOS, Linux, Android, iOS, web), shown by a build target, a platform folder, or a release artifact.

1. **Build for all.** List the platforms in the plan. A new or changed feature covers all of them in the same PR, with the UI each device type needs. Compile or type-check every platform the tools here can. Leave one out only when it lacks the capability or the owner agrees. A fix for one platform's own bug covers that platform only. Done when each platform has the code or a `not built` row.
2. **Record what is not tested.** Before the real test, add one row per platform it will not run on to the project's `docs/agents/untested-platforms.md`, in the same PR, and copy the rows to the PR's Caveats. Done when each platform is in the test brief or has a row.

   | Platform | Change | After version | Status | How to test |
   |---|---|---|---|---|
   | Android | Dark mode switch (settings) | v1.4.0 | untested | Turn it on, restart: the app is still dark |
   | iOS | Dark mode switch (settings) | v1.4.0 | not built: <reason> | Same |

   `After version` is the last release before the change (tag, else version file, else base commit). Give each change a unique name. A build contains the change when its commit contains the row: `git grep -F "<change>" <commit or tag> -- docs/agents/untested-platforms.md`.
3. **Gate.** The verdict names each platform it ran on. A platform with neither a run nor a row is a review `blocker`. A row is never a `PASS` and does not replace the one the current machine must give. If no platform of the change can run here, follow Verify and ship in `../quoc-studio/workflow.md`.
4. **Clear rows.** Read the file at task start. When a real test runs on a platform with open rows, the tester also runs those rows on that build, and the verdict lists each. Passed: delete the row in that PR. Failed: set `failed at <commit>: <what>` and tell the owner; it blocks this PR only if this PR caused it. Nothing else clears a row.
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
