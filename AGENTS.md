# Working on jterm

Read the [README](README.md), check `git status` and preserve local edits.

- Keep one PTY per session. Pass the program and its arguments unchanged
  and preserve the child status. Service hidden sessions without blocking.
- Retain partial UTF-8 and VT sequences between reads. Draw preedit locally
  and send each IME commit once. Match grid and PTY dimensions on resize.
- Send automated input only to a private display.

Fetch missing pins with `jihoop fetch --locked`. For grid work, run
`jihoop test --offline grid/unicode grid/reflow` without a display.
Leave full suites to CI. Push only when authorized. Monitor CI only on request.

Use the relevant section of [AGENTS-full.md](AGENTS-full.md) for
[sessions and input](AGENTS-full.md#sessions-and-input),
[focused checks](AGENTS-full.md#focused-checks),
[private displays](AGENTS-full.md#private-displays),
[shared tools](AGENTS-full.md#shared-tools)
or [tests and CI](AGENTS-full.md#tests-and-ci).
