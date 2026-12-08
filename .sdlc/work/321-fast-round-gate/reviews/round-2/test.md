VERDICT: PASS

## Notes

All the changes kept last round for the tests are in, and so is the helpers-in-the-graph nit. From reading the code against each new test, each one would fail if the behaviour it pins were removed. I didn't mutate the code to confirm it.

- **Exit 5:** pytest alone fails, and neither validate runs.
- **The `LIMIT` half:** the file is restored first, so only the constant's edit counts.
- **Fixed point and attribute chains:** the outer caller is defined above its callee, so it needs a second pass.
- **`main()`:** the test asserts the exact sorted lines, the empty-list case and the case where `select` raises.
- **Other cases:** the empty `SDLC_CHANGED` run of `round-check.sh`, the `uv_run`-only file and the script that won't parse are each covered.
- **The two new selector rules:** chained attributes and `@command` dispatch each have a test that no other rule satisfies. On the real scripts, `_pipeline` is now a caller of `pipeline_counts`, and `cli_close` of `_inherit_lock`.

The three nits from round 1 are still true, so I raise them again, followed by one new one on code the rework added:

- NIT: tests/test_round_tests.py:1: the plan's rule (c) stem match (`factory` without `.py`) has no case; `test_by_file.py` holds the full file name {tests S low}
- NIT: tests/test_factory_gate.py:1: the `CHANGED_MAX` boundary is untested (a list of exactly the limit should still run the round check), and the value 16384 isn't pinned {tests S low}
- NIT: tests/test_factory_gate.py:1: no test shows a round check exiting `[park] exit` parks the change, an edge case the spec names; the parking code itself is unchanged {tests S low}
- NIT: tests/test_factory.py:357: only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of its four call sites would pass, and a held build would then read as a changed run {tests S med}

**Checks:** the change has no `checks.md`, and I ask for none.

**The run:**
- The gate record `build/round-2.gate.md` is PASS (`./check.sh`, exit 0, 296.3s, tree unchanged). Its 80-line tail holds only validate output, so it shows no test count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider` on `tests/test_round_tests.py`, `test_the_run_digest_covers_the_round_check_when_set` and the two reworded `tests/test_skills.py` tests: 32 passed in 24.53s.
