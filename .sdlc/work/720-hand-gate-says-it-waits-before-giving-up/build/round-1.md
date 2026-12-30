I've made the fix and the new test passes. The hand gate (`_hand_slot()` in `scripts/sdlc.py`) now prints what it is waiting for before it checks whether its time is up. That is the same order the factory's `machine_slots()` uses.

**What changed:** each time-up check moved below its line; nothing else in the code changed.
- **Memory wait:** the `MemoryTimeout` check now comes after the "waiting for memory" line and before the sleep.
- **Slot wait:** the `SlotTimeout` check now comes after the "waiting for a gate slot" line and the "place N in line" line, and before the sleep.

Both checks still come after the ticket's cause is noted. The limits, refusals, line text and the 0.25-second grace are all unchanged.

**The new test:** `test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for`, in `tests/test_hand_gate.py`, with a limit of 0 seconds. That limit is always past by the first check, so the result doesn't depend on how fast the machine is.
- With the one slot held, the gate gives up with `SlotTimeout`, and its first stderr line is the "waiting for a gate slot (1 of 1 in use), up to 0 seconds" line. No ticket is left.
- With the slot free under memory pressure, it gives up with `MemoryTimeout`, and the memory line is its only output. No ticket is left.

**Proving it can fail:**
- I wrote the slot half first and ran it against the old code. It failed on its assertion: stderr was empty.
- For the memory half, I put the `MemoryTimeout` check back above the memory line. The test failed on its assertion again (stderr `[]`, expected the memory line). I restored the fix with Edit and the diff is back to the intended one.

**Tests run:**
- The seven tests named for the slot and memory waits all pass (7 passed), with their limits as they were. These include the three the intent names: `test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`, `test_the_hand_gate_takes_a_gates_weight` and `test_a_hand_gate_behind_the_head_waits_on_memory`. The other four are the ticket-removal, the never-reads-memory and the grace tests.
- All of `tests/test_hand_gate.py` passes: 93 passed.
- I didn't run the full suite, since the gate runs it next.

- UNTESTABLE: none

## Evidence

- The new test against the old code: 1 failed, `AssertionError: []`.
- `uv run --group dev pytest -q tests/test_hand_gate.py -k "first_look or gives_up_after or gates_weight or behind_the_head or every_way_out or never_reads_memory or grace"` after the fix: 7 passed.
- The new test with the memory check moved back above its line: failed with `AssertionError: []`.
- `uv run --group dev pytest -q tests/test_hand_gate.py` after the restore: 93 passed.
- `uv run --group dev ruff check` on both files: "All checks passed!"
- `ruff format --check` on both files: "2 files already formatted".
- `git grep -n "SlotTimeout\|MemoryTimeout" -- README.md docs/ plugins/factory/README.md`: no hits. The change adds or changes no count or list, and the `_hand_slot()` docstring still holds as written.
