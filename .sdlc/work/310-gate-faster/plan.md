---
id: 310
slug: gate-faster
kind: plan
created: 2026-12-07
updated: 2026-12-08
---

# 310 — The gate gets faster: the train reads git once per question, and the slow and drifted tests are pruned · plan

> Written after reading `landing.py`'s reading (`cmd_train()`, `_train_reading()` and the helpers
> it calls), `factory.py`'s `_git()`/`_git_z()`/`load_config()`, the train tests and their driver,
> and the ten drifted test files (read by four read-only agents, each finding checked here
> against the code before anything was changed).

## Files to change

- `plugins/factory/scripts/factory.py`: `_GIT_MEMO`, `git_memo()`, `_git_class()`,
  `_git_forget()` and `_git_call()`, the one runner `_git()` and `_git_z()` now wrap, their
  signatures and returns unchanged; `load_config()` opens the memo for its own call (its table
  readers each read the base branch's `factory.toml`), its body moved to `_load_config()`;
  `_sdlc()` empties an open memo before it runs `sdlc.py`.
- `plugins/factory/scripts/landing.py`: `cmd_train()`'s plain reading opens the memo around the
  whole reading, its body moved to `_train_command()`; `_status_entries()`, `_z_listing()` and
  `_tree_changed()` read through `_git_call()`/`_git_z()`.
- `tests/factory_helpers.py`: `git_calls()`, the git subprocesses counted.
- `tests/test_train.py`: R1–R6's tests; `_ready()` makes its change with `sdlc.cmd_new` in
  process; `_three()` takes `n`; the slow six cut (below); a stop's rows moved into
  `test_a_stopped_trains_rows_name_it`.
- `tests/test_modules.py`: `_train_command` among the landing's names.
- The drifted files, each as `notes.md`'s `## Drifted tests` says: `test_metrics.py`,
  `test_retro.py`, `test_archive.py`, `test_records_ledger.py`, `test_readiness.py`,
  `test_setup_lifecycle.py`, `test_windows.py` (with `.sdlc/evidence.py`, which the widened scan
  caught naming no encoding).
- `.sdlc/work/310-gate-faster/checks.md` (new), `notes.md` (new).

## Work order

1. The counter (`git_calls()`) and R1–R6's tests, red; the base count for R2 measured (743).
2. The memo in `factory.py`, `_git()`/`_git_z()` over `_git_call()`; the reading's direct git
   reads routed through it; `_sdlc()` forgets. R4–R6 green.
3. The memo opened by `cmd_train()`'s plain reading (R1 counts the whole `cmd_train(root)`,
   whose preamble reads `worktrees` and the config before `_train_reading()`); R1–R3 green, R2 at
   352 of 743, under its bound of 370.
4. `load_config()`'s own memo: the steps a train takes call it often, each call 12 git reads of
   one file.
5. The slow six: `_ready()` in process; the ejection test's stop half into the stop rows test;
   the killed-at-its-gate, kept-change, gate-fault and failing-acceptance tests on two changes.
   In the two `train --run` tests the first change is the one at fault, so the loop still
   re-stacks and lands a change past an ejection; the acceptance test names the tests that drive
   a third change past one.
6. The drifted files: each finding checked against the code, then corrected, removed or kept,
   recorded in `notes.md`.
7. `checks.md`; the after figures in `notes.md`.

## Tests

- R1 `test_a_reading_asks_git_each_question_once`; R2 `test_a_driven_train_reads_git_within_its_bound`;
  R3 `test_the_memo_changes_no_reading`; R4 `test_the_memo_lives_for_one_reading`; R5
  `test_a_git_write_empties_the_memo`; R6 `test_the_memo_keeps_git_z_unstripped`; R7 the three
  memo tests marked `portable`, git and the scripts in process alone. The spec's Never, no
  working-tree or index read kept: `test_the_memo_never_keeps_a_working_tree_or_index_read`
  (portable); `_sdlc()` emptying the memo: `test_a_run_of_sdlc_empties_the_memo` (round 1).
- R8 the `checks.md` section `Slow train tests`; R9 `Removed tests are accounted for`; R10
  `Cited tests still exist`; R11 `Drifted files reviewed`; R12 `Nothing newly skipped`; R13
  `Gate time recorded`; R14 the gate.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, and the memo keeps nothing
past the call that opened it.
