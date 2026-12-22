VERDICT: PASS

## Notes

I found no gap. The intent is Tier 1, so I checked the tests against its Outcome.

**Coverage**
- **Sets, changes or removes the key:** the first three cases of `test_a_change_that_sets_the_handover_codes_carries_a_signal` assert the signal kind, the exact wording with base and landed values, the `commands` entry, the line in `shown`, and `clear` is false. Without the key in `CLOSE_KEYS` they would fail. The builder reports removing it and seeing all three fail with `[] == ['commands']`; I didn't repeat that.
- **Leaves the key as forked:** the fourth case edits `[review] sensitive` and asserts there is no `commands` signal. It guards against naming a key merely because it is set.
- **Pinned to `CONFIG_KEYS`:** `test_close_keys_are_config_keys` now counts eight keys and still checks each one against `sdlc.py`.
- **Autopilot never lands it:** `test_land_batch_holds_a_change_that_sets_a_close_key` in `tests/test_autopilot.py` holds any `commands` signal, whichever key raised it.
- **Docs lists:** the land skill's Step 1, the factory README and `docs/REFERENCE.md` all name the key in the diff. No test is needed for these.

**Checks:** the change has no `checks.md`.

**Run**
- The gate record (`build/round-1.gate.md`) shows `GATE: PASS`, `./check.sh --round`, `Scope: round`, exit 0 and 407.0 seconds. The 80 lines of output it keeps don't include a pytest test count.
- I ran `uv run --group dev pytest -q "tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal" tests/test_modules.py::test_close_keys_are_config_keys`: 5 passed.
