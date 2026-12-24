# Start a shell and check its exit status

Use jpm on x86-64 or AArch64 Linux with a local Wayland session, glibc 2.34+, libxkbcommon and Vulkan 1.1. Run the following from a terminal.

## Check the exit status

```sh
jpm install jterm --tag v0.4.0
jterm --font-size 20 -e /bin/sh
```

Enter `exit 7` in the new window. Once it closes, run `echo $?` immediately in the original shell. Expect `7`. For the default shell, start `jterm` without arguments.

## Try Korean input

Open a new session with `jterm`. Enable Hangul in your desktop input method and type `echo 한글`. Notice the underline before you commit the last syllable. See [input and selection](input.md) for shortcuts.

![Hangul composition inside jterm](@/jterm.png)

[Troubleshooting](troubleshooting.md)
