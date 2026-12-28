# Start a shell and check its exit status

Use Git and [Jihoop 0.21.0](https://jihoop-lang.github.io/jihoop/#install) or later.
See [Install with Jihoop](session.md#install-with-jihoop) for source and update options.
Run the commands from a terminal on x86-64 or AArch64 Linux with a local
Wayland session, glibc 2.34+, libxkbcommon and Vulkan 1.1.

## Check the exit status

```sh
jihoop install jterm
jihoop tool run jterm -- --font-size 20 -e /bin/sh
```

Enter `exit 7` in the new window. Once it closes, run `echo $?` immediately in the original shell. Expect `7`. For the default shell, run `jihoop tool run jterm`.

## Try a command

Open a new session with `jihoop tool run jterm`. Type `echo ready` and press Enter. The shell prints `ready`. When you use an input method, jterm underlines the text until you commit it. See [input and selection](input.md) for shortcuts.

![Hangul composition inside jterm](@/jterm.png)

[Troubleshooting](troubleshooting.md)
