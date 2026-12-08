VERDICT: PASS

The change does what the spec describes after the rebase onto `2417262`.

- **Spec's tests:** its Verification filter ran 31 tests, all passing. I ran R3, R5, R6 and the slot-wait half of R4 again by name, and all four passed.
- **Windows share:** the `portable` selection of `tests/test_train.py` had 127 passed and 1 skipped.
- **Train paths:** eight tests covering landing, ejecting, replaying a resolution, a killed-and-resumed run, `train --run` and reviewing a resolution all passed.
- **Conflict resolution:** the `_run_check()` docstring keeps the other side's wording and adds the memo sentence. The `_git_forget()` call is still there before the host's command runs.

## Notes

- **`checks.md`:** the change has none, so there are no acceptance checks to predict. It has no `decisions.md` either.
- **Suite:** I did not rerun it. The landing gate record, `build/land-1.gate.md`, is a PASS of `./check.sh` with the tree unchanged.
- **Spec's Verification filter:** `-k "memo or git or step"` does not select `test_a_landing_gate_keeps_nothing_across_its_slot_wait`, although the spec says the command runs R1–R6's tests. The test passes when named, so only the spec's wording is off.
- **Git counts:** the step bound holds, but I did not re-measure the 395 and 149 figures given in the constant's comment.
- **Existing tests:** `tests/test_train.py` has 257 lines added and none removed.

## Evidence

$ uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
$ uv run --group dev pytest tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call -v
$ uv run --group dev pytest -q -m portable tests/test_train.py
$ uv run --group dev pytest -q -n auto tests/test_train.py::test_a_train_of_three_lands_as_three_closes tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault tests/test_train.py::test_train_run_records_each_step tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
$ git diff 2417262856187d400d6369d05d9717ef4beefc17...HEAD --numstat -- tests plugins
$ grep -n -A14 "^def _run_check" plugins/factory/scripts/factory.py
