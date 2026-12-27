# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 432f496b-537a-4acc-9848-e204f81985ac
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_train.py
Exit: 0
Output:
    6622:<<<<<<< HEAD
    6628:=======
    6632:>>>>>>> dc5259c2 (A marshal agent plans the landing train and rules on its patch rounds)

### Call 2

Command:
    SDLC_CPUS=2 uv run --quiet --group dev pytest -q tests/test_train.py -k test_the_step_memos_change_no_step 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                monkeypatch.setattr(factory, "git_memo", opened)
                _begin(root, capsys)
                readings = drive_train(factory, root, capsys)
                assert readings[-1]["next"] == "done", readings[-1]
                assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
                runs[name] = seen
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 546 git processes
    E       assert 546 <= 545
    E        +  where 546 = len([('-C', '<tmp>/pytest-of-<user>/pytest-1546/test_the_step_memos_...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',

    tests/test_train.py:6664: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    1 failed, 431 deselected in 8.25s

### Call 3

Command:
    SDLC_CPUS=2 uv run --quiet --group dev pytest -q tests/test_train.py -k test_the_step_memos_change_no_step 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 431 deselected in 7.34s

