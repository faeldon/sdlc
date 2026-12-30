VERDICT: PASS

Every requirement in the intent's Outcome has a test that fails on the old code. I read the diff's tests and the gate record. I did not run any tests myself.

Requirement to test:
- **Dollar cap counts landed changes:** `test_two_landed_changes_reach_the_cap` and `test_a_landed_change_keeps_its_higher_figure`. The board side is covered by `test_the_bands_figures_are_autopilots`, which now includes a landed change whose folder is gone.
- **A train under way stops on a budget or cancel:** `test_a_budget_or_cancel_reached_mid_train_stops_it_once`, parametrized over `usd`, `hours` and `cancel`. Two further tests cover a proposed train being left under way and a spent budget never reading it again.
- **A train already there holds nothing:**
  - `test_the_runs_own_train_still_there_is_run_again`
  - `test_a_train_moving_holds_nothing_and_begins_nothing`, for both `autopilot` and `person`
  - `test_a_train_standing_still_ends_the_run_naming_it`
  - `test_a_change_landed_during_a_crash_counts_as_landed`
  - `test_the_preview_warns_of_a_train_under_way`
- **A crashed run can be ended:** `test_cancel_ends_a_crashed_run_and_begin_then_works`.
- **Old state still loads:** `test_two_landed_changes_reach_the_cap` also sums the same state without kept figures and expects $0.

How I judged the tests:
- **Can they fail:** the evidence record shows the new tests failing on the old code (13 failed, 1 passed). The one that passed is the higher-figure test, which guards against lowering the figure.
- **Mutation breaks:** the report lists a break and a red result for each requirement. The evidence record can't confirm those edits, so I'm taking them from the report.
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote`.
- **Acceptance checks:** there is no `checks.md`, and none is needed. All the proof is in the suite.

## Notes
- Two decisions in the builder's report are `[default]` and not mine to settle:
  - A resumed train adds no change risk.
  - `--cancel` on a crashed run runs `hand_back()`.
  - Both are recorded in `notes.md` and the report, and neither stops the review.
- NIT: tests/test_autopilot.py: the three parametrized mid-train cases share one body. A failure names the case, so this is fine as is {tests S low}
- Test command: I ran none. The gate's record is the count I rely on.
