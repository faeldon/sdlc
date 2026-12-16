Done. 396 is built and left uncommitted for the landing. The full gate passed with the wrapper on, and it made the suite 35% faster.

**What was built** (one slice, test first)
- **`tests/conftest.py`**: at import, on macOS only and unless `SDLC_TESTS_FORK_GIT=1`, it replaces `subprocess.Popen.__init__` on the class. A call qualifies if its argv is a list or tuple starting with the plain string `git`, it has no extra positional argument, and it passes none of the arguments that rule the fast path out (`cwd`, `preexec_fn`, `pass_fds`, `start_new_session`, `process_group`, `user`, `group`, `extra_groups`, `umask`, `shell`, `executable`, `close_fds`). Such a call gets the `git` its own `PATH` finds and `close_fds=False`. Every other call goes through exactly as given. The original `__init__` is read through `__wrapped__`, so importing the module twice still wraps it only once.
- **One departure from the Approach** (written into `plan.md`): git is found by a small POSIX lookup of its own (`_find_git()`), not by a kept `shutil.which`. `test_factory_agent.py` sets the shared `sys.platform` to `win32`, which sends `shutil.which` down its Windows branch, and it raises.
- **`tests/test_spawn_git.py`** (39 tests):
  - The fast path is taken for a plain call and for one started under `_Guarded`, proved by recording each `os.posix_spawn` call.
  - Each kind of call that must pass through reaches the original `__init__` unchanged: 14 arguments, 7 argv shapes, an extra positional argument, and no `PATH` in the process.
  - The `git` that runs is the one on the call's `PATH`, whether from `env` or from the process. A fake `git` added to a folder already on `PATH` is found.
  - A test that replaces `shutil.which`, or that sets the platform to `win32`, still gets a spawned git.
  - With the switch set, or on Linux or Windows, `__init__` stays the interpreter's own. A child process that imports the file twice ends up with one wrapper. One `portable` test pins the installed state for CI.
- **`docs/CONTRIBUTING.md`**, *The gate*: describes the wrapper and the `SDLC_TESTS_FORK_GIT` switch.

**Fixes on the way**
- My first full gate failed 4 tests:
  - **Round test selector:** `.sdlc/round-tests.py` crashed on my test calling `in_process._Guarded(...)` and `conftest._WHICH(...)`. It also counted the test file as starting a script because of `conftest.__file__` in an argv, and read `"status"` in `["git", "status"]` as the script's `status` command. I worked around all of these in the test file rather than changing the selector.
  - **Unused fixture:** one test took a fixture it never used; I removed it.
  - **Windows stand-in:** the `win32` test above; fixed by the lookup change.
  - **`test_machine` bash-timeout cases:** two cases failed because they read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, which my agent session exports. They fail the same with the wrapper off, so they predate this change. I unset both for the measurement runs.

**Measurement** (`notes.md`): four full gates at 7 workers, alternating off and on, plus one run that counted git starts.

| | Wall (mean) | Kernel time (mean) |
|---|---|---|
| Off | 773.9 s | 2,370 s |
| On | 501.9 s | 1,106 s |
| Reduction | 35.1% (the bar was 15%) | 53.4% |

208,708 of 209,246 git starts (99.7%) went through `posix_spawn`. Every run was green: 6,406 passed with the wrapper on, and 6,374 with it off, where 32 of the new tests skip.

**Left in `notes.md`** as unticked lines: the selector's `KeyError` bug, and the `test_machine` cases needing a `monkeypatch.delenv` of both timeout variables.

- UNTESTABLE: none

## Evidence

$ uv run --quiet --group dev pytest -q tests/test_spawn_git.py "tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows" tests/test_suite_shape.py tests/test_round_tests.py
$ SDLC_TESTS_FORK_GIT=1 uv run --quiet --group dev pytest -q tests/test_spawn_git.py
$ uv run --quiet --group dev pytest -q -m portable tests/test_spawn_git.py
$ uv run --quiet --group dev ruff check tests/conftest.py tests/test_spawn_git.py
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS SDLC_TESTS_FORK_GIT=1 /usr/bin/time -l uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 396 > /tmp/check396-off3.log 2>&1
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS SDLC_TESTS_FORK_GIT=0 /usr/bin/time -l uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 396 > /tmp/check396-on4.log 2>&1
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS SDLC_TESTS_FORK_GIT=0 PYTHONPATH=/tmp/spawncount396 PYTEST_ADDOPTS="-p spawncount396" uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 396 > /tmp/check396-count.log 2>&1
