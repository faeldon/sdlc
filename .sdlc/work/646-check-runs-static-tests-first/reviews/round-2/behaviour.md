VERDICT: PASS

Last round's kept change is fixed. `tests/test_static_gate.py` now has an end-to-end test, `test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test`, with two cases, "missing" and "takes-tmp_path".

- **How it works:** a small plugin sets `static_gate.STATIC` to the real set plus one extra id. The test then runs a real `pytest -p plant_static --static --collect-only` in a subprocess.
- **What it asserts:** the run exits 4 and stderr names the planted id.
- **What it proves:** only `_keep_static` in `tests/conftest.py` raises that error, through `missing()` and `offenders()`. If that wiring were removed, both cases would fail. I didn't remove it to confirm, because I can't edit files.
- **Wiring seen:** `conftest.py` lines 188–192 call `missing()` first, then `offenders()` on the kept tests, and raise `pytest.UsageError` for each.

## Notes
- `checks.md` doesn't exist in this change's folder, so there are no acceptance checks to read.
- `check.sh` runs `pytest --static` first, at line 92 and again at line 101.
- Nothing was left unrun or unreadable. My first command was refused by the machine's slots (exit 75), so I read the files with other calls.

## Evidence
- I read `tests/test_static_gate.py` and the `--static` parts of `tests/conftest.py`.
- I ran `uv run --group dev pytest tests/test_static_gate.py -q -p no:cacheprovider -k refuses`. It gave `2 passed, 7 deselected in 7.59s`, so both end-to-end refusal cases pass.
- I didn't run the gate again. Its record, `.sdlc/work/646-check-runs-static-tests-first/build/round-2.gate.md`, shows `GATE: PASS` (`./check.sh --round --remote`, exit 0).
- The same file has `test_static_collects_exactly_the_set`, which covers the real set with no refusal.
