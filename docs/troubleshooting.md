# Troubleshooting

## The window closes immediately

Check the status in the parent shell. Codes 126 and 127 can indicate a missing or unusable executable. Arguments after `-e` go directly to the program. Use `-e sh -c` with a quoted command for a pipeline.

## Hangul input does not switch

Select Fcitx 5 or IBus in the compositor and check the configured shortcut. With two-set Hangul active, typing `gksrmf` produces `한글`. Underlined text is still being composed.

[Start a shell and check its exit status](start.md) · [Reference](https://github.com/jihoop-lang/jterm/blob/main/README.md)
