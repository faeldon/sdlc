VERDICT: PASS

The change kept last round is fixed. `seedsView()` in `scripts/board.html:1349` now shows "nothing free to start: All shows what holds each open seed" when the Not taken filter is empty but open seeds exist. It keeps "no open seeds" for an empty register.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate record `build/round-2.gate.md` is green (`Scope: round`). I didn't rerun the gate.
- I found nothing else the rework could have broken. The REFERENCE.md edit is docs only.

## Evidence
- **Code read:** the `seedsView` empty-state branch. A register with no open seeds still says "no open seeds". The Not taken pill counts rows with no `taken_by`, as the spec says.
- **Test run:** I ran `tests/test_board.py` with `-k "not_taken or filter_picked or held"`, one worker, and got 31 passed.
- **Tests that cover the fix:** `test_not_taken_says_nothing_is_free_when_every_seed_is_held` runs `seedsView` in node. It checks that a register whose only seed is held gives the "nothing free to start…" text, and an empty register gives "no open seeds". The held-row tests check that a taken row says `held by <holder>` and has no copy button.
