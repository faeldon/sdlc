VERDICT: PASS

All four changes kept last round were made. The round-2 gate (`build/round-2.gate.md`) is green. I read the new tests and ran none of them.

- **`train --aside` guards:** `test_train_aside_is_refused_unless_the_reading_named_it` runs `cmd_train(aside=…)` with no `patch-aside` reading. It asserts a refusal, no `patch-1.aside.md`, and an unchanged HEAD and status. A second part patches `autopilot_running` to True and asserts `NO_PATCH_AUTOPILOT`, through both `cmd_train` and `_train_aside`. Either guard, `mine["aside"]` or `autopilot_running`, would now fail a test if it were deleted.
- **A set-aside round's other effects:** `test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop` covers the `TRAIN_PATCHES` cap through `_patch_halt` with the cap patched to 1. It also asserts `patch_unamended` leaves the round out and `_round_diffs` carries nothing. It checks `_round_step` gives no `eject`, and that `--stop` leaves the round in `aside`.
- **R6 reviewer roles:** `test_a_round_paired_below_is_gated_at_the_tip` now builds an unpaired round on the same red and asserts `v["missing"] == unpaired`, with `test` in it. The paired round's red attempt names no fix, and its done record says `GATE: tip`.
- **R9 red tip with none of the evidence lines:** `test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path` adds a new red, `bad-c.txt`. It asserts the marshal is asked a second time and the tip is bisected. It also asserts no eject or second rerun before the next patch.

## Notes
- NIT: plugins/factory/scripts/factory.py:7944: `landing_facts()` has two near-identical dict builders for ready and nearly-ready changes; a small helper would remove the repetition {refactor S low}
- Done well: each guard is tested by driving the real `cmd_train` readings and asserting that nothing was written. The R9 negative case would catch a `_pair_rerun()` that returned the upper change for every red.
- Ran nothing. I read the gate record and the diffs.
