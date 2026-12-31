VERDICT: PASS

## Notes

All four parts of the intent have code, and each has a test that would fail on the old code:

- **The lock.** `_add_worktree()` and the worktree a failing hook leaves in `_make_checkout()` both call `lock_worktree()`. `closing._step_remove_worktree()` unlocks only a reason that opens with `WORKTREE_LOCK`, removes without force, and locks again with the same reason when git refuses. The tests cover each outcome:
  - `new` and `checkout` lock their worktree.
  - A lock that fails is printed and stops nothing.
  - Close and drop remove a locked worktree.
  - A worktree made before the lock still closes.
  - Another person's lock is left alone and close refuses.
  - A refused removal leaves the worktree locked again.
  - A close stopped after the unlock is finished by a rerun.
  - `checkout`'s new advice works where `git worktree prune` alone leaves a locked worktree listed.
- **Other removals.** No other code path removes a change's worktree. The factory's spike worktrees still use their own `--force` removal and are never locked, as the constraint asks.
- **The register's copy.** `cached()` drops `holders` unless they have the shape `_holder()` gives them. The builder also checks `number` and `labels` (D1). Its reason holds: a holder shaped `{"number": 1}` still crashes on `labels`. The existing `test_register_cache` "served from the copy" assertion shows a good copy is still used, which the new test couldn't show on its own, since it only shows a damaged one is fetched again.
- **The path.** Only a `z` reading in `_git_call()` is read as bytes. The memo key already includes the kind of reading, so a `text` and a `z` answer can't be confused. Strict UTF-8 decoding of stdout behaves as it did before the change.
- **The hash.** `checks_unshown()` now takes the recorded `checks_sha`. The new train test edits `checks.md` and puts it back between the entry's hash and the comparison, which is exactly the gap in nit 2026-12-31-35. The old code passes that case and the new code refuses it.

The two comments the diff adds, on the `z` branch and above `WORKTREE_LOCK`, each state a constraint the code can't show and point to 753, so they stay.

- NIT: scripts/sdlc.py:3716: `_checked_out()`'s advice puts `tree.as_posix()` into `git worktree unlock …` unquoted, so the command breaks when pasted for a clone path with a space in it {robustness S low}
- NIT: tests/test_worktree_lock.py:145: `subprocess.run(["rm", "-rf", …])` where `shutil.rmtree` would do the same without an outside command {tests S low}

The same `\r` fault in `sdlc.py`'s NUL-separated readers is already recorded as the builder's D3 and is out of scope here, so I didn't raise it again.

Commands run: `git status`, `git diff`, a read of the surrounding code (`_make_checkout`, `_git_call`/`_git_z`, `_train_begin`, the tracker's `_holder()`), and the new tests only, with one worker as `SDLC_CPUS` allows: `tests/test_worktree_lock.py`, `test_git_z_keeps_a_carriage_return_in_a_path`, `test_a_damaged_copy_counts_as_no_copy` and `test_begin_compares_what_was_shown_with_the_hash_it_recorded`. All 20 passed. For the full suite I relied on the gate's record, `build/round-1.gate.md`, which says PASS at `Scope: round`.
