VERDICT: PASS

The kept change was made. `docs/REFERENCE.md:1509-1511` now reads "…rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs." That is the wording last round asked for, and it matches what `_Run.retitle()` does.

## Notes

- Round 2 reworked only `docs/REFERENCE.md`. The test files (`tests/test_register_github.py`, `tests/test_register_move.py`) were not reworked, and last round's review raised no test finding. I did not re-review them or run any test this round.
- I did not read the gate record at `build/round-N.gate.md` this round. The pass rests on the docs change alone, so I have no test count to report.
- `checks.md`: I did not read it and have no expectation of any check.
- No NITs.
