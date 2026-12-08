# Notes

## Git calls of a driven train's steps

The git processes `land`, `gate --land` and `land --close` start in process over a train of
three (`_three(tmp_path, check="true")`) driven strict to `done`, seven steps in all, counted by
`test_a_driven_trains_steps_read_git_within_their_bound` (R6):

- with `factory.git_memo` stood out by `contextlib.nullcontext`: 395
- with the step memos: 149

`STEP_GIT_BOUND` is 175. The "before" figure stands the memo out everywhere, `load_config()`'s
own included, so it is a little above what the steps started before this change. The git calls of
`sdlc.py ship` and `close`, which run as subprocesses, are not counted either way.

## Beyond the nit's list

`_relanded_by_person()`'s and `_say_fixed()`'s `commit --amend` go through `_git_run()` too: R2
holds every direct git call in `landing.py` to it, though the nit named only the four kinds of
write.
