VERDICT: PASS

## Notes

All four parts match the intent. Each requirement has code and a test that the builder's broken runs show would fail without that code, apart from the docstring, which the `checks.md` check proves.

- **The lock.** `_copy_lock()` covers only the load, change and save in `_touched()`, in `fresh()`'s failure branch and in `fresh()`'s closing save (`scripts/register_github.py:244`, `:264`, `:294`). The GitHub reads (`holders()` and each `issue()`) all finish before it is taken, and it is not `_main_lock()`. Nothing inside the lock calls `_touched()` or `fresh()` again, so the lock doesn't need to be re-entrant.
  - It reaches the platform locks as `sdlc.closing._lock` and `sdlc.closing._unlock`, which keeps the module boundary and the Windows rule.
  - `REGISTER_LOCK` carries the fixed words and is in `WRITES_WITH_NO_WAIT`.
  - `sdlc-register.json` keeps its shape.
- **The keys.** `_number()` takes ASCII digits only, and `_wrote()`, `ids_used()` and `adopting()` all use it.
- **Uninstall.** `guide["present"]` is already a POSIX path relative to the repo. Passing every path through `Path(r).as_posix()` makes `./AGENTS.md` and `AGENTS.md` one entry. It also fixes a double listing that was there before this change, which the builder reported.
- **What's done well.** `_second_between()` is a neat way to test the race. It counts only the main thread's loads, so each of the five pairs puts the second update exactly between the first's load and its save. With the lock in place, the result doesn't depend on timing. Every test came with a broken run.
- **The `test_groom.py` edit.** Letting the lock file appear beside the copy is right. It is state in the common dir, as the copy is.

- NIT: [correctness] scripts/register_github.py:205: if `sdlc.closing._lock(fd)` raises (for example `ENOLCK` where the common dir is on a filesystem without flock), the error escapes `_copy_lock()`. The outer `suppress(OSError)` then skips the whole update, so the copy isn't saved and the `wrote` mark is lost. The docstring says a lock that can't be had leaves the update unlocked. Nothing fails either way, but to match the docstring, catch `OSError` from `_lock` and go on without the lock {robustness S low}
- NIT: tests/test_register_github.py:278: in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway. With the lock in place the test is deterministic, so this only weakens the broken run {tests S low}

**What I ran:** I read the intent, `checks.md`, the round's report, its gate record (`GATE: PASS`, `Scope: round`) and the full diff. I ran these tests by name, one worker each:
- the five `test_two_updates_to_the_copy_at_once_keep_both` cases, `test_updating_the_copy_waits_on_no_landing`, `test_a_lock_that_can_t_be_made_leaves_the_copy_as_today`, the three `test_a_key_int_cant_read_is_no_key` cases and `test_a_write_made_during_a_read_stays_to_read`: 11 passed.
- the two new uninstall tests in `tests/test_setup_lifecycle.py` and `tests/test_groom.py::test_groom_writes_nothing`: 3 passed.

I didn't run the gate or the `checks.md` check.
