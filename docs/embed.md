# Embed a terminal in a gui window

In your gui application, run `jihoop add jterm` and use `import jterm`.
Match the application's gui revision to jterm's so both
use the same window and event types. The host owns the window, frame,
layout, focus and damage. Embedded terminals leave partial updates to
their host. Give each session a zeroed `jterm.Terminal` and its own
arena. The PTY, scrollback, selection and pending input are independent.
The [standalone loop](../src/main.jhp) and [offscreen example](../tests/embedded.jhp)
show the calls in context.

## Session lifecycle

1. Call `jterm.open(t, window, arena, area, font, argv, entries)` on the
   window thread. Pass a gui rectangle, a shared `CellFont` or just its
   pixel size, and a null-terminated argument vector. A return value of
   zero means the program started. `jterm.shell(entries)` selects the default.
   To share all four styles, call `jterm.font_family(window, entries, pixels, null)`
   once and pass the result as the fifth argument of `jterm.open_with_fonts`.
   Supply a custom font path instead of `null` to override the family. Check
   `family.regular.face` for a failed load before opening the session.
2. Forward input and focus with `jterm.event(t, event)` in window
   coordinates. Send `gui.Leave` when the pointer leaves the terminal
   pane and keep forwarding drag events through release.
   Call `jterm.resize(t, area)` when the rectangle changes.
   The grid dimensions are `t.grid.cols` and `t.grid.rows`.
3. Reserve two `PollFd` entries per live session. Use the timeout returned
   by `jterm.watch(t, fds, timeout)` with `gui.poll_with_fds`. Call
   `jterm.pump(t)` on readiness or timeout, even for hidden sessions.
4. When painting the frame, call `jterm.paint(t)` between the host's
   clear and present calls. It clips to the supplied rectangle and clears
   `t.dirty`. After `t.ended`, the exit code remains in `t.status` and the
   last screen is still selectable. For a visible session that has ended,
   `jterm.frame_wait(t, now)` gives milliseconds to the next animation frame,
   or −1 when idle. Pass monotonic milliseconds and repaint at zero.
   Call `jterm.close(t)` before releasing the arena or window. Closing a
   live session hangs up the PTY and reaps the child.

If the host handles paste shortcuts, use `jterm.paste_key(code, mods)`
to recognize them and call `jterm.request_paste(t)`. On success, route
the next `gui.Clipboard` event to that session, including an empty reply.
Send `gui.Focus(false)` when switching panes or call `jterm.cancel_paste(t)`
when opening a local prompt. Discard replies for closed sessions. Hosts
that deliver clipboard text directly can still use `jterm.event`. Only
requests started through jterm can hold later keystrokes in order.

## Share or override a theme

`open` and `open_with_fonts` keep the original Iris defaults. To supply a
[profile](themes.md), prepare one `jterm.Appearance` per distinct look on a
window. A session borrows its fonts and optional background texture.

`jterm.prepare_appearance(a, window, entries, &profile, fonts, options, &look)`
returns an empty string on success. Use a profile loaded for `jterm` and
enable `options` to read `apps.jterm`. To inherit the host's choices, supply
its profile and fonts and disable `options`. Supplied fonts determine the
base size. A zeroed `jterm.Fonts` uses the profile's settings.
`jterm.check_appearance` checks options without a display. `jterm.check_assets`
also decodes configured assets.

The host owns window chrome, shortcuts, icons and component layers.
Use `gui.theme.prepare_icons` and `gui.theme.apply_icons` to install the
window's icons and parts before releasing the preparation arena.
Embedded terminals use the host window's `jterm.track` and `jterm.thumb` rules.

1. Open a session with `jterm.open_styled(t, window, arena, area, &look, argv, entries)`.
   The first PTY size includes the chosen padding and font.
2. Prepare each update in a fresh appearance. Use `jterm.apply_appearance(t, &next)` in the same area or `jterm.apply_in_area(t, area, &next)` to move
   and restyle in one step. For several distinct sessions on the same window,
   use `jterm.apply_many([left, right], [left_area, right_area], &next)`.
   Changes in grid size reflow the text and clear the selection. Zoom
   adjustments, queued input, composition and the PTY survive the change.
3. On success, redraw the affected panes and release the former appearance
   once no sessions borrow it. On failure, the old views remain active and
   `jterm.release_appearance(window, &next)` can discard the candidate.
   During a batch, child processes may have already received a resize
   signal. jterm attempts to restore earlier PTY dimensions on failure.

After preparation the parser arena can be released. Free each owned
appearance with `jterm.release_appearance(window, &look)` after its last
session closes or switches and before closing the window. A copied value
borrows the texture and does not own another reference.
