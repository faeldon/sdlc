I've built change 420 and left it uncommitted. The full check passes: 6426 tests passed, 76 skipped, and ruff and plugin validation are clean.

It's Tier 1 and touches two test files, so there's no `plan.md`. No production code changed.

**Slice 1: git's background gc is off in every test.** In `tests/conftest.py`, `git_identity()` now adds `[gc] auto = 0` and `[maintenance] auto = false` to the session's global git config, and its docstring says why. Every scratch repo and every child process a test starts reads that config.

**Slice 2: a failing git call now shows git's message.** `tests/conftest.py` has a new `pytest_runtest_makereport` hook. When a test fails on a `subprocess.CalledProcessError`, the hook adds a report section titled ``output of `<command>` `` holding git's captured stderr, or stdout when stderr is empty. Bytes output is decoded first. The hook only adds a section and never changes a test's outcome. The 46 `_git` helpers are unchanged.

**Tests added**, in the new `tests/test_git_harness.py`, all marked `portable` so they also run on Windows:
- `test_no_scratch_repo_runs_git_automatic_gc_or_maintenance`: a child `git config --get` in a fresh repo reads `gc.auto` as `0` and `maintenance.auto` as `false`.
- `test_a_failing_git_calls_report_carries_gits_message`: a real failing `git rev-parse HEAD` produces a report that is still failed and contains "not a git repository" and the command.
- `test_the_report_shows_stdout_when_stderr_is_empty_and_decodes_bytes`: stdout is used when stderr is empty, and bytes are decoded rather than printed as `b'…'`.
- `test_the_hook_adds_nothing_to_any_other_report`: a passing test, a different exception, or a process error with nothing captured adds no section.

All four failed before the code was written, for the expected reasons: the hook didn't exist and `gc.auto` wasn't set. I also ran a throwaway failing test, since deleted, and pytest's real output showed the section ``output of `git rev-parse HEAD` `` with `fatal: not a git repository …`. That run isn't in the Evidence below.

**Named runs:** `test_git_harness.py`, `test_spawn_git.py` and `test_suite_shape.py` gave 48 passed. Ruff check and format are clean on both files. I ran the full check because conftest reaches every test.

Nothing was added to `notes.md`, and I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_git_harness.py tests/test_spawn_git.py tests/test_suite_shape.py
$ uv run --group dev ruff check tests/conftest.py tests/test_git_harness.py && uv run --group dev ruff format --check tests/conftest.py tests/test_git_harness.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 420
```
