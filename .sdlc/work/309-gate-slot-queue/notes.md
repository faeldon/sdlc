# Notes

- [x] `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving → seed: 2026-12-08-7
  a flock to the descriptor's close. That is right for every caller today, since each closes at
  once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next
  time `closing.py` is touched for a reason of its own.

- [x] test: tests/test_gate_queue.py: the rework's `SLOT_GRACE` wait, which keeps R12 when the gate ahead has taken its slot but not yet removed its ticket, has no test that reliably fails without it (in `gate_slot()` or `_hand_slot()`). The only test naming it pins the two constants, and `test_an_uncontested_gate_starts_as_before` leaves both slots free, so it never reaches the grace. Add one for each function: `jobs=2`, one slot lock held by the test, a live ticket ahead that a thread drops shortly after the waiter's ticket appears, and `SLOT_GRACE` monkeypatched large so load can't outrun it. Assert `waited == 0.0` and nothing on stderr. → seed: 2026-12-08-8
