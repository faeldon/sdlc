VERDICT: PASS

Every requirement from R1 to R17 maps to a test or an acceptance check that would fail without the change. The gate is green: `build/round-1.gate.md` records `GATE: PASS` for attempt 1, run with `./check.sh --round --remote`, `Scope: round`, exit 0. I did not run the gate or any test. I read the tests in `tests/test_factory_spike.py`, `tests/test_metrics.py` and `tests/test_factory_seed.py` against the plan's Tests section.

## Notes

Requirement-to-test map:
- **R1:** the skills tests in `tests/test_skills.py` (`GATED`, `PREVIEW_NAMES`, `READS_CONFIG`, the found set, and the worktree-leaving allowance).
- **R2:** `test_the_spike_starts_no_session` and `test_spike_runs_only_git_and_sdlc`.
- **R3:** `test_spike_state_reads_none_open_and_ending`.
- **R4:** `test_spike_begin_refuses_each_case_writing_nothing`, parametrised over the cases the spec lists. Each case asserts the exit code, the refusal text, and that files and git state are unchanged.
- **R5:** `test_spike_begin_makes_the_worktree_on_the_base_tip_and_resumes`.
- **R6:** `test_a_standing_spike_is_never_a_change` covers `next_id`, `change_dirs`, `ready_to_close`, `status`, `sweep` and the board state.
- **R7:** `test_spike_check_holds_the_pool_and_writes_no_record` wraps the pool and `_run_check` and asserts the order held, ran, let go. `test_status_shows_a_spikes_ticket` and `test_spike_check_refuses_without_a_spike_or_a_check` cover the rest.
- **R8:** four `test_spike_question_*` tests. The heading-fence test is parametrised on `## ` and `# `.
- **R9:** `test_spike_end_appends_the_section_and_cleans_up`, `test_spike_end_finishes_once_however_it_stopped` (one run per `END_STEPS` step), and `test_spike_end_refuses_findings_changed_since_the_question`.
- **R10:** `test_spike_discard_leaves_the_notes`.
- **R11:** `test_spike_end_keeps_a_branch_with_a_commit` and `test_spike_end_on_a_seed_no_longer_open`.
- **R12:** `test_a_spike_row_holds_only_names_and_numbers`.
- **R13:** three `test_branch_figures_*` tests for the mid-session move, the sub-agent and the earlier spike, plus `test_branch_figures_command_reads_this_repos_transcripts`.
- **R14:** `test_seed_refuses_a_seed_with_a_spike`. It also checks that an ended spike's `records.jsonl` alone is no refusal.
- **R15:** `test_open_seed_carries_a_seeds_spike_rows_once`. It stops after the append, reruns, and asserts the rows are not duplicated.
- **R16:** `test_a_seeds_spikes_alone_give_the_seed_keys_from_history`, `test_a_seeds_spikes_follow_the_changes_own_spike_keys`, `test_no_seed_rows_change_nothing` and `test_close_reports_a_seeds_spikes_from_the_branch`. `test_a_change_without_a_spike_reports_none` is kept.
- **R17:** `tests/test_feature_map.py` and the `checks.md` section.

`checks.md` has one section, *The spike is documented*. It squeezes whitespace with `tr -s` before grepping, so a rewrap cannot break it. The greps are fixed strings, and the block only reads files, so the tree stays unchanged. I expect it to pass.

I ran no test. The gate's output tail in the record is only the line "its output went to the session that ran the check", so it gives no test count.
