VERDICT: PASS

The change does what the intent's Outcome says. `gate --land --build` records its own `build` step, and the board reads it as "slow gate" at the gate's position. In a train, the changes below the tip record the same step with their own `TRAIN: k of n`. A bisect prefix marks only the changes in it.

The spec names no end-to-end command, so I ran the closest path, the change's own train tests. The three new tests in `tests/test_train.py` pass. `tests/test_board.py` and `tests/test_modules.py` pass, including the pinned copies of `LAND_STEPS`.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate's record is `build/round-1.gate.md`. I took it as the suite's result and didn't run the suite again.
- Nothing was left unrun.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "own_landing_step or lower_changes_show or bisected_gate_marks" tests/test_modules.py tests/test_board.py
$ uv run --group dev pytest -q -n 2 tests/test_modules.py tests/test_board.py
```
