# Start a shell and check its exit status

Use Git and a [Jihoop build from main](https://github.com/jihoop-lang/jihoop/tree/main).
The [catalog and installer](session.md#install-with-jihoop) were added after `v0.19.0`.
Run the commands from a terminal on x86-64 or AArch64 Linux with a local
Wayland session, glibc 2.34+, libxkbcommon and Vulkan 1.1.

## Check the exit status

```sh
jihoop install jterm
jihoop tool run jterm -- --font-size 20 -e /bin/sh
```

Enter `exit 7` in the new window. Once it closes, run `echo $?` immediately in the original shell. Expect `7`. For the default shell, run `jihoop tool run jterm`.

## Try Korean input

Open a new session with `jihoop tool run jterm`. Enable Hangul in your desktop input method and type `echo 한글`. Notice the underline before you commit the last syllable. See [input and selection](input.md) for shortcuts.

![Hangul composition inside jterm](@/jterm.png)

[Troubleshooting](troubleshooting.md)
