# jterm

Run the Jihoop REPL on Jihoox, or open a shell and search scrollback on Linux.

- [Open a shell](start.md)
- [Examples](#examples)

## Guides

- [Jterm on Jihoox](jihoox.md) ![](@/jihoop/computer.svg) Start Jihoop or Jsh in JWC or directly on the display.
- [Keys and selection](input.md) ![](@/jihoop/typewriter.svg) Compose text, copy a selection and scroll back through earlier output.
- [Inline images](images.md) ![](@/jihoop/picture.svg) Print a picture to the grid, play a GIF and check transfer limits.
- [Embed a terminal](embed.md) ![](@/jihoop/computer.svg) Give a gui window its own PTY, event loop and scrollback.

## Examples

See how commands, tables and images share the same grid.

### Text composition

![jsh listing shortcuts with the next command under composition](@/jterm.png)

The program receives the text when you commit it. [Keys and selection →](input.md)

### ANSI colors and borders

![Syntax colors and a continuous box border in bat](@/gallery.png)

With bat installed, run `bat --theme=ansi folio.toml` in the checkout. [Session settings →](session.md)

### Print a picture

![Shell prompt below an inline image](@/images.png)

Try `jterm --imgcat hello.png` inside jterm. [Inline images →](images.md)

## Resources

- [Session settings](session.md) Choose a command, font and rendering path.
- [Troubleshooting](troubleshooting.md) Diagnose a closing window or a missing input method.
- [tui](https://jihoop-lang.github.io/tui/) Build an app that draws on the terminal grid.
- [GitHub ↗](https://github.com/jihoop-lang/jterm) Browse the jterm source, examples and test plan.
