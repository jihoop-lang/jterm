# Install and configure jterm

## Install a release

[jpm](https://github.com/jihoop-lang/jpm) installs a matching GitHub release
or asks jbuild to compile the selected commit. Both paths use
[release.jbuild](../release.jbuild) to ship Nanum Gothic from the locked gui
revision. Installing jterm needs no jway checkout or display tests.

```sh
jpm install jterm --tag v0.4.1
jterm
```

Omit `--tag` to follow the default branch with `jpm update jterm`. Choose `--binary` to
require a release or `--source` to build locally. Use Jihoop 0.16.1 and jbuild 0.2.0
for source builds. This release uses gui 0.4.1 and tui 0.2.0.

## Build and launch a program

Run [jbuild](https://github.com/jihoop-lang/jbuild) from inside the jterm
checkout. The first build fetches the compress, image, gui and tui releases
specified in [jihoop.jihoop](../jihoop.jihoop). [jihoop.lock](../jihoop.lock)
records the exact commits for offline builds.
`out/assets` points to the fonts in the selected gui checkout.

```sh
jbuild build
./out/jterm
```

In a Jihoop workspace, you can obtain the exact commits from sibling Git
histories without contacting GitHub. Run from the workspace root.

```sh
(cd jterm && ../jihoop/out/jihoop fetch --local compress ../compress --local image ../image --local gui ../gui --local tui ../tui)
jbuild -C jterm build
./jterm/out/jterm
```

## Pass a command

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
