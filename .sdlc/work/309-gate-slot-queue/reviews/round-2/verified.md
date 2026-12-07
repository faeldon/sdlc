- KEPT: test: C1: tests/test_gate_queue.py: no test reliably fails if the `SLOT_GRACE` retry is removed from `gate_slot()` or `_hand_slot()`; add one for each, with `jobs=2`, one slot held, and a live ticket ahead that is dropped shortly after, asserting `waited == 0.0` and an empty stderr

## Notes

I ran only reads: `git status`, `git diff --stat`, greps, and the two slot functions, `_take_place()` and the R12 test. I ran no tests and did not run the gate. `build/round-2.gate.md` records `GATE: PASS`.

- **Why it's kept:** the second case in `test_an_uncontested_gate_starts_as_before` holds a ticket ahead but leaves both slots free. `_take_place()` therefore succeeds on the first try, and the grace branch is never reached.
- **Other tests:** the only mentions of `SLOT_GRACE` in the tests are the pin on the two constants and a comment in `tests/test_hand_gate.py`.
- **What it protects:** `plan.md` says the grace is there to keep R12. `build/round-2.md` says the suite only sometimes caught the bug it fixes.
- **Not checked:** I didn't remove the grace and rerun the suite, since that means editing a file. I also didn't read the other `gate_jobs = 2` tests (`tests/test_hand_gate.py:670` and `:932`, `tests/test_factory_gate.py:1039`). Any of them could reach the grace only through timing, or not at all. Running them with `SLOT_GRACE` set to 0 would settle it.
- **For the rework:** the ticket ahead has to rank above the waiter, for example a `land` ticket or an earlier one. The hand gate's waiter also needs it to stay locked until it's dropped, or `_queue_at(..., clear=True)` removes it as dead.
