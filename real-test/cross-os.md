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
2. **Record what is not tested.** Give each covered target one state. `run`: it has the code and a machine, device, or emulator on hand can run it (WSL also runs Windows, and a web build runs anywhere); put it in the test brief. A run counts only for the architecture and GPU backend it used. `untested`: it has the code but nothing on hand can run it. `not built`: left out in step 1. The last two each get a row; targets with the same status and test share one. Before the real test, add the rows to the project's `docs/agents/untested-platforms.md` (an older table gets the CPU and GPU columns), in the same PR, and name them in the PR's Caveats. While another covered target gets a `PASS`, an `untested` row needs no `try-first.md` attempts, and the merge does not wait for the owner. Done when each covered target has one state.

   **Test script.** When a row's test needs more than one command, write it as one script, committed in the project (its `scripts/` or test folder), and let **How to test** be the one command that runs it.
   - One file for all targets, in a language each of them already runs, such as the project's own toolchain or Python. The owner then runs the same code that ran here.
   - It builds what it needs, makes its own inputs in a fresh temp folder, uses a free port, touches nothing outside that folder and the build output, and checks absolute paths. It prints one line per check, then `PASS`, or `FAIL <what>` with a non-zero exit.
   - A protection is checked on both sides: the allowed action works, and each blocked one fails.
   - A blocked action must target something only that protection blocks. For each target, look up what the OS already denies such a process: a Windows AppContainer cannot reach `127.0.0.1` even when the network is allowed, so its network test uses an address off the machine. In the same run, first show that the action succeeds outside the protection; if it does not, that check prints `FAIL`, never `PASS`.
   - `--without` runs the same checks with the feature or protection taken away and must print `FAIL` for each check it guards. This switch lives in the script, which starts the unprotected action itself, never in the app.
   - Before the real test, run it here both ways on the committed head and write the result in Status: `tried on <target>: PASS, FAIL without it`. Where nothing here can run a part, such as Metal: `not tried: <part, reason>`.

   Only what a person must judge by eye stays as manual actions, tried here the same way. Done when each `untested` row has a one-command script or manual actions, with its try result.

   | Platform | CPU | GPU | Change | After version | Status | How to test |
   |---|---|---|---|---|---|---|
   | macOS | arm64 | Metal | Photo upscaling | v1.4.0 | untested: no Mac; not tried: the Metal part, no Metal here | `python3 scripts/test-upscale.py` |
   | Linux | arm64 | any | Dark mode switch (settings) | v1.4.0 | untested: no arm64 machine; tried on Linux x64: PASS, FAIL without it | Turn it on, restart: the app is still dark |
   | Web | any | any | Tray icon | v1.4.0 | not built: browsers have no tray API (MDN) | n/a |

   `After version` is the last release before the change (tag, else version file, else base commit). Give each change a unique name. A build contains the change when its commit contains the row and the status is not `not built`: `git grep -F "<change>" <commit or tag> -- docs/agents/untested-platforms.md`. Once a `not built` target gets the code, test it and delete the row when it passes, or, if nothing on hand can run it, set it to `untested` with a new `After version`.
3. **Gate.** The verdict names each target it ran on, with CPU and GPU. A covered target with neither a run nor a row for this change is a review `blocker`, and so is a `not built` row without a step 1 reason. A row is never a `PASS` and does not replace the one the current machine must give. If no covered target can run here, follow Verify and ship in `../quoc-studio/workflow.md`.
4. **Clear rows.** Read the file at task start. When a real test runs on a target with `untested` or `failed` rows, the tester also runs those rows on that build, and the verdict lists each. Passed: delete the row in that PR, or only the tested target when the row covers more. Failed: set `failed at <commit> (PR <number>): <what>` and tell the owner; it blocks this PR only if this PR caused it. The owner's own test result clears or fails a row the same way, in the next PR, but is never a `PASS`. Otherwise delete a row only in the PR that removes its feature or drops its target.
5. **Hand over the tests.** After the merge (or the `ready` or best-effort PR), the final message asks the owner to test the `untested` rows of this change, in the shape of `../write-for-human/owner-steps.md`: one numbered step per machine, covering every row that machine can run. This is the one exception to that file's limits of 5 steps and one action per step. **Where** names the machine (OS, CPU, GPU). The step holds the build to get (a link or one command), then the rows' commands or manual actions, copied unchanged, then **Done when**: the script prints `PASS`. Say which parts were not tried. List `not built` targets with their reasons in Caveats. Done when a step covers every `untested` row of this change.
6. **Release together.** Ship every target from one commit and one version, never one ahead. The release question to the owner lists every row left in the file. Done when the owner has seen them and answered.

## Fastest path on each machine

For work that creates or changes a model inference engine, and for any native or ML build that users install, download or call (app, library, runtime), even for one OS.

1. **Serving plan, before any other step.** Write into the plan where it is served, a server or edge devices (users' own machines), then each target's OS, CPU architecture, CPU extensions and GPU, with its dispatch and fallback. If the repo and request do not say, ask the owner; do not assume.
2. **Dispatch.** Edge, the usual case: by default the installed build picks the fastest path each machine's CPU and GPU support. Reuse the project's runtime dispatch (several CPU modules or GPU backends, chosen at run time); with none, use the runtime's own. Machines with only a baseline CPU or no GPU still work. A build tuned to the build machine (`-march=native`, `target-cpu=native`) or pinned to one instruction set where a target has faster ones is for measurement, never shipped to edge. A server with one known hardware set may be built for that set.
3. **Prove it on the built artifact**, not on build flags: list the bundled modules or kernels for each target, run it, and record which one loaded. On edge, force the baseline path once, or run on a baseline machine. A path nothing here can run gets an `untested` row.
4. **Release check.** The release step reads each target's built artifact and fails when an expected module or kernel is missing. See it fail with one removed.
5. **Results.** Compare each runnable path's output with the baseline's. A change in output or a quality score is reported to the owner, with numbers, before it ships.

Done when the plan has the serving table, and each target has its bundled list, the path that ran or its `untested` row, and the release check. Work that ships nothing yet stops after step 1 plus the dispatch design.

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
