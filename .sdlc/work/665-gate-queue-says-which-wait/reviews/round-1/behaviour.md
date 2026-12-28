VERDICT: PASS

## Notes

`checks.md` has one section, `## The docs name each kind of wait`. I read it and did not run it. It greps `MACHINE.md`, `REFERENCE.md` and the factory `README.md` for `cores booked`, `behind`, `deciding` and `fallback`. I separately confirmed that all 12 terms are present in those three files, so I expect the check to pass.

Nothing was left unrun. I did not run the whole suite. The gate record `build/round-1.gate.md` reports `GATE: PASS` for `./check.sh --round`, exit 0.

## Evidence

- **Named tests exist.** I grepped for the 17 tests the spec names. Each exists in the file the spec gives, and `test_a_new_ticket_says_deciding` and `test_the_hand_gate_says_which_wait` are in `test_hand_gate.py` too.
- **Queue and hand-gate tests.** I ran those tests with `-k` filters on `tests/test_gate_queue.py` and `tests/test_hand_gate.py`. 204 passed.
- **Machine tests.** I ran the behind, memory, CPU, fallback and written-when-changed tests in `tests/test_machine.py`. 32 passed.
- **Board tests.** I ran `-k "queue_row or machine_wait"` on `tests/test_board.py`. 2 passed. These are the Python-side board tests, so the board JS shown by the node tests wasn't run separately here.
- **End-to-end words.** I loaded `scripts/run_records.py` and called `wait_words()` on the 2026-12-28 case, a `cpu-booked` wait with 10.2 cores needed, one hold declaring 10.2, 18 cores and load 3.0. It printed `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`. That is the spec's table word for word.
- **My own mistake.** A second call with a `pool-full` dict I made up raised `KeyError('others')`. The dict used the wrong field names, so this is not a finding.
- **Not run.** I did not run `status` against live tickets or the board in a browser.
