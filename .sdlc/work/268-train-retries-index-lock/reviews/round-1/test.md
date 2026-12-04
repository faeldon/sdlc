VERDICT: PASS

I mapped each outcome to a test and read the gate's record. I ran no tests of my own. The only requirement left unproven is the one noted below on the gate and accept exclusion.

## Notes

- **Lock once, then success:** `test_train_run_retries_a_step_that_met_gits_lock` covers it. The step fails with the lock in its `refusals`, and the test asserts `land` ran twice and the loop finished. It would fail without `_run_retried`, because the first failure would stop the loop.
- **Lock every time:** `test_train_run_stops_naming_the_lock_once_its_tries_are_spent` covers it. It asserts `len(ran) == LOCK_TRIES`, which is greater than 1, so a retry loop that never ran couldn't pass. It also asserts the stop's reason names the lock and that `way_on` carries `RERUN` and neither "eject" nor `PUT_BACK`.
- **A real refusal isn't retried:** `test_train_run_never_retries_a_refusal` asserts exactly one try, with the original reason kept.
- **Refusal after the retries are spent:** `test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected` uses a real `index.lock` file in the worktree, not a mock.
  - It checks `_train_fail` is never called and the recorded step says `LOCK_PLAIN`.
  - It checks HEAD is unchanged and the lock file is still there.
  - After the lock is removed, the rerun commits.
- **Constraint that a retry never forces or removes the lock:** the `lock.is_file()` assertion covers it.
- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS`, exit 0, and the check ran against the build as it stands. I didn't re-run the suite.
- **Checks:** the change has no `checks.md`, and none is needed. Every behaviour is testable in the suite.
- NIT: tests/test_train.py:1: `_met_lock` excludes a gate's or accept's output, and no test pins that. A red gate whose output mentions `index.lock` should stay a single try. Its `problem` branch is also untested; only `refusals` and `said` are exercised. {tests S med}
- NIT: tests/test_train.py:1: the retry path's stderr line (`train: … met git's lock: trying again`) is never asserted. {tests S low}
