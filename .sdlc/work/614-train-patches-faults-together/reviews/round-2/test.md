VERDICT: PASS

All four changes kept last round were made, and each new test is built to fail without the code it covers.

- **`train --aside` guard (R8):** `test_train_aside_is_refused_unless_the_reading_named_it` runs `cmd_train(aside=…)` with no `patch-aside` reading.
  - It asserts a refusal that names no round to set aside, and that no `build/patch-1.aside.md` is written.
  - It also asserts that HEAD, the porcelain status and the round state are unchanged.
  - It then sets `aside` in the state and patches `autopilot_running` to True. It asserts `NO_PATCH_AUTOPILOT` through both `cmd_train` and `_train_aside`, with the worktree still untouched.
  - Deleting `mine["aside"]` or `autopilot_running` would now fail it.
- **Set-aside round (R8):** `test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop` covers the cap count, the amend side, the put-back carry and the stop reading.
  - `_patch_halt` is None at the default cap and halts once `TRAIN_PATCHES` is 1.
  - `1 not in patch_unamended`, and `_round_diffs` returns `([], None)`.
  - `_round_step` is None, so there is no `eject`, and `--stop` leaves the round in state `aside`.
- **Paired round's reviewers (R6):** `test_a_round_paired_below_is_gated_at_the_tip` now builds an unpaired round on the same red. It asserts `test` is in that round's `missing` and that the paired round's `missing` equals it.
- **Red tip with none of the pair's lines (R9):** `test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path` adds a new `bad-c.txt` red.
  - It asserts the marshal is asked about it a second time and the tip is bisected.
  - It also asserts no `eject` reading appears, so it is not a rerun.
  - It would fail if `_pair_rerun()` returned the upper change for every red.

## Notes
- **Gate:** `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0). I didn't run the gate.
- **Run:** I ran the four tests above by name, each in the foreground: `uv run --group dev pytest -q tests/test_train.py::<three tests> tests/test_patch_round.py::test_a_round_paired_below_is_gated_at_the_tip`. 4 passed in 19.81s.
- **`checks.md`:** I didn't review one for this round.
