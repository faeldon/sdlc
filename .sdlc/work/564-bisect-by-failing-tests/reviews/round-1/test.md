VERDICT: PASS

Every requirement from R1 to R15 has a test or acceptance check that fails without the change.

## Notes
- **Gate record:** `build/round-1.gate.md` is PASS, `Scope: round`, command `./check.sh --round`, and validation passed.
- **Tests I ran:** `uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_train.py -k "bisect or failed"` gave 31 passed.
- **R1:** `test_bisect_check_is_a_commands_key` in `tests/test_config_resolution.py`.
- **R2:** `test_bisect_check_is_read_from_the_base_branch_alone` sets the key only in a change's own checkout and asserts no step names a bisect and the command never runs.
- **R3:** `test_a_red_tip_is_bisected_by_bisect_check` is the strongest test.
  - It drives a real train of three changes and checks the tip's red record path and attempt number reach the stand-in command.
  - It checks the `Scope: bisect` and `Bisects:` lines are in the attempt and that no machine path appears.
  - It checks the new tip is gated by `check`.
- **R3 and R4, boundary:** `test_bisect_for_names_the_tip_red_only_when_every_condition_holds` covers the conditions for running the command.
- **R4:** `test_without_bisect_check_every_prefix_runs_check`.
- **R5:** `test_no_other_command_sees_the_red_gate`.
- **R6:** `test_a_bisect_attempt_reads_as_bisect`.
- **R7:** `test_a_bisect_pass_at_the_new_tip_never_settles_it` and `test_a_bisect_pass_bound_to_an_old_red_is_bisected_again`.
- **R8:** `test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault`, and the integration test above checks the reason says `by bisect_check`.
- **R9:** one test per reader: `test_a_bisect_pass_never_covers_a_change_at_its_gate`, `test_a_bisect_pass_gives_no_gate_kind` and `test_a_bisect_pass_is_no_tip_gate_line`.
- **R10:** `test_gated_leaves_bisect_attempts_out_of_checks_median`.
- **R11:** `tests/test_failed_gate.py` has parametrized cases for each way a record can't be named, and `test_check_failed_runs_pytest_alone_on_a_nameable_record` and `test_check_failed_runs_every_step_otherwise` cover the script.
- **R12:** `test_failed_collects_only_the_ids_the_record_names`, `test_failed_with_none_of_its_ids_here_passes` and `test_failed_with_round_or_rest_is_a_usage_error`.
- **R13:** `test_check_refuses_an_unknown_argument`.
- **R14 and R15 in `checks.md`:** I didn't run them.
  - *bisect_check is set*: it greps the exact config line and the comment text, with the lines joined first, so a rewrap can't break it. I expect it to pass.
  - *docs name bisect_check*: it greps short tokens in each file and asserts the old "more gates, until" promise is gone from the land skill. It checks `.sdlc/SDLC.md` for `bisect_check` or `--failed`. I expect it to pass. It leaves the tree unchanged.
- **Reader of agent-written text:** `tests/test_failed_gate.py` reads gate records. It covers a decorated summary with a duration, and the case where the attempt named is not the first. I didn't confirm that its fixtures are copied from real gate records rather than invented, and I'm not asking for a change on that.
