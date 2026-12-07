VERDICT: CHANGES

- CHANGE: tests/test_hand_gate.py: R14 says the hand gate honours the urgent file, but no test would fail if `_queue_at()` in `scripts/sdlc.py` ignored it; add one that writes an urgent mark and asserts `sdlc.gate_queue()` ranks that change's `normal` ticket `urgent`, ahead of an older `normal` one with more dependents
- CHANGE: tests/test_hand_gate.py: R14 says the hand gate removes its ticket on every way out, but only the path where it takes a slot is tested; add one that makes `_hand_slot()` end in `SlotTimeout` and in `MemoryTimeout` and asserts no `sdlc-factory-gate-ticket-*` file is left, with a dead ticket placed ahead that the waiting hand gate must also remove (R9)
- CHANGE: tests/test_hand_gate.py: R14 says the hand gate's ticket carries its change's dependents, but `test_the_hand_gate_counts_its_dependents` calls only `_hand_dependents()`, so `_hand_slot()` writing 0 passes; give the waiting hand gate a dependent and assert the ticket's `dependents`
- CHANGE: tests/test_gate_queue.py: R13 says the place line is printed again when the effective level changes, but `test_a_waiting_gate_says_its_place` changes only the place, so comparing the place alone would pass; add a step where the waiting change is marked urgent with its place unchanged and assert one new line saying `urgent`

## Notes

- NIT: tests/test_gate_queue.py:580: `"waited 0s"` fails if a second passes between taking the ticket and `status` reading the queue, which a loaded `-n auto` run can do; match `waited \d+s` instead {tests S med}
- NIT: tests/test_hand_gate.py:1092: no test reads the hand gate's own place line on stderr; `test_the_hand_gate_waits_its_turn` already captures the hand waiter's `err` and could assert the line {tests S med}
- NIT: tests/test_gate_queue.py:268: the two freed-slot tests, like the hand gate's turn test, depend on poll timing to fail without the ordering, so they usually catch it but not always; holding a better ticket from the test process, as the place-line test does, would make it certain {tests M low}

**Well covered:**
- R2 and R3: the order table is checked against both the factory's function and core's copy, with a real token tie-break.
- R1: all four ways out of the factory's wait.
- R5 to R8.
- R9: the factory waiter's half, and `status` leaving a dead ticket in place.
- R10 to R12, R15 and R16.
- R17: the portable marks the spec lists are present.

**Checks:** the change has no `checks.md`.

**Run:** I ran no tests, because each finding is about a test that is missing, which I confirmed by reading and searching `tests/`. The gate record `build/round-1.gate.md` shows `./check.sh`, `Verdict: PASS`, `Exit: 0`, tree unchanged. Its last 80 lines hold only the plugin validation output, so I have no test count to quote.
