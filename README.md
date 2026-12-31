# jterm 0.8.0

[Manual](https://jihoop-lang.github.io/jterm/) · [Korean](README.ko.md) · [Source](src/main.jhp) · [Tests](tests/main.jhp) · [CI](ci.jhp)

A terminal emulator written in Jihoop for Linux and Jihoox. Both builds
share the VT parser, Unicode grid, scrollback and reflow engine.

**[Run on Jihoox](https://jihoop-lang.github.io/jterm/jihoox/)** ·
At the `jihoox>` prompt of a desktop image, enter `jihoox.jterm()`.
In JWC, press **Ctrl+G**, then **Enter** to open a Jihoop REPL.
[Build the JX64 app](docs/jihoox.md#build-and-test-on-the-host).

On Linux the standalone window runs one shell or program on its own
pseudo-terminal (PTY). The `gui` library handles Wayland and Vulkan.
`tui` supplies character boundaries and column widths.

**In 0.8.0** the terminal reflows wrapped output on resize and keeps
pasted text ahead of the next keystroke. Full-screen applications can
request mouse reports, modified keys and synchronized screen updates.

Double-click a word or triple-click a wrapped line to select
it. Drag the scrollbar at the right edge to revisit earlier output.
Press **Ctrl+Shift+F** to [find text](#find-earlier-output) and use the
arrow buttons or keys to move between matches.

**Inline images** · Run `jterm --imgcat FILE` inside the terminal to
[preview a picture or play a GIF](#inline-images). The same renderer
works in Jem's terminal panel.

[Embed a terminal](#embed-a-terminal) in your own gui window. Each session
has a separate PTY and scrollback. After a program exits, the host can keep
its output visible and show its exit status.

![jsh showing jterm's shortcuts](examples/jterm.png)

## Install with Jihoop

Use Git and [Jihoop 0.30.0](https://jihoop-lang.github.io/jihoop/#install) or later.
Jihoop builds the entry in [project.jhp](project.jhp) and installs Jihoop Gori
and Gori Mono from gui. Installation needs no jway checkout.

```sh
jihoop install jterm
jihoop tool run jterm
```

The first command is equivalent to
`jihoop install https://github.com/jihoop-lang/jterm.git --branch main`.
Run `jihoop tool update jterm` to rebuild from the latest commit on `main`.
To install your own checkout, run `jihoop install .` in it.
Add `$HOME/.local/bin` to PATH to run `jterm` directly with the default prefix.

## Build from source

Run `jihoop build` in the jterm checkout to build the terminal with
[build.jhp](build.jhp). The first build fetches canvas, compress, image, gui
and tui at the revisions in [jihoop.lock](jihoop.lock).
`out/assets` points to the fonts in the selected gui checkout.

```sh
jihoop build
./out/jterm
```

In a Jihoop workspace, you can obtain the exact commits from sibling Git
histories without contacting GitHub. Run from the workspace root.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --locked --local canvas ../canvas --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
jihoop -C jterm build --offline
./jterm/out/jterm
```

With no arguments jterm starts `$SHELL` or falls back to `/bin/sh`. To
try the local jsh in a separate session, build it and specify its path.

```sh
jihoop -C jsh build
./jterm/out/jterm -e ./jsh/out/jsh --private --no-config
```

Use `-e jsh` if jsh is on PATH. `-e` and `--` pass the program and all
remaining arguments directly to the PTY child. The working directory
carries over. Use an explicit shell for pipelines. The window closes when
the session ends and jterm returns the child status. An invalid command
line returns 2. An unavailable executable returns 126 or 127.

```sh
./jterm/out/jterm --font-size 20 -e bash
./jterm/out/jterm --app-id org.example.build --title "Build log" -e bash
./jterm/out/jterm -- sh -c 'ls -la | less'
```

The standalone terminal uses the Wayland application ID
`io.github.jihoop-lang.jterm` and the title `jterm`. Use `--app-id` to
place a session with a desktop rule and `--title` to recognize it in the
window switcher. Put both options before `-e` or `--`. Use UTF-8, up to
4,000 bytes per value, and a nonempty ID. Embedded terminals keep the
host window's identity.

The runtime needs x86-64 or AArch64 Linux, glibc 2.34 or later,
`libxkbcommon.so.0`, a local Wayland session and a Vulkan 1.1
driver. PTY creation uses `/dev/ptmx` and the Linux `TIOCGPTPEER` ioctl.
Mesa lavapipe works for software rendering. Set `JIHOOP_GUI_SHM=1`
to force Wayland shared memory.

The default font size is 17 logical pixels, adjustable from 9 to 48.
Jihoop Gori Mono provides regular, bold, italic and bold italic faces.
Hangul syllables occupy two cells in every style. Find uses Jihoop Gori.
Set `JTERM_FONT` to a TrueType file to use one custom face for all four
terminal styles. Missing characters use the matching Gori Mono face.
If you move the binary,
set `JIHOOP_GUI_ASSETS` to the absolute path of the assets. From the
jterm checkout, use `export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`.

## Input

Switch languages with the shortcut configured in Fcitx 5 or IBus.
jterm displays the current composition with an underline and sends only
committed text to the program.
If the desktop leaves Shift+Space unassigned, it types a space.

Choose the input method in the Wayland compositor's settings. jterm
uses `text-input-v3` to report the cursor position without sharing the
terminal contents. If the input method is unavailable, ordinary
layout-aware keys still work.

By default, **Ctrl+I** and **Tab** send the same byte. Applications such as
Vim can request xterm `modifyOtherKeys` level 2 to bind them separately.
Level 1 keeps familiar control bytes such as **Ctrl+C** while reporting
combinations such as **Alt+X**. Resetting the mode restores the default.
Both levels leave committed input method text and pasted text unchanged.

| Action | Shortcut |
| --- | --- |
| Select text | Drag with the left button. Hold Shift if the app tracks the mouse. |
| Select a word or logical line | Double-click or triple-click. Drag to extend by the same unit. |
| Copy the selection or paste text | Ctrl+Shift+C or Ctrl+Shift+V. Shift+Insert also pastes. |
| Read earlier output | Use the wheel, Shift+PageUp or Shift+PageDown. Move over the right margin to drag the scrollbar. |
| Find text in the standalone window | Ctrl+Shift+F, then Up for older matches or Down for newer ones |
| Enlarge, shrink or reset the font | Ctrl+Plus, Ctrl+Minus or Ctrl+0 |
| Interrupt a foreground command | Ctrl+C |
| Move an undecorated Wayland window | Drag the top margin |

Programs that track the mouse receive both horizontal and vertical wheel
events. When you drag with several buttons held, motion follows the most
recent button still down. When the window loses focus, jterm reports a
release for each held button it sent to the program.

The clipboard accepts up to 256 KiB of UTF-8 text per transfer.
Control bytes are filtered and bracketed paste is used when requested by
the application. Pasting line breaks into a shell can run commands.

Press **Enter** immediately after **Ctrl+Shift+V** or **Shift+Insert**
to send it after the pasted text. While the clipboard is pending,
**Ctrl+C** cancels the paste and goes straight to the program. Losing
focus, opening Find or switching between the primary and alternate
screens also cancels the paste. The request times out after five seconds.
Cancellation or timeout drops any input queued behind the paste.

### Find earlier output

Run `echo ready` in your shell. Press **Ctrl+Shift+F**, type `ready`
and press **Enter**. jterm selects the newest match. Press **Enter** again
to look further back or **Shift+Enter** to move forward. The arrow buttons
and the **Up** and **Down** keys do the same. Both directions wrap. The
counter numbers matches from the oldest to the newest. The bar moves to
the top if it would cover the match. **Ctrl+Shift+C** copies the selection.
**Escape** or the close button leaves the match selected.

Type or paste a single line of up to 512 UTF-8 bytes. **Ctrl+U** clears the
query. The program keeps running while the prompt takes input locally. Each
search reads the current screen and its scrollback. Alternate screens have
their own contents. Search is case-sensitive, matches whole characters and
continues across automatically wrapped rows. Explicit line breaks separate
matches. Embedded terminals keep their host's key bindings.

Use the mouse or **Left** and **Right** to move through the query.
Hold **Shift** to select, press **Ctrl+A** to select all, and replace a
selection by typing or pasting. Backspace removes a complete visible
character. The [gui field](https://github.com/jihoop-lang/gui/tree/main/widgets)
keeps the pending composition and clipboard request with the query.
You can press **Enter** immediately after pasting. Find waits for the
query and counts each navigation key you press while the clipboard
responds. Editing the query or leaving the window cancels the pending
search. Closing Find discards late replies.

![Finding Prompt in the output of grep](examples/find.png)

## Inspect input in checked Jihoop

[The terminal](src/keys.jhp) uses `inputCode` from [input.jihoop](input.jihoop)
for every decoded scalar. That module also provides two text filters that
use only `Alloc` and `State`. Both return `Option(String)`.

* `commitText(text)` keeps printable IME output and drops controls.
* `pasteText(text)` accepts complete pastes of up to 256 KiB. It retains
  Tab, turns LF and CRLF into one Return each, and keeps a lone Return.

Both filters drop malformed UTF-8 one byte at a time and preserve an
actual U+FFFD. Provide the complete input, since a read can end partway
through a multibyte sequence. The [example](examples/input.jihoop)
writes the payload before bracket framing to standard output without
opening a display, PTY or shell.

```sh
jihoop build checked_input --offline -O3
printf '한글\r\nabc\t' > out/input.txt
out/checked-input commit out/input.txt > out/commit.bin
out/checked-input paste out/input.txt > out/paste.bin
jihoop test --offline -O3 checked
```

The commit file contains `한글abc`. The paste file also has a Return
before `abc` and a Tab after it. The optional tests compare both modes
with [the terminal's input code](src/keys.jhp). Check three properties
of the scalar filter independently, covering permitted controls in each
mode and rejection of malformed bytes.

```sh
jihoop check --offline --cubical-proof out/input.jcube input.jihoop
jihoop check --offline --cubical-goals out/input.jgoals input.jihoop
jproof out/input.jcube out/input.jgoals
```

## Terminal behavior

jterm sets `TERM=xterm-256color` and `COLORTERM=truecolor`. It handles
common VT cursor and editing commands, ANSI and RGB colors, scroll
regions, alternate screens, application cursor keys, mouse reporting
and focus events. Try `vim`, `tmux` or the workspace's `tui` gallery.
The primary screen rewraps on resize. The application receives the new
PTY dimensions.

Applications can check a mode before changing it and restore the user's
settings on exit. For example, a program can send `CSI ? 2004 $ p` to
check bracketed paste. jterm replies with `CSI ? 2004 ; 1 $ y` when
enabled or `CSI ? 2004 ; 2 $ y` when disabled. The spaces separate
bytes in the notation. These queries leave the mode unchanged.

Applications can group a redraw between `CSI ? 2026 h` and `CSI ? 2026 l`.
jterm keeps the previous frame visible while it reads the new text and
images. Keyboard input, composition and terminal queries still work.
If the closing sequence never arrives, jterm shows the new frame after
one second.

Box drawings, blocks and Braille use cell geometry so adjacent lines meet
at each zoom level. Programs can select DEC line drawing in either G0
or G1 and switch between them with Shift Out and Shift In. A border such
as `┌──┐` stays intact when you search for it or copy it.

Programs can save and restore the cursor with `ESC 7` and `ESC 8`,
`CSI s` and `CSI u`, or mode 1048. Each screen remembers its own cursor
position, text attributes, character sets and origin mode. If a program
moves the scrolling margins while the cursor is saved, restoring a
margin-relative cursor keeps it inside the new region.

Switching screens keeps the live cursor and scrolling margins in place.
Mode 47 keeps the text on both screens. Mode 1047 clears the alternate
screen on exit. Mode 1049 saves the cursor and clears the alternate
screen on entry, then restores the cursor on exit.

The terminal palette affects the first 16 ANSI colors.
The remaining indexed colors and explicit RGB sequences keep their values.

Programs can query palette entries with OSC 4 and the default text,
background and cursor colors with OSC 10, 11 and 12. The color scheme
query `CSI ? 996 n` reports a dark theme. These queries are read-only.

![ANSI syntax colors and a continuous box border in bat](examples/gallery.png)

The grid starts at 96 × 28 and supports up to 512 columns and 256 rows.
The main screen and its history share 1,024 rows. A cell holds up to
37 bytes for a character cluster. In insert mode, an emoji such as `❤️`
shifts the text after it by two cells even if its bytes arrive separately.
With wrapping disabled, a heart that gains its variation selector in the
last column stays in that column and copies as the complete emoji.
Search and copy also keep `👩‍⚕️` and `❤‍🔥` intact when the PTY sends their
parts in separate reads.

Try this in jterm. The first sun uses the text color and the second uses
Gori Emoji. Copy 👩🏽‍🔬, open Find with **Ctrl+Shift+F** and paste it with
**Ctrl+Shift+V**. One Backspace removes the whole emoji.

```sh
printf '%s\n' '🤔 ☀ ☀️ ⭐ 🚀 👋🏽 👩🏽‍🔬 🏳️‍🌈'
```

Run `jihoop test emoji` to check output and the Find field.
For additional emoji, set `JIHOOP_GUI_EMOJI_FONT` to a
TrueType outline file or enable system fonts through PangoCairo with
`JIHOOP_GUI_SYSTEM_EMOJI=1`. Missing glyphs still copy as the original text.

jterm ignores title changes and remote clipboard writes.

## Inline images

Run this in a jterm shell with the executable on PATH. From the workspace
root, try `./jterm/out/jterm --imgcat ./gui/examples/hello.png`.

```sh
jterm --imgcat hello.png
```

![The shell prompt returns below the image printed by jterm --imgcat](examples/images.png)

`--imgcat` validates one local file, then sends the bytes to standard
output. It needs no display and works over SSH. PNG, JPEG, GIF, BMP,
QOI and static lossless WebP use the [image decoders](https://github.com/jihoop-lang/image#formats).
The preview fits the available space. Scroll back to see it again.
Erasing or writing over its cells removes the placement.

`--imgcat` transmits the original bytes. When displaying an OSC 1337 file,
jterm reads the EXIF orientation in JPEG, PNG or lossless WebP before
calculating its size. Kitty PNG crops keep the sender's stored pixel
coordinates.

* [iTerm2 inline files](https://iterm2.com/documentation-images.html)
  use OSC 1337 with `File=inline=1`. Width and height accept cells,
  pixels (`px`), percentages or `auto`. Use `preserveAspectRatio=0` to stretch.
* The [Kitty graphics protocol](https://sw.kovidgoyal.net/kitty/graphics-protocol/)
  supports direct transfers (`t=d`) of RGB, RGBA or PNG, including chunks
  and zlib compression. Query, transmit, display, crop or delete using
  image and placement IDs. Use `c` and `r` for cell dimensions and `C=1`
  to leave the cursor in place. File paths, shared memory and downloads
  are disabled.

Each transfer accepts up to 16 MiB after Base64 decoding and up to
8,388,608 pixels, with a maximum of 8,192 per axis. Each session keeps
up to 32 images and 64 placements within a 64 MiB budget for pixel data
and playback buffers. Oldest entries leave first. GIFs advance only
while visible. The PTY reports grid pixels and answers CSI `14t` and `16t`.

For compressed Kitty RGB and RGBA images the [decoder](src/pictures.jhp)
inflates the declared number of bytes directly into the final pixel buffer.
[The checked conversion](pixels.jihoop) expands RGB triples backwards in
that buffer. This saves a temporary decoded image of three or four bytes
per pixel. Two proofs cover the packed RGB channels and opaque alpha.

```sh
jihoop test --offline pixels images/kitty images/rejected
jihoop check --offline --cubical-proof out/pixels.jcube pixels.jihoop
jihoop check --offline --cubical-goals out/pixels.jgoals pixels.jihoop
jproof out/pixels.jcube out/pixels.jgoals
```

## Embed a terminal

In your gui application, run `jihoop add jterm` and use `import jterm`.
Match the application's gui revision to jterm's so both
use the same window and event types. The host owns the window, frame,
layout, focus and damage. Embedded terminals leave partial updates to
their host. Give each session a zeroed `jterm.Terminal` and its own
arena. The PTY, scrollback, selection and pending input are independent.
The [standalone loop](src/main.jhp) and [offscreen example](tests/embedded.jhp)
show the calls in context.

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

## Check a change

Run specific cases from the workspace root. The PTY cases use local
sockets and `/dev/ptmx`. Offscreen rendering needs Vulkan.

```sh
jihoop -C jterm test --groups
jihoop -C jterm test --show grid/reflow
jihoop -C jterm test grid/reflow keys/composition pty/command
jihoop -C jterm test search
jihoop -C jterm test pty/isolation render/embedded render/cells
jihoop -C jterm test images render/images cli/imgcat
```

The [optional groups](tests/optional.jhp) `headless` and `wayland` use
`automation.jhp` from a sibling `../jway` checkout, Vulkan and the normal
terminal fonts and keymap. Tests build the private Wayland compositor
automatically. Each case has its own home, display socket and input channel.
The `programs` case follows the selected color in the tui gallery, evaluates
an expression in the Jihoop REPL and saves a file in Vim. The `shell` case
checks that Ctrl+C reaches the foreground job. Neither case needs the
optional Linux `/proc` task children files. Some cases also use Bash and tmux.
Build the sibling programs for `shell` and `programs`.
The `modified_keys` case records the exact PTY bytes. The `vim_keys` case
requires `vi` to launch Vim with `modifyOtherKeys` support (tested on 9.1).

```sh
jihoop -C jsh build
jihoop -C tui build
jihoop -C jterm test headless/shell headless/programs headless/clipboard
jihoop -C jterm test headless/modified_keys headless/vim_keys
jihoop -C jterm test grid/mode_queries grid/mode_aliases grid/mode_limits headless/mode_queries
jihoop -C jterm test grid/synchronized_output render/sync_images
jihoop -C jterm test headless/synchronized_output headless/sync_timeout
jihoop -C jterm test headless/images
jihoop -C jterm test grid/saved_origin grid/page_cursor headless/cursor_context
jihoop -C jterm test headless/mouse headless/tmux headless/default headless/exit
jihoop -C jterm test grid/theme_queries grid/palette_queries headless/color_queries
```

`jihoop -C jterm test wayland/input` checks ordinary key input and Korean
clipboard transfer with the compositor. `headless/clipboard` copies in both
directions between two live jterm clients. `headless/mouse` uses a [Jihoop program](testing/mouse-reader.jhp)
in raw terminal mode to check the exact bytes delivered to the PTY.
The `paste` group checks input ordering, failure and cancellation.
`wayland/paste_return` and `wayland/bracketed_paste` send the paste
shortcut and Enter together on a private display.

Use `wayland/composition` to check preedit cancellation on focus loss and
the PTY bytes after each commit. `wayland/search` finds Hangul in scrollback,
copies across a soft wrap and verifies that search input stays out of the PTY.
`wayland/resize` compares the whole 773×491
grid before and after fullscreen and checks all four PTY sizes.
`wayland/window` compares the 17 px and 9 px grids through jway's EGL and
shared-memory paths. Only this last comparison needs EGL, GLES 2 and a GPU
with linear DMA-BUF support.

`render/damage` compares partial frames with full renders at 100% and 125%.
In the 988×668 fixture, typing and erasing `x` changes two 10×23 cells.
For each operation, `wayland/damage` checks a 1,840-byte SHM snapshot
update. `wayland/vulkan_damage` checks the same texture upload size
and compares the restored output byte for byte. These counts exclude
the client buffer repair and the automation readback.

```sh
jihoop -C jway/examples/vulkan fetch --locked
jihoop -C jterm test render/damage wayland/damage wayland/vulkan_damage
jihoop -C jterm test wayland/input wayland/composition wayland/search wayland/resize
jihoop -C jterm test render/family render/graphics render/cursor keys/selection wayland/selection
jihoop -C jterm test keys/scrollbar wayland/scrollbar wayland/search_buttons
jihoop -C jterm test wayland/window
```

The optional `kwin` group uses a temporary home, a private D-Bus session,
a virtual KWin Wayland output and Qt 6's `qdbus`. The [input helper](testing/kwin-keys.jhp)
checks the socket peer PID and the virtual session before sending input. The input
cases use Fcitx 5 or the IBus Wayland panel and the
matching Hangul engine. The window case uses Spectacle and ImageMagick
to compare the default and shared-memory frames at 988×668 and 508×360.
The resize case checks the pixels and PTY dimensions of a 773×491
window before and after a fullscreen transition in that virtual session.

```sh
jihoop -C jterm test kwin/fcitx kwin/ibus kwin/window kwin/resize
```

`display/wayland` briefly opens a window on the current
desktop without generating input. `compile/linux` cross-builds both Linux
architectures.
