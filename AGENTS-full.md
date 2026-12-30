# jterm development guide

## Sessions and input

Keep jterm independent of the shell. Each [PTY session](src/pty.jhp)
owns a single child terminal. Preserve the requested program, every
argument, the working directory and the child's exit status. Keep session
descriptors close-on-exec and reap the child when closing the session.

- Share the loop through [mod.jhp](mod.jhp).
  [Embedded terminals](README.md#embed-a-terminal) borrow the host window.
  Paint inside the assigned rectangle. The host owns focus, layout and
  damage. Use one arena per session, poll hidden PTYs and close each
  session before releasing its arena or window.
- Preserve [VT decoder](src/vt.jhp) state when reads split UTF-8 or control
  sequences. Keep cells and history in [grid.jhp](src/grid.jhp) and
  wrapping in [reflow.jhp](src/reflow.jhp). Keep the grid and PTY size in
  sync. Use tui for cluster boundaries and column widths.
- Draw cells through the public gui API in [view.jhp](src/view.jhp).
  Keep keymaps, clipboard protocols and display polling in Canvas through
  gui. Use `gui.widgets` for the local Find field. Its input stays local.
- Leave language switching and composition to Fcitx 5 or IBus. Display
  `Preedit` temporarily, send `Commit` once and forward unconsumed keys.
  Keep the pending paste ahead of later keystrokes. Discard stale replies
  when focus moves, a session closes or the paste is cancelled.
- Keep [inline images](README.md#inline-images) bounded by transfer, pixel
  and session limits. Accept direct Kitty transfers only. Keep remote
  clipboard writes and title changes disabled.

## Focused checks

After fetching the lock, `jihoop build --offline` builds the terminal with
assets from the pinned gui. Select cases in this checkout. Use Linux local
sockets and `/dev/ptmx` for PTY tests. Offscreen rendering needs Vulkan.

| Change | Cases |
| --- | --- |
| Child arguments and concurrent sessions | `pty/command`, `pty/isolation` |
| Fragmented output and resize | `grid/unicode`, `grid/streams`, `grid/reflow` |
| Composition and paste | `keys/composition`, `paste/input`, `paste/focus`, `paste/timeout` |
| Find and inline images | `search/wrap`, `search/paste_cancel`, `images/inline`, `images/quota` |
| Host coordinates, PTY exit and cells | `render/embedded`, `render/cells` |
| Partial presentation | `render/damage`, `wayland/damage`, `wayland/vulkan_damage` |

## Private displays

Send automated input only to private displays. Keep private session helpers
under `testing/`. Register display and cross-build groups in `tests/optional.jhp`.
Read the [test prerequisites](README.md#check-a-change) before selecting them.

- The `headless` and `wayland` groups use a sibling jway, Vulkan, fonts and
  keyboard data. Use `wayland/composition` for blur and commits and
  `wayland/resize` for fullscreen restoration. Fetch the locked dependencies
  in jway's `examples/vulkan` project before `wayland/vulkan_damage`.
- `wayland/window` compares hardware DMA-BUF and SHM on jway. It needs EGL,
  GLES 2 and a compatible GPU. For the private KWin output, `kwin/window`
  and `kwin/resize` check the grid. Use `kwin/fcitx` or `kwin/ibus` for
  desktop IME changes with the matching Hangul engine.

## Shared tools

Look for problems in dependencies even when only this project shows them.
When you copy a helper, rely on a private API, pack typed values into an
integer or rebuild arguments as text, reduce the problem to a small example.
Check the public API, the revision in use and other callers. Prefer an
existing operation and improve its examples if it was hard to find.

When a shared session changes, repeat the operation in Jem's terminal
panel against the selected jterm commit. The host chooses panel layout
and shortcuts. Keep terminal state and PTY lifetime here.

Fix shared behavior in the component that owns it. Use the smallest useful
change here and test both the owner and the original workflow, including
boundaries and failures. Remove obsolete workarounds. If an upstream fix
is out of scope or its source is unavailable, report the reproducer, impact,
paths, proposed fix and when any remaining workaround can go.

Treat `.jihoop/deps` as a cache. Edit the source checkout. From the consumer
use `jihoop path NAME` to check resolution and `jihoop fetch --local NAME DIR`
to fetch a locked commit. Use `jihoop update NAME --local DIR` to select a
new local commit when intended. Verify the revision before testing.

## Tests and CI

Keep the entry, dependencies and resources in [project.jhp](project.jhp),
targets in [build.jhp](build.jhp) and repeatable jobs in [ci.jhp](ci.jhp).
Write scripts and helpers in Jihoop. Use `std.task` with separate arguments.
Register one file per topic with `pub import` in `tests/main.jhp` or use
`tests/optional.jhp` for groups that need extra tools. Use `std.testing` and
put shared helpers under `testing/`. Do not add private runners.

Give each `pub fn test_name` a stable ID, a short behavior description and
an observable expectation. Use `jihoop test --groups`, `jihoop test --list`
and `jihoop test --show GROUP/CASE` to choose cases. Run each new case by
ID and its group when relevant. Check affected script modes and arguments.
Write guides, default docs and examples in English. Put Korean translations
in `*.ko.md` or `docs/ko/`. Test behavior independently of each edition's
examples. Check changed links, examples and workflow commands.

In each checkout, read the README and local instructions, check Git status
and preserve local work. Reuse valid caches. Leave full suites,
installation sweeps and unrelated optional checks to CI unless requested
or needed to reproduce a failure. Push commits or tags only when authorized.
Report the commit or tag, local results and an Actions link. Leave CI,
deployments and releases running unless asked to monitor them.
