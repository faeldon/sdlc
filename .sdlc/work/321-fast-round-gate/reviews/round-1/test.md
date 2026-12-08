VERDICT: CHANGES

- CHANGE: tests/test_round_tests.py: R10's "no tolerance for exit 5" has no test. In `test_round_check_runs_its_steps_in_order`, `FAKE_EXIT=5` fails every fake, so the script stops at the selector and pytest never runs; adding `|| true` to the pytest line would still pass. Make the fake fail only on the pytest call, then assert exit 5 and that neither `claude plugin validate` ran.
- CHANGE: tests/test_round_tests.py: the second half of `test_a_changed_function_selects_its_tests_and_its_callers_tests` can't fail. The comment edit above `helper` is never reverted, so `helper` still counts as changed whether or not the `LIMIT = 4` edit is read. Restore the file first (or commit it), change only `LIMIT`, and assert both tests are picked.
- CHANGE: tests/test_round_tests.py: R11b's "to a fixed point across those scripts" has no test that would fail without it. The fixture has one script, and no case needs a second pass or an attribute reference, so dropping the `attrs` edges (`sdlc.<name>`, `factory.<name>`) or the `while grew` loop passes. Add a second script that calls `app.helper`, and a caller of that caller defined above it, and assert the outer caller's test is picked.
- CHANGE: tests/test_round_tests.py: R11 says the selector reads the two env values and prints the files one per line, but `main()` is only tested on its `tests/` fallbacks; a `main()` that always printed `tests/` would pass. Run `main()` with a valid `SDLC_FORK` and a two-path `SDLC_CHANGED` and assert the exact sorted lines. Also cover `SDLC_CHANGED=""`, which should print the always-run set, not `tests/`.
- CHANGE: tests/test_round_tests.py: the spec's "a round with no changed paths still runs `ALWAYS` and the validates" is untested in `round-check.sh`. Changing `${SDLC_CHANGED+set}` to `${SDLC_CHANGED:-}` would run `check.sh` instead and no test would fail. Run the script with `SDLC_CHANGED=""` and a fork, and assert the selector, pytest and both validates, with no ruff and no `check.sh`.
- CHANGE: tests/test_round_tests.py: R11e names `uv_run` or `--script`, and only `--script` is tested; removing `uv_run` from `RUNS_WHOLE` passes. Add a test file whose only marker is `uv_run` and assert a script change picks it.
- CHANGE: tests/test_round_tests.py: the design's widening on doubt has no test for either error path. Add one where the changed script won't parse and assert the tests naming its file are picked. Add one where `select` raises and assert `main()` prints `tests/`.

## Notes

- NIT: tests/test_round_tests.py:1: nothing tests that the name graph includes the tests' non-`test_` helpers, so a test reaching a changed function only through `factory_helpers.py` could be dropped from `_graph_files()` unnoticed {tests S med}
- NIT: tests/test_round_tests.py:1: the plan's rule (c) stem match (`factory` without `.py`) has no case; `test_by_file.py` holds the full file name {tests S low}
- NIT: tests/test_factory_gate.py:1: the `CHANGED_MAX` boundary is untested (a list of exactly the limit should still run the round check), and the value 16384 isn't pinned {tests S low}
- NIT: tests/test_factory_gate.py:1: no test shows a round check exiting `[park] exit` parks the change, an edge case the spec names; the parking code itself is unchanged {tests S low}

**Well covered:**
- R1 to R9, R12 and R13 each have a test that would fail without them.
- The gate tests set different values on the base branch and in the checkout, check the full and landing paths, and check stale env values.
- The retro tests check exact figures, including a null rate with nothing to divide by.

**Checks:** the change has no `checks.md`, and I ask for none.

**The run:**
- The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0, 319.0s). Its 80-line tail holds only the validate output, so it shows no test count.
- I ran `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_round_tests.py`: 22 passed in 83.69s.
- The findings above come from reading the code and tests; I did not mutate the code to confirm them.
