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
