---
name: ui-anti-flicker
description: Use after a large UI task, and when someone reports a flash, a jump, a button that pops in late, or a part of the page that blinks on a page change.
---

# UI anti-flicker

Flicker is a frame the user sees for a moment and then loses. A model watching video finds it slowly and at high cost. A script finds it from frames and costs almost nothing.

Output shape: one line per transition (`pass` or `FAIL`), plus one contact sheet image for each failing transition.

## Steps

1. **List the transitions** a user can trigger on the touched screens: each nav link, route change, anchor link, tab, theme or language switch, dialog open and close, and the load of every screen that fetches data. Done when each one is a `--step`.
2. **Run the check** from the project folder, with the app running (a production build for the final run):
   `node <skill folder>/flicker.mjs --url <page> --step "click:<selector>" --step "wait:800" --out flicker`
   Steps are `click:`, `hover:`, `goto:`, `wait:`, `scroll:`, `scrollslow:` (small steps, like a finger), `press:` (`press:Tab` walks focus). Add `--ignore "<selector>"` for something that loops on purpose, such as a demo carousel. It keeps recording 2.5 s after the screen is still (`--watch <ms>`, `0` to stop) so a late pop-in is caught. `--late note` prints late changes without failing, for a declared skeleton that is replaced by content. Run again with `--scheme dark` for the dark theme, and with `--slow` (slow network, CPU 4x slower) to see what a phone sees. It needs `playwright-core` and `sharp`. Install both in a scratch folder (`npm i playwright-core sharp`) and run the script from there, so the project gets no new dependency. It tries `CHROMIUM_EXECUTABLE_PATH`, then Chrome, Edge, then Playwright's own Chromium. Any Chromium-based browser works. Exit codes: 0 pass, 1 flicker found, 2 usage or runtime error (bad flag, unknown step, no browser). Done when it has printed a line for the page load and every step.
3. **Read the result.** A `pass` line needs nothing more. Open only the contact sheet a `FAIL` names. Find the cause in `findings.md` (flash, blank frame, part that returns, short state, late change, layout shift). Done when every `FAIL` has a cause.
4. **Fix the cause**, then run again until the exit code is 0. Exit code 2 means the check did not run: fix the command, do not count it as a pass.
5. **Report** by filling the `Flicker:` line of the `ui` report block (its format is in `../ui/SKILL.md`, step 7), with the transitions recorded and the frames flagged.

## Cost

The script costs a few hundred tokens a run. Do not use repeated screenshots (they miss short flashes) or video a model watches (highest cost, only for native apps, see `ui/testing.md` Flicker). Limits are in `findings.md`.
