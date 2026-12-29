# Cross-OS apps

- Prefer code that works on every OS when the user experience stays the same. Keep OS-specific code in one small module.
- Run the real test on the current machine's OS. WSL counts as Windows.

## All platforms together

For a project with more than one **target**: a platform the code already builds for or says it supports (Windows, macOS, Linux, Android, iOS, web), with each CPU architecture (x64, arm64) and, where the change touches GPU code, each GPU backend (CUDA, Metal, Vulkan) supported there. Build targets, platform folders, release artifacts, and the docs show them.

1. **Build for all, now.** List the targets the change covers in the plan. A new or changed feature covers all of them in the same PR, with the UI each device type needs. A fix covers the targets that share the fixed code. A docs-only change covers none.
   - Write the platform-specific part too (sandbox, permissions, tray, installer, GPU kernel) and wire it to the control the user uses. A stub, a `todo`, a hidden control, an "unsupported here" message, or a silent CPU fallback is a missing part: build it.
   - Leave a target out only when it cannot have the feature (name the missing API or hardware and the source) or the owner agrees. Hard, slow, or no machine to test on is no reason.
   - Keep every security gate. Where a protection such as a sandbox is missing or fails to start, the feature refuses to run. A feature that relies on a protection no real test has proven on that target ships switched off there, and its row says how a test build turns it on.
   - Read the code of each target nothing here can run beside the one that runs, line by line: working folder, inputs, outputs, exit codes, errors, cleanup. Fix each difference the user would notice, and name the ones you keep in the PR body. A known bug in this change's code is fixed now, never left in Caveats.
   - Compile or type-check every target the tools here can, installing missing toolchains.

   Done when each covered target has the wired code or a `not built` row with its reason.
2. **Record what is not tested.** Give each covered target one state. `run`: it has the code and a machine, device, or emulator on hand can run it (WSL also runs Windows, and a web build runs anywhere); put it in the test brief. A run counts only for the architecture and GPU backend it used. `untested`: it has the code but nothing on hand can run it. `not built`: left out in step 1. The last two each get a row; targets with the same status and test share one. Before the real test, add the rows to the project's `docs/agents/untested-platforms.md` (an older table gets the CPU and GPU columns), in the same PR, and name them in the PR's Caveats. While another covered target gets a `PASS`, an `untested` row needs no `try-first.md` attempts, and the merge does not wait for the owner. Before the real test, run each row's **How to test** on a target here, from the folder it names, in a throwaway copy: it passes with the change and fails with the feature or protection taken away. Write the result in the row's Status: `tried on <target>: passes, fails without it`, or `not tried: <reason>`. Done when each covered target has one state and each `untested` row a try result.

   | Platform | CPU | GPU | Change | After version | Status | How to test |
   |---|---|---|---|---|---|---|
   | macOS | arm64 | Metal | Photo upscaling | v1.4.0 | untested: no Mac; not tried: needs Metal | Open a photo, press Upscale: it is sharp and the log says Metal |
   | Linux | arm64 | any | Dark mode switch (settings) | v1.4.0 | untested: no arm64 machine; tried on Linux x64: passes, fails without it | Turn it on, restart: the app is still dark |
   | Web | any | any | Tray icon | v1.4.0 | not built: browsers have no tray API (MDN) | n/a |

   `After version` is the last release before the change (tag, else version file, else base commit). Give each change a unique name. A build contains the change when its commit contains the row and the status is not `not built`: `git grep -F "<change>" <commit or tag> -- docs/agents/untested-platforms.md`. Once a `not built` target gets the code, test it and delete the row when it passes, or, if nothing on hand can run it, set it to `untested` with a new `After version`.
3. **Gate.** The verdict names each target it ran on, with CPU and GPU. A covered target with neither a run nor a row for this change is a review `blocker`, and so is a `not built` row without a step 1 reason. A row is never a `PASS` and does not replace the one the current machine must give. If no covered target can run here, follow Verify and ship in `../quoc-studio/workflow.md`.
4. **Clear rows.** Read the file at task start. When a real test runs on a target with `untested` or `failed` rows, the tester also runs those rows on that build, and the verdict lists each. Passed: delete the row in that PR, or only the tested target when the row covers more. Failed: set `failed at <commit> (PR <number>): <what>` and tell the owner; it blocks this PR only if this PR caused it. The owner's own test result clears or fails a row the same way, in the next PR, but is never a `PASS`. Otherwise delete a row only in the PR that removes its feature or drops its target.
5. **Hand over the tests.** After the merge (or the best-effort PR), the final message asks the owner to test the `untested` rows of this change, in the shape of `../write-for-human/owner-steps.md`: one numbered step per machine, even past its limit of 5, covering every row that machine can run. **Where** names the machine (OS, CPU, GPU). The step holds the build to get (a link or one command), then numbered actions, then **Done when** for each row. A test of a protection checks both sides: the allowed action works and the blocked one fails. Use each row's tried actions unchanged, and say which were not tried. List `not built` targets with their reasons in Caveats. Done when a step covers every `untested` row of this change.
6. **Release together.** Ship every target from one commit and one version, never one ahead. The release question to the owner lists every row left in the file. Done when the owner has seen them and answered.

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
