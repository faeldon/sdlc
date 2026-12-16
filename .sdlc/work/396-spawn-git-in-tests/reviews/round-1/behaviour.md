VERDICT: PASS

The change does what the intent says. With the wrapper on, the 39 pins in `tests/test_spawn_git.py` pass. With `SDLC_TESTS_FORK_GIT=1`, 7 pass and 32 skip. The 32 skips are the pins that need the wrapper on, which matches `notes.md`.

## Notes
- There is no `checks.md` and no `spec.md`. It is a Tier 1 change, so I used the intent's Outcome as the spec.
- I did not run the whole suite or the gate. The round-1 gate record (`build/round-1.gate.md`) shows `GATE: PASS`.
- `notes.md` records four alternated whole-gate runs: mean wall 773.9 s with the switch off and 501.9 s with it on, which is 35.1% under and clears the 15% bar. 99.7% of git starts took `posix_spawn`.
- I did not re-measure that timing. It rests on `notes.md`.
- I did not inspect `tests/conftest.py` itself. The pins exercise it.
- `notes.md` lists two out-of-scope problems that are not CHANGEs here:
  - `.sdlc/round-tests.py`'s `_passed_arguments()` raises `KeyError` on some calls.
  - Two `test_machine.py` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment they run in.

## Evidence
$ uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2
$ SDLC_TESTS_FORK_GIT=1 uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2
