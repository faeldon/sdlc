I've fixed both kept changes from round 1. The factory's tune now treats a core figure as measured only when it was taken over at least 5 changes (`TUNE_FEW`). The full check passed on the remote gate after the fix, and nothing is committed.

## Kept changes

- **code, `tuning.py`, `measured` check:** the reviewer was right. `retro._tune_row` never adds `few` to a row, so a figure over 1 or 2 changes counted as measured, and the skill's end line would name that key. `_core` now also requires an integer `n` of at least `TUNE_FEW` before a row counts. It still rejects rows marked `few` or `unmeasured`, or with no value. The module docstring now says `sdlc.py tune` marks no row `few`, so the factory compares `n` itself.
- **code, `tests/test_factory_tune.py`, `FEW` fixture:** `FEW` is now a row in the real shape, with `n = TUNE_FEW - 1` and no `few` flag. I added `AT_FEW`, with `n` exactly at `TUNE_FEW`, as `review.sensitive`'s figure, which must count as measured. With the old `_core`, the test went red on `commands.round_check` (`measured: True != False`), and green after the fix.

## Proving the test can fail
- **Below the threshold:** the old `_core` went red on the rebuilt `FEW` row, as above.
- **At the threshold:** I changed `>= TUNE_FEW` to `> TUNE_FEW`. `test_tune_copies_the_core_keys_figures_from_sdlc_tune` went red on `review.sensitive` (`measured: False != True`). I restored it with Edit, and it went green.

## Runs
- `tests/test_factory_tune.py`: 25 passed.
- Ruff format and check are clean on both files.
- Full `check` passed.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_tune.py
$ uv run --group dev ruff check plugins/factory/scripts/tuning.py tests/test_factory_tune.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 631
```
