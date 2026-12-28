# jterm

Run a shell, search scrollback and view images in a Wayland terminal.

- [Open a shell](start.md)
- [Examples](#examples)

## Guides

- [Keys and selection](input.md) ![](@/jihoop/typewriter.svg) Compose text, copy a selection and scroll back through earlier output.
- [Inline images](images.md) ![](@/jihoop/picture.svg) Print a picture to the grid, play a GIF and check transfer limits.
- [Embed a terminal](embed.md) ![](@/jihoop/computer.svg) Give a gui window its own PTY, event loop and scrollback.

## Examples

See how a shell, a full-screen program and an image share the same grid.

### Text composition

![Fcitx 5 preedit in a jsh session](@/jterm.png)

The program receives the text when you commit it. [Keys and selection →](input.md)

### True color

![The tui palette at 74 columns](@/gallery.png)

The tui gallery draws its palette on the alternate screen. [Session settings →](session.md)

### Print a picture

![Shell prompt below an inline image](@/images.png)

Try `jterm --imgcat hello.png` inside jterm. [Inline images →](images.md)

## Resources

- [Session settings](session.md) Choose a command, font and rendering path.
- [Troubleshooting](troubleshooting.md) Diagnose a closing window or a missing input method.
- [tui](https://jihoop-lang.github.io/tui/) Build an app that draws on the terminal grid.
- [GitHub ↗](https://github.com/jihoop-lang/jterm) Browse the jterm source, examples and test plan.
