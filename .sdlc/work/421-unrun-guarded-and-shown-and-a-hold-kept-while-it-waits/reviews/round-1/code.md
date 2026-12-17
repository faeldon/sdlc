VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:2509: Once `runs/unrun` has been vouched, the stop for an edited note can no longer be cleared by following its own instructions. `UNRUN_FORGED` says "remove it, then rerun". After the person removes it, `ever_vouched()` is true, so `unrun_replies()` returns `UNRUN_FORGED` again on every rerun. `_note_unrun()` (line 2529) also leaves every later note unvouched, so another reviewer run doesn't clear it either. A note deleted outside a builder session has no `.before` copy, and the message tells the person to remove a file that is already gone. Fix: give the stop a remedy that works and pin it with a test that follows it. For example, have the message say to restore the version the script wrote and name where to get it, or keep a person-run clearing path the ledger records. Keep the factory's and `factory_records.py`'s wording in step. This replaces D1's default of reusing the wording unchanged.

## Notes

- NIT: scripts/factory_records.py:359: a vouched `runs/unrun` that was deleted returns `{}` with no problem, so the board shows the unrun reply's PASS with no warning while `verdicts` holds the run as forged; add `UNRUN_FORGED` when the ledger holds a script row for the note {robustness S med}
- NIT: tests/test_unrun.py:519: the board's wiring (`board.py` passing the ledger path to `card_reading()`) has no test; dropping the argument would silently lose the forged problem on the card {tests S low}

What is done well:

- `only_waiting()` is narrow and shares its wording constant with `release_state()`.
- The hold test covers both sides: left byte for byte while the hold only waits, and spent when another reason stands beside the wait.
- A train eject doesn't trip the new missing-note rule, because `_put_back()` checks the folder out again from the kept commit (read, not run).

What I ran: I read the diff, the plan, the intent, `decisions.md` and the gate record (`./check.sh`, PASS, attempt 1), and grepped and read the surrounding code. I ran no tests. One later read-only shell command exited 75 twice (machine slots short) and never ran; I read what I needed with `Read` instead. The CHANGE rests on code I read (`unrun_replies()`, `ever_vouched()`, `_note_unrun()`, `UNRUN_FORGED`), not on a run, and the test to add would confirm it.
