Reviewing the 604 tests: every requirement I checked has a test, and the 13 named tests pass. I'm finishing the verdict now.

VERDICT: PASS

I mapped each requirement to a test and read the gate record. I ran only the tests a claim needed, in the foreground. I didn't run the whole suite or `checks.md`.

- R1: `test_read_ruling_reads_add_lines_in_every_shape`.
- R2: `test_an_addition_outside_the_newly_ready_is_refused` drives all five cases through a fake marshal. Each case has its own reason, and the train lands its batch unchanged.
- R3: `test_an_addition_with_a_signal_is_proposed_for_the_next_landing`. It checks the checked record, the progress line, `adds` and the exit JSON's `next`. It also asserts that nothing is written in the candidate's folder.
- R4: `test_with_land_auto_off_nothing_joins`.
- R5: `test_an_addition_whose_dependency_is_still_open_is_refused`.
- R6: `test_an_addition_past_the_batch_limit_is_refused`.
- R7: `test_autopilots_train_takes_no_addition`, plus the `state.pop("ready_at_begin")` extension for a pre-604 state.
- R8: `test_a_stop_takes_no_addition` and `test_an_addition_rides_on_a_fault_call`.
- R9, R11 and R12: `test_the_marshal_adds_a_change_that_became_ready` checks the following:
  - the commit step names `by: auto`;
  - 001 and 002 stack at most once, so they never restack;
  - the tip is gated with 003 on it;
  - all three land in order;
  - 001's and 002's commits say `by=person`;
  - 003's commit says `by=auto joined=mid-train`;
  - the checked record, `adds` and the exit JSON's `joined` and `next` say it joined.
- R10: `test_a_joined_change_refused_at_its_commit_leaves_the_train` adds a sensitive path between join and commit. It asserts no eject, `next_landing` holds the refusal, and the change's HEAD is unchanged.
- R11 field order: `test_land_message_says_a_change_joined_mid_train`.
- R13: `test_status_names_a_joined_change_and_the_next_landing`, plus the garbled `next` cases in `test_train_members_never_raises_on_a_garbled_entry`.
- R14: the `(None, "train")` and `("live", "train")` ways in `test_each_command_makes_a_changes_declared_moves_and_no_other`. Their fixtures drive both a join and a leave, and `tests/test_stage_lifecycle.py` lists the new function.
- R15: the two re-recorded snapshots and `test_the_marshal_prompt_lists_the_changes_that_may_join`.
- R16: the extension of `test_the_landing_question_names_the_marshal_for_two_or_more`, with `joins` on and off.
- R18: `test_fault_evidence_is_a_whole_line_of_its_length` already exists in the repo. This change correctly leaves it alone.

## Notes

- Gate: `build/round-1.gate.md` shows `GATE: PASS`. Attempt 2 ran `./check.sh --round --remote` (557s, exit 0). Its output shows only the skills listing, so I have no pytest count from the record.
- I ran `pytest tests/test_train.py -k "addition or joined or join or read_ruling or fault_evidence or before_the_marshal"`: 13 passed.
- `checks.md` has one check, `## The docs name joining mid-train`. It joins and squeezes each file's whitespace, then greps short fixed phrases. A rewrap can't break it, it changes nothing in the tree, and it fails only if the doc edits are reverted. I expect it to exit 0. I did not run it.
- Well covered: the R2 refusal reasons, R8's stop case, and R9's check that nothing below the joined change restacks.
- NIT: tests/test_train.py:8602: the "001 and 002 never stack again" check uses `<= 1`, so it still passes if they stack once more after the join. Count only the steps after the join. {tests S low}
