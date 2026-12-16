# Notes

- [x] `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed → nit: 2026-12-16-16
  once in round 1's gate (a `git commit` in its scratch repo exited 128, on the sixth `_close`),
  and passed run alone (36.7s). Its `_git` helper raises `CalledProcessError` with
  `capture_output=True`, so the gate's tail shows no git stderr and the cause can't be read. A
  later change could make `_git` put git's stderr in the failure, so the next flake names itself.
  Not this change's: it touches only `tests/test_machine.py`.
