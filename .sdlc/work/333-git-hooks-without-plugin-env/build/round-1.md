Every git call in both scripts now gets the person's environment. The one exception is the GitHub tracker's `git remote -v`, as the spec allows. So a host hook that runs a bare `python` gets the person's `python`, not the plugin's. Everything is left uncommitted. The full gate passed: 5439 tests, 55 skipped, ruff clean, and `claude plugin validate --strict` passed for both plugins.

**Plan:** I wrote `plan.md` after reading the code, then updated it where the build departed from it:
- R6's test is in `tests/test_land.py`, next to the factory module it loads.
- The static test's minimum count of git calls is 31, the number found when I built it.
- `closing.py`'s `_close_commit` was kept to its old line count because of the 100-line limit described under slice 2.

**Slices built:**
1. **`git_env` and its copy (R1, R2).** `git_env(over=None)` in `sdlc.py` is `host_env()` with the call's own values laid on top. `factory.py` has an identical copy, and a test fails if the two differ.
2. **Every git call (R3, R4, R8).** All 31 calls now pass `env=git_env(...)`, `sdlc.git_env(...)` or `factory.git_env(...)`. The values that were spread over `os.environ` are now passed as overrides:
   - `GIT_EDITOR=true` for resolve, `_go_on` and the landing's three rebases.
   - `GIT_TERMINAL_PROMPT=0` for the push, the notes fetch and `ls-remote`.
   - `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE` through `_git_env()`.

   `landing._git_run()` now treats its `env` as overrides, on both the text and binary paths. The first version pushed `_close_commit` to 102 lines, over the 100-line limit (`test_close_is_a_sequence_of_named_steps` failed), so I rewrapped those two calls.
3. **The factory, by behaviour (R6, R7).** The new test failed when I temporarily took `env=` out of `_git_call()` and `_git_run()` (git got `None`). It passes with them back.
4. **A real hook (R5).** The test failed when I temporarily took `env=` out of `new`'s worktree add and close's `Close` commit loop. Both hook lines then showed the plugin's uv environment path instead of the fake `python`. It passes with them back.
5. **Docs (R9).** AGENTS.md, the `host_env()` docstring and the `child_env()` docstring now name `git_env()`. The doc test failed before the edit.

**Tests added:**
- `test_git_env_is_host_env_with_its_overrides` (R1): with the plugin's own environment faked, `git_env()` equals `host_env()`; an override wins; `os.environ` is never changed; the person's own venv is kept.
- `test_the_copies_of_host_env_are_sdlc_s`, extended (R2): `factory.py`'s copy of `git_env` matches `sdlc.py`'s.
- `test_every_git_call_gets_git_env` (R3, R4, R8): every git call gets `git_env`, none passes `os.environ`, and there are no git command lists that aren't run where they're written. The GitHub tracker exemption is checked to be the only one, at least 31 calls are found, and `--no-verify` appears only twice, both in `cmd_resolve`.
- `test_the_factory_s_git_calls_get_git_env` (R6, R7): `_git()` with and without the memo, and `_git_run()` in text and binary mode, all hand git `git_env`; a read made twice under one memo still runs git once.
- `test_a_git_hook_finds_the_persons_python` (R5): run through `uv run --script` in a scratch repo, the `post-checkout` hook from `new` and the `pre-commit` hook from close's `Close` commit both reach the fake `python`.
- `test_the_docs_point_to_the_parking_module`, extended (R9): AGENTS.md names `git_env()`.

**Named tests run:** the R4 regression files and the two touched test modules (`test_resolve`, `test_train`, `test_host_cases`, `test_push`, `test_windows`, `test_modules`): 726 passed, 1 skipped, 1 failed. The failure was the 100-line limit, fixed and rerun green. The seven new and changed tests at the end: 7 passed.

**`notes.md`:** nothing left there.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 333
$ uv run --group dev pytest -q tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_land.py::test_the_factory_s_git_calls_get_git_env tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
