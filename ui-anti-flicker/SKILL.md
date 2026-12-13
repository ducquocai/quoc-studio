---
name: ui-anti-flicker
description: Use after a large UI task before calling it done, and when someone reports a flash, a jump, or a part of the page that blinks on a page change. Finds web flicker from screen frames, no video.
---

# UI anti-flicker

Flicker is a frame the user sees for a moment and then loses. A model watching video finds it slowly and at high cost. A script finds it from frames and costs almost nothing.

Output shape: one line per transition (`pass` or `FAIL`), plus one contact sheet image for each failing transition.

## Steps

1. **List the transitions** a user can trigger on the touched screens: each nav link, route change, anchor link, tab, theme or language switch, dialog open and close, and the load of every screen that fetches data. Done when each one is a `--step`.
2. **Run the check** from the project folder, with the app running (a production build for the final run):
   `node <skill folder>/flicker.mjs --url <page> --step "click:<selector>" --step "wait:800" --out flicker`
   Steps are `click:`, `goto:`, `wait:`, `scroll:`, `press:`. Add `--ignore "<selector>"` for something that loops on purpose, such as a demo carousel. It needs `playwright-core` (or the project's browser helper) and `sharp`, and uses `CHROMIUM_EXECUTABLE_PATH` when set. Done when it has printed a line for the page load and every step.
3. **Read the result.** A `pass` line needs nothing more. Open only the contact sheet a `FAIL` names; it is already small. Done when every `FAIL` has a cause.
4. **Fix the cause**, then run again until the exit code is 0.
5. **Report** one line for the `ui` report block: `Flicker: <n> transitions, <n> flagged, <n> fixed`.

## What each finding usually means

| Finding | Usual cause | Fix |
|---|---|---|
| A part changes and comes back | Server and browser start in different states (signed-out then signed-in, loading then error), or a layout remounts on each route | Render the final state first, or a placeholder of the same size. Keep shared chrome in one layout that does not remount |
| Blank frame | White page or missing background while a route or font loads | Set the background on the root, keep the old page until the new one is ready |
| Flash (A, B, back to A) | A state set and then undone, such as a banner or menu that closes itself | Decide the state before the first paint |
| Short state | An in-between state shown for under 200 ms | Remove it or make it a declared loading state that lasts long enough to read |
| Layout shift | Content or an image with no reserved size | Reserve the size, as the `ui` Stability rules say |

## Cost and limits

| Method | Cost | Catches |
|---|---|---|
| This script (screencast frames, compared in code) | A few hundred tokens a run | Flashes, blanks, parts that return, layout shift |
| Repeated screenshots | Cheap, but about 8 frames a second | Misses short flashes. Do not use |
| Video that a model watches | Highest | Only for native apps, where no screencast exists: use `ui/testing.md` Flicker |

- A change in a screen area that happens once is not flagged. Hover and focus states are not exercised unless you add a step.
- A page that runs its own looping motion needs `--ignore`, or its loop reads as flicker.
- The script judges frames from the headless browser. Confirm a fix by eye on the real device only when the finding was about speed.
