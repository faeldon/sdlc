DECISION: ESCALATE

**Why:** The rounds ran out with one change still kept: no test reliably fails if the new `SLOT_GRACE` retry is removed. D1 edits the repo's policy doc, so it is yours to decide. The round 2 gate is green, and the code, behaviour, UI, UX and docs reviewers passed.

**Open items**
- test (kept by the arbiter as C1): `tests/test_gate_queue.py` needs a test for the `SLOT_GRACE` retry in `gate_slot()` and one for `_hand_slot()`.

**Decisions to confirm**
- ESCALATED: D1: it changes a policy sentence in `AGENTS.md`, this repo's policy doc, so that core now writes two files for the factory to read. The spec's *Contracts touched* names the edit and calls it your decision, and the build made it as described there.
- SETTLED: D2: R12 requires `waited == 0.0` and no waiting line when a slot is spare, and the 0.25s grace is what keeps that while the gate ahead is still removing its ticket. The round 2 code review found that it only delays the first waiting line and still reaches both timeouts. The behaviour check ran five pairs of gates on two free slots with no waiting or place line, and `plan.md` records the grace.

## Reconsider the approach
The approach does not need to change: the one thing left is a missing test for the `SLOT_GRACE` retry, so add the two tests the test reviewer described and leave the spec and plan as they are.

Nothing came back from one round to the next. All seven changes kept in round 1 were made. The round 2 item is new: it covers code added during that rework to fix a timing race the suite found.

The arbiter did not remove the grace and rerun the suite, so run the new tests with `SLOT_GRACE` set to 0 and check that they fail. The ticket ahead must rank above the waiter and stay locked until it is dropped.

**For the person at ship**
- **Look first:** `gate_slot()` and `_take_place()` in `plugins/factory/scripts/factory.py`, and their copy in `_hand_slot()` in `scripts/sdlc.py`.
- **`_unlock()` now really unlocks on POSIX:** it sends `LOCK_UN`, which the spec did not call for. `plan.md` explains that the queue deadlocked without it. The ledger, autopilot and landing locks also use it.
- **Memory pressure (F3, recorded):** only the gate at the head of the line reads memory. Gates behind it can time out reporting busy slots when a slot was free, so they would not be reported as waiting on memory.
- **Gate queue strip:** it has never been seen rendered, because neither screenshot had a waiting gate.
- **Interfaces you already approved in the spec:**
  - `factory.py urgent <id> [--clear]` (R7, R8).
  - The `Gate queue` section in `status` (R15).
  - `gate_queue` in the board's `/state.json` (R16).
  - The ticket and urgent files in the git common dir (Design and *Contracts touched*).

- IMPACT: minor — you can newly mark a change urgent and see the gate queue in `status` and on the board, and gate slots now go to landings first.

- UNDONE: `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving a flock to the descriptor's close. That is right for every caller today, since each closes at once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next time `closing.py` is touched for a reason of its own. → seed: Make the POSIX unlock in closing.py and board.py a real LOCK_UN
- UNDONE: test: tests/test_gate_queue.py: the rework's `SLOT_GRACE` wait, which keeps R12 when the gate ahead has taken its slot but not yet removed its ticket, has no test that reliably fails without it (in `gate_slot()` or `_hand_slot()`). The only test naming it pins the two constants, and `test_an_uncontested_gate_starts_as_before` leaves both slots free, so it never reaches the grace. Add one for each function: `jobs=2`, one slot lock held by the test, a live ticket ahead that a thread drops shortly after the waiter's ticket appears, and `SLOT_GRACE` monkeypatched large so load can't outrun it. Assert `waited == 0.0` and nothing on stderr. → seed: Test the gate queue's SLOT_GRACE retry in both slot functions
