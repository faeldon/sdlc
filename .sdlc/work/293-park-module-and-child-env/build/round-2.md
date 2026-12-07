Round 2 changes only a test. `test_every_host_command_gets_child_env` now also checks how many arguments each `child_env()` call takes: one in `_run_check` and `_claude`, none in `_run_setup`, `_serve` and `shots`. A UI command given `SDLC_CPUS` now fails it, which closes the gap both reviewers found.

To see it fail, I made `_serve` call `child_env(2)` for one run. The test failed with "child_env() is given jobs in ['_serve']: they take no SDLC_CPUS", and I then restored `factory.py` from its backup. Its diff is the same as before the probe.

**Rework**
- KEPT (test, `tests/test_modules.py:693`): done.
  - `_given_child_env` now returns the `child_env(...)` call itself, or None.
  - The test counts each call's arguments by function. `SHARED_CHILDREN` (`_run_check`, `_claude`) must take one and `UNSHARED_CHILDREN` (`_run_setup`, `_serve`, `shots`) none; `HOST_CHILDREN` is the two sets together.
- Nit (code, `tests/test_modules.py:695`): the same change covers it, as it asks for the same argument check.

**Tests run:** `test_every_host_command_gets_child_env` and `test_one_env_builder` pass (2 passed). `ruff check` and `ruff format --check` are clean across the repo.

**`plan.md`:** R10's line in *Tests* now names the argument count.

**`notes.md`:** no change. The same two open items are still there.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_one_env_builder
$ git diff --stat plugins/factory/scripts/factory.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
