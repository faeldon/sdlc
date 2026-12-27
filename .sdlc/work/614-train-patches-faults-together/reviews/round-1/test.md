VERDICT: CHANGES

- CHANGE: tests/test_train.py: R8 says `train --aside <NNN>` is refused unless the last reading named `patch-aside`, and always under autopilot. The only caller in the tests is `tests/train_driver.py:224`, and it passes the change the reading just named. Add a test that runs `cmd_train(aside=…)` with no `patch-aside` reading. It should assert a refusal that writes no `build/patch-<k>.aside.md` and leaves the worktree untouched. Add a second case with `autopilot_running` patched to True, as the neighbouring tests do. Either guard (`mine["aside"]`, `autopilot_running`) can be deleted today without a test failing.
- CHANGE: tests/test_train.py: R8 says a set-aside round "counts towards `TRAIN_PATCHES`, is never amended (`patch_unamended()`), never carried when a change is put back (`_round_diffs()`), and never read as a stop". `test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again` covers the amend side through the commit message. Nothing covers the cap count, the put-back carry or the stop reading. Add the following:
  - a train where the aside round is the change's third patch round, which should halt a fourth round;
  - a put-back of a change whose latest round is `aside`, asserting no diff is carried;
  - an assertion that `_patch_halt()` and the stopped-round reader ignore an aside round.
- CHANGE: tests/test_patch_round.py: `test_a_round_paired_below_is_gated_at_the_tip` doesn't cover R6's "its reviewers run as today, `test` included for a red". It stops after `_reviewed(root, capsys, v["missing"])` without asserting that `missing` includes `test`. Assert the paired round's `missing` roles equal those of an unpaired round with the same red.
- CHANGE: tests/test_train.py: R9 says a red tip holding none of the paired `FAULT`'s evidence lines "takes today's path". `test_a_red_tip_after_a_pair_runs_the_upper_round_again` covers the rerun and the second red bisecting, and R19's test covers `_pair_rerun()` directly. But no integration case has a red tip after a pair that holds none of the evidence lines. Add one asserting it takes the marshal or bisect path, not a rerun. Without it, `_pair_rerun()` could return the upper change for every red and the suite would still pass.

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, `./check.sh --round --remote`, `Scope: round`, exit 0, 624.6s. It doesn't give a count I could quote. I ran no tests and no checks myself.
- Requirements mapped to tests, each of which can fail without the change:
  - R1: `test_a_fault_names_one_or_two_changes` (several real shapes) and `test_a_fault_naming_three_changes_falls_back` (asserts the refusal reason in the checked record).
  - R2: `test_a_two_change_fault_proves_each_change_alone` (both proven, one proven, a shared line, a short line, a partial line).
  - R3: `test_a_proven_pair_opens_both_rounds_at_once` (the all-or-nothing refusal) and `test_a_pair_that_would_halt_takes_the_serial_path` (cap, loop and round cases).
  - R4: `test_a_pair_builds_each_round_on_its_own_stack`.
  - R5: `test_a_pairs_run_plan_joins_its_groups` and the `real_processes` test `test_the_loop_runs_a_pairs_steps_in_one_group`, which asserts the builders' start and end times overlap.
  - R6, R12, R14: the named patch tests.
  - R7: `test_independent_faults_are_patched_together_and_gated_once`.
  - R10: `test_a_restack_conflict_after_a_pair_resolves_as_serial`.
  - R11: `test_a_pair_ends_on_every_way_out`, parametrized over four ways out.
  - R13, R15: `test_handback_prints_what_landing_now_weighs` and `test_the_handback_facts_run_nothing_but_git`.
  - R16: `test_nearly_ready_is_one_rule_in_factory`.
  - R19: `test_fault_evidence_is_a_whole_line_of_its_length`, extended to `_fault_proof()` and `_pair_rerun()`.
  - R8: the lifecycle table gains an `aside` row.
- The two `checks.md` sections (R17, R18) are reasonable, with no fixed-phrase check on a single line.
  - Each joins the file's lines and squeezes its spaces before `grep -qF`, and each is a read-only `sh` block.
  - Each should fail on the tree before this change, because the phrases are new, and pass on the current tree.
  - They cover the multi-word phrases in `plugins/factory/skills/build/SKILL.md` and `plugins/factory/skills/build/patch-round.md`, and the doc phrases in the README, `steps.md`, `AGENTS.md`, `agents/marshal.md` and `prompts/marshal.md`.
  - I did not run them.
- The R2 and R19 tests mostly stub `_red_tail`, `_own_reds` and `_own_paths`. That is acceptable, since they are the change's own readers and the integration tests exercise them for real.
- No `PREEXISTING` or `NIT` findings.
