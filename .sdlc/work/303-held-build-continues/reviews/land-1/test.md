VERDICT: PASS

## Notes

**Coverage.** Each of R1–R13 has a test that would fail without it, matching the table in `plan.md`'s Tests section. R12's "`autopilot.py` isn't edited" also holds, since the file isn't in the diff. The extra behaviour has tests too: the spent yes (D5), `SEEN:`, the `HOLD_WAIT` bound and the board's `held_approves`.

**Conflict resolution.** In `tests/test_modules.py`, `RECORD_NAMES` keeps both 307's two names and 303's three. I found no conflict markers there or in `plugins/factory/README.md`, which `conflicts.md` also names.

**Gate.** There is no `build/land-1.gate.md`. `build/land-1.md` says the gate runs at the train's tip, so this review has no whole-suite result or count for the rebased commit. I didn't run the suite. The resolver reported 103 tests passing in `tests/test_modules.py`.

**Run.** I ran the change's named tests in the foreground with `uv run --group dev pytest -q -p no:cacheprovider`, and got 70 passed. They came from these files:
- `tests/test_factory.py`: the 303 tests and `test_hold_refuses`.
- `tests/test_land.py::test_a_close_reports_the_holds_it_released`.
- `tests/test_train.py::test_the_loop_reports_released_holds`.
- `tests/test_modules.py`: `test_the_held_record_is_one_name` and `test_held_step_names_an_approved_run`.
- `tests/test_board.py`: `test_an_approving_hold_names_its_run_on_status_and_the_board` and `test_status_records_only_gain_keys`.
- `tests/test_factory_seed.py`: the two held-seed tests.

**Checks.** The change has no `checks.md`.

**Earlier nits.** The five test gaps from rounds 3 and 4 are already recorded, so I haven't raised them again. I found no new ones.
