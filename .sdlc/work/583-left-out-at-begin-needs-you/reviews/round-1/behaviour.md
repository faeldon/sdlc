VERDICT: PASS

The spec names no end-to-end command, so I ran the closest path the change's own tests exercise. A change that `train --begin` leaves out is recorded as a stop, and `status` and the board then show it under Needs you.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- **Spec's Landing pointer:** the spec asks the Landing pointer to name the stop's way on instead of `rebase and ship again`. The code satisfies this by omission. `_close_line` adds that mark only when `rec["needs"]` is empty, and a left-out change now has a need, so the mark never shows for it. The change is correct, but the pointer is not reworded.
- **Not run:** I did not run the whole suite, because the gate record already covers it. The gate record is `build/round-1.gate.md`: `Verdict: PASS`, `Scope: round`, `./check.sh --round --remote`, exit 0.
- **Unsettled rerun question:** the spec's open question asks whether a rerun that leaves the change out again replaces its stop. `_record_land` rewrites the file on each `eject`, so a rerun replaces the stop, as the spec recommends. I did not run a second `train --begin` to confirm this.

## Evidence
- `git status` shows the work uncommitted in the worktree. It touches `train.py`, `factory.py`, `run_records.py`, `sdlc.py`, the docs and three test files.
- **`train.py`:** `_train_begin()` now calls `_record_left_out()`. For each left-out change it writes an `eject` landing record, using the new `after=BEGIN_AFTER` (`begin`), with a problem that holds the reason and the way on. That way on is `bring it up to date with /sdlc:ship N from its worktree or sdlc.py resolve; then /sdlc-factory:land N`. It also appends a `runs/ejections.jsonl` row with cause `refusal` and the train's `began`.
- **`needs_of()`:** it reads that stop as `landing stopped at begin: <reason and way on>`, with commas turned into `;` so `status` can join needs with commas. The `_record_land` change keeps its behaviour for other steps and only takes an explicit `after` for `stop` and `eject`.
- **Tests:** I ran `pytest -n 2 tests/test_land.py tests/test_board.py tests/test_sdlc.py -k "left_out or begin or left"`. 14 passed. They include the new `test_a_change_left_out_at_begin_records_its_stop`, `test_a_change_left_out_at_begin_needs_you` (parametrised on stage) and `test_a_stop_at_begin_names_its_way_on`. These cover the stop record, the ejections row, and the need at `test` and `shipped`.
