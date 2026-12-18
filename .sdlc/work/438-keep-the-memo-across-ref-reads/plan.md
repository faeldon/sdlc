# Plan

> Tier 1 with an Approach across more than a couple of files: how it is built, written after
> reading the code.

## What the code does now

Under 429's memo, `retro()` over a three-change window with one release makes 182 git calls; 10
of them are classed `write` by `_git_class()` and empty the memo (`tag --contains/--merged
… --list`, ×6; `-c core.quotePath=false log`, ×2; `for-each-ref`, ×1; `grep -I -c "" main`,
×1), so 36 kept reads (`show`, `rev-parse`, `log`, `diff --numstat`, `ls-tree`) run twice.
Measured with the test below, red on the code before this change.

## Files to change

- `plugins/factory/scripts/factory.py`: `_git_class()`; `_GIT_KEPT` gains `for-each-ref`; two
  new constants, `_TAG_LISTING` (the flags that put `tag` in list mode and those it reads beside
  them) and `_GREP_FLAGS` (the no-value flags a kept `grep` may carry). `cmd_tell()`'s and
  `cmd_instruct()`'s `words_path.unlink()` under `contextlib.suppress(OSError)` (nit
  2026-12-18-7).
- `scripts/sdlc.py`: the same constants and `_git_class()`, copied.
- `scripts/retro.py`: `_lookback(home, trunk, rows=None)` takes the window's rows keyed by name;
  `retro()` passes `f["rows"]`.
- `tests/test_factory_eval.py`: each new argv in `test_core_s_git_class_is_the_factory_s`, and a
  test pinning the class of each.
- `tests/test_retro.py`: the counting test. Put there, not in `tests/test_git_reads.py` as the
  Approach says, since the window fixture (`_memo_window()`, `_git_runs()`) is 429's and lives
  there.
- `tests/test_factory_edits.py` and `tests/test_supervisor.py` for the nit: `tell` and `instruct`
  each record their row when the unlink fails.

## As built

The same retro makes 145 git calls, none classed a write. `_GREP_TREES` was dropped while
building: any flag outside `_GREP_FLAGS` (`--cached`, `--untracked`, `--no-index` among them)
already makes a `grep` a `pass`. A value-taking `tag` flag followed by a flag (`--contains -d`)
stays a write.

## Work order

1. Counting test, red (done: 36 repeats, 10 writes).
2. Classifier in `factory.py`: `-c k=v` stripped; `for-each-ref` kept; `tag` kept only in list
   mode with nothing it doesn't know; `grep` kept with a revision, `pass` otherwise. Class tests
   red, then green.
3. Copy into `sdlc.py`; pin test extended; counting test's `writes` assert goes green.
4. `_lookback()` takes the rows; counting test's `repeats` assert goes green (the `diff
   --numstat` repeats would be served by the memo anyway once nothing empties it, so the
   test's count of git processes is what shows the classifier; `_lookback()`'s own saving is
   checked by a test that it calls `_change_rows()` only for a change outside the window).
5. Nit: unlink suppressed, its test.

## Tests

- `test_a_retrospective_repeats_no_kept_read`: no kept read runs twice in a retro, and no read in
  it is classed as a write (the Outcome's counting test).
- `test_git_class_of_each_ref_read` (parametrised): each new argv's class, writes included
  (`tag x`, `tag -d x`, `tag -f x y`, `-c k=v tag x`, `-c k=v commit`, `-c` with no `=`).
- `test_core_s_git_class_is_the_factory_s`: the same argv, copy equals factory.
- `test_lookback_reads_only_the_changes_the_window_did_not_size`.
- `test_tell_keeps_its_row_when_the_words_file_cannot_be_removed`,
  `test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed`.

## Rollback

`git revert` undoes all of it: nothing is written outside the code.
