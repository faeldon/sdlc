Confirmed: core's rows never carry `few`.

- KEPT: code: C1: plugins/factory/scripts/tuning.py:166: `sdlc.py tune`'s rows (`retro._tune_row`) never carry `few`, so `_core` counts a row over fewer than `TUNE_FEW` changes as measured. It needs an `n >= TUNE_FEW` check.
- KEPT: code: C2: tests/test_factory_tune.py:516: the `FEW` fixture uses `"few": True`, which core's `sdlc.py tune` never emits. It should be a real row with no `few`, plus a case with `n` exactly at `TUNE_FEW`.

## Notes
I ran nothing. I read `tuning.py`, `retro._tune_row` and `git status`. I did not open the test file past the grep hits.

The factory's own `_row` in `tuning.py` does set `few`. That is a separate path from the core rows C1 concerns.
