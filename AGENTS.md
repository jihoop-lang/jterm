# Working across the Jihoop Project

This workspace contains independent Git repositories. Read the README and
local instructions in each repository you touch. Check its Git status and
preserve the user's work. Write `AGENTS.md` files in English. For a new
project, point its local guide to `../.github/AGENTS.md` and describe its
own design decisions and test commands.

## Improve the tools you use

Every project can improve its dependencies. Apply this principle to any
library, framework, tool or language, including ones added in the future.
One real application can reveal a shared bug or a missing capability.
Look for these opportunities even when the request only mentions the app.

1. While building a feature, notice where you copy helpers, depend on private
   details, pack typed values into integers or reconstruct arguments as text.
   Reduce the problem to a small example and state the expected behavior.
   Judge the cost by its effect on correctness and maintenance. Line count
   alone is a poor guide.
2. Check the public API, the revision the caller actually uses and how other
   callers solve the same problem. Follow the problem through dependencies
   until you find the component responsible for the behavior.
3. Use an existing API when it fits. If it was hard to discover, improve its
   documentation or examples. When a shared fix is in scope, correct the bug
   or add the smallest useful capability in the component that owns it. Use
   the improvement in the original caller. Keep product decisions in the app.
   Avoid adding public APIs for hypothetical needs.
4. Test the behavior in the owning component and the original user workflow.
   Cover boundary and failure cases, check affected consumers and remove
   obsolete workarounds. Keep default docs and examples in English and
   Korean translations in `*.ko.md` or `docs/ko/`. Test program behavior
   independently of how each edition presents its examples.
5. Before finishing, review any remaining workarounds. If an upstream fix
   is outside the task or the source is unavailable, report the reproducer,
   impact, relevant paths and a concrete proposed fix. Keep any necessary
   workaround small and explain when it can go.

## Examples of where to make a change

- If Backspace in Jem splits a visible character, check `tui/src/unicode.jhp`.
  Test the character boundary in tui and replay the edit in Jem. Cursor
  placement and undo decisions belong in the editor.
- If a future GUI app must implement Tab navigation in every dialog, check
  whether the framework can handle focus traversal. Add that capability
  there if missing. The app chooses the controls and their order.
- A manual that needs to repair generated links may expose a Folio bug.
  A repeated proof workaround may point to a missing lemma in libmath.
- For language semantics, check `jihoop/compiler`. Check `jihoop/lib/std`
  for shared operations, `jihoop/lib/libjihoop` for OS interfaces,
  `jihoop/compiler/pkg` for dependency resolution and `jihoop/compiler/tools`
  for installation.

## Write tests for people

Keep the project entry, dependencies and runtime resources in `project.jhp`.
Use `build.jhp` for build targets and `ci.jhp` for jobs that developers and
CI can run with the same arguments. Write scripts and helpers in Jihoop.
Use `std.task` for child processes with separate arguments.

Register default groups in `tests/main.jhp` and groups that need extra
tools in `tests/optional.jhp`. Import a file per topic with `pub import`.
Give each `pub fn test_name` a stable ID, a short behavior description and
an observable expectation. Use `std.testing` and put shared helpers under
`testing/`. Do not add private test runners.

Use `jihoop test --groups` for an overview, `jihoop test --list` for IDs and
`jihoop test --show GROUP/CASE` to inspect the actual test. Run each new
case by ID. Include its group when the surrounding cases are relevant.
See `jihoop doc testing` and `jihoop doc tasks` for examples.

## Local verification and CI

- Run the smallest checks that exercise the change. Select cases with
  `jihoop -C REPO test GROUP/CASE` or choose a focused group. Check a relevant
  consumer when changing shared behavior. For documentation and CI changes,
  check the affected examples, links or workflow commands.
- For typing changes, cover accepted and rejected programs. For scripts,
  exercise the affected execution modes and argument handling. Keep Jihoop
  buildable from the bundled seed. Use an ordinary stage 1 build locally.
- Leave full repository and workspace suites, installation sweeps and
  unrelated optional checks to CI. Run them locally only on explicit
  request or when needed to reproduce a specific failure. Reuse valid
  caches. Do not clear them just to repeat a successful check.
- Jihoop release CI handles the stage 2/3 comparison, seed reproduction,
  packaging and archive checks on version tags. Do not repeat these locally
  before a push or release. Run a relevant step locally only when explicitly
  requested or debugging that step.
- Push commits or tags only when authorized. After pushing, report the
  commit or tag, local checks and an Actions link. Leave CI, deployments
  and releases running asynchronously. Do not watch, poll, sleep or block
  on completion unless the user explicitly asks. Distinguish checks that
  passed locally from remote results that are still unknown.

## Workspace setup

- If needed, run `./jihoop/bootstrap/stage1` from the workspace root and put
  `$PWD/jihoop/out` on PATH. See `.github/CONTRIBUTING.md` for full setup.
- Edit the source repository. Treat `.jihoop/deps` as a cache. From the
  consumer's manifest directory, `jihoop path NAME` shows the resolved path
  and `jihoop fetch --local NAME DIR` fetches a locked commit. To test a new
  local commit selected by the manifest, use `jihoop update NAME --local DIR`.
  Check that the consumer uses the intended revision.

## Working on jterm

The shared instructions above come from the [workspace guide](../.github/AGENTS.md).
When refreshing them, keep this section with the project.

- Keep jterm independent of the shell. Each session in `src/pty.jhp` owns
  one PTY. Pass the program and its arguments unchanged to the child and
  preserve its exit status.
- Share the session loop through `mod.jhp`. Embedded terminals borrow the
  host window and paint within their rectangle. Keep session descriptors
  close-on-exec and service hidden PTYs without blocking the UI thread.
- A PTY read can split a UTF-8 character or an escape sequence. Preserve
  decoder state across reads in `src/vt.jhp`. Keep screen state in
  `src/grid.jhp` and line wrapping on resize in `src/reflow.jhp`. Use
  `tui` for character boundaries and column widths.
- Draw cells through the public `gui` API in `src/view.jhp`. Keep keyboard
  layouts, clipboard protocols and display polling in `canvas` through `gui`.
  Use `gui.widgets` for the local search field. On resize,
  keep the grid and the PTY dimensions in sync.
- Leave language switching and composition to the desktop input method
  (Fcitx 5 or IBus). Display `Preedit` locally and send each `Commit` to
  the PTY exactly once. Handle unconsumed keystrokes as terminal input.

### Focused checks

From the workspace root, run `jihoop -C jterm build` and inspect
`jihoop -C jterm test --list`. Select cases with `jihoop -C jterm test GROUP/CASE`.
Register core groups in `tests/main.jhp` and display or cross-build groups in
`tests/optional.jhp`. Keep private display helpers in `testing/`.

- Use `pty/command` for argument passing, `grid/unicode` for fragmented
  input, `grid/reflow` for wrapping and `keys/composition` for text input.
- Use `pty/isolation` for multiple sessions, `render/embedded` for host
  coordinates and PTY exit, and `render/cells` for offscreen drawing.
  Use `render/damage` and `wayland/damage` for cell updates. Fetch the
  locked `jway/examples/vulkan` dependencies before `wayland/vulkan_damage`.
  Use `wayland/composition` for
  focus and preedit, `wayland/resize` for fullscreen restoration and
  `wayland/window` for a hardware DMA-BUF and SHM comparison on jway.
  The optional `kwin/window` and `kwin/resize` cases exercise a desktop
  compositor with the same grid.
- Send automated input only to private displays. Use the `headless` and `wayland`
  groups for interaction. For desktop input method changes, select
  `kwin/fcitx` or `kwin/ibus` on the private Wayland session. See the
  [test prerequisites](README.md#check-a-change) before running optional cases.
