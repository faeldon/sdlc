VERDICT: PASS

The change patches the board's next step for a stop at `begin` and leaves every other stop's wording alone. It does what the intent's Approach says. The gate record for round 1 is green.

## Notes
- This is a Tier 1 change with no `spec.md` and no `checks.md`, so there are no acceptance checks to read.
- The landing rebase only touched `docs/REFERENCE.md`. The added clause sits after "`/sdlc:close` after;", and the rest of that paragraph is the train-patches text.
- One cosmetic point, not a finding: the added clause makes the first line of that REFERENCE.md paragraph run long. It affects nothing.
- Nothing was left unrun.

## Evidence
- **Gate record:** I read `build/round-1.gate.md`. It shows `GATE: PASS`, scope round, exit 0. I did not run the gate again.
- **Diff:** I read `git diff b61eaff...HEAD` for `scripts/board.py`, `tests/test_board.py` and `docs/REFERENCE.md`. In `next_action()`, when `landing.get("after") == run_records.BEGIN_AFTER`, the board returns `the landing stopped at begin: <first problem>`. It adds `, then /sdlc-factory:land NNN` unless the problem already names the landing. With no problem recorded it falls back to the text "the train left it out: bring it up to date with /sdlc:ship NNN from its worktree, or sdlc.py resolve". Stops at other steps still return the hand-way wording.
- **Wording differs from the Approach:** the card reads `the landing stopped at begin: …`, not the Approach's `the train left it out at begin: …`. The meaning is the same, and the test pins the wording as built.
- **Tests:** I ran `pytest tests/test_board.py -k left_out_at_begin`, and 4 passed.
  - They cover a begin stop with a problem (no `by hand` in the card, and the problem is quoted whole).
  - They cover a begin stop with no problem recorded (begin's own way on).
  - They cover a begin stop with a problem that names no landing (the landing is appended).
  - They cover a stop at `gate`, which keeps `by hand`.
  - They run for both the `test` and `shipped` stages.
- I did not run the end-to-end path beyond these tests. The board is a server, and the tests build its cards directly.
