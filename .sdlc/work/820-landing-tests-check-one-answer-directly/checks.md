# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The cut tests are gone and their cover stays

Only a revert brings a removed test or case back, or takes away a test that covers one (R28): each
removed text is absent from its file, each covering test's `def` is present.

```sh
grep -cF 'def test_with_land_auto_off_nothing_joins(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'def test_an_addition_whose_dependency_is_still_open_is_refused(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'def test_an_addition_past_the_batch_limit_is_refused(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'def test_autopilots_train_takes_no_addition(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'def test_a_fault_naming_three_changes_falls_back(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'def test_a_plan_that_breaks_a_dependency_is_refused(' tests/test_train_marshal.py | grep -qx 0
grep -cF 'test_the_loop_runs_a_pairs_steps_in_one_group' tests/test_train_marshal.py | grep -qx 0
grep -cF 'test_the_loop_runs_a_pairs_steps_in_one_group' tests/in_process.py | grep -qx 0
grep -cF 'before-604' tests/test_train_marshal.py | grep -qx 0
grep -cF '("none", "before")' tests/test_train_marshal.py | grep -qx 0
grep -cF '"no call on a kept line"' tests/test_train_marshal.py | grep -qx 0
grep -cF '("shared", "own")' tests/test_train_marshal.py | grep -qx 0
grep -cF '"self": ([' tests/test_train_marshal.py | grep -qx 0
grep -cF 'test_a_kept_landing_change_ejects_only_its_change' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_no_reuse_without_a_valid_build_when(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_bisect_check_is_read_from_the_base_branch_alone(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_bisect_remote_is_read_from_the_base_branch_alone(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_a_check_on_merge_base_fails_as_stacked(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_a_remote_round_pass_is_reusable(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_a_remote_tip_gate_covers_the_train_and_lands_gate_full(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_a_train_of_one_runs_the_build_before_it_lands(' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_no_build_runs_unless_a_change_calls_for_it(' tests/test_train_gate.py | grep -qx 0
grep -cF '("docs/bb.md", ["docs/"], "same")' tests/test_train_gate.py | grep -qx 0
grep -cF '("docs/bb.md", None, "batch")' tests/test_train_gate.py | grep -qx 0
grep -cF '"leave it out"' tests/test_train_gate.py | grep -qx 0
grep -cF '"other-digest"' tests/test_train_gate.py | grep -qx 0
grep -cF '"code-move", "build-due", "unvouched"' tests/test_train_gate.py | grep -qx 0
grep -cF 'ids=["still", "rebased"]' tests/test_train_gate.py | grep -qx 0
grep -cF 'def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(' tests/test_pull_request.py | grep -qx 0
grep -cF 'def test_a_change_s_paths_leave_out_the_base_it_landed_on(' tests/test_pull_request.py | grep -qx 0
grep -cF 'def test_the_retrospective_counts_the_review_wait(' tests/test_pull_request.py | grep -qx 0
grep -cF '@pytest.mark.parametrize("reverted", [False, True])' tests/test_pull_request.py | grep -qx 0
grep -cF '@pytest.mark.parametrize("fetched", [False, True])' tests/test_pull_request.py | grep -qx 0
grep -cF '@pytest.mark.parametrize("sep", [' tests/test_pull_request.py | grep -qx 0
grep -cF '["amended", "rebased", "reset", "merged"]' tests/test_pull_request.py | grep -qx 0
grep -cF '@pytest.mark.parametrize("before", [True, False])' tests/test_pull_request.py | grep -qx 0
grep -cF '("_step_shape", True)' tests/test_pull_request.py | grep -qx 0
grep -cF '("_step_archive", True)' tests/test_pull_request.py | grep -qx 0
grep -cF '("_step_record_landing", True)' tests/test_pull_request.py | grep -qx 0
grep -cF '("_note_deploying", True)' tests/test_pull_request.py | grep -qx 0
grep -cF '("_push_change", True)' tests/test_pull_request.py | grep -qx 0
grep -cF '("numbers", lambda r' tests/test_pull_request.py | grep -qx 0
grep -cF '("base branch", lambda' tests/test_pull_request.py | grep -qx 0
grep -cF '@pytest.mark.parametrize("repo", [' tests/test_pull_request.py | grep -qx 0
grep -cF 'def test_prose_with_no_pair_is_sent_as_it_is(text)' tests/test_pull_request.py | grep -qx 0
grep -cF 'in (None, "waiting")' tests/test_pull_request.py | grep -qx 0
grep -qF 'def test_addition_refusal_answers_each_kind_of_addition(' tests/test_train_marshal.py
grep -qF 'def test_an_addition_with_a_signal_is_proposed_for_the_next_landing(' tests/test_train_marshal.py
grep -qF 'def test_the_marshal_adds_a_change_that_became_ready(' tests/test_train_marshal.py
grep -qF 'def test_a_plan_past_the_batch_limit_is_refused(' tests/test_train_marshal.py
grep -qF 'def test_autopilots_train_meets_the_marshals_checks(' tests/test_train_marshal.py
grep -qF 'def test_a_train_from_before_the_marshal_lands_as_before(' tests/test_train_marshal.py
grep -qF 'def test_a_pairs_build_group_starts_both_builders_together(' tests/test_train_marshal.py
grep -qF 'def test_independent_faults_are_patched_together_and_gated_once(' tests/test_train_marshal.py
grep -qF 'def test_with_no_marshal_reply_the_train_lands_as_today(' tests/test_train_marshal.py
grep -qF 'def test_marshal_check_refuses_a_fault_past_the_pair(' tests/test_train_marshal.py
grep -qF 'def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(' tests/test_train_marshal.py
grep -qF 'def test_fault_evidence_is_a_whole_line_of_its_length(' tests/test_train_marshal.py
grep -qF 'def test_a_fault_on_a_path_another_live_change_edits_still_bisects(' tests/test_train_marshal.py
grep -qF 'def test_a_plan_that_adds_or_drops_a_change_is_refused(' tests/test_train_marshal.py
grep -qF 'def test_a_repeated_patcher_and_broken_pair_calls_the_marshal(' tests/test_train_marshal.py
grep -qF 'def test_train_run_starts_a_rounds_reviewers_together(' tests/test_train_loop.py
grep -qF 'def test_train_run_stops_at_a_kept_change_and_resumes(' tests/test_train_loop.py
grep -qF 'def test_autopilot_s_train_never_opens_a_round(' tests/test_train_patch.py
grep -qF 'def test_land_remote_is_read_from_the_base_branch_alone(' tests/test_factory_gate.py
grep -qF 'def test_reusable_build_answers_each_earlier_build(' tests/test_train_gate.py
grep -qF 'def test_a_docs_only_fix_reuses_the_green_build(' tests/test_train_gate.py
grep -qF 'def test_a_fix_the_green_build_cant_cover_runs_it_in_full(' tests/test_train_gate.py
grep -qF 'def test_bisect_for_reads_bisect_check_from_the_base_branch_alone(' tests/test_train_gate.py
grep -qF 'def test_failing_acceptance_checks_as_stacked_eject_only_that_change(' tests/test_train_gate.py
grep -qF 'def test_a_stacked_check_out_of_time_pauses_the_train(' tests/test_train_gate.py
grep -qF 'def test_a_remote_round_gate_taken_before_the_report_runs_land_rest(' tests/test_train_gate.py
grep -qF 'def test_a_red_remote_tip_is_bisected_remotely(' tests/test_train_gate.py
grep -qF 'def test_land_rest_for_runs_only_on_the_rounds_own_digest(' tests/test_train_gate.py
grep -qF 'def test_a_round_scope_gate_runs_check_without_its_remainder(' tests/test_train_gate.py
grep -qF 'def test_reusable_gate_refuses(' tests/test_train_gate.py
grep -qF 'def test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict(' tests/test_train_gate.py
grep -qF 'def test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh(' tests/test_train_gate.py
grep -qF 'def test_train_build_names_the_build_only_when_due(' tests/test_train_gate.py
grep -qF 'def test_a_red_build_stops_the_train(' tests/test_train_gate.py
grep -qF 'def test_gate_build_runs_the_bases_build_and_records_it(' tests/test_train_gate.py
grep -qF 'def test_a_train_of_one_is_gated_at_its_tip(' tests/test_train_gate.py
grep -qF 'def test_a_green_train_of_one_records_its_tip_gate(' tests/test_train_gate.py
grep -qF 'def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(' tests/test_train_gate.py
grep -qF 'def test_a_fixup_under_the_work_folder_is_refused(' tests/test_pull_request.py
grep -qF 'def test_overlaps_holds_every_spelling_of_the_work_folder(' tests/test_pull_request.py
grep -qF 'def test_a_changed_command_is_asked_again(' tests/test_pull_request.py
grep -qF 'def test_a_run_that_waits_approves_nothing_new(' tests/test_pull_request.py
grep -qF 'def test_a_path_can_t_hide_another_in_the_preview(' tests/test_pull_request.py
grep -qF 'def test_one_line_quotes_each_line_break(' tests/test_pull_request.py
grep -qF 'def test_a_diverged_branch_is_refused(' tests/test_pull_request.py
grep -qF 'def test_a_commit_close_didn_t_push_is_never_overwritten(' tests/test_pull_request.py
grep -qF 'def test_a_finish_stopped_at_any_step_runs_the_deploy_once(' tests/test_pull_request.py
grep -qF 'def test_a_rerun_resumes_from_any_stop(' tests/test_pull_request.py
grep -qF 'def test_a_fold_resumes_from_any_stop(' tests/test_pull_request.py
grep -qF 'def test_pr_check_says_whether_github_requires_the_named_checks(' tests/test_pull_request.py
grep -qF 'def test_pr_check_says_what_auto_merge_would_wait_on(' tests/test_pull_request.py
grep -qF 'def test_merge_requirements_read_into_each_pr_check_line(' tests/test_pull_request.py
grep -qF 'def test_pr_check_names_each_prerequisite_unmet(' tests/test_pull_request.py
grep -qF 'def test_only_a_base_that_is_behind_is_marked_behind(' tests/test_pull_request.py
grep -qF 'def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(' tests/test_pull_request.py
grep -qF 'def test_a_change_landed_after_review_is_dated_measured_and_counted(' tests/test_pull_request.py
grep -qF 'def test_prose_with_no_pair_is_sent_as_it_is(' tests/test_pull_request.py
grep -qF 'def test_close_check_reads_each_named_check_on_the_pushed_head(' tests/test_pull_request.py
grep -qF 'test_a_pairs_build_group_starts_both_builders_together' tests/in_process.py
grep -qF '"no call on a kept line"' tests/test_train_patch.py
grep -qF 'test_train_run_stops_at_a_kept_change_and_resumes' tests/test_train_gate.py
```

## Only tests changed

No production code changes (R29): only a revert of the rule would put a file outside `tests/` and
this change's folder into the diff from the change's base, the working tree included.

```sh
git diff --quiet "$SDLC_BASE" -- . ':(exclude)tests' ':(exclude).sdlc/work/820-landing-tests-check-one-answer-directly'
```
