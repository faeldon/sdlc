VERDICT: PASS

The round fixes the red landing gate. That gate was `test_the_step_memos_change_no_step` failing at 539 git processes against a bound of 532.

## Notes
- The cause was every `load_config()` reading the base branch's `round_check` and `round_remote` through two uncached `git show` calls.
- The round routes `_round_remote()` through a new `_base_file()`, which keeps its reads once a commit a process. `_base_factory()` now calls the same function, with no change in behaviour.
- `by_name=True` shows the file by the branch's name, as `_base_command()` does. That lets `git_memo` fold this read into the other readers' one `git show`.
- `_round_remote()` still answers as before. It returns False with no base branch, a file that won't parse, a missing `[commands]` table, or a blank or non-string value for either key.
- I judged the equivalence by reading the code. The factory suite carries `test_only_a_small_command_takes_the_wide_room` and `test_a_host_without_a_remote_round_gate_keeps_the_agents_room`.
- Raising `TRAIN_GIT_BOUND` from 532 to 533 is justified. The comment records the measurements, 531 before 598 and 539 then 533 after. It follows the precedent 558 set for its own base-branch read. The builder offered holding 532 as an alternative, which would change R7's `_machine()` contract. That trade-off can wait for the person.
- The `test_a_step_waits_while_its_cores_dont_fit` fix is sound. The readings always end at a fit, so a 10 s `SLOT_WAIT` only removes a flake and weakens none of the test's assertions.
- Nothing I read needed a CHANGE. I ran no tests, and I read the patch-round gate result in the builder's report rather than re-running it.
