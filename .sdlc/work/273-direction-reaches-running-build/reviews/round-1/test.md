VERDICT: PASS

Every requirement from R1 to R13 has a test that would fail without it. No test was found that can't fail.

## Notes

**Requirement to test map**
- R1: `test_a_direction_line_is_read_and_never_a_ledger_entry`.
- R2: `test_a_direction_written_mid_run_is_in_the_next_builder_prompt` asserts the words appear in the `rework` prompt and are absent from the one after. `test_a_restarts_fresh_builder_is_told_every_direction` covers the restart case.
- R3: `test_a_delivered_direction_is_recorded_and_vouched` checks the record's contents, that it is vouched, that a later delivery adds to it, and that it names only what a prompt carried. `test_an_unvouched_directed_record_delivers_nothing` checks that a hand-written record delivers nothing.
- R4: `test_verdicts_names_direct_for_an_undelivered_direction` walks the whole sequence:
  - `direct` is named over `gate` and over `approve`.
  - `review` and `arbitrate` are not interrupted by a new direction.
  - The direct round is gated again.
  - The whole reviewer list reads the direct round.
- R5: `test_an_answered_decision_raised_again_is_not_filed` and `test_a_reraise_matches_only_its_own_raiser`.
- R6: `test_a_blocking_reraise_resumes_the_builder_with_the_answer` checks `decide` is not named, the prompt carries the answer, and a third raise moves the run on.
- R7: `test_the_decided_prompt_says_every_answer_stands`, plus the updated recorded prompt copies.
- R8: `test_reviewers_arbiter_and_approver_are_told_the_directions` checks that the three prompts carry a delivered direction and not a later undelivered one.
- R9 and R10: the two tests in `tests/test_factory_docs.py`.
- R11: `test_autopilot_holds_a_change_at_direct` asserts the hold text. It asserts that only `decisions` and `verdicts` ran, which is the loop's own readings and no agent step.
- R12: `test_a_direct_step_sits_at_rework`.
- R13: the `The docs name the direction step` check in `checks.md`.

**The recorded prompts** are covered: `direct.txt`, `review-directed.txt`, `arbitrate-directed.txt`, `approve-directed.txt`, and the two updated `decided-*.txt` files all go through the byte-for-byte prompt test.

**The run:**
- The gate record `build/round-1.gate.md` shows attempt 1 failed: 3 failed, 4541 passed, 30 skipped. One failure is quoted verbatim, `test_every_prompt_matches_its_recorded_copy`, which failed on the R7 line not yet in the recorded copy.
- Attempt 2 is `GATE: PASS`, the final verdict of the record.
- I did not rerun the gate. I ran the named direction tests across `tests/test_factory_agent.py`, `tests/test_factory_decisions.py`, `tests/test_factory_loop.py`, `tests/test_factory_docs.py`, `tests/test_autopilot.py`, `tests/test_board.py` and `tests/test_prompts.py`, selected with `-k`, in the foreground: 22 passed.

**The `checks.md` check, `The docs name the direction step`**
- Five `grep -q` lines. They change nothing in the tree and fail only if those doc lines are removed.
- I expect it to pass against the current tree. I did not run it.

- NIT: tests/test_autopilot.py: `test_autopilot_holds_a_change_at_direct` fakes `run_step` wholesale, so it proves the hold text but not that no agent step is reachable from `direct` {tests S low}
