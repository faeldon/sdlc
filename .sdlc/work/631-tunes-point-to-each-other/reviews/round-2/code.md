VERDICT: PASS

Both changes kept last round were made, and the round-2 gate is green.

## Notes
- **`_core` fix (`tuning.py:164-166`):** `measured` now needs `value is not None`, no `unmeasured` key and `n >= TUNE_FEW`. The `few` check stays as an extra guard. This is the fix I asked for.
- **`FEW` fixture (`tests/test_factory_tune.py`):** it is now a real row with `n = TUNE_FEW - 1` and no `few` flag. `round_check` holds `[FEW, UNMEASURED]` and expects `measured` false. The old `_core` would have counted that row as measured, so the test fails without the fix.
- **Threshold case:** `AT_FEW` has `n == TUNE_FEW` and expects `measured` true, under `review.sensitive`.
- I did not run any tests myself. I relied on the gate record `build/round-2.gate.md`, which shows `./check.sh --round --remote` passing.
- **Done well:** the test patches `Path.read_text` to prove the core part never reads `config.toml`, and the failure cases are parametrized, each checking the `core_why` text.
- NIT: plugins/factory/scripts/tuning.py:146: the first-line fallback in `_core` builds a `why` that reads `printed no JSON: <first line>` only when the exit is 0, and uses the bare first line otherwise. A short comment or a single format would make the two cases read the same. {style S low}
