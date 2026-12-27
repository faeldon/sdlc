VERDICT: PASS

The `_core` fix from round 1 is in place and works. No `checks.md` exists for this change, and I found nothing else to fix.

## Notes
- **checks.md:** there is no file, so there were no acceptance checks to read.
- **Kept change 1:** `tuning.py` now counts a row as measured only when `value is not None`, there is no `unmeasured` key, and `n` is an int of at least `TUNE_FEW` (5). The `few` flag stays as an extra check. This is the fix the arbiter asked for.
- **Kept change 2:** the `FEW` fixture in `tests/test_factory_tune.py` is now a real row shape, with `n = TUNE_FEW - 1` and no `few` key. A new `AT_FEW` row has `n` exactly at the threshold. The test expects `commands.check` and `review.sensitive` to be measured because each has a row with `n` of 5 or more. It expects `commands.round_check` not to be, because its rows are below the threshold or unmeasured.
- **Not run:** the gate and `checks.md`. The round-2 gate record is `PASS` (`./check.sh --round --remote`, exit 0).

## Evidence
- I read the round-2 gate record, `build/round-2.gate.md`: `GATE: PASS`, `Scope: round`.
- I read `_core` in `plugins/factory/scripts/tuning.py` and the tune tests in `tests/test_factory_tune.py`.
- I ran `pytest tests/test_factory_tune.py -q -n 2`. All 25 tests passed.
- I ran `scripts/sdlc.py tune` against the worktree. Its rows carry only `figure`, `value`, `n`, `of` and `unmeasured`, with no `few`, so the new fixtures match the real output.
- I saw no sign the rework broke anything else the test file covers.
