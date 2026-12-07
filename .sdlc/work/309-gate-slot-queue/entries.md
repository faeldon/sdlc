# 309-gate-slot-queue — entries

## [2026-12-08-7] [idea] Make the POSIX unlock in closing.py and board.py a real LOCK_UN

Left undone by 309-gate-slot-queue, carried forward when it landed: `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving a flock to the descriptor's close. That is right for every caller today, since each closes at once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next time `closing.py` is touched for a reason of its own.
See .sdlc/work/309-gate-slot-queue/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-8] [idea] Test the gate queue's SLOT_GRACE retry in both slot functions

Left undone by 309-gate-slot-queue, carried forward when it landed: test: tests/test_gate_queue.py: the rework's `SLOT_GRACE` wait, which keeps R12 when the gate ahead has taken its slot but not yet removed its ticket, has no test that reliably fails without it (in `gate_slot()` or `_hand_slot()`). The only test naming it pins the two constants, and `test_an_uncontested_gate_starts_as_before` leaves both slots free, so it never reaches the grace. Add one for each function: `jobs=2`, one slot lock held by the test, a live ticket ahead that a thread drops shortly after the waiter's ticket appears, and `SLOT_GRACE` monkeypatched large so load can't outrun it. Assert `waited == 0.0` and nothing on stderr.
See .sdlc/work/309-gate-slot-queue/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-9] [nit] under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free.

Raised by the code review of 309-gate-slot-queue, round 1: plugins/factory/scripts/factory.py:4846: under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free. The README says a build round's gate parks on `memory`.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: M
Value: med
Raised by: 309-gate-slot-queue (correctness)
