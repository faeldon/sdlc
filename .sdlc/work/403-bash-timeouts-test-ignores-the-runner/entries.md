# 403-bash-timeouts-test-ignores-the-runner — entries

Retire 2026-12-14-29: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-14-30: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-15-2: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-15-4: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-15-15: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-16-6: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-16-9: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-16-10: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-16-11: taken in by 403-bash-timeouts-test-ignores-the-runner
Retire 2026-12-16-14: taken in by 403-bash-timeouts-test-ignores-the-runner

## [2026-12-16-16] [nit] make the `_git` helper put git's stderr in its failure

Left undone by 403-bash-timeouts-test-ignores-the-runner, filed as a nit when it landed: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed once in round 1's gate (a `git commit` in its scratch repo exited 128, on the sixth `_close`), and passed run alone (36.7s). Its `_git` helper raises `CalledProcessError` with `capture_output=True`, so the gate's tail shows no git stderr and the cause can't be read. A later change could make `_git` put git's stderr in the failure, so the next flake names itself. Not this change's: it touches only `tests/test_machine.py`.
See .sdlc/work/403-bash-timeouts-test-ignores-the-runner/notes.md in its commit.

Theme: tests
Paths: tests/test_retro.py
Cost: S
Value: med
Raised by: 403-bash-timeouts-test-ignores-the-runner
