---
id: 451
slug: a-handed-off-close-lets-the-lock-go-after-its-close-commit
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 451 — A handed-off close lets the main lock go once its Close commit is made · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/closing.py`: `LOCK_RELEASE_ENV`, `RELEASE_LINE` (new names); `_inherited()` (new: on
  `_LOCK_DEPTH`, a thread-local dict of each lock file `_inherit_lock()` recorded to the token its
  parent asked on, empty when none: the spec's set and token in one); `_inherit_lock(home, held,
  release=None)` records it; `_hand_back(home)` (new) zeroes the inherited depth, then writes the
  line; `_handoff(..., release=None)` asks only on its own depth-1 hold, starts a `Popen`
  (`encoding="utf-8"`, `errors="replace"`, so a stray byte can't stop the wait and kill the child)
  and reads stderr on the thread that holds the lock, stdout on another, kill and wait on any
  exception; `_run_close_steps()` passes `release=hold.close` to the merged handoff and calls
  `_hand_back(main)` after each `hold.close()`; `cmd_close()` pops `LOCK_RELEASE_ENV` with
  `LOCK_HELD_ENV`. Reuses `_lock_path()`, `_lock_depth()` and the `ExitStack` already there.
- `scripts/closing.py` docs: the module docstring, the comment above `_LOCK_DEPTH`, and the
  docstrings of `_inherit_lock()`, `_handoff()`, `cmd_close()`, `_run_close_steps()` (R11).
- `AGENTS.md`: *Closing* says the handoff inherits the hold until the child's `Close` commit (R11).
- `tests/test_train.py`: R1–R9's tests beside the existing handoff tests; the existing
  `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` loses its `subprocess.run` fake
  half (the handoff now starts a `Popen`; R1's test covers that half), gains R3's and R8's asserts;
  `_close_env()` drops `LOCK_RELEASE_ENV` too; `_plugin_copy()` and `_script_change()` (new
  helpers) set up the scratch plugin and its change for both `uv` handoff tests, the existing one
  moved onto them.
- `tests/in_process.py`: R5, R6, R7 and R9 added to `REAL_PROCESS_TESTS` (see below).
- `tests/test_modules.py`: `LOCK_RELEASE_ENV`, `RELEASE_LINE`, `_hand_back`, `_inherited` in
  `CLOSING_NAMES`.
- `.sdlc/work/451-…/checks.md` (new): R11's acceptance check.

## Work order

1. **The parent asks (R1).** `_inherited()`, `_inherit_lock()` recording the key, and `_handoff()`'s
   environment with `LOCK_RELEASE_ENV` only on its own depth-1 hold with a `release`. `_handoff()`
   moves to `Popen` in the same slice (the env is recorded off it), reading both pipes as before
   but without the release yet. Test: R1's.
2. **The child says so (R2, R3, R8).** `cmd_close()` pops the new variable and hands the token to
   `_inherit_lock()`; `_hand_back()`; the two calls in `_run_close_steps()`. Tests: R2's, R3's and
   R8's asserts.
3. **Its later locks are real (R4).** Follows from slice 2's zeroed depth; the test proves it.
4. **The parent lets go on the line (R5, R6, R7).** The stderr reader matching the exact line and
   token, `release` once, the line kept out of `why`, kill and wait on any exception;
   `_run_close_steps()` passes `release=hold.close`. Tests: R5, R6, R7, with a stub script.
5. **End to end (R9).** A real handed-off close through `uv` with a push hook and a deploy that
   wait on files.
6. **Docs (R11)**, and `checks.md`; `CLOSING_NAMES`.

## Tests

- R1: `test_the_handoff_asks_for_the_release_only_on_its_own_hold` (portable): a fake `Popen`
  records the env in four cases (no hold, own hold, inherited, nested), plus own hold with no
  `release`.
- R2: `test_a_handed_off_close_says_it_let_go_after_its_close_commit` (portable, in-process): a
  probe on `sys.stderr` records main's tip subject, the depth and whether `_step_tell_issues()` ran
  when the line is written; a variant with `_close_commit()` failing writes none.
- R3, R8: asserts added to `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`.
- R4: `test_after_the_release_the_childs_lock_is_real` (portable).
- R5: `test_the_parent_lets_go_when_the_child_says_so`; R6:
  `test_a_child_that_never_says_so_is_held_until_it_exits` (three shapes); R7:
  `test_a_parent_that_fails_while_waiting_stops_the_child`. Each is `portable` and also
  `real_processes`: `_handoff()` runs `<main>/scripts/sdlc.py`, which `tests/in_process.py`'s
  guard refuses outside the boundary set, and these tests are about a real child process.
- R9: `test_a_handed_off_close_frees_the_lock_after_its_close_commit` (`real_processes`, needs uv).
- R10: `tests/test_windows.py`'s scans; R1–R7 marked `portable`.
- R11: `checks.md`, `## The docs say the hold ends at the child's Close commit`.

## Rollback

`git revert` undoes it whole: nothing is written outside the repo, and the signal is a line on a
pipe, not a file. A parent and a child of different versions fall back to today's hold either way
(spec, *Versions*), so a revert landed after a later close is safe.
