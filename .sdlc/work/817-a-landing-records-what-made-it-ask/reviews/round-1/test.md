VERDICT: PASS

I reviewed the diff against the spec and the gate record (`build/round-1.gate.md`: PASS, `./check.sh --round --remote`, exit 0). I ran no tests myself.

- FINDING: R15's check says `test_a_green_train_of_three_gates_once` fails if R12's and R13's reads come back, and it doesn't. The builder measured 254/170 with those reads restored, and that drive never reaches `change_entry`. So `READING_GIT_BOUND` and `STEP_GIT_BOUND` guard none of R12 or R13. The bounds also rose from 255/171 to 267/187 (+12 and +16 calls), which follows R15's "wherever the figure falls" but loosens those two guards. Only `TRAIN_GIT_BOUND` (494 to 485) guards R11. R12 and R13 are held by their own tests, so no requirement goes unproven.

Every requirement maps to a test that would fail without it. The builder reported breaking each one's code and seeing its test go red.
- **R1:** `test_the_shown_record_keeps_each_changes_signal_kinds` and `test_a_shown_entry_without_good_kinds_reads_as_before`.
- **R2:** `test_begin_by_person_records_the_kinds_its_question_showed`. It is parametrized over the five cases, with no refusal.
- **R3:** `test_begin_by_autopilot_records_the_kinds_the_loop_passed` covers a good item, `none`, a missing change, an unknown word and malformed items. `test_begin_refuses_signals_not_by_autopilot` covers the refusal.
- **R4:** `test_land_batch_passes_begin_the_kinds_land_check_read`.
- **R5:** `test_a_landed_commit_records_the_kinds_that_made_it_ask` and `test_each_landing_in_a_train_records_its_kinds_through_close`. The unrecorded landing's why line is asserted, and so is its absence elsewhere.
- **R6:** `test_a_relanded_change_records_the_kinds_the_persons_question_showed`, in `test_train_lifecycle.py`.
- **R7:** the edited pull-request and direct-train tests.
- **R8:** `test_the_landed_signal_kinds_are_the_trailers` pins the copy, and `test_landed_signals_reads_what_a_landing_recorded` covers the cases.
- **R9:**
  - `test_the_pipeline_counts_what_made_each_landing_ask`
  - `test_clearing_removes_the_kind_that_clears_the_most_first`
  - `test_clearing_settles_a_tie_by_the_kinds_order`
  - `test_clearing_removes_a_pair_no_one_kind_clears`
  - `test_clearing_stops_at_seven_steps_all_cleared_or_nothing_more`
- **R10:** `test_the_landing_signals_line_says_when_none_were_raised` covers `no signal recorded`, the pair line and the no-line case. The full line and its order after `Landings gated:` are asserted in the pipeline test.
- **R11:** `test_begin_asks_git_for_no_changes_paths`.
- **R12:** `test_a_change_below_the_bound_is_never_compared_with_its_base`.
- **R13:** `test_a_change_entry_reads_its_parts_once_but_after_a_probe`.
- **R14:** `test_the_reads_dropped_change_no_signal`.
- **R16:** the acceptance check in `checks.md`, expected to pass.

The `checks.md` section, *The field is documented*, greps the four named files for `signals=` and the `gate=` last-field wording. It names no `$SDLC_BASE` and leaves the tree unchanged. One thing to watch: its line `grep -qF 'last field, \`gate=<kind>\`' scripts/metrics.py` matches a multi-word phrase on one line, so a rewrap of that docstring would break it while the text is still there. I'm not calling it a CHANGE, because a revert of the docs would also fail it.

## Notes
- NIT: .sdlc/work/817-a-landing-records-what-made-it-ask/checks.md:22: the check greps a multi-word phrase as one line of a prose file, which a rewrap breaks; grep a short token such as `last field` instead {tests S low}
- NIT: tests/test_train_gate.py:1: the two bounds that rose (267 and 187) no longer guard the dropped reads; drive one step through `change_entry`, or state in the comment that only `TRAIN_GIT_BOUND` guards them {tests S med}
- The gate's record shows a pass. The builder's reported runs include 236 autopilot tests and 454 in the land group, and the full gate ran green.
