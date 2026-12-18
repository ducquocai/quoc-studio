---
name: ui
description: Design, change, review, and test user interfaces so they are consistent, calm, and free of flicker. Use for any plan, change, or review of something a user sees, in a desktop app, web, mobile, or TUI.
---

# UI

The user is detail-sensitive. A 2px misalignment, two buttons of different widths, or a one-frame flash reads as a bug. Aim for the fewest decisions, eye movements, and surprises.

## Self-improvement scope

On every screen you touch, fix each `rules.md` violation without asking. Polish covers spacing, alignment, sizes, typography, contrast, labels, focus, states, transitions, the order of existing elements, and opening or collapsing an existing section. Adding a new screen, window, popup, control, step, or automatic action, or removing a feature, is frozen behavior, as is a product-wide term rename. Copy fixes on touched screens are polish. For frozen changes, use the `escalate` skill if installed, otherwise ask the user, and list the change under **Proposed**.

## Steps

Run all 7 steps, in order, for every visible change, however small. Reading this file is not running it. The reviewer checks that the step 7 block is in the PR body, and a missing block is a blocker.

1. **Map the UI.** Find the project's UI inventory: every screen, and for each screen every state. States include default, loading, empty, each error, success, disabled, long text, small and large window, and each theme. If no inventory exists, write it as a test script beside the project's tests and commit it. Done when every screen reachable from the app's entry points is listed.
2. **Plan the frame.** Before coding, write down each touched view's width, minimum and maximum height, scroll region, and position, plus the slot each state fills. Every state renders inside the same frame, so a state change never moves the frame or its neighbors.
3. **Review against the rules.** Read every touched screen against each rule in `rules.md` and the laws in `laws-of-ux.md`. Read every touched string against `copy.md` for Vietnamese or English text. List each violation. Done when every rule has been checked against every touched screen and every touched string against `copy.md`.
4. **Build** the change and fix every violation from step 3.
5. **Measure.** On every state of every touched screen, run the **Measure** check, and the **Skeleton** check where a skeleton exists, in `testing.md` over the whole screen and look at one screenshot. Fix each finding and measure again. Done when no finding remains without a written reason, and no screenshot shows anything you would still change.
6. **Test the whole UI.** Run the full inventory from step 1 against the real app and its real backend, as `testing.md` describes. Press Tab through each screen. Trigger every backend action, such as Save, and wait for its real result. Done when every `screen/state` line passes.
7. **Report.** Commit the screenshots and any frame sequence or GIF that `testing.md` Evidence requires to `pr-assets`, and link them in the PR body when it opens. End your reply with this block, every line filled from a command you ran. A line you cannot fill means its step is unfinished: go back and run it.

   ```
   Inventory: <path of the inventory test>, <N> screen/state lines
   screen/state: <screen>/<state>: pass | fail: <reason>   (one line each, each starting `screen/state:`)
   Keyboard: <screens tabbed through>, focus order ok | <problem>
   Backend: <each action triggered>: <real result seen>
   Measure: findings before <count by kind>, after <count by kind>
   Flicker: <transitions recorded>: <frames flagged> | none
   Skeleton: <each skeleton compared, boxes match | n/a>
   Screenshots: <pr-assets links, before and after | n/a>
   Fixed: <each rule violation fixed>
   Proposed: <frozen changes for the user to decide> | none
   ```

## Rules

The rules live in `rules.md` in this folder: consistency, layout, flow, accessibility, platform, showcase, and stability. Step 3 reads each touched screen against every line.
