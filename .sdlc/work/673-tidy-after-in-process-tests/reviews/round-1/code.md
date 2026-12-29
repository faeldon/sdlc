VERDICT: PASS

The change matches its intent, and the tests I ran for it pass.

- **`_host_scope()`:** it now waits through `_communicate_whole()`. The duplicate kill and Ctrl-C branches are gone, since the helper already ends the group on both. It keeps its own `TimeoutExpired` branch, so the `timed out after <limit>s` answer is unchanged.
- **Timed-out-scope test:** it shortens only the hanging scope's limit, to 0.2 s, and starts that clock once the scope has written its grandchild's pid. It also asserts that the limit passed in was `CASE_SCOPE_TIMEOUT` and that the report reads exactly `timed out after <limit>s`.
- **Guard:** `_script_argv()` now refuses an `sh -c` whose command text names `sdlc.py` or `factory.py`. It leaves git argvs alone, and a command that only mentions `sdlc-py` still runs. `test_a_script_process_outside_the_boundary_set_fails` covers both the refusals and the allowed echo.
- **Unmarked spike test:** a new test runs the spike check with its `real_processes` mark stripped by a pytest plugin. It fails with `InProcessRefused`, so the guard now holds that mark. I didn't confirm the same for `test_open_seed_writes_the_approved_intent`. The new test covers only the spike check, and intent.md doesn't ask for more.
- **`test_factory_tune.py`:** the two remaining launcher calls go through `in_process.sdlc_stand_in`. The one test that stays real is untouched.
- **No test is renamed, merged or deleted.**

## Notes

- NIT: tests/in_process.py:100: the regex matches the script name as a word anywhere in the command text, so a command that merely mentions `sdlc.py` in an `echo` would be refused. It only runs in test code, and the intent's open question accepts this trade-off. {robustness S low}
- Done well: the timed-out-scope test keeps every original assertion and makes the reported text stricter. The guard's own test exercises it end to end through an unmarked pytest subprocess.
- Ran, in the foreground, `test_a_script_process_outside_the_boundary_set_fails`, `test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked` and `test_a_timed_out_scope_takes_its_children_with_it` (3 passed). I read the gate record `build/round-1.gate.md`: PASS, `Scope: round`.
