VERDICT: PASS

The rebase kept every 576 requirement and its test, and the merge with 572 is covered where it matters.

## Notes

- **Run:** I ran `uv run --group dev pytest -q -n 2 tests/test_remote_gate.py` in the foreground and got `59 passed in 15.38s`. It matches land-1.md's count. `build/land-1.gate.md` shows `GATE: PASS`, `Exit: 0`, `./check.sh`, 416.4 s. I did not run the full suite.
- **Test carry-over:** the round-1 test review mapped each requirement to a test. The landing diff keeps those tests, and `tests/test_remote_gate.py` still collects them, with no zero-test collection.
- **R11 and R12:** the 572 tests (`test_a_failed_run_carries_the_ids_in_the_scratch_commit` and `test_a_failed_run_s_shards_run_the_named_ids_alone`) pass against the merged `shard()`. The second one asserts `--failed` is in argv, `--round` is not, and `IDS_ENV` holds the ids with `SDLC_CHANGED` unset. It still asserts `seen["argv"][-1] == "tests/test_a.py"`, and that holds with the added `--junitxml` and `-o junit_family=xunit1` arguments placed before the files.
- **The 576 tests:** `test_a_shard_prints_each_files_time` runs real pytest, including a failing file, and asserts no line for a file the round left out. `test_a_shard_reads_the_trees_times` and the `split()` tests cover the time-aware split.
- **`checks.md`:** none. Nothing here is an acceptance check.
- NIT: tests/test_remote_gate.py:1134: no test covers a run with `Failed:` ids and the per-file time lines together, which is what the landing merge combined. The 572 test stubs pytest's run and so never reaches `junit_times`, and the real-pytest time test has no ids {tests S med}
- NIT: tests/test_remote_gate.py: the "slow" case stubs `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times` {tests S low}
- NIT: tests/remote_gate.py:`carry_times`: its swallow-on-failure branches (a `hash-object` or `update-index` failure) have no test {tests S low}
