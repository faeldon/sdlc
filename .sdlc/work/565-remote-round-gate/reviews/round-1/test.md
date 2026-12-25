VERDICT: PASS

Every requirement from R1 to R17 has a test that fails without it. R18 to R21 have `checks.md` sections.

## Notes

**Test run**
- I ran `pytest -q -n 2 tests/test_remote_gate.py tests/test_round_gate.py tests/test_windows.py`. 414 passed.
- The gate record `build/round-1.gate.md` is PASS. It ran `./check.sh --round` (Scope: round), not the new remote form.

**Mapping**

| Requirement | Test |
|---|---|
| R1 | `test_check_refuses_an_unknown_argument`, parametrized over the extra argument forms |
| R2 | `test_check_remote_passes_with_the_validates_alone`, `test_check_remote_red_runs_nothing_else`, `test_check_remote_falls_back_to_the_round`, `test_check_remote_fallback_still_stops_at_a_red_step` |
| R3 | `test_a_mirror_is_owner_and_name`, `test_no_mirror_falls_back_before_anything_runs` |
| R4 | `test_the_scratch_commit_is_the_worktree_and_moves_nothing` |
| R5 | `test_only_a_gate_ref_is_pushed_and_it_is_removed` |
| R6 | `test_a_refused_push_is_retried_once` |
| R7 | `test_a_stale_mirror_workflow_falls_back` |
| R8 | `test_the_runner_leaves_out_what_the_round_would`, `test_the_dispatch_passes_the_four_inputs` |
| R9 | `test_every_test_file_is_in_exactly_one_shard`, `test_the_split_is_deterministic` |
| R10 | `test_polls_are_spaced` |
| R11 | `test_the_verdict_by_how_the_run_ended`, `test_a_run_that_never_reaches_its_tests_falls_back` |
| R12 | `test_a_red_run_ends_with_its_failures`, `test_the_summary_keeps_every_failure_it_can` |
| R13 | `test_the_redactor_replaces_every_mention`, `test_output_never_names_the_mirror` |
| R14 | `test_a_spent_budget_cancels_and_falls_back`, `test_the_budget_leaves_room_for_the_local_gate` |
| R15 | `test_a_signal_cancels_and_removes_the_ref`, `test_stale_own_refs_are_swept_and_no_other` |
| R16 | `test_the_gate_workflow_is_read_only_and_dispatch_only`; I read `gate.yml` and it matches the spec (dispatch only, `contents: read`, env-passed inputs, 4-way matrix with `fail-fast: false`, pinned actions, gate steps named `ruff check`, `ruff format --check` and `pytest`) |
| R17 | `tests/remote_gate.py` is added to `SCRIPTS` in `tests/test_windows.py` |

**Checks in `checks.md`** (read, not run)
- *The round gate runs remote and the landing runs in full* (R18): greps `config.toml` for the `round_check` value and for no `land_rest`. It fails if the config is edited back.
- *The docs say where the round gate runs* (R19): greps for `gate.mirror`, `--remote`, the section heading, "Protect the mirror's" and "never skips". It joins and squeezes the lines before grepping the multi-word phrases, so a rewrap won't break it. It also fails if the mirror's name appears. It leaves the tree unchanged.
- *Design philosophy points at the Principles* (R20): one `sed | head -4 | grep` on the section's opening. It fails if the pointer is removed.
- *Nothing in the plugin changes* (R21): empty diff against `$SDLC_BASE`, plus no untracked files, over the plugin paths and `check.yml`. It passes now, since `git status` shows no changes under those paths.

I expect all four to exit 0.

- NIT: tests/test_remote_gate.py: the signal, poll and budget tests rely on stand-ins and a faked clock, which is right for these boundaries. A real round-trip against a live mirror stays with the person's Verification steps. {tests S low}
