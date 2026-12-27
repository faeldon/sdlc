I resolved the one conflict in `tests/test_train.py`, in the comment and value of `TRAIN_GIT_BOUND`. The bound test passes at 546.

- **From the earlier stack:** I kept the comment that says the bound was 533 once 598 read `round_check` and `round_remote` from the base branch once a commit.
- **From 596:** I kept its sentence about the marshal's plan and its call on the red tip, where each reply is read and its checked record vouched. I appended it after the 598 text.
- **The value:** The two sides gave 533 and 544, and neither is right for the stack. 596's own +12 on 532 would make 545 on top of 533, but the stack measures 546. I set `TRAIN_GIT_BOUND = 546`. It is the exact count the test's own comment asks for.

I made no other edits. 603, 617 and 618 didn't touch this conflict. If one of them adds git processes to the driven train, the bound will need another look at the train's tip. I didn't run the full suite.

## Evidence

```
$ SDLC_CPUS=2 uv run --quiet --group dev pytest -q tests/test_train.py -k test_the_step_memos_change_no_step
```

It ran green: 1 passed, 431 deselected. An earlier run at 545 failed with "546 git processes", which is how I got the value.
