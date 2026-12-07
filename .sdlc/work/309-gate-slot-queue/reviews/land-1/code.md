VERDICT: PASS

## Notes

I found no Critical or Required issue in the rebased change.

**Landing resolution**
- The one conflict was in `tests/test_board.py`, and both sides are intact. The held-build test from the base and `test_the_board_shows_the_gate_queue` both pass.
- `held_approves` is in the expected-keys set of `test_status_records_only_gain_keys`.

**Interaction with the held-build change on the base**
- Both `held()` readers still read only the `HELD:` line, so the dependent count is unaffected by the new `APPROVES:` and `RELEASED:` lines.
- `_unlock()` now sends `LOCK_UN` on POSIX. In the ledger, train run-lock and autopilot callers I read, it is called only by the code that took the lock, just before the descriptor is closed or after a probe. I saw no change in behaviour there.

**Already recorded, not raised again**
- The missing test for the `SLOT_GRACE` retry (F18) is filed as a seed.
- The memory-pressure reporting for gates behind the head of the line (F3) is also filed.

**Nit**
- NIT: plugins/factory/README.md:294: the line starting "gates however many changes wait on them" was not rewrapped and runs well past the width of the lines around it {style S low}

**Done well**
- The ticket's lock is taken before its content is written, so liveness comes from the OS rather than from a pid check.
- `status` and the board read the queue without creating or removing any file.

**What I ran**
- `tests/test_gate_queue.py`: 32 passed.
- `tests/test_board.py`, three named tests (the gate queue, the approving hold, and the status record keys): 3 passed.
- I did not run the gate. `build/land-1.gate.md` records `./check.sh` as PASS, exit 0, with the tree unchanged.
