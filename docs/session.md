# Install and configure jterm

## Install with Jihoop

Use Git and [Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main).
Jihoop builds the entry in [project.jhp](../project.jhp) and installs Jihoop Gori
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

## Build and launch a program

Run `jihoop build` in the jterm checkout to build the terminal with
[build.jhp](../build.jhp). The first build fetches canvas, compress, image, gui
and tui from `main`. Run `jihoop fetch` to refresh them.
`out/assets` points to the fonts in the selected gui checkout.

```sh
jihoop build
./out/jterm
```

In a Jihoop workspace, you can fetch `main` from sibling Git
repositories without contacting GitHub. Run from the workspace root.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local canvas ../canvas --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
jihoop -C jterm build --offline
./jterm/out/jterm
```

## Pass a command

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

Place `--theme NAME|PATH` before `-e` or `--`.
See [Customize jterm](themes.md) for toolbar and search placement,
backgrounds, live switching and ANSI colors.

## Display and fonts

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
