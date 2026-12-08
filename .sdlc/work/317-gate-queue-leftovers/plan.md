---
id: 317
slug: gate-queue-leftovers
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 317 — The gate queue's leftovers · plan

> The builder's plan, written after reading the code: the files it changes, the slices in order,
> the test each slice owes, and what a revert wouldn't undo.

## Files to change

- `scripts/closing.py`: `_flock_unlock()` calls `fcntl.flock(fd, fcntl.LOCK_UN)`, as `factory.py`'s
  `_unlock()` does. Its one caller, `_main_lock()`, already calls `_unlock(fd)` in the `finally`
  just before `os.close(fd)`, so nothing is released earlier than today; the other caller,
  `sdlc.py`'s `_vouch()`, likewise unlocks right before its close.
- `scripts/board.py`: `_release()` gets the POSIX branch, `fcntl.flock(fd, fcntl.LOCK_UN)`, imported
  inside the function. Its one caller, `_lock_held()`, closes the descriptor right after.
- `plugins/factory/scripts/factory.py`: `_take_place()` returns `(keep, free)`, the slot kept and
  how many it found free, so `gate_slot()` knows a slot was free without trying the locks a second
  time (a second try could make the head miss its slot for a poll). In `gate_slot()`, the grace
  retry moves ahead of the memory reading, and memory is read whenever a slot is held *or* one
  was found free: a gate behind the head with a free slot under pressure waits on memory (its
  line, `MEMORY_POLL`, `MemoryWaitExpired`) rather than on a busy slot. With every slot held,
  memory is not read, as today.
- `scripts/sdlc.py`: the hand gate's copies, `_take_place()` and `_hand_slot()`, changed the same
  way (`MemoryTimeout` in place of `MemoryWaitExpired`).
- `plugins/factory/README.md`: the gate queue's sentence on memory says a gate behind the head
  under pressure waits on memory too; `docs/REFERENCE.md`'s *The machine's share* says the same.
- Reused as they are: `_try_lock()`, `_unlock()`, `_slot_unlock()`, `_short_of_memory()`,
  `_take_ticket()`/`_drop_ticket()` (the tests' live ticket ahead), the tests' `_repo()`,
  `_common()`, `_jsons()`.

## Work order

1. **close's lock lets go on POSIX.** Test: lock a file through `closing._lock()`, let go through
   `closing._unlock()` with the descriptor still open, and a second descriptor takes it without
   waiting. Then `_flock_unlock()`.
2. **the board's lock probe lets go on POSIX.** Same test through `sdlc._try_lock()` and
   `board._release()`. Then `_release()`.
3. **`gate_slot()`'s grace has a test.** Two slots, slot 0 held on a descriptor of the test's own,
   a live `land` ticket ahead (`_take_ticket()`), dropped by a thread just after the waiter's own
   ticket appears, `SLOT_GRACE` made 5 s: the gate gets slot 1 with `waited == 0.0` and prints
   nothing. Seen failing with `SLOT_GRACE = 0`. No code change.
4. **`_hand_slot()`'s grace has a test.** The same through `sdlc._hand_slot()`. Seen failing with
   `sdlc.SLOT_GRACE = 0`. No code change.
5. **a gate behind the head waits on memory.** Test: one slot, free; a live ticket ahead;
   `memory_pressure` True; a short `SLOT_WAIT`: `MemoryWaitExpired`, the memory line printed, the
   slot line not. And with the slot held, memory short, it still waits on the slot
   (`SlotWaitExpired`, not the memory kind). Then `_take_place()`'s count and `gate_slot()`'s
   reading.
6. **the hand gate behind the head waits on memory.** The same through `_hand_slot()`
   (`MemoryTimeout`), then its copies.
7. The README and REFERENCE.md sentences.

## Tests

- Slice 1 → Outcome 1 (close's main lock): `tests/test_windows.py`, beside the lock's other tests.
- Slice 2 → Outcome 1 (the board): `tests/test_board.py`.
- Slices 3–4 → Outcome 2: `tests/test_gate_queue.py`, `tests/test_hand_gate.py`.
- Slices 5–6 → Outcome 3: `tests/test_gate_queue.py`, `tests/test_hand_gate.py`.
- Outcome 4 (everything else as today): the existing gate queue, hand gate, board and close tests.

## Rollback

Nothing outside the code: no data written, nothing published. `git revert` undoes it all.
