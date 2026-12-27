# Install and configure jterm

## Install with Jihoop

Use Git and a [Jihoop build from main](https://github.com/jihoop-lang/jihoop/tree/main).
The catalog and installer were added after the `v0.19.0` tag.
Jihoop builds the entry in [project.jhp](../project.jhp) and installs Nanum Gothic
from the locked gui revision. Installation needs no jway checkout.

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
[build.jhp](../build.jhp). The first build fetches compress, image, gui and tui.
[jihoop.lock](../jihoop.lock) records the exact commits for offline builds.
`out/assets` points to the fonts in the selected gui checkout.

```sh
jihoop build
./out/jterm
```

In a Jihoop workspace, you can obtain the exact commits from sibling Git
histories without contacting GitHub. Run from the workspace root.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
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
./jterm/out/jterm -- sh -c 'ls -la | less'
```

## Display and fonts

The runtime needs x86-64 or AArch64 Linux, glibc 2.34 or later,
`libxkbcommon.so.0`, a local Wayland session and a Vulkan 1.1
driver. PTY creation uses `/dev/ptmx` and the Linux `TIOCGPTPEER` ioctl.
Mesa lavapipe works for software rendering. Set `JIHOOP_GUI_SHM=1`
to force Wayland shared memory.

The default font size is 17 logical pixels, adjustable from 9 to 48.
jterm looks for Hack, Adwaita Mono or Liberation Mono and uses gui's
Nanum Gothic fonts for Korean and fallback. Set `JTERM_FONT` to the path
of a TrueType file to select another primary face. If you move the binary,
set `JIHOOP_GUI_ASSETS` to the absolute path of the assets. From the
jterm checkout, use `export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`.
