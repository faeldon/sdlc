Fixed, with a test. The nit about the half-second join remains.

VERDICT: PASS

## Notes
- The kept change was made. `_copy_lock()` now catches `OSError` from `sdlc.closing._lock` and goes on unlocked (register_github.py:205-212). The docstring now says so too. `test_a_lock_that_can_t_be_made_leaves_the_copy_as_today` covers both the lock file that can't be had and the lock the filesystem refuses (`ENOLCK`).
- I did not run the tests. I read the diff and the tests only.
- NIT: tests/test_register_github.py:3078: in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway. With the lock in place the test is deterministic, so this only weakens the broken run {tests S low}
- The lock is held only while the copy is loaded, changed and saved, never around a call to GitHub. It also stays out of `_main_lock()`, which close holds through its writes.
