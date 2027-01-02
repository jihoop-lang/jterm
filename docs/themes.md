# Customize jterm

`--theme NAME|PATH` selects a profile. `--check-theme NAME|PATH` validates
the profile, terminal settings and assets without a display.
**Ctrl+Shift+P** switches between Iris and Iris Light in this window. **Ctrl+Shift+R**
reloads the configured profile. Both shortcuts leave the shell running and
keep the configuration file unchanged.

## Choose a theme

The first available setting wins. The configuration directory is
`$XDG_CONFIG_HOME` or `$HOME/.config`.

1. `--theme NAME` or `--theme PATH` before `-e` or `--`
2. `JTERM_THEME`
3. `jterm/theme.json` in the configuration directory
4. `GUI_THEME`
5. `gui/theme.json` in the configuration directory
6. The built-in `iris` profile

The built-in names are `iris` and `light`. Installed
profiles use `gui/themes/NAME/theme.json`. Both `jterm/theme.json` and
`gui/theme.json` accept a full profile or a single `theme` key with the
selected name. Font and image paths are relative to the defining file.

If an automatic setting is invalid, startup reports the error and tries
Iris. An invalid explicit `--theme` stops startup before the shell runs.
A failed reload keeps the last working appearance. Correct the file and
press **Ctrl+Shift+R** again.

## Profile fields

`overrides.jterm.base` selects the starting profile. Shared fields apply
next, followed by the remaining fields in `overrides.jterm`. Use `colors`
and `controls` for shared colors and widget styling. Set terminal layout,
cursor and scrollbar behavior independently in `apps.jterm`.

The shared `controls` switches `underline` and `highlight` affect the
default toolbar buttons. `flat_panels` affects the floating Find panel
and notifications. Toolbar and Find backgrounds can be replaced in `parts`.

`colors` accepts `#RGB` and `#RRGGBB`. `light` reports the background
brightness to programs. `gradients` accepts top and bottom colors for
`background`, `surface`, `raised`, `accent`, `selected` and `hover`.
`font` supplies interface text. `mono_font` takes precedence over
`JTERM_FONT` for the grid. `icons` maps a symbol name to a local image.
jterm uses `Terminal`, `Search`, `Add`, `Minus`, `Refresh`, `Moon`, `Sun`,
`Up`, `Down` and `Close`.

## Component painting

Set `parts` at the root or in `overrides.jterm`. Each named part replaces
the default background with its ordered `layers` array. An empty array
leaves the background clear. Layer fields include `fill`, `opacity`,
`inset`, `radius`, `stroke`, `edge`, `size`, `path` and `when`.
On a part, `inset` specifies left, top, right and bottom spacing around its
content and `ink` sets text or icon color. Button insets leave the full
button clickable. Track and thumb layers only affect the drawing.

| Part | Supported states |
| --- | --- |
| `jterm.toolbar`, `jterm.title` | Normal |
| `jterm.tool` | `hover`, `pressed` and `selected` for the active Find button |
| `jterm.search` | `focused` |
| `jterm.search_button`, `jterm.track`, `jterm.thumb` | `hover` and `pressed` |

## Terminal settings

Inside `apps.jterm`, measurements use logical pixels unless specified.
Unknown keys, duplicates and invalid values reject the profile.

| Setting | Values and effect |
| --- | --- |
| `font_size` | 9–48. The default is 17. `--font-size` overrides this setting. |
| `padding_x`, `padding_y` | 0–128 per side. Padding shrinks in a narrow pane to protect the grid. |
| `toolbar` | `none` (default), `top`, `bottom`, `left` or `right`. Only the standalone window draws it. Side strips use a compact title and zoom readout. |
| `toolbar_size`, `toolbar_gap` | Strip thickness 32–96 (default 48) and gap 0–24 (default 8). Controls shrink to fit small windows. |
| `toolbar_items` | A nonempty ordered list. Use each of `title`, `space`, `zoom_out`, `scale`, `zoom_in`, `find`, `palette` and `reload` at most once. `space` expands and `scale` resets zoom. |
| `search` | Dock at `top` or `bottom`. Add `-left`, `-center` or `-right` for a floating card. It changes edges to reveal the current match. |
| `search_style` | `icons` (default) or `command` for a monospaced prompt with clickable key names. |
| `frame` | `none`, `line` or `ring`. The frame needs space in the padding. |
| `cursor`, `cursor_color` | `block`, `bar`, `underline` or `outline` plus a hex color. A program can request a different cursor shape. |
| `blink_ms` | 0 for steady, or 100–5000 milliseconds per phase. Focus loss and Find pause blinking. |
| `scrollbar`, `scrollbar_width` | `left`, `right` or `off` and a 2–32 pixel target within the available margin. |
| `scrollbar_auto_hide` | `true` by default. Use `false` to show the thumb whenever there is scrollback. |
| `opacity` | 0–100 percent for the grid background. The default is 100. |
| `background_image`, `image_opacity` | Local image path and opacity from 0–100 percent, default 30. The image covers the pane and is cropped around its center. |
| `ansi` | Exactly 16 hex colors in index order. Already visible cells and scrollback follow the new palette. |

The background, optional image and grid are separate layers. Text,
controls and explicit cell backgrounds stay opaque. An embedded terminal
shows the host frame through translucent areas. Indexed colors 16–255
and explicit RGB text keep their values. See [color queries](input.md)
and [embedding](embed.md) for application behavior.
