# Type, select and copy text

![Korean text under composition in jsh](@/jterm.png)

## Composition and shortcuts

Switch languages with the shortcut configured in Fcitx 5 or IBus.
jterm displays the current composition with an underline and sends only
committed text to the program. For example, enable Hangul in your desktop
input method and type `gksrmf` with the two-set layout to enter `한글`.
If the desktop leaves Shift+Space unassigned, it types a space.

Choose the input method in the Wayland compositor's settings. jterm
uses `text-input-v3` to report the cursor position without sharing the
terminal contents. If the input method is unavailable, ordinary
layout-aware keys still work.

| Action | Shortcut |
| --- | --- |
| Select text | Drag with the left button. Hold Shift if the app tracks the mouse. |
| Copy the selection or paste text | Ctrl+Shift+C or Ctrl+Shift+V. Shift+Insert also pastes. |
| Read earlier output | Mouse wheel or Shift+PageUp and Shift+PageDown |
| Enlarge, shrink or reset the font | Ctrl+Plus, Ctrl+Minus or Ctrl+0 |
| Interrupt a foreground command | Ctrl+C |
| Move an undecorated Wayland window | Drag the top margin |

The clipboard accepts up to 256 KiB of UTF-8 text per transfer.
Control bytes are filtered and bracketed paste is used when requested by
the application. Pasting line breaks into a shell can run commands.

## Grid and scrollback

jterm sets `TERM=xterm-256color` and `COLORTERM=truecolor`. It handles
common VT cursor and editing commands, ANSI and RGB colors, scroll
regions, alternate screens, application cursor keys, mouse reporting
and focus events. Try `vim`, `tmux` or the workspace's `tui` gallery.
The primary screen rewraps on resize. The application receives the new
PTY dimensions.

![The interactive tui palette at 74 columns and 20 rows](@/gallery.png)

The grid starts at 96 × 28 and supports up to 512 columns and 256 rows.
The main screen and its history share 1,024 rows. A cell holds up to
32 bytes for a character cluster. In insert mode, an emoji such as `❤️`
shifts the text after it by two cells even if its bytes arrive separately.
With wrapping disabled, a heart that gains its variation selector in the
last column stays in that column and copies as the complete emoji.

For color emoji, install Noto Color Emoji
and a compatible PangoCairo (`libpangocairo-1.0.so.0`). Run
`jihoop test emoji/colors` to check rendering. Without color support,
jterm tries Noto Emoji or Symbola outlines. Joined emoji may then show
only the first component. jterm ignores title changes and remote clipboard
writes.
