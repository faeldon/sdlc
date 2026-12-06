I fixed the test stand-in. `test_a_held_ready_change_is_handed_back_at_stage_test` and the rest of `tests/test_autopilot.py` now pass: 105 tests.

The cause: the test now runs the real `land-check`. Its preflight call, in `landing.py`, passes `pinned=True` to `factory._sdlc`, and the stand-in didn't accept that keyword. I ran that one test first and it failed with `TypeError: Steps.sdlc() got an unexpected keyword argument 'pinned'`.

The fix is one line in `tests/test_autopilot.py`: `Steps.sdlc` is now `def sdlc(self, args, cwd, *, pinned=False):`. That matches `factory._sdlc`'s own signature, and the stand-in ignores the flag as before. Ruff check and format are clean on that file, and I ran no git command.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_autopilot.py
$ uv run --group dev ruff check tests/test_autopilot.py && uv run --group dev ruff format --check tests/test_autopilot.py
