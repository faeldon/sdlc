---
id: 396
slug: spawn-git-in-tests
tier: 1
impact: none
stage: shipped
created: 2026-12-16
opened: 2026-12-15T21:22Z
updated: 2026-12-16
shipped: 2026-12-16
idea: 2026-12-16-1
depends_on:
serves: none
origin: self
---

# 396 — Start git by posix_spawn in the test harness on macOS

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The suite starts about 209,000 git processes, nearly all of them from inside a pytest worker: a
test calls a `cmd_*` function or a step in process, and the script's `subprocess.run(["git", "-C",
<root>, …])` forks the worker itself. On macOS that fork is where the gate's time goes. Measured
on the base branch on 2026-12-16, at 7 workers with `--dist worksteal`, the runs alternated on one
machine:

| Run | Wall | Kernel time | Result |
|---|---|---|---|
| The suite as it is | 651 s, 678 s | 2,263 s, 2,227 s | 6,365 passed, 62 skipped |
| The same, git started by `os.posix_spawn` | 421 s, 436 s | 1,049 s, 1,067 s | one failure, the prototype's own (below) |

That is 35% off every gate, round and landing alike, with no test left out. 385 and 388 cut how
many git processes start (231,968 to 209,235); this cuts what each one costs. 393 tried to run
fewer tests in a round instead and gained 0.1%.

CPython's `Popen._execute_child` (3.12, the version the gate runs) starts a child by
`os.posix_spawn` only when the call's `executable` has a directory part and `close_fds` is false,
with no `cwd`, `preexec_fn`, `pass_fds`, `start_new_session`, `process_group`, `user`, `group`,
`extra_groups` or `umask`. The scripts call a bare `git` with the default `close_fds=True`, so
every start takes fork and exec. The prototype wrapped `subprocess.Popen.__init__` to give an
eligible `git` call an absolute `executable` and `close_fds=False`: 208,692 of the suite's 209,231
git starts qualified.

The prototype's one failure was `tests/test_update.py::test_hook_is_silent_when_it_can_t_tell`:
it looked git up through `shutil.which` at call time, and that test (with others in
`tests/test_update.py`, `tests/test_land.py`, `tests/test_retro.py` and `tests/test_windows.py`)
replaces `shutil.which` on the shared `shutil` module with a stand-in that takes one argument.

## Outcome

- On macOS, a `git` a test process starts through `subprocess` with none of the arguments above
  goes through `os.posix_spawn`. A test pins it for a plain `subprocess.run(["git", …])` and for
  one started while `tests/in_process.py`'s `_Guarded` stands in for `subprocess.Popen`, by
  recording the calls `os.posix_spawn` gets. The test fails if the fast path stops being taken,
  so a Python upgrade or an import reorder can't make the wrapper silently inert.
- Every other call is passed through exactly as it was given: a call with `cwd`, `preexec_fn`,
  `pass_fds`, `start_new_session`, `process_group`, `user`, `group`, `extra_groups`, `umask`,
  `shell`, its own `executable` or its own `close_fds`; an argv that isn't a list or tuple
  starting with the string `git`; any extra positional argument; an `env` with no `PATH`; and a
  `PATH` on which no `git` is found. A test pins each kind.
- The `git` that runs is the one the call's own `PATH` finds (`env["PATH"]` when the call gives
  an `env`, else the process's): a test puts a fake `git` first on a call's `PATH` and sees it
  run.
- With the environment switch set, and on any platform but macOS, `subprocess.Popen.__init__` is
  the interpreter's own. A `portable` test pins the second, so CI's Linux and Windows jobs run it.
- A test that replaces `shutil.which` still passes: the whole suite is green with the wrapper on.
- `./check.sh` passes.
- `notes.md` records the whole suite's wall and kernel time with the switch set and unset, at the
  same worker count, at least two runs each, alternated, with the count of git starts that took
  the fast path. The wall with the wrapper is at least 15% under the wall without it; if it
  isn't, the builder stops and says so instead of handing the change back as done.

## Affected

- **Area:** the test harness only.
- **Files & components:** `tests/conftest.py` (the wrapper, installed at import), a new test
  file for its pins, and `docs/CONTRIBUTING.md`'s *The gate*, which lists what `conftest.py`
  stands in and each of the suite's own switches.
- **Downstream:** every test that starts git in process, which is most of the suite, and so every
  gate on macOS: `./check.sh`, `round-check.sh`, the factory's round and landing gates, a
  builder's own runs. No host: nothing under `scripts/`, `plugins/`, `skills/`, `defaults/` or
  `templates/` changes.
- **Contracts:** none of the policy doc's. `tests/in_process.py`'s boundary (`_Guarded` refuses a
  script process outside the boundary set) must hold unchanged.

## Constraints

- The shipped scripts are not changed, and neither is any process a test starts as a child: a
  script run as a process (`uv run --script`, `sys.executable`) starts its own git by fork and
  exec as a host's does. So the usual path stays covered on macOS by every test that runs a
  script as a process, and on Linux and Windows by CI.
- The wrapper changes how a process starts and nothing else: the child's argv still begins with
  `git`, its environment and its standard streams are the call's, and it raises what the call
  would have raised.
- `close_fds=False` must hand git no descriptor it didn't get before. Python opens every
  descriptor non-inheritable (PEP 446), so only one a caller made inheritable on purpose could
  pass, and a call with `pass_fds` is left alone. Don't make any descriptor inheritable.
- Git only. Widening it to other programs is a separate change with its own measurement.
- `tests/conftest.py` is imported on Windows by the `portable` job: nothing at import may need
  `os.posix_spawn` to exist.
- Installing twice (a second import of the module) must not wrap the wrapper.

## Open questions

None. The prototype run answered whether the suite passes with git started this way, and which
calls qualify.

## Approach

In `tests/conftest.py`, at import, when `sys.platform == "darwin"` and `SDLC_TESTS_FORK_GIT` is
not `1`: keep the interpreter's `subprocess.Popen.__init__` and the real `shutil.which` in module
globals, and replace `subprocess.Popen.__init__` on the class itself with a wrapper. Patching the
method, not the name `subprocess.Popen`, is what makes it reach every subclass and every reference
taken earlier (`in_process._REAL_POPEN`, `_Guarded`, a test's own stand-in that calls the real
class) whatever the import order. The wrapper decides from its arguments alone: for an eligible
call (the Outcome's list) it resolves `git` on the call's `PATH` with the kept `which`, on every
call and with no cache, since a few `stat` calls are nothing beside a process start and a cache
keyed on `PATH` goes stale when a test adds a fake `git` to a folder already on it; then it sets
`executable` to that path and `close_fds=False` and calls the original. Anything else, and any
call it has a doubt about, goes to the original untouched.

The pins go in a new test file: the fast path is taken (recording `os.posix_spawn`, each call
still made), plain and under `_Guarded`; each kind of call that must pass through; the fake `git`
on a call's `PATH`; the switch; and the `portable` test that the method is the interpreter's own
off macOS. `docs/CONTRIBUTING.md`'s *The gate* gets the wrapper and its switch in the paragraph
that lists what `conftest.py` stands in. The measurement runs the suite as the gate does
(`uv run --quiet --group dev pytest -q -n <N> --dist worksteal`) with the switch set and unset in
turn, under `/usr/bin/time -l` or the like for kernel time, and goes in `notes.md`.
