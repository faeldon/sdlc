VERDICT: CHANGES

- CHANGE: tests/test_land.py:415: The intent's Outcome says "each of the two tests fails when its `real_processes` mark is removed". Only the spike test is pinned. `test_open_seed_writes_the_approved_intent` still passes with its mark removed (1 passed). The new `sh -c` refusal doesn't reach whatever real launch it makes. Either find what that test starts and extend the guard to cover it, or restate the Outcome and Approach so only the spike test is claimed. Add a test for whichever the change settles on.

## Notes
`checks.md` doesn't exist in this change folder, so there are no acceptance checks to read.

The other Outcome items hold:
- `_host_scope()` waits through `_communicate_whole()` and keeps its own `TimeoutExpired` branch for the `unread` answer.
- The timed-out-scope test shortens only that scope's limit and asserts the exact `timed out after <limit>s` message.
- The remaining `REAL_SDLC` calls in `tests/test_factory_tune.py` past `_no_core_run` go through `in_process.sdlc_stand_in`. The one kept real still uses `REAL_SDLC`.
- No test was renamed, merged or deleted.

## Evidence
I read the gate record `build/round-1.gate.md`: PASS, `Scope: round`. I didn't rerun the gate.

I read the diff against the merge base. I ran four tests by name, and all passed:
- `test_a_timed_out_scope_takes_its_children_with_it`
- `test_a_script_process_outside_the_boundary_set_fails`
- `test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked`
- `test_the_boundary_set_is_named`

I then removed the `real_processes` mark from each of the two named tests, using a scratch pytest plugin in a temp directory:
- **Spike test** (`test_spike_check_holds_the_pool_and_writes_no_record`): it failed as intended.
- **Open-seed test** (`test_open_seed_writes_the_approved_intent`): it passed, so the guard doesn't cover it.
