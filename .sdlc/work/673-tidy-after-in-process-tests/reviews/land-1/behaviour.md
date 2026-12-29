VERDICT: PASS

The spec names no end-to-end command, because this is a test-harness and tidy-up change. I ran the closest path, which is the tests the change itself added or reworked. All four passed.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- Outcome 1 holds against the code. `_host_scope()` now waits through `_communicate_whole()`. It still returns `timed out after <limit>s` on a timeout. A Ctrl-C ends the group through the helper's `BaseException` branch.
- Outcome 2 holds against the code. `_script_argv()` refuses an `sh -c` command that names `sdlc.py` or `factory.py`. A git argv is still never refused. The new test pins both the refusal and the case where a command that names neither script still runs.
- Outcome 3 holds against the diff. The two `REAL_SDLC` calls in `tests/test_factory_tune.py` that were past `_no_core_run` now use `in_process.sdlc_stand_in`.
- No test was renamed, merged or deleted.
- I did not run the whole suite. The round-2 gate record (`build/round-2.gate.md`) says `GATE: PASS`, with `Scope: round`.

## Evidence
I ran four tests with `uv run --group dev pytest`:
- `test_a_timed_out_scope_takes_its_children_with_it`
- `test_a_script_process_outside_the_boundary_set_fails`
- `test_the_seed_and_spike_boundary_tests_fail_unmarked`
- `test_the_boundary_set_is_named`

All four passed in 2.42s, with exit 0.

The timed-out-scope test now finishes in well under the old 3 s. It still asserts the exact `timed out after …s` message and that the grandchild process is killed.

`test_the_seed_and_spike_boundary_tests_fail_unmarked` runs the two boundary tests in a subprocess with a plugin that strips their `real_processes` marks. It asserts that both fail, so each mark is now held by more than the boundary list.

The open-seed test is held by its own count of the `new` it starts as `sdlc.py`'s child, not by the `sh -c` rule. That is a sensible reading of 673's constraint, since that test's child isn't an `sh -c`.
