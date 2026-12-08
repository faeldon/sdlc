# Notes

> What the build noticed on the way and left out of 317.

## Left for later

- [x] `sdlc.py`'s `_slot_unlock()` keeps its own POSIX `LOCK_UN` beside `closing._unlock()` for → dropped: an optional tidy-up with no change in behaviour, not worth a change of its own
  Windows; now that `closing._flock_unlock()` lets go too, it could be `closing._unlock(fd)` on
  both platforms. Left as is: a refactor this change didn't need.
