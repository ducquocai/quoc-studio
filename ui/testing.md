# UI testing

## Scope

Every UI change runs the whole UI inventory, not only the touched screens, because shared styles and state ripple. Run it against the real app and its real backend. Every action that calls the backend must finish and show its real result: saved data reloads, sent requests return, and errors come from real failures.

## States

For every screen in the inventory, trigger every state for real: default, loading, empty, each error message, success, disabled, and long text. Add offline or permission denied when they apply. Use bad input, a stopped network, or a mocked failure. Reading the code is not a test.

## Checks per state

Run the checks in a script and read only its text summary.

- **Measure**: read sizes and positions from the rendered UI, not from screenshots or CSS: element boxes and computed styles on the web, the UI tree on native, and character columns in a TUI. Check a small and a large window, plus each theme. In a TUI the unit is one character cell: buttons in one group must match in size, stacked items whose left edges differ by exactly 1 cell are a finding, the scale is 1 cell, radius does not apply, a visible label serves as the accessible name, and contrast is measured against a named default palette. Each item below is a finding to fix, or to keep with a written reason:
  - content clipped by its box (except single-line ellipsized text, which the ellipsis item below checks, and a scroll region's content past the edge it scrolls toward, which the scroll item below checks), or sibling boxes that overlap (except a tooltip, menu, or dialog shown above the content, and scrolled content under a sticky header or footer at the edge it continues past, which the scroll item below checks)
  - buttons in one group whose width or height differ by more than 1px
  - stacked items whose left edges differ by 1 to 6px, unless a written optical offset of 1 to 2px
  - gaps up to 64px that are off the spacing scale, or neighboring gaps that differ by more than 0 but less than one scale step
  - text contrast below 4.5:1, or below 3:1 for large text, icons, and control borders (disabled controls and decorative content exempt)
  - inputs or buttons without an accessible name
  - more than one solid primary-colored button per page, dialog, or region
  - at scroll top, any box cut at the top edge or hidden under a sticky header; at scroll bottom, the last component not ending fully inside the view with its padding, or hidden under a sticky footer
  - in each error and notice state, the message not in its defined place, an error not next to the field or action that caused it, or its box intersecting another element
  - a concentric nested box (fills its outer box's corner with uniform padding) whose inner radius differs from max(0, outer radius minus padding), or changing digits not in tabular numerals (`font-variant-numeric: tabular-nums` on the web, the platform's tabular-digit feature on native; a TUI's monospace font passes)
  - body text or a message cut by ellipsis, or single-line text cut by ellipsis whose full text does not show on hover (with a pointer), focus, or long press (touch); in a TUI, the status line
  - the same slots at different sizes or edges between the states of one screen at the same window size and theme (state parity)
  - a collapsed section with fewer than 5 fields whose expanded height is under half the view
  - a control missing a focus, active, or disabled style, or a hover style where the platform has a pointer
- **Skeleton**: for each loading skeleton, compare its layout boxes with the loaded UI's. The frame and slot boxes, their edges, spacing, and radii must match, and the swap must shift nothing (zero layout shift). Text and row boxes inside a slot may differ in width and count. Any other difference is a finding.
- **Timing**: for each action, time the triggering input (click, tap, key, or gesture) to the pressed state and to the real result. Report both; missing or late pressed feedback, or progress before it, is a finding. See Flicker for the threshold.
- **Strings**: list every UI string (labels, buttons, errors). Flag the same concept worded differently, and errors written in different styles.
- **Keyboard**: press Tab through the screen (on macOS, first turn on Keyboard navigation; on mobile, attach a hardware keyboard to the emulator; on iOS, also turn on Full Keyboard Access). Every control is reached in visual order with a visible focus ring, and Enter or Space activates it.
- **Errors**: record console errors and page errors, and the app's own log.
- **Flicker**: on the web, run `../ui-anti-flicker/SKILL.md` after each large change; it does the recording and the comparison in code. Elsewhere, record load and each transition with CDP `Page.startScreencast`. It sends a timestamped frame only when the screen changes. A frame that stays on screen for less than 200ms before a visible change is flicker, unless it is the declared pressed, loading, or progress state or part of a declared animation. Where CDP is unavailable, use a 60 fps screen recording (`screencapture -v`, `adb shell screenrecord`, `xcrun simctl io recordVideo`, `ffmpeg x11grab`; `asciinema rec` for a TUI). Also flag an action whose pressed state is absent or appears more than 400ms after input. Do not use repeated `screenshot()` calls, because they capture only about 8 frames per second and miss short flashes.
- **Error messages**: each one is visible and tells the user what to do next.

## Evidence

- The PR body carries before and after screenshots of each changed screen and state, plus scroll top and bottom for scrollable screens. In a TUI, a text capture of the screen counts.
- `gh` cannot upload images. Commit them to the orphan branch `pr-assets`, append-only (never delete or force-push it, never commit them to the task branch or `main`). In a bare repo, add them through a separate worktree or git plumbing, never by switching branches in the control directory. Link `https://github.com/<owner>/<repo>/blob/<sha>/<path>?raw=true`.
- In a private repo the blob link needs a signed-in browser. The grader reads the same files with `gh api -H "Accept: application/vnd.github.raw" "repos/<owner>/<repo>/contents/<path>?ref=<sha>" > <file>`. Without network access, `git fetch origin pr-assets`, then `git show <sha>:<path>` from a local clone. A grader screenshot in a verdict is linked from `pr-assets` the same way.
- For flicker, a jump, or any transition, the PR carries the `ui-anti-flicker` contact sheet as the finding, plus a short clip for people: a GIF (it shows inline in the PR body) or, if the GIF is over about 5 MB, a clip of at most 10 seconds as webm or mp4 linked from `pr-assets` (it shows as a link, not inline). Record it on the web with Playwright `recordVideo` and `ffmpeg` to GIF, elsewhere with the Flicker recorders above. The clip is for the human; the script finds the flicker.
- Give the grader the links before the real test, so it checks the images exist and match the claims.

## Cost

- Outside `ui` step 5 and the grader's evidence check, look only at screenshots of states that fail a check, downscaled to about 800px wide, and never look at frames one by one.
- Save every screenshot to a file. Outside `ui` step 5 and the grader's evidence check, do not send passing ones to the model; the PR evidence above is for the grader and reviewers.
- Report one line per state: `screen/state: <screen>/<state>: pass | fail: <reason>`.

## Tools

| Surface | Tool |
|---|---|
| Web, Electron | Playwright (`screenshot`, `recordVideo`, `page.on('console')`) |
| Tauri on Windows | Playwright `connectOverCDP`, with the app started with `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=--remote-debugging-port=<port>` |
| Tauri on Linux | `tauri-driver`, under Xvfb on a machine without a display |
| macOS native | Accessibility API or XCUITest for boxes, `screencapture` for images; for Tauri on macOS, measure the same frontend in Playwright WebKit |
| Windows native | UI Automation |
| Linux native | AT-SPI (GTK) |
| Android, iOS | UI Automator, XCUITest |
| TUI | `tmux capture-pane` |

A state you could not trigger is untested, so the PR becomes a best-effort PR.
