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
| Read earlier output | Use the wheel, Shift+PageUp or Shift+PageDown. Move over the right margin to drag the scrollbar. |
| Find text in a standalone window | Ctrl+Shift+F |
| Enlarge, shrink or reset the font | Ctrl+Plus, Ctrl+Minus or Ctrl+0 |
| Interrupt a foreground command | Ctrl+C |
| Move an undecorated Wayland window | Drag the top margin |

The clipboard accepts up to 256 KiB of UTF-8 text per transfer.
Control bytes are filtered and bracketed paste is used when requested by
the application. Pasting line breaks into a shell can run commands.

## Find earlier output

Run `echo ready` in your shell. Press **Ctrl+Shift+F**, type `ready`
and press **Enter** to select the newest match. Press **Enter** again to
search backward or **Shift+Enter** to move forward. Both directions wrap.
You can also use **Up** and **Down** or click the arrow buttons. The bar
moves above the output if it would cover the match. **Ctrl+Shift+C**
copies the match. **Escape** or the close button leaves the text selected.

Search uses the current screen and scrollback. It matches whole characters
and crosses soft wraps. An explicit line break ends a match. The query
stays local while the program runs. Embedded terminals use their host's
shortcuts.

Use the mouse or **Left** and **Right** to move through the query.
Hold **Shift** to select, press **Ctrl+A** to select all, and replace a
selection by typing or pasting. Backspace removes a complete visible
character. The [gui field](https://github.com/jihoop-lang/gui/tree/main/widgets)
keeps the pending composition and clipboard request with the query.
Closing Find discards late replies.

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
at each zoom level. The terminal palette affects the first 16 ANSI colors.
The remaining indexed colors and explicit RGB sequences keep their values.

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
