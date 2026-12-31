# Jterm on Jihoox

Boot the Jihoox desktop image. At the `jihoox>` prompt, enter
`jihoox.gui()`. In JWC, press **Ctrl+G**, release the keys, then press
**Enter** to open Jterm. To use the whole display directly from the
Jihoox prompt, run `:run /bin/jterm`.

## Try the Jihoop REPL

At the `jihoop>` prompt enter these lines one at a time.

```text
:help
let six = 6
six * six + six
println("안녕하세요, Jihoox!")
fn twice(n: i64) -> i64 { n * 2 }
twice(21)
```

Both calculations return `42`. In JWC, press **Ctrl+G**, then **M** to
maximize the window. Enter `six * 7` to use the same declaration in
the resized terminal. Type `:quit` to close the session.

![The Jihoop REPL, Korean output and two calculations in Jterm on Jihoox](@/jihoox.png)

## Choose a program

Run one command at a time from the Jihoox prompt.

```text
:run /bin/jterm -- --ko
:run /bin/jterm -- --no-hold -- /bin/jsh
:run /bin/jterm -- -- /bin/jihoop --help
```

The first `--` belongs to the Jihoox launcher. Jterm accepts
`[--ko|--en] [--hold|--no-hold] [-- PROGRAM [ARG ...]]`.
Use `--` or `-e` before the program to pass every argument literally.
The default is `/bin/jihoop repl`. With a program, Jterm keeps the output
and exit code visible until you press Enter or Esc. Use `--no-hold` for
an interactive shell or `--hold` to review a finished REPL.
Jterm returns the child's status after displaying its final output.

## Input and history

| Action | Keyboard or pointer |
| --- | --- |
| Switch between English and Korean two-set input | Ctrl+Shift+K or click EN / 한 |
| Select text, a word or a wrapped line | Drag, double-click or triple-click |
| Copy or paste within this window | Ctrl+Shift+C, Ctrl+Shift+V or the toolbar |
| Read earlier output | Wheel, drag the scrollbar or Shift+Page Up / Page Down |
| Go to the oldest or newest output | Shift+Home, Shift+End |
| Request close | Ctrl+Shift+Q or the close button |

The keyboard starts in English even with `--ko`. While a Korean syllable
is underlined, Backspace retracts one key and Esc cancels the syllable.
The child receives each committed syllable once. A close request for a
running program asks for confirmation. Esc keeps it running. Enter
stops its process group.

Jihoop and Jsh read keys directly in raw mode, including Ctrl+C and
Ctrl+D. When a program waits for a line in cooked mode, a local input
field appears at the bottom. Use arrows, Home, End, Delete and Backspace
to edit the line. Enter submits it. Ctrl+D sends the remaining text
and closes input. Ctrl+C stops the process group. The field accepts
one line of up to 4,096 UTF-8 bytes. Multi-line paste is refused there.

## Limits and services

Each Jterm owns one private Jihoox console. The terminal queues up to
128 KiB of input, retries short writes and reads stdout and stderr in
write order. The local clipboard holds 64 KiB. The shared VT grid uses
up to 256 columns, 128 visible rows and 384 rows including history.
The native renderer shows the first frame of direct inline images.
Transfers are limited to 1 MiB, decoded images to 262,144 pixels and
the image cache to 2 MiB. Desktop clipboard sharing, Find and animated
playback are available in the Linux build.

Jterm uses the Jihoox window and session APIs, a CPU surface and Gori
fonts. The desktop builds of JWC and Jterm request console, files,
clock, threads and tasks so the guest compiler can run. A child can
only request services already granted to its parent.

## Build and test on the host

Use Jihoop 0.30.0 or later and a matching Jihoox checkout with
`jihoox.session.waiting`. From the jterm checkout, run the following.

```sh
(cd ../jihoox && jihoop build sdk --offline)
jihoop fetch --locked
export JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib"
jihoop build jihoox --offline -O3
jihoop test --offline jihoox
```

The JX64 program is `out/jihoox/jterm`. The desktop image provides
`/bin/jterm`, `/bin/jihoop`, `/bin/jsh` and the fonts in `/assets/gui`.
Host tests use offscreen surfaces. They replay the changed rectangles
and compare every pixel with a fresh render.
