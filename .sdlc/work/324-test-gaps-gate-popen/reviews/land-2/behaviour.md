VERDICT: PASS

## Notes
- **`gate --land` and an unvouched record:** the new test and `test_an_unvouched_pass_is_not_passed` both pass.
- **The new test depends on the refusal:** I ran it against a scratch copy of `HEAD` with `gate --land`'s early landing refusal replaced by `if why := None:`. It failed on "the check never ran", so that command's exit 1 is expected.
- **The mutation script:** the last command below runs a script I wrote in a scratch directory. It extracts `git archive HEAD` into a second scratch directory, makes that one replacement in `plugins/factory/scripts/factory.py` after asserting it matches exactly once, and runs the new test there.
- **`Popen` scans:** the selected encoding, `shell=` and `Popen` tests in `tests/test_windows.py` pass under `-m portable` (122 passed, 38 deselected). The new test shows both scans catching a `Popen` call that breaks its rule.
- **Conflict resolution:** apart from the change folder, the diff against the rebase base touches only `tests/test_land.py` and `tests/test_windows.py`. No script changes, which matches the intent's constraint.
- **Whole suite:** I didn't rerun it. `build/land-2.gate.md` records `./check.sh` passing on build `de09a4d5bad1cfd5`.
- **Acceptance checks:** the change folder has no `checks.md`, so there are none to predict.

## Evidence
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -m portable -k "popen or encoding or shell_true"
$ bash <tmp>/tmp.JHKyKvs4Hb/mutate.sh
