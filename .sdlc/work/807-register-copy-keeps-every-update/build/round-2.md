I fixed the KEPT change: when the filesystem refuses the copy's lock, the copy is now still saved, unlocked, rather than silently not saved.

- **KEPT (code, `scripts/register_github.py:205`):** `_copy_lock()` now catches an `OSError` from `sdlc.closing._lock(fd)` (the `ENOLCK` case on NFS) and goes ahead without the lock. It releases the lock only when it actually took it. Before this, the error escaped before the `yield`, and the callers' `suppress(OSError)` skipped the save without a word. The docstring now names this case beside the lock file that can't be opened.

`test_a_lock_that_can_t_be_made_leaves_the_copy_as_today` now runs two cases:
- **"no lock file":** the case from round 1.
- **"a lock refused":** new. It replaces `sdlc.closing._lock` with one that raises `OSError(37, "No locks available")`. Before the fix it failed on its assertion "the write's mark is saved". After the fix it passes, and `fresh()` saves `holders` again too.

I didn't run the full suite this round; the gate runs it.

## Evidence

- **New case before the fix:** `uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_made"` failed on "the write's mark is saved" (`is_file()` False).
- **After the fix:** `-k "can_t_be_made or two_updates or waits_on_no_landing or int_cant_read"` gave 11 passed.
- **Lint:** `ruff format --check scripts tests` and `ruff check` on the two files were clean.
