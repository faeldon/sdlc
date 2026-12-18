A handed-off close now lets the main lock go once the child's `Close` commit is made, instead of holding it through the child's push, deploy and cleanup. The new tests and the R11 check pass, but the last full suite run had 3 failures. I fixed all three and they pass when run by name; the suite as a whole hasn't run again since.

**How it works (R1–R10):**
- **Parent:** `_handoff()` sets `LOCK_RELEASE_ENV` to a fresh token, but only when it was given a `release` and holds the lock itself at depth 1. It then reads the child's stderr as it arrives, on the thread that holds the lock, while another thread reads stdout. On the first line that is exactly `RELEASE_LINE` plus its token, it calls `release` once.
- **Failures:** any exception while it waits, an interrupt included, kills the child and waits for it before the exception goes on.
- **Child:** `cmd_close()` takes the new variable out of the environment alongside `LOCK_HELD_ENV`. Right after its own hold is closed, and before it tells the issues, `_hand_back()` sets its depth to 0 and then writes the line. A child that wasn't asked writes nothing and keeps today's behaviour.
- **One addition beyond the spec:** the pipes are read with `errors="replace"`. Reading as the child runs means a non-UTF-8 byte would otherwise raise mid-close and kill the child partway through its landing. R5's test now covers that byte; I watched it fail without the setting.

**Tests added**, all in `tests/test_train.py`. Each failed for the expected reason before the fix, except R6's, which pins behaviour that doesn't change and so passes either way.
- **R1** `test_the_handoff_asks_for_the_release_only_on_its_own_hold`: the token goes to the child only with no hold above or below the parent's own lock.
- **R2** `test_a_handed_off_close_says_it_let_go_after_its_close_commit`: the line is written once, when main's tip is the `Close` commit, the depth is 0 and the issues haven't been told. No line when `_close_commit()` fails.
- **R3, R8:** asserts added to `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`: a child given no token (or an empty one) writes no line and keeps depth 1, and neither variable reaches anything it starts. I removed that test's old `subprocess.run` fake, because the handoff now starts a `Popen`; R1's test covers what it checked.
- **R4** `test_after_the_release_the_childs_lock_is_real`.
- **R5** `test_the_parent_lets_go_when_the_child_says_so`, **R6** `test_a_child_that_never_says_so_is_held_until_it_exits` (three shapes), **R7** `test_a_parent_that_fails_while_waiting_stops_the_child` (`RuntimeError` and `KeyboardInterrupt`). These run a stub `scripts/sdlc.py`, which the in-process test guard refuses, so they are marked `real_processes` as well as `portable` and added to `REAL_PROCESS_TESTS`. The spec said only portable.
- **R9** `test_a_handed_off_close_frees_the_lock_after_its_close_commit`: a real close through `uv` with a `pre-push` hook and a deploy that each wait on a file. On the old release path it failed at the first step: the lock was still held during the push.
- **R11:** the docs are updated, and `checks.md` has the docs check. It exits 0 on this tree and 1 on the files at `HEAD`.
- **R10:** covered by `test_windows.py`'s existing scans.

**Other changes:**
- `_plugin_copy()` and `_script_change()` are shared by both `uv` handoff tests; the existing one now uses them.
- `CLOSING_NAMES` gains the new names.
- `tests/test_archive.py`'s stand-in for `_handoff` now accepts `release`.

**The full run** (`factory.py check 451`): 6992 passed, 3 failed, all from this change:
- 2 failed in `tests/test_archive.py`: its stand-in for `_handoff` didn't accept `release`.
- 1 failed in `tests/test_suite_shape.py`: R6's test took `capsys` and never used it.

**plan.md:** written first. It now also says:
- `_inherited()` keeps the spec's set and its token together, as one per-thread dict from lock file to token.
- The `Popen` uses `errors="replace"`.
- Which helpers the tests share.
- Why R5–R7 are `real_processes`.

Nothing is left in `notes.md`, and the tree is uncommitted. The last `git status` didn't run because the machine was short of slots; no commit was made.

- UNTESTABLE: none
- PERSON: after this lands, in the first close of a later change that touches `scripts/`, run `uv run --quiet --script scripts/sdlc.py inbox-commit` from another session while that close pushes or deploys, and check it commits at once; the maintainer. This change's own close won't show it, because its parent is the old code.

No decisions raised.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "handoff or hand_back or release or lets_go or says_so or stops_the_child or frees_the_lock or hands_off"
$ uv run --group dev pytest -q -n 4 tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_archive.py -k "hands_off or handoff or hands_the_rest or fixture_it_never_uses"
$ uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_modules.py tests/test_land.py::test_the_boundary_set_is_named tests/test_deploy.py tests/test_suite_shape.py tests/test_archive.py
$ sh /tmp/check451.sh
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
