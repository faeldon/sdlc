# 359-board-machine-waits — entries

## [2026-12-13-17] [idea] Count the hand gate's slots and wait cause on the board

Left undone by 359-board-machine-waits, carried forward when it landed: The hand gate (`sdlc.py`'s `_hand_slot()`) still takes slots with no hold and writes no cause into its ticket (D-default in the round's report), so the board's strip leaves its slots out of `used` and shows its wait as `cause unknown`. Giving it a hold and a cause would mean copies of `_take_hold()`/`_note_cause()` in core, pinned to the factory's.
See .sdlc/work/359-board-machine-waits/notes.md in its commit.
Raised 2026-12-13.

## [2026-12-13-18] [nit] `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held.

Raised by the code review of 359-board-machine-waits, round 2: tests/test_gate_queue.py:816: `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held. On a loaded machine it could miss the `slots` wait and fail `noted == [...]`. Release the holder once the ticket reads `slots` instead of on a timer

Theme: tests
Paths: tests/test_gate_queue.py
Cost: S
Value: med
Raised by: 359-board-machine-waits (correctness)
