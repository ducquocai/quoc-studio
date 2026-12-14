# Flicker findings and limits

Side file of `SKILL.md`.

## What each finding usually means

| Finding | Usual cause | Fix |
|---|---|---|
| A part changes and comes back | Server and browser start in different states (signed-out then signed-in, loading then error), or a layout remounts on each route | Render the final state first, or a placeholder of the same size. Keep shared chrome in one layout that does not remount |
| Blank frame | White page or missing background while a route or font loads | Set the background on the root, keep the old page until the new one is ready |
| Flash (A, B, back to A) | A state set and then undone, such as a banner or menu that closes itself | Decide the state before the first paint |
| Short state | An in-between state shown for under 200 ms | Remove it or make it a declared loading state that lasts long enough to read |
| Late change (a button, banner or label appears or swaps after the screen looked ready) | Content that depends on the session, a fetch or a country lookup is rendered only after it answers | Render the slot from the first paint: same-size placeholder, or the final state when it is known. Keep the answer in a store shared by every page so the next page starts with it |
| Layout shift | Content or an image with no reserved size | Reserve the size, as the `ui` Stability rules say |

## Cost and limits

| Method | Cost | Catches |
|---|---|---|
| This script (screencast frames, compared in code) | A few hundred tokens a run | Flashes, blanks, parts that return, layout shift |
| Repeated screenshots | Cheap, but about 8 frames a second | Misses short flashes. Do not use |
| Video that a model watches | Highest | Only for native apps, where no screencast exists: use `ui/testing.md` Flicker |

- A change that happens once, within a second of your action or inside a run of quick steps, is the answer or an animation and is not flagged. The same change after the screen has been still for 500 ms is a late change and is flagged. Hover and focus states are not exercised unless you add a step.
- A transition now takes about 2.5 s longer because of `--watch`.
- A page that runs its own looping motion needs `--ignore`, or its loop reads as flicker.
- The script judges frames from the headless browser. Confirm a fix by eye on the real device only when the finding was about speed.

## Covered by a flag or a step

| Case | How |
|---|---|
| Hover, focus, pressed | Steps `hover:<selector>` and `press:Tab` |
| Font swap | Reported as `font swap after the first paint` |
| Dark or light theme flash on load | `--scheme dark` (and the default light). A blank first frame of the other theme is reported as `theme flash` |
| Slow network or slow device | `--slow`. Parts that paint in pieces show as late changes |
| Scroll-linked effects | `scrollslow:<y>` |
| Motion in an iframe, canvas or video | Reported with the hint to add `--ignore` when it moves on purpose |

## Not covered yet

Add a row to the table above when one of these turns up in a real bug.

| Case | Why the script misses it |
|---|---|
| Two colors with the same brightness | Frames are compared in grey. A red to blue change at equal brightness is invisible |
| A cause inside an iframe, canvas or video | The screencast sees pixels, not the code that moved them |
| Hover that needs real pointer paths | `hover:` jumps the pointer to the element, it does not move through other elements first |
| Flicker only on a real phone GPU | The check runs in a desktop browser with throttling, not on the device |

## Known noise

A step that clicks a link far down the page scrolls first, so the contact sheet can show another part of the same page for a moment. That is a scroll, not a wrong page. Click from the top, or read the `--timeline` before you trust a "different page" frame.
