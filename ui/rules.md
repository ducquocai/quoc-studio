# UI rules

Read each touched screen against each line. Lines with a measurable limit are tested in `testing.md`; the rest are judged against the line.

**Consistency**

- Use one spacing scale for gaps up to 64px: the project's tokens, or multiples of 4px. Larger gaps and the space left by centering are free. The same relationship gets the same gap everywhere.
- Give each column one alignment edge. Labels, text, inputs, and buttons share left edges, and text in a row shares a baseline.
- Buttons in one group have equal height and equal width, and the group aligns to the content edge. Buttons with the same role have the same size on every screen.
- Button sizes come from one small scale, set by the platform's control sizes or the project's own button tokens. A secondary or recovery button (Try again, Cancel, Retry) is never taller than the primary action visible in the same view, including the bar at the top. When a view has two sizes of the same kind of button, the one off the scale is the bug. A primary or hero button that is deliberately larger is on the scale, not a bug.
- The same component keeps the same place and wording on every screen. The primary action sits in the same position everywhere.

**Layout**

- On a scrolling page, at scroll top nothing is cut or hidden under a sticky header at the top edge, and at scroll bottom the last component ends fully inside the view with its padding, not hidden under a sticky footer. Only the edge that content continues past may cut content.
- Icons and text align by eye (optical alignment), not only by coordinates. An intended optical offset of 1 to 2px is kept with a written reason.
- Nested corners: where an inner box fills its outer box's corner with uniform padding (concentric corners), inner radius = max(0, outer radius minus padding).
- Digits that change use tabular (equal-width) numerals, so columns do not jitter.
- Single-line text, such as labels, names, and table cells, ellipsizes and never breaks the frame. Body text and messages wrap inside their slot's reserved height. The full text shows on hover where there is a pointer, on keyboard focus, and on long press on touch (in a TUI, in a status line). Adding that tooltip is polish.
- Content sits in a centered column with a readable maximum width and even whitespace around it. For reading and form content it never stretches edge to edge on a wide window; tables, editors, canvases, multi-pane layouts, mobile, and TUIs follow their platform.
- Spacing follows hierarchy: the gap between groups is larger than the gap between rows, which is larger than the gap inside a row.
- Related items share a card or section. In each row, the label (with an optional short muted hint) sits on one side and its control on the other, so labels form one edge and controls form another.
- Rows of one kind share one height and padding, and controls of one kind share one width.
- Surfaces are calm: neutral backgrounds, one accent color, secondary text smaller and muted, and one icon set at one size.
- Each pattern, such as a group, card, or row, is built once as a shared component and reused on every screen.
- Licence and credit text stays off the screen and goes in the notices file installed with the app or served with the site, unless a term requires an on-screen mark, notice, link or source offer. Check that before removing any, or when a request asks for credit on screen (Shipped material in `../law/rules.md`).

**Flow**

- Order elements in the order the user acts.
- Emphasis has levels. A page or dialog gets at most one strong highlight: the primary action, or one critical message when present. Each independent region (card, panel, widget) gets at most one light accent, such as bold text or a tinted color, never a solid primary button. A region never holds two highlights.
- Show short content directly. Collapse a section only when it is long (about 5 or more fields, or over half the view) and rarely needed. A 2 or 3 field password section stays open.
- Choose defaults that cover the common case, so the user reaches the result with the fewest clicks.
- A first-time user finishes the main task without help. For each control, number, and state on the main path, ask whether that user needs it now; if not, let the program handle it, or fold it away where the collapse rule above allows (Hard Parts Inside in `../quoc-studio/principles.md`). Removing a control or adding an automatic action is a **Proposed** change.
- A kind of message always appears in the same place, and an error appears where it applies (next to the field or action that caused it, in a slot reserved in the frame so it shifts nothing). It never overlaps other content and is never missing for a failing state.
- Error messages say what happened in the user's terms and what to do next. Internal details go to the log.

**Accessibility** (WCAG 2.2 AA)

- Focus, active, and disabled states, and hover where the platform has a pointer, exist for every control, in the same style across controls.
- Text contrast is at least 4.5:1. Large text (24px, or 18.66px bold), icons, and control borders are at least 3:1. Disabled controls and purely decorative content are exempt from both limits, as in WCAG 1.4.3 and 1.4.11.
- Every action works by keyboard. Focus order follows visual order, and the focus ring is always visible when focus came from the keyboard.
- Every input has a visible label tied to it. Icon-only buttons have an accessible name.

**Platform**

- Follow the host platform's conventions: Fluent 2 on Windows, Apple HIG on macOS and iOS, Material on Android, GNOME HIG on Linux, and the project's design system on the web. This covers dialog button order (the primary button is leftmost on Windows and rightmost on macOS), system font, control sizes, title bar, and shortcuts.
- Build screens from the platform's own containers and controls (on iOS: tab bar, navigation stack, inset list, menu picker, toggle, toolbar), styled through their own options. Draw by hand only what the platform has no control for, such as a signature gauge. A hand-made copy of a system container, row, bar, or switch is a violation even when it looks close: users read it as a demo. Swapping a hand-made control for the system one with the same place and behavior is polish; changing the navigation structure, or adding or removing a control, is a **Proposed** change. Where the UI is not built with the platform's native toolkit (web, Tauri, Electron, a cross-platform toolkit, TUI, game), or a native project has its own design system, that component library takes the place of the system controls.

**Showcase** (a demo, example, or screenshot that the public sees, such as a site hero, store listing, or docs)

- It must pass for real use. Show the real app and OS windows with content a person would work with: a believable page, file, or command, with believable names. No placeholder or test text, no throwaway paths or setup the demo itself needed typed on screen, no empty window areas, and no marks of a test harness. Before it ships, look at each frame at its shipped size and ask: would a real user's screen look like this? In a site with more than one language, each language shows its own interface and everyday wording, not an English screen under a translated caption. For a CLI product, the install or run command shown on screen is the real use, so keep it. Disclose anything staged in the PR.

**Stability**

- Reserve space for content that loads: a fixed frame, and placeholders at the final size.
- A loading skeleton matches the loaded UI: same frame, slot sizes, alignment edges, spacing, and radii, so the swap changes content only and nothing moves (zero layout shift). Compare the two layout boxes in the Skeleton check of `testing.md`.
- State parity: at the same window size and theme, every state of a screen (loading, empty, error, loaded) fills the same slots with the same sizes and alignment edges.
- A failed or offline dependency leaves the frame intact and shows an inline message in its slot.
- Never use optimistic UI: show a changed-data or success state only after the real backend result. Pressed, loading, and progress states are expected. Removing existing optimistic UI is a **Proposed** change.
- Show a window or view only after its first real frame is ready.
- A transition changes content inside a stable frame. Each frame the user sees is the old state, a declared pressed, loading, or progress state, a frame of a declared animation, or the new one.
- Every action gives feedback within 400ms: a pressed state first, then progress.
