VERDICT: PASS

I mapped each of R1–R20 to a test or a `checks.md` section. Each one has a test that would fail without it.

- **R1–R2:** `test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue` and `test_a_confirm_on_a_sensitive_change_is_carried`.
- **R3:** the parametrised `test_unfollowed_defaults_lists_what_the_build_does_not_follow`. It has one case for each of the eight cases the spec names, and it also checks id order and the `{id, source, question}` shape. Two more tests cover the supervisor's default and the default that echoes a followed builder default.
- **R4:** `test_a_rework_prompt_names_each_unfollowed_default`. It covers the part being named, absent when none is listed, and absent in a docs round.
- **R5–R6:** `test_the_approve_prompt_names_each_unfollowed_default`, `test_a_confirm_for_an_unfollowed_default_is_uncarried` and `test_a_settled_line_for_an_unfollowed_default_ticks_nothing`.
- **R7–R8:** `test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing` and `test_a_confirmed_default_alone_is_never_clear`.
- **R9:** the `checks.md` section `the-approver-carries-scope-defaults`. It greps for both removed sentences and for the new rule in all three files, and it is written to survive a rewrap.
- **R10–R11:** `test_a_change_whose_only_open_line_is_carried_says_ship`, `test_ask_takes_a_settled_or_carried_call_back` and `test_ask_refuses_to_take_any_other_line`.
- **R12:** the `checks.md` section `decide-takes-a-settled-call`.
- **R13–R14:**
  - `test_an_overturned_line_reads_as_the_persons_changed_answer` includes the stray `OVERTURNED` lines under a look, an open line and an autopilot answer.
  - `test_an_overturned_call_is_unbuilt_until_a_patch_round_builds_it`, `test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn` and `test_an_overturned_builder_default_is_no_longer_followed`.
- **R15–R16:** the two landing tests (`test_the_landing_shows_an_overturned_call_with_both_calls`, `test_land_parts_gives_each_overturned_call`) and the three R16 tests, including the rerun and autopilot cases.
- **R17–R19:** `test_autonomy_counts_reads_the_settled_calls_marks`, `test_retro_counts_the_settled_calls_overturned` and `test_a_window_from_before_the_marks_never_reads_zero_overturned`. The last one asserts `count` is None and `n` is 0, and checks the "unmeasured" text.
- **R20:** `test_landing_hashes_never_reads_an_unlanded_output` and `test_the_bring_up_reads_only_how_far_behind`.

I read the gate record (`build/round-1.gate.md`). It is `GATE: PASS` at `Scope: round`, with exit 0, from `./check.sh --round --remote`. I did not run the gate myself.

I ran the new tests with `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 -k "unfollowed or overturn or carried or unbuilt_default or landing_hashes or bring_up or shown or settled_call"` on `tests/test_factory_decisions.py`, `tests/test_land.py`, `tests/test_train.py`, `tests/test_retro.py` and `tests/test_prompts.py`. All 77 passed.

## Notes
- Both `checks.md` sections can fail only on a revert of the prose they grep, and neither changes the tree. I expect both to pass.
- I did not run `checks.md`, since the landing does that.
- This change adds no reader of a free-form agent reply that the spec didn't already cover. The `BUILT` and `OVERTURNED` readers have fenced and stray-line cases tested.
- The R3 fixture exercises each of the done and stopped patch-round states, using vouched records.
