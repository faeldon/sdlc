VERDICT: PASS

I found no Critical or Required problems. The wrapper changes only how a bare `git` call starts. Every call the Outcome lists is passed through as given, and `tests/test_spawn_git.py` has a pin for each.

## Notes
- Correctness: each Outcome item has code and a test that would fail without it.
  - The fast path is pinned by recording `os.posix_spawn`, both plain and under `_Guarded`.
  - Each pass-through kind is pinned by standing in `_REAL_INIT`.
  - A fake `git` first on a call's `PATH` is pinned for both the call's `env` and the process's `PATH`. A `git` added to a folder already on `PATH` is found, so there is no stale cache.
  - A second install does not wrap the wrapper, pinned in process and in a child interpreter that imports `conftest.py` twice.
  - The off-macOS and switch-set cases are pinned, and the live-state pin is marked `portable`.
  - `os.posix_spawn` is not needed at import, so Windows is safe.
- The custom `_find_git` instead of `shutil.which` departs from the plan's Approach, and the plan says why. `test_factory_agent.py` sets `sys.platform` to `win32`, and a test pins that case.
- The measurement in `notes.md` meets the 15% bar: wall is 35.1% under, with two alternated runs each and 99.7% of git starts taking the fast path.
- The gate record at `build/round-1.gate.md` is PASS.
- I ran no tests; I read the diff and the gate record.
- Done well:
  - The wrapper decides from its arguments alone and falls back to the original on any doubt.
  - The patch is on the class method, so it reaches every subclass and every earlier reference.
  - The notes record the unrelated failures in `test_machine` and the `round-tests.py` bug rather than hiding them.

- NIT: docs/CONTRIBUTING.md:107: the paragraph's last sentence, "`pyproject.toml` only gives the tests an", now sits on a line well over the width of the lines around it, because the new text was inserted mid-paragraph. Rewrap it. {style S low}
- NIT: tests/test_spawn_git.py:187: `test_a_child_importing_conftest_twice_wraps_once_or_not_at_all` has a `module` that is `"first"` only on macOS. It is easy to misread, so a one-line comment saying "the first import's module holds the wrapper" would help. {docs S low}
