VERDICT: PASS

I read the diff, the builder's report, the gate record and the new tests. The gate record `build/round-1.gate.md` says PASS, so I did not run the suite. I did run `tests/test_direct_landing.py` by itself, which gave 30 passed in 10.64s. I read the tests for R9, R12 and R18 in full. For the other requirements I checked that a test of the named shape exists and read its docstring, not its body.

## Notes
- Coverage by requirement (the R9, R12 and R18 mappings come from a full read of those tests):
  - R1: `test_config_resolution.py` has a test for the three roles and the warning on any other value.
  - R2: `test_the_key_is_read_from_the_base_branch_alone`.
  - R3: the `CLOSE_KEYS` pin in `test_modules.py` and the case in `test_land.py`.
  - R4: `test_archive.py::test_permission_reads_the_viewer_s_role_and_nothing_else_counts`.
  - R5 and R6: `test_check_reports_direct_only_when_the_key_is_set`, `test_direct_is_offered_by_rank_and_never_on_an_unknown_role`, `test_an_account_below_the_floor_sees_today_s_question` and `test_a_qualifying_account_gets_the_third_answer_and_its_own_key`.
  - R7: the tag test in `test_pull_request.py`.
  - R8: `test_the_run_reads_the_role_again`.
  - R9: `test_way_direct_refuses_what_no_yes_named` has one case per bullet, and each case checks that nothing was written.
  - R10: `test_a_change_behind_the_remote_is_refused_and_never_rebased` and `test_a_local_base_ahead_is_refused`.
  - R11: `test_a_direct_landing_pushes_first_then_finishes`.
  - R12: `test_a_refused_push_changes_nothing_here_or_there`, parametrized over a commit pushed after the fetch and a `pre-receive` hook. It checks the base, the branch, the remote, the record and the issue are unchanged, and that GitHub's words and both ways on appear.
  - R13: `test_a_push_reported_failed_that_landed_still_finishes` and `test_an_unreadable_remote_after_a_failed_push_keeps_the_record`.
  - R14: `test_a_stop_between_the_push_and_the_finish_resumes_as_direct`, `test_a_direct_record_the_remote_lacks_is_forgotten` and the table tests in `test_proposal_lifecycle.py`.
  - R15: `test_the_finish_moves_nothing_it_can_t_take_back`.
  - R16: `test_way_direct_survives_both_handoffs`.
  - R17: `test_status_says_a_direct_landing_waits_on_close`, `test_a_change_landing_directly_can_t_be_dropped` and the `way=direct` row in `test_checkout.py`.
  - R18: `test_a_direct_landing_is_landed_to_release_and_retro` checks `closed_changes`, `unreleased`, `_change_base`, `parse_trailers` and `retro.pull_requests`.
  - R19: `test_only_the_named_steps_push` is updated in `test_skills.py`.
- R20 and R21 are covered by the two sections in `checks.md`. I did not run them. Both are plain `grep` calls, so they leave the tree unchanged. They should fail if the phrases are removed.
  - The R20 section greps `direct.offered`, the answer text, the `--way direct --approved <direct.approves>` command and the two ways on in `pull-request.md`. It also greps `direct.preview` in `SKILL.md`.
  - The R21 section greps the `[git] direct` passage, "no boundary", "a ruleset stays optional" and `Sdlc-LandedVia: way=direct` in `REFERENCE.md`. It also greps `way=direct` in `metrics.py` and `FEATURES.md`, `_push_direct()` and the new answer in `AGENTS.md`, and `permission(timeout)` in `CONTRIBUTING.md`.
  - Both use whitespace-tolerant `-z` patterns for multi-word phrases, so a rewrap won't break them.
- Gate record: PASS, `./check.sh --round --remote`, attempt 1, exit 0.
- Tests run: `uv run --group dev pytest -q tests/test_direct_landing.py -n 2` gave 30 passed.
- The builder's report says it broke the code and saw each named test fail. I did not repeat that.
- NIT: tests/test_direct_landing.py:196: the `local` case in R9's table says only `"pull request"`, so any refusal containing those words would pass. Assert the refusal's exact phrase. {tests S low}
