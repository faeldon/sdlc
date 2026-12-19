VERDICT: PASS

The change does what the intent's Outcome asks. The spec names no command to run, so I ran the closest path, the change's own tests. They cover the tip and lower changes recording `gate`/`build`, the bisect prefix, the board label and the pinned copies.

- `gate <NNN> --land --build` now records `build`. The plain gate still records `gate`. `LAND_STEPS` and `factory_records.py`'s copy both hold `build`.
- The board puts `build` at the gate's position (2) and labels it `slow gate`. `LAND_TIMES_STEPS` already lists `build`, so `land-times.jsonl` keeps its seconds apart from the gate's.
- `landing.train_gating()` gives each live, stacked change before the gated one the same step, with its own `TRAIN: k of n`. It skips a change that was ejected or stopped, one whose checkout is gone, one not yet stacked, and everything after the gated change.
- Per the diff, the prefix rule rests on `cmd_gate()` calling `train_gating()` for whichever change is gated, so a bisect prefix gets the step only up to its own last change.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, scope round). I didn't rerun it.

## Notes
- `checks.md` doesn't exist for this Tier 1 change, so there were no acceptance checks to read.
- I only ran the test subsets below, not a live train, because a real train needs a host repo with a landing in flight.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_train.py -k "build or slow or prefix or bisect or below or lower"
$ uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_board.py tests/test_modules.py -k "land or slow or pinned or record or copies"
```
