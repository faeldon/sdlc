2 findings:

1. `scripts/register_github.py:205`: The `_copy_lock()` docstring says a lock that can't be had leaves the update unlocked, so nothing fails. That only covers `os.open` failing. If `sdlc.closing._lock(fd)` raises OSError (for example flock giving ENOLCK on a network filesystem, or a msvcrt error other than EACCES/EDEADLOCK), the generator raises before its `yield`, and the `suppress(OSError)` around it in `fresh()` and `_touched()` quietly skips the save. Fix: catch OSError from `_lock` as well, and yield without the lock in that case.

   Failure scenario: The git common dir is on NFS, where flock raises ENOLCK. `_touched()` never records the `wrote` mark, so an entry just written does not show until the listing catches up. A successful `fresh()` never saves `holders` or `checked`, so `status` and the board keep serving a stale copy and nothing reports why.

2. `scripts/register_github.py:264`: With two readings at once, the newer one's `holders` can still be lost, even though the change says two updates each keep the other's. `fresh()` reads the listing and computes `now` before it takes the lock, then overwrites `holders` and `checked` with no check that the saved copy is newer. Fix: compare `checked` under the lock and keep whichever listing is newer. The new parametrized test does not cover the "fresh, fresh" case.

   Failure scenario: Session A lists the holders at T1. Session B lists at T2, after a new entry was filed, and saves. Session A then takes the lock and saves its T1 holders with checked=T1. For up to REGISTER_EVERY seconds, every copy-only reader (`status`, the board) shows the register without B's newer entry.
