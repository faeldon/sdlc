VERDICT: PASS

The kept change from round 1 is done. The round gate record (`build/round-2.gate.md`) is `GATE: PASS`.

- `tests/test_factory_seed.py:880` wraps `subprocess.run` during `cmd_open_seed` and counts the `sdlc.py new` launches. It asserts exactly one. A launch counts only when the test runs open-seed's `new` as a child process, which only the marked, real mode does. With the mark removed, the stand-in starts no process, so the count is 0 and the test fails.
- `tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked` runs both tests in a child pytest with the mark taken off. It checks `2 failed` and a distinct reason for each: the guard's `InProcessRefused` for the spike test, and the launch count for the seed test. The builder's evidence shows it was made to fail by disabling the new seed check, then restored.
- The Outcome ("each of the two tests fails when its `real_processes` mark is removed") now holds for both tests. The mechanism for the seed test is a launch count rather than the guard. The round-2 report records that choice as a `[default]` decision superseding D1, and the intent's text is unchanged.

## Notes

- NIT: tests/in_process.py:100: the regex matches the script name as a word anywhere in the command text, so a command that merely mentions `sdlc.py` in an `echo` would be refused. It only runs in test code, and the intent's open question accepts this trade-off. {robustness S low}
- Done well: `_host_scope()` now shares `_communicate_whole()`, and its test asserts the exact limit passed and the exact `timed out after <limit>s` message. The guard test also checks that a harmless `sh -c "echo sdlc-py"` still runs.
- I ran no tests. I relied on the gate record and the builder's evidence for the test results.
