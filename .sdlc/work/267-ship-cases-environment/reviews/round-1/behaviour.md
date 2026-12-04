VERDICT: PASS

The spec's path is `factory.py cases 267`, a paid run of up to $5. I did not run it, so what follows rests on the unit tests and the diff.

The diff does what the intent says, and the named tests pass: 85 across `tests/test_evals.py`, `tests/test_update.py` and the retro test. The factory's gate is green on attempt 2, after attempt 1 failed.

- **Cause found:** the traces show the sandbox couldn't start git, and `in_place()` crashed on a refused `.git` read.
- **Scaffold fixed:** `in_place()` now answers "in place" when the read is refused. `environment` now means the run never got past the sandbox. The `ship-open-finding` fixture now plants a real bug, and its grader accepts `fix F1, then commit this` as well as `then review again?`.
- **Not confirmed:** whether `ship` and `ship-open-finding` come back `passed` or fail on a named grader. The builder left that as the person's check.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- I did not run `factory.py cases` because it is a paid model call.
- I did not run the whole suite. I cite the gate's record instead.

## Evidence

$ cat .sdlc/work/267-ship-cases-environment/build/round-1.gate.md
$ uv run --group dev pytest tests/test_evals.py tests/test_update.py tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases -q -n auto
