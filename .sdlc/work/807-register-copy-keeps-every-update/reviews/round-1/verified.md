C1 holds up: `_lock` can raise, and when it does the generator raises before its `yield`, so the save is skipped. C2 is a case the intent puts out of scope. Here are my answers:

- KEPT: code: C1: important: scripts/register_github.py:205: if `sdlc.closing._lock(fd)` raises OSError, `_copy_lock()` raises before its `yield`. `_flock_lock` passes on any `flock` error, and `_msvcrt_lock` re-raises any errno other than EACCES or EDEADLOCK. The `suppress(OSError)` around the lock in `fresh()`'s two saves and in `_touched()` then quietly skips the update. On such a filesystem the copy is never saved again: no `wrote` mark, no `holders`, no `checked`. That goes against the intent's constraint that a lock that can't be had leaves the write and the reading as they are today, and against the docstring's own promise. The fix is to catch OSError from `_lock` and yield without the lock.
- DROPPED: code: C2: spec: scripts/register_github.py:264: a slower `fresh()` that listed earlier can save its older `holders` over a newer reading's — intent.md, *Constraints*, puts this out of scope in so many words: "A slower `fresh()` that read GitHub earlier and saves later is out of scope: a lock doesn't settle which reading is newer". Its Outcome covers only what is lost between one update's load and its save.

## Notes

I read `intent.md`, the diff of `scripts/register_github.py`, and `_lock`/`_unlock` in `scripts/closing.py` (lines 90–133). Those show that `_flock_lock` passes on any `fcntl.flock` OSError, and `_msvcrt_lock` re-raises any errno that isn't EACCES or EDEADLOCK. I ran no tests and not the gate.

I'm not fully sure C1 is important rather than minor. A lock failing where opening the file worked is rare on a local disk. I kept it for two reasons: it breaks a constraint the intent names, and on a filesystem where it happens the copy silently never saves again. If your round-1 rules say a failure that rare is minor, it moves to notes.md instead.
