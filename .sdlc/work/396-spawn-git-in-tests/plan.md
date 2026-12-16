# Plan

> How 396 is built: the files, the order, the tests. Tier 1, written because the Approach touches
> three files.

## Files to change

- `tests/conftest.py`: `_spawn_git()`, the wrapper of `subprocess.Popen.__init__`, and
  `_install()`, called at import. It keeps the interpreter's `__init__` (`_REAL_INIT`, read
  through `__wrapped__` so a second import never wraps the wrapper). Git is found by
  `_find_git()`, a POSIX lookup of its own, not the kept `shutil.which` the Approach names:
  `test_factory_agent.py` sets `sys.platform` to `win32` on the shared `sys`, and `shutil.which`
  then takes its Windows branch and raises. Reused: CPython's own `posix_spawn` path in `Popen._execute_child`, which takes an
  eligible call once `executable` has a directory part and `close_fds` is false.
- `tests/test_spawn_git.py`: the pins.
- `docs/CONTRIBUTING.md`, *The gate*: the wrapper and `SDLC_TESTS_FORK_GIT` beside the other
  stand-ins `conftest.py` makes.

## Work order

1. The fast path: a plain `subprocess.run(["git", …])`, and one through `in_process._Guarded`,
   reach `os.posix_spawn` (recorded, still made). Then the wrapper.
2. Pass-through: each kind of call the Outcome lists reaches `_REAL_INIT` exactly as given
   (recorded by standing in `conftest._REAL_INIT`).
3. `PATH`: a fake `git` first on the call's `env["PATH"]`, and on the process's, is the one run.
4. Install: the switch and a platform other than macOS leave `__init__` the interpreter's
   (`_install()` given each, and a child interpreter importing `conftest.py` with the switch
   set); a second install keeps one wrapper; the `portable` pin of the live state.
5. Docs, then the measurement into `notes.md`.

## Tests

All in `tests/test_spawn_git.py`: the fast-path pins (Outcome 1), the pass-through pins
(Outcome 2), the `PATH` pins (Outcome 3), the install pins (Outcome 4). Outcome 5 is the whole
suite green with the wrapper on; Outcome 7 is the measurement in `notes.md`.

## Rollback

Nothing outside the tree: `git revert` undoes it all.
