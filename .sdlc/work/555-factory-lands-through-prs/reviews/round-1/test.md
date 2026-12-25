VERDICT: PASS

I mapped every requirement to a test or a check and found no gaps. I ran `tests/test_land_pr.py` alone, with 2 workers: 24 passed. I didn't run the whole suite. The gate's record (`build/round-1.gate.md`) shows attempt 2 passed: `./check.sh --round --remote`, scope round, exit 0, tree unchanged.

## Notes

- **R1:** `checks.md`'s first section greps `plugins/factory/` and `tests/test_land.py` for `pr_mode_refusal|PR_MODE`. `test_land.py` also lost its `_pr_mode` helper and the old refusal test.
- **R2:** `test_an_unmet_prerequisite_refuses_before_the_question` is parametrised over rebase merging off and a local base behind the remote's. It checks that `land-check` and `train --begin` refuse, name the prerequisite, and leave the status and refs unchanged. `test_autopilot_refuses_a_pr_repo_with_a_prerequisite_unmet` covers autopilot's preview and begin, and runs against a fake `sdlc`, so only the "couldn't be read" refusal is exercised.
- **R3, R4:** `test_the_question_says_each_change_is_proposed` and `test_a_local_train_runs_close_alone` cover these. The `tests/test_land.py` change widens the step-set assertion to include `wait`. Your spec says the suites should pass unchanged apart from the removed assertion, but that assertion has to include `wait` once the step exists, so this is a legitimate edit.
- **R5–R21:** each has the test the spec names:
  - R5: `test_nothing_is_proposed_before_the_gate`
  - R6: `test_a_train_proposes_one_change_at_a_time`
  - R7: `test_another_deploy_than_the_yes_stops_before_the_proposal`
  - R8: `test_a_remote_base_that_moved_stops_the_proposal`
  - R9: `test_a_proposed_change_is_never_written_to`
  - R10: `test_the_loop_waits_then_stops_at_wait`
  - R11: `test_a_stale_proposal_is_never_pushed_again`
  - R12: `test_a_merged_change_is_finished_with_its_own_landed_line`, once for each of the three `by=` values
  - R13: `test_a_merge_onto_a_moved_base_gates_the_next_again`
  - R14: `test_a_closed_pull_request_stops_the_train`
  - R15: `test_stop_leaves_a_proposed_change_proposed`, which asserts the record bytes, HEAD and the remote branch are unchanged, and that eject refuses
  - R16: `test_a_killed_train_proposes_once`, parametrised over the three kill points
  - R17: `test_a_repo_that_switches_to_pull_requests_mid_train`
  - R18: the updated table in `test_train_lifecycle.py`
  - R19: `test_status_and_the_board_show_a_change_waiting_on_its_pull_request`
  - R20: `test_autopilot_builds_on_while_a_proposal_waits`
  - R21: `test_a_proposal_releases_no_hold`
- **Checks in `checks.md`:** both match the spec, and neither runs a command that changes the tree.
  - *The pull-request refusal is retired* uses a negated `git grep`. It fails only if a name comes back.
  - *The docs say the factory proposes through pull requests* squeezes whitespace before grepping multi-word phrases, so a rewrap won't break it. It also checks that the retired sentences are gone. I expect both to pass; I didn't run them.
- **Readers of agent-written text:** this change adds none.
- **NIT:** `tests/test_autopilot.py`: the autopilot refusal test only covers the "pr-check couldn't be read" path through a fake `sdlc`. A case with a named unmet prerequisite would show that autopilot's `--preview` and `--begin` pass pr-check's way on. {tests S low}
