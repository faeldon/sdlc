VERDICT: CHANGES

- CHANGE: tests/test_gate_queue.py: the rework's `SLOT_GRACE` wait, which keeps R12 when the gate ahead has taken its slot but not yet removed its ticket, has no test that reliably fails without it (in `gate_slot()` or `_hand_slot()`). The only test naming it pins the two constants, and `test_an_uncontested_gate_starts_as_before` leaves both slots free, so it never reaches the grace. Add one for each function: `jobs=2`, one slot lock held by the test, a live ticket ahead that a thread drops shortly after the waiter's ticket appears, and `SLOT_GRACE` monkeypatched large so load can't outrun it. Assert `waited == 0.0` and nothing on stderr.

## Notes

**Kept changes from round 1:** all are done.
- **C1:** `test_an_unreadable_intent_elsewhere_never_stops_the_count` writes a non-UTF-8 `intent.md` and would fail without the skip.
- **Urgent file:** the new test fails if `_queue_at()` ignores the mark.
- **Every way out:** both the slot timeout and the memory timeout are covered. The memory half also proves the hand gate removes a dead ticket.
- **Dependents on the hand ticket:** the test now asserts 1.
- **R13 level change:** the expected `("2", "urgent")` line fails if only the place is compared.
- **README:** both edits are in.

**Round-1 nits handed to the builder:** both are done (`waited \d+s`, and the hand gate's place lines).

**Nits:**
- NIT: tests/test_gate_queue.py:268: the two freed-slot tests, like the hand gate's turn test, depend on poll timing to fail without the ordering, so they usually catch it but not always; holding a better ticket from the test process, as the place-line test does, would make it certain {tests M low}
- NIT: tests/test_hand_gate.py:1195: in the slot-timeout half, `_dead_ahead()` runs before the factory holder starts, so the holder's own queue read removes the dead ticket and that half proves nothing about the hand gate clearing it; place it after `_hold()` returns {tests S low}

**Checks:** the change has no `checks.md`.

**Run:** the gate's record (`build/round-2.gate.md`) is PASS, exit 0, on `./check.sh`. Its kept tail shows only plugin validation, so it gives no test count. I ran `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py -k "unreadable_intent or says_its_place or status_shows or uncontested or waits_its_turn or urgent_file or every_way_out or slot_copies"`: 8 passed, 98 deselected.
