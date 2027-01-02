# Type, select and copy text

![Korean text under composition in jsh](@/jterm.png)

## Composition and shortcuts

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
| Read earlier output | Use the wheel, Shift+PageUp or Shift+PageDown. Drag the scrollbar in the margin, by default on the right. |
| Find text in a standalone window | Ctrl+Shift+F |
| Switch between Iris and Iris Light in the standalone window | Ctrl+Shift+P |
| Reload the configured theme | Ctrl+Shift+R |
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

## Find earlier output

Run `echo ready` in your shell. Press **Ctrl+Shift+F**, type `ready`
and press **Enter** to select the newest match. Press **Enter** again to
search backward or **Shift+Enter** to move forward. Both directions wrap.
You can also use **Up** and **Down** or click the arrow buttons. The bar
switches edges if it would cover the match. **Ctrl+Shift+C**
copies the match. **Escape** or the close button leaves the text selected.

Search uses the current screen and scrollback. It matches whole characters
and crosses soft wraps. An explicit line break ends a match. The query
stays local while the program runs. Embedded terminals use their host's
shortcuts.

Try `printf 'abc\t한글\n'` at the start of a line. With the default tab
stops, Find and Copy treat the gap after `abc` as five spaces, even after
you narrow the window. If a wide character wraps with one column left,
that unused column adds no space.

Use the mouse or **Left** and **Right** to move through the query.
Hold **Shift** to select, press **Ctrl+A** to select all, and replace a
selection by typing or pasting. Backspace removes a complete visible
character. The [gui field](https://github.com/jihoop-lang/gui/tree/main/widgets)
keeps the pending composition and clipboard request with the query.
You can press **Enter** immediately after pasting. Find waits for the
query and counts each navigation key you press while the clipboard
responds. Editing the query or leaving the window cancels the pending
search. Closing Find discards late replies.

![Finding Prompt in the output of grep](@/find.png)

## Check a terminal mode

Applications can check a mode before changing it and restore the user's
settings on exit. For example, a program can send `CSI ? 2004 $ p` to
check bracketed paste. jterm replies with `CSI ? 2004 ; 1 $ y` when
enabled or `CSI ? 2004 ; 2 $ y` when disabled. The spaces separate
bytes in the notation. These queries leave the mode unchanged.

jterm answers one mode per DECRQM query. A status of `0` means the
mode is unknown. For ANSI insert mode use `CSI 4 $ p`. For DEC private
modes add `?` before the number.

| DEC mode | Setting |
| --- | --- |
| 1, 6, 7, 25 | Application cursor keys, origin relative to the scroll region, automatic wrap, visible cursor |
| 47, 1047, 1049 | Alternate screen active |
| 1000, 1002, 1003 | Mouse reporting on press and release, on drag, or on all motion |
| 1004, 1006, 2004 | Focus events, SGR mouse encoding, bracketed paste |
| 2026 | Synchronized output |

## Show a complete frame

Applications can group a redraw between `CSI ? 2026 h` and `CSI ? 2026 l`.
jterm keeps the previous frame visible while it reads the new text and
images. Keyboard input, composition and terminal queries still work.
If the closing sequence never arrives, jterm shows the new frame after
one second.

Use `CSI ? 2026 $ p` to check support. The reply ends in `1 $ y` during
a redraw or `2 $ y` between redraws. Repeating the opening sequence
keeps the original deadline. Resizing the grid, resetting the terminal
or reaching the end of the PTY also ends the update. jterm can show a
frame early to keep both sets of images within its 64 MiB budget.

## Grid and scrollback

jterm sets `TERM=xterm-256color` and `COLORTERM=truecolor`. It handles
common VT cursor and editing commands, ANSI and RGB colors, scroll
regions, alternate screens, application cursor keys, mouse reporting
and focus events. Try `vim`, `tmux` or the workspace's `tui` gallery.
The primary screen rewraps on resize. The application receives the new
PTY dimensions.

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

Programs can check the theme before choosing colors. The query
`CSI ? 996 n` returns `CSI ? 997 ; 1 n` for dark or `CSI ? 997 ; 2 n` for
light. A program can opt into [palette notifications](https://contour-terminal.org/vt-extensions/color-palette-update-notifications/)
with `CSI ? 2031 h` and turn them off with `CSI ? 2031 l`. A palette change
sends the same report even if the light or dark mode stays the same.
Reloading unchanged colors sends nothing. OSC 10, 11
and 12 report the default text, background and cursor colors even when
an application has set different colors for the current text.

For example, with a background of `#171922`, `OSC 11 ; ? BEL` returns
`OSC 11 ; rgb:1717/1919/2222 BEL`.
OSC 4 accepts palette indices from 0 through 255. A request such as
`OSC 4 ; 1 ; ? ; 196 ; ? ST` gets two replies in order. Each response
uses the same terminator as the request. Spaces here separate fields
for readability. Queries are read-only. A batch with an invalid field
or a color assignment gets no reply.

![ANSI syntax colors and a continuous box border in bat](@/gallery.png)

The grid starts at 96 × 28 and supports up to 512 columns and 256 rows.
The main screen and its history share 1,024 rows. A cell holds up to
37 bytes for a character cluster. In insert mode, an emoji such as `❤️`
shifts the text after it by two cells even if its bytes arrive separately.
With wrapping disabled, a heart that gains its variation selector in the
last column stays in that column and copies as the complete emoji.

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
