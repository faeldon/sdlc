# Notes

> What the build of 396 found on the way: the measurement the intent's Outcome asks for, and what
> was left for another change.

## Measurement

The whole gate, `factory.py check 396` (so `./check.sh`, its pytest at the gate's share, 7
workers, `--dist worksteal`), under `/usr/bin/time -l`, on 2026-12-16, alternated on one machine,
with `SDLC_TESTS_FORK_GIT=1` (off) and `=0` (on). Wall is pytest's own `in Ns`, which leaves out
the wait for a gate slot; kernel time is `time`'s `sys`, the whole gate's children.

| Run | Switch | Wall | Kernel time | Result |
|---|---|---|---|---|
| 1 | off | 777.2 s | 2,376.9 s | 6,374 passed, 94 skipped |
| 2 | on | 481.0 s | 1,094.5 s | 6,406 passed, 62 skipped |
| 3 | off | 770.5 s | 2,363.0 s | 6,374 passed, 94 skipped |
| 4 | on | 522.8 s | 1,116.7 s | 6,406 passed, 62 skipped |

Mean wall: 773.9 s off, 501.9 s on, 35.1% under (the bar is 15%). Mean kernel time: 2,370.0 s
off, 1,105.6 s on, 53.4% under. The 32 more skips with the switch set are
`tests/test_spawn_git.py`'s pins that need the wrapper on.

A fifth run, on, counted each pytest process's git starts (a throwaway `-p` plugin outside the
repo, through `PYTEST_ADDOPTS`, recording `Popen._execute_child` and `os.posix_spawn`): 208,708 of
209,246 git starts took `posix_spawn` (99.7%), in 8 processes (the controller and 7 workers); the
rest each carried an argument that rules the spawn path out.

These runs unset `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: see the second line below.

## Left for another change

- [x] `.sdlc/round-tests.py`'s `_passed_arguments()` raises `KeyError` when a test file calls a → seed: 2026-12-16-5
  helper module's name that isn't a function through the module (`in_process._Guarded(...)`,
  `conftest._WHICH(...)`): `_foreign_callee()` maps any `module.attr` call, and `foreign` holds
  only the module's functions. It broke every `test_round_tests.py` corpus case; this change calls
  `_Guarded` by a `from` import instead.
- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `{}` and → nit: 2026-12-16-6
  `x` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment the
  suite runs in, never unsetting them, so they fail when the gate is run from an agent session
  that exports them (as `factory.py check` from a builder does). They fail the same with the
  switch set, so they are not this change's; a `monkeypatch.delenv` of both would fix them.
