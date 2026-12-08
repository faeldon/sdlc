VERDICT: PASS

## Notes

All three outcomes in the intent have code and a test, and I found no Critical or Required problem.

- **Unlocks:** `closing._flock_unlock()` and `board._release()` now release the lock themselves. Every caller unlocks only where it was about to close the descriptor, so no lock is released any earlier. `_main_lock()` still releases only at the outermost level, and `fcntl` is imported inside each function.
- **Grace:** both `SLOT_GRACE` tests go through the real retry. The builder reports that both failed with the grace set to 0; I did not repeat that.
- **Memory behind the head:** `gate_slot()` and `_hand_slot()` match each other. With every slot held, memory is still not read. `MemoryWaitExpired` reaches the existing handler that parks the change on `memory`.

- NIT: plugins/factory/scripts/factory.py:5367: the head keeps the slot locked while it reads memory (a `sysctl` subprocess on macOS), so a gate behind that probes at that instant counts 0 free, prints the busy-slot line and, if its wait expires on that poll, raises `SlotWaitExpired` instead of the memory one. The window is a few milliseconds and the next poll corrects it. `_hand_slot()` has the same window. I got this from reading the code and did not reproduce it. {robustness M low}
- NIT: docs/REFERENCE.md:251: the added sentence leaves this line well past the paragraph's wrap width; rewrap it. {style S low}

**Done well:** `_take_place()` returns the free count it already had, so no second round of lock attempts can make the head miss its slot. Each memory test also checks the opposite case, where every slot is held and the gate still reports a busy slot.

**Ran:** `git status`, `git diff`, and these six new tests in the foreground, all of which passed:
- the two unlock tests (`tests/test_windows.py`, `tests/test_board.py`)
- the two grace tests (`tests/test_gate_queue.py`, `tests/test_hand_gate.py`)
- the two behind-the-head memory tests (same two files)

I did not run the gate. Its record (`build/round-1.gate.md`) shows PASS for `./check.sh`; the last 80 lines it keeps don't include a test count.
