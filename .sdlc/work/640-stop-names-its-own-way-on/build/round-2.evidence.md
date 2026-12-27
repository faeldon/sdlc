# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c412626-c39a-49a8-b96b-78284d9d1631
Task: rework

### Call 1

Command:
    sed -n 9640,9652p tests/test_train.py | grep -n "_round_diffs"; grep -n "_round_diffs(tree, folder, rounds, back, tmp_path)" tests/test_train.py
Exit: 0
Output:
    10:    assert factory.train._round_diffs(tree, folder, rounds, back, tmp_path) == ([], None)
    9649:    assert factory.train._round_diffs(tree, folder, rounds, back, tmp_path) == ([], None)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them tests/test_train.py::test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop tests/test_train.py::test_a_put_back_keeps_the_train_s_patches tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 26.58s

### Call 3

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

