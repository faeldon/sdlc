VERDICT: PASS

I judged the tests from the diff and the gate's record. I ran no test of my own.

The gate record `build/round-1.gate.md` is a PASS: `./check.sh --round`, scope round, exit 0, `Tree: unchanged`. I didn't re-run it, and I didn't run the whole suite.

Two of my read-only shell calls returned exit 75 because the machine's slots stayed short. The calls that ran afterwards worked, so nothing my verdict rests on went unrun.

Each requirement has a test that fails without it:

- **R1:** `test_a_round_attempt_records_its_tree_and_changed_paths` and `test_a_round_attempt_without_a_tree_still_records_its_verdict` in `tests/test_factory_gate.py`. `tests/test_patch_round.py` also changed, for the patch round's gate.
- **R2:** `test_reusable_gate_refuses` is parametrized over:
  - a code move
  - a due build
  - an unvouched record
  - a newest attempt that fails
  - a different command
  - a pruned tree
  - no `Worktree:` line
  - an untracked path (decision D1)

  `test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict` covers the positive case. It also covers the resolved-conflict refusals: `conflict`, `replayed` and `runs/land-resolved`.
- **R3, R6:** `test_a_train_of_one_reuses_its_round_gate` and `test_train_run_says_a_gate_was_reused`.
- **R4:**
  - `test_a_round_scope_reuse_runs_land_rest`
  - `test_a_round_scope_gate_runs_check_without_its_remainder`, covering `land_rest` unset and a different digest
  - `test_a_red_land_rest_ejects_the_change`
- **R5:** `test_a_train_of_two_never_reuses_the_tips_round_gate`.
- **R7:** `test_land_rest_is_a_commands_key`.
- **R8:** `test_rest_and_round_split_the_suite`, `test_rest_with_nothing_left_out_exits_0` and `test_check_rest_runs_pytest_alone`.
- **R9:** `test_the_question_names_the_reused_gate_when_gated`.
- **R10:** the `test_retro.py` fixture:
  - a reused attempt adds no seconds
  - a `land_rest` attempt reads as scope `land_rest`, never `full`
  - the reused attempt has `seconds` None
- **R11:**
  - the five kinds
  - the `by=` rewrite keeping `gate=`
  - a rerun leaving HEAD unchanged
  - the `test_metrics.py` round-trip
- **R12:** `test_the_pipeline_counts_how_landings_were_gated` and `test_landings_gated_is_null_with_nothing_to_count`. Together they check:
  - the kinds, with `unknown` counted for a change without `gate=`
  - `alone`
  - the seconds medians
  - `saved_s` as an estimate, null with nothing to count
  - the `ready_wait` split
  - the report line
- **R13:** the `checks.md` section, a revert-only grep. It is sound, with one exception: its only multi-word match is `reuses no round gate`, which joins the lines and squeezes spaces first. It leaves the tree unchanged.

## Notes
- FINDING: `decisions.md` has D1 (default, never reuse when a path was untracked as the round ran) and D2 (finding, the gate tests a tree but a check reading git's index can differ) still unticked. The untracked case is tested, so the behaviour is covered either way. The person's answer to D1 settles whether it stays.
- NIT: `tests/test_train.py`: the untracked refusal rests on an `Untracked:` line in the record that R1 doesn't list. Add it to the spec's R1 text, or note it in `plan.md`, so the record's shape is documented. {docs S low}
- Check expected: the `checks.md` section "The docs name the reused landing gate" should pass against the current tree. I didn't run it.
