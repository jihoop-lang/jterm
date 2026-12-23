# jterm

[한국어](README.ko.md) · [Source](src/main.jhp) · [Test plan](build.jbuild)

A Linux terminal emulator written in Jihoop. The standalone window runs
one shell or program on its own pseudo-terminal (PTY). The `gui` library
handles Wayland, X11 and Vulkan. `tui` supplies character boundaries and
column widths.

**New in 0.2.0** · [Embed a terminal](#embed-a-terminal) in your own gui
window. Each session has a separate PTY and scrollback. Programs no longer
inherit the PTY master of another session. After a program exits, the host
can keep its output visible and show its exit status.

![jsh in jterm with Fcitx 5 composing the last Korean syllable](examples/jterm.png)

## Install with jpm

[jpm](https://github.com/jihoop-lang/jpm) installs a matching GitHub release
or asks jbuild to compile the selected commit. Both paths use
[release.jbuild](release.jbuild) to ship Nanum Gothic from the locked gui
revision. Installing jterm needs no jway checkout or display tests.

```sh
jpm install jterm
jterm
```

Use `jpm update jterm` to follow the latest commit. Choose `--binary` to
require a release or `--source` to build locally. Source builds need
`std.socket_stream`, available in Jihoop 0.14.1 and the jpm installer.

## Build from source

Run [jbuild](https://github.com/jihoop-lang/jbuild) from inside the jterm
checkout. The first build fetches the gui and tui commits in
[jihoop.lock](jihoop.lock). Later builds can use the cached checkouts offline.
`out/assets` points to the fonts in the selected gui checkout.

```sh
jbuild build
./out/jterm
```

In a Jihoop workspace, you can obtain the exact commits from sibling Git
histories without contacting GitHub. Run from the workspace root.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local gui ../gui --local tui ../tui)
jbuild -C jterm build
./jterm/out/jterm
```

With no arguments jterm starts `$SHELL` or falls back to `/bin/sh`. To
try the local jsh in a separate session, build it and specify its path.

```sh
jbuild -C jsh build
./jterm/out/jterm -e ./jsh/out/jsh --private --no-config
```

Use `-e jsh` if jsh is on PATH. `-e` and `--` pass the program and all
remaining arguments directly to the PTY child. The working directory
carries over. Use an explicit shell for pipelines. The window closes when
the session ends and jterm returns the child status. An invalid command
line returns 2. An unavailable executable returns 126 or 127.

```sh
./jterm/out/jterm --font-size 20 -e bash
./jterm/out/jterm -- sh -c 'ls -la | less'
```

The runtime needs x86-64 or AArch64 Linux, glibc 2.34 or later,
`libxkbcommon.so.0`, a local Wayland or X11 session and a Vulkan 1.1
driver. PTY creation uses `/dev/ptmx` and the Linux `TIOCGPTPEER` ioctl.
Mesa lavapipe works for software rendering. Automatic display
selection tries Wayland first. Set `JIHOOP_GUI_BACKEND` to `wayland`
or `x11` to choose one. `JIHOOP_GUI_SHM=1` uses Wayland shared memory.

The default font size is 17 logical pixels, adjustable from 9 to 48.
jterm looks for Hack, Adwaita Mono or Liberation Mono and uses gui's
Nanum Gothic fonts for Korean and fallback. Set `JTERM_FONT` to the path
of a TrueType file to select another primary face. If you move the binary,
set `JIHOOP_GUI_ASSETS` to the absolute path of the assets. From the
jterm checkout, use `export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`.

## Input

Switch languages with the shortcut configured in Fcitx 5 or IBus.
jterm displays the current composition with an underline and sends only
committed text to the program. For example, enable Hangul in your desktop
input method and type `gksrmf` with the two-set layout to enter `한글`.
If the desktop leaves Shift+Space unassigned, it types a space.

On Wayland, choose the input method in the compositor's settings.
jterm uses `text-input-v3` and reports the cursor position without
sharing the terminal contents. On X11, gui uses `XMODIFIERS`
(`@im=fcitx` or `@im=ibus`) and the matching optional client library,
`libFcitx5GClient.so.2` or `libibus-1.0.so.5`. If the input method is
unavailable, ordinary layout-aware keys still work.

| Action | Shortcut |
| --- | --- |
| Select text | Drag with the left button. Hold Shift if the app tracks the mouse. |
| Copy the selection or paste text | Ctrl+Shift+C or Ctrl+Shift+V. Shift+Insert also pastes. |
| Read earlier output | Mouse wheel or Shift+PageUp and Shift+PageDown |
| Enlarge, shrink or reset the font | Ctrl+Plus, Ctrl+Minus or Ctrl+0 |
| Interrupt a foreground command | Ctrl+C |
| Move an undecorated Wayland window | Drag the top margin |

The clipboard accepts up to 262,016 bytes of UTF-8 text per transfer.
Control bytes are filtered and bracketed paste is used when requested by
the application. Pasting line breaks into a shell can run commands.

## Terminal behavior

jterm sets `TERM=xterm-256color` and `COLORTERM=truecolor`. It handles
common VT cursor and editing commands, ANSI and RGB colors, scroll
regions, alternate screens, application cursor keys, mouse reporting
and focus events. Try `vim`, `tmux` or the workspace's `tui` gallery.
The primary screen rewraps on resize. The application receives the new
PTY dimensions.

![The interactive tui palette at 74 columns and 20 rows](examples/gallery.png)

The grid starts at 96 × 28 and supports up to 512 columns and 256 rows.
The main screen and its history share 1,024 rows. A cell holds up to
32 bytes for a character cluster. Emoji coverage depends on available
outline fonts. Joined emoji can show only the first component.
Control strings for images, title changes and remote clipboard writes
are ignored.

## Embed a terminal

Use `import jterm` in a gui application. The host owns the window, frame,
layout and focus. Give each session a zeroed `jterm.Terminal` and its own
arena. The PTY, scrollback, selection and pending input are independent.
The [standalone loop](src/main.jhp) and [offscreen example](tests/embedded.jhp)
show the calls in context.

1. Call `jterm.open(t, window, arena, area, font, argv, entries)` on the
   window thread. Pass a gui rectangle, a shared `CellFont` or just its
   pixel size, and a null-terminated argument vector. A return value of
   zero means the program started. `jterm.shell(entries)` selects the default.
2. Forward input and focus with `jterm.event(t, event)` in window
   coordinates. Call `jterm.resize(t, area)` when the rectangle changes.
   The grid dimensions are `t.grid.cols` and `t.grid.rows`.
3. Reserve two `PollFd` entries per live session. Use the timeout returned
   by `jterm.watch(t, fds, timeout)` with `gui.poll_with_fds`. Call
   `jterm.pump(t)` on readiness or timeout, even for hidden sessions.
4. When painting the frame, call `jterm.paint(t)` between the host's
   clear and present calls. It clips to the supplied rectangle and clears
   `t.dirty`. After `t.ended`, the exit code remains in `t.status` and the
   last screen is still selectable. Call `jterm.close(t)` before releasing
   the arena. Closing a live session hangs up the PTY and reaps the child.

## Check a change

Run specific cases from the workspace root. The PTY cases use local
sockets and `/dev/ptmx`. Offscreen rendering needs Vulkan.

```sh
jbuild -C jterm test --groups
jbuild -C jterm test --show grid/reflow
jbuild -C jterm test grid/reflow keys/composition pty/command
jbuild -C jterm test pty/isolation render/embedded render/cells
```

The [test manifest](testing/jihoop.jihoop) uses workspace-only display helpers.
The optional `headless` and `wayland` cases use the sibling jway and gui repositories,
the workspace Jihoop Script, Vulkan and the normal terminal fonts and keymap.
jbuild builds the private Wayland compositor automatically. Each case has
its own home, display socket and input channel. Some cases also exercise
Bash, Vim and tmux. Build the sibling programs for `shell` and `programs`.

```sh
jbuild -C jsh build
jbuild -C tui build
jbuild -C jpm build
jbuild -C jterm test headless/shell headless/programs headless/clipboard
jbuild -C jterm test headless/mouse headless/tmux headless/default headless/exit
```

`jbuild -C jterm test wayland/input` checks ordinary key input and Korean
clipboard transfer with the compositor. `headless/clipboard` copies in both
directions between two live jterm clients. `headless/mouse` uses a Script
program in raw terminal mode to check the exact bytes delivered to the PTY.

Use `wayland/composition` to check preedit cancellation on focus loss and
the PTY bytes after each commit. `wayland/resize` compares the whole 773×491
grid before and after fullscreen and checks all four PTY sizes.
`wayland/window` compares the 17 px and 9 px grids through jway's EGL and
shared-memory paths. Only this last comparison needs EGL, GLES 2 and a GPU
with linear DMA-BUF support.

```sh
jbuild -C jterm test wayland/input wayland/composition wayland/resize
jbuild -C jterm test wayland/window
```

The following cases use temporary homes and private D-Bus sessions.
The `ime` group starts Xwayland inside jway with Fcitx 5 or IBus, its
client library and its Hangul engine. The restart case compares the
actual frames before, during and after an interrupted composition.
The `kwin` group uses
a virtual KWin Wayland output and Qt 6's `qdbus`. Jihoop Script checks the
socket peer PID and the virtual session before sending input. The input
cases use Fcitx 5 or the IBus Wayland panel and the
matching Hangul engine. The window case uses Spectacle and ImageMagick
to compare the default and shared-memory frames at 988×668 and 508×360.
The resize case checks the pixels and PTY dimensions of a 773×491
window before and after a fullscreen transition in that virtual session.

```sh
jbuild -C jterm test ime/fcitx ime/ibus ime/restart
jbuild -C jterm test kwin/fcitx kwin/ibus kwin/window kwin/resize
```

`display/wayland` and `display/x11` briefly open windows on the current
desktop without generating input. `compile/linux` cross-builds both Linux
architectures.
