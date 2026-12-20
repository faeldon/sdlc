I fixed the deploy test on its own: `test_the_deploy_starts_in_a_group_of_its_own` now gets past the missing `SIGKILL` on Windows. Only `tests/test_deploy.py` changed, and it's uncommitted. The scripts are untouched, which `git diff --stat -- scripts/` confirms by printing nothing. I tested this on macOS by deleting `SIGKILL` to act like Windows. The actual Windows CI job hasn't run on it yet, so whether main goes green there is still to be seen.

**What changed in the test**
- Beside the `killpg` patch, the test now sets `signal.SIGKILL` to a stand-in value of 9 with `raising=False`. On Windows, where the attribute doesn't exist, it's added for the test and removed again by `monkeypatch.undo()`.
- The `killpg` stand-in now records the signal as well as the pid, and the `posix` case asserts `groups == [(4321, 9)]`. That still checks that the group is killed through `killpg`, that `taskkill` is never called, and that what the deploy said before the kill is kept. It now also checks which signal is sent.
- `import signal` went into the module's imports, and the test stays `portable` with both cases.

**The test failing first, then passing**
- **Bug reproduced:** I temporarily added `monkeypatch.delattr(signal, "SIGKILL")` without the patch. The `posix` case raised `AttributeError: module 'signal' has no attribute 'SIGKILL'` at `scripts/sdlc.py:5666`, the same error CI's Windows job gives (1 failed, 1 passed).
- **Fix proved:** with the patch added and `SIGKILL` still deleted, both cases passed. I then took the throwaway `delattr` out.
- **It can fail on the behaviour:** I changed `signal.SIGKILL` to `signal.SIGTERM` in `_kill_group()`. The `posix` case went red on its assertion, `[(4321, <Signals.SIGTERM: 15>)] == [(4321, 9)]`. I put the line back with Edit, and both cases passed again.

**Runs**
- The test by name: 2 passed.
- The `portable` tests in `tests/test_deploy.py`: 19 passed.
- `ruff check` and `ruff format --check` on the file both pass.

No `plan.md`, since this is Tier 1 and touches one file. Nothing went into `notes.md` and no `checks.md` was needed. The change doesn't alter any count or list the docs repeat, so no docs needed updating.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q "tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own"
$ uv run --group dev ruff check tests/test_deploy.py && uv run --group dev ruff format --check tests/test_deploy.py
$ uv run --group dev pytest -q -m portable tests/test_deploy.py
$ git diff --stat -- scripts/
```
