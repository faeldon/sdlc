---
id: 333
slug: git-hooks-without-plugin-env
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 333 — A host's git hooks run in the person's environment, not the plugin's own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. One builder for a git call's environment in core.** `scripts/sdlc.py` defines
   `git_env(over: dict[str, str] | None = None) -> dict[str, str]`, which returns `host_env()` with
   `over` laid on top. It returns a new dict on every call and is never cached, because `os.environ`
   and `sys.prefix` are read when it is called. `test_git_env_is_host_env_with_its_overrides`
   (`tests/test_windows.py`, marked `portable`) fakes a running virtual environment through
   monkeypatched `sys.prefix`/`sys.base_prefix` and `os.environ`, then checks three things. With no
   `over`, `git_env()` equals `host_env()`: it has no `PATH` entry under the fake prefix and no
   `VIRTUAL_ENV` naming it, and `GIT_DIR`, `HOME`, a person's own `VIRTUAL_ENV` and the order of the
   other `PATH` entries are as given. With `over={"GIT_EDITOR": "true"}`, that value wins over one
   already set. It never mutates `os.environ`. The test fails if `git_env` is missing or still
   passes the plugin's `bin` through.
2. **R2. The factory's copy, pinned.** `plugins/factory/scripts/factory.py` defines `git_env` with
   the same source as `sdlc.py`'s. `test_the_copies_of_host_env_are_sdlc_s` (`tests/test_windows.py`)
   also asserts `_function(factory, "git_env") == _function(SDLC_PY, "git_env")` and fails when the
   two differ. `landing.py` and `autopilot.py` call it as `factory.git_env(...)` and define no
   copy of their own.
3. **R3. Every git child takes it.** In `scripts/*.py` and `plugins/factory/scripts/*.py`, every
   `subprocess.run`/`Popen` whose argv is a list literal starting `"git"` passes as `env=` a call
   of `git_env(...)`, `sdlc.git_env(...)` or `factory.git_env(...)`. Today that covers `repo_root`
   and `_git`, `_git_env`, `_git_input`, `_git_err`, `_go_on`, `new`'s `worktree add`, the
   hash-object, status, diff and cat-file reads, the notes fetch, `release`'s helper, closing.py's
   `git()` helper, the `Close` commit loop, the cleanup check-ignore and `_push()`, retro.py's
   reads, updates.py's `ls-remote`, `factory._git_call()`, the factory's three direct reads,
   `landing._git_run()` and autopilot's `merge-base`. Also, no list literal starting `"git"` in
   those files is anything but such an argv, so an argv built in a variable and run elsewhere is
   caught. `test_every_git_call_gets_git_env` (`tests/test_modules.py`, `portable`) lists every
   miss as `file:line in function`. It fails today on all of them, and it fails if it finds fewer
   git children than the floor it states, set to today's count when the change is built. The one
   named exemption is `scripts/trackers/github.py`'s `remote -v`, which the test lists alone, by
   file and verb (see Design).
4. **R4. What each call set over the environment, it still sets.** These calls keep their values,
   now passed as `git_env`'s `over` rather than spread over `os.environ`:
   - `GIT_EDITOR=true`: resolve's rebase and `_go_on()`, and the landing's three rebases.
   - `GIT_TERMINAL_PROMPT=0`: the push, the notes fetch and the update check's `ls-remote`.
   - `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE=1`: `_base_tree()`.

   `test_every_git_call_gets_git_env` also asserts that no `env=` on a git child names
   `os.environ`. The existing tests of `resolve` (`tests/test_resolve.py`), the train's rebases
   (`tests/test_train.py`), `_base_tree()` and host cases (`tests/test_host_cases.py`) and the push
   (`tests/test_push.py`) pass unchanged. A lost `GIT_EDITOR` would leave a `rebase --continue`
   waiting on an editor and fail them.
5. **R5. A real hook finds the person's python.** `test_a_git_hook_finds_the_persons_python`
   (`tests/test_adoption.py`, skipped on Windows like 332's shebang test) does the following:
   - It builds a scratch repo, with a fake `python` in a `bin` that echoes `the-persons-python`,
     placed first on the `PATH` the script is started with through `uv run --script`. uv then puts
     its own environment's `bin` ahead of it.
   - Before `new --worktree`, it installs a `post-checkout` hook running
     `python -c 'import sys; print(sys.prefix)' >> <log>`.
   - After the test's own ship commit, it installs the same line as a `pre-commit` hook.
   - It runs `close 001`.

   It asserts that the log has at least two lines and that every line is `the-persons-python`:
   one line from `new`'s `worktree add`, one from close's `Close` commit. Without R3 the plugin's
   interpreter answers with its prefix and the test fails.
6. **R6. The factory's git calls, by behaviour.** `test_the_factory_s_git_calls_get_git_env`
   (`tests/test_modules.py` or `tests/test_land.py`) sets a fake prefix (R1's setup) and
   monkeypatches `subprocess.run` to record `env`. It checks two things and fails if either still
   receives `None` or `os.environ`:
   - `factory._git()`, with and without an open `git_memo()`, hands git an env equal to
     `factory.git_env()`.
   - `landing._git_run(root, ["rebase", "--continue"], env={"GIT_EDITOR": "true"})` hands git
     `factory.git_env({"GIT_EDITOR": "true"})`, the binary path included.
7. **R7. The memo keeps and forgets what it did.** `_git_call()`'s memo key stays
   `(root, kind, args)`, and `_git_class()` is unchanged. The existing memo tests (the 246/310/326
   tests in `tests/`) pass unchanged, and `test_the_factory_s_git_calls_get_git_env` asserts that a
   `keep` read made twice under one memo reaches `subprocess.run` once.
8. **R8. No hook is skipped that wasn't before.** `--no-verify` appears exactly twice across
   `scripts/` and `plugins/factory/scripts/`, both in `cmd_resolve()`'s aside commits, as today.
   `test_every_git_call_gets_git_env` counts it and fails at any other number.
9. **R9. The docs say it.** These texts name git calls as taking `git_env()`:
   - AGENTS.md's sentence on `host_env()` ("the environment without the plugin's own virtual
     environment that core's host commands get too (332)").
   - `host_env()`'s docstring in `sdlc.py`.
   - `child_env()`'s docstring, where "`take_markers()` still guards what this doesn't reach: git
     and its hooks" stays true and gains that git gets `git_env()`.

   The 293/332 doc test in `tests/test_modules.py` (the one asserting the docs name `host_env()`)
   also asserts that AGENTS.md names `git_env()`. It fails without the edit.

## Design

**Assumptions, checked in the code.**
- `host_env()` (`scripts/sdlc.py`:840) already strips exactly the plugin's own environment. When
  `sys.prefix == sys.base_prefix` it returns `os.environ` as it is, so a run outside a virtual
  environment changes nothing.
- 332 gave it to `_sh(...)` children and the scripts' reruns only. Every git child today passes no
  `env`, or `{**os.environ, …}`, at the sites R3/R4 name.
- `factory.py` already carries a pinned copy of `host_env` (`test_the_copies_of_host_env_are_sdlc_s`).
- `take_markers()` pops the loops' markers from `factory.py`'s own `os.environ` as `main()` starts,
  so `host_env()` there holds no marker.
- On POSIX, `subprocess` looks up `git` on the `PATH` of the `env` it is given. Git is never inside
  the plugin's virtual environment, so stripping that environment can't hide git.

**The piece.** `git_env(over=None)` is `{**host_env(), **(over or {})}`. It is defined once in
`sdlc.py` and once, as a pinned copy, in `factory.py`. It is a thin layer on `host_env()`, not a
third environment builder: it removes nothing `host_env()` keeps and adds only what its caller
names.

**The call sites.**
- *Core.* `_git()`, `_git_err()`, `_git_input()` and `repo_root()` pass `env=git_env()`.
- *Wrappers that set an override.* `_git_env(root, env, …)` passes `env=git_env(env)`, and
  `_base_tree()` is unchanged. `cmd_resolve()` holds `{"GIT_EDITOR": "true"}` instead of
  `{**os.environ, "GIT_EDITOR": "true"}`, and `_go_on(tree, over)` passes `env=git_env(over)`.
- *The other direct calls in `sdlc.py`.* The worktree add, the hash-object, status and diff reads,
  the cat-file and the notes fetch pass `git_env()`. The fetch passes `git_env({"GIT_TERMINAL_PROMPT": "0"})`.
- *Bound modules* (`closing.py`, `retro.py`, `updates.py`) call `sdlc.git_env(...)`. They get it
  through their live binding, so a test's stand-in reaches them. That covers closing.py's local
  `git()` helper, the `Close` commit loop at :791, the cleanup check-ignore and `_push()` (with
  `GIT_TERMINAL_PROMPT`).
- *Factory.* `_git_call()` passes `env=git_env()`, and its three direct reads (`hash-object`,
  `diff --diff-filter=U`, `ls-files --stage`) do the same. `landing._git_run(root, args, env=…)`
  now reads `env` as overrides and passes `env=factory.git_env(env)` on both its text and binary
  paths. The three landing callers pass `{"GIT_EDITOR": "true"}` rather than a spread of
  `os.environ`. Autopilot's `merge-base` passes `factory.git_env()`.

**Every call, not only those that fire hooks.** Git runs hooks from reads as well as writes:
`core.fsmonitor` set to a hook script runs on any command that reads the index (status, diff,
ls-files), and `reference-transaction` runs on every ref update, `update-ref` and
`branch --show-current`'s neighbours included. No fixed list of verbs is safe. A rule of "every
call" is also the only one a static test can check without a classifier that itself drifts.

**The factory takes `git_env()`, not `child_env()`.** `child_env()` is for host commands and
agents. It adds `SDLC_CPUS` semantics, and its marker-stripping is redundant here because
`take_markers()` has already emptied `os.environ` of them. `test_every_host_command_gets_child_env`
already exempts git children, and still does.

**The memo.** The key stays environment-free. Within one process, `git_env()` gives the same
answer for every call, since `os.environ` and `sys.prefix` don't move. The memo opens and empties
within one command (`git_memo()`), so no answer outlives an environment.

**The tracker exemption.** `scripts/trackers/github.py` runs `git remote -v`, which reads config
only and fires no hook. A tracker never imports `sdlc.py`, and only `trackers/command.py` keeps a
`host_env` copy. A third pinned copy for one config read costs more than it protects, so the test
names this call as its only exemption. If the person would rather have no exemption, see the
questions.

**Cost.** `host_env()` copies the environment and normalises the `PATH` entries per call, a few
microseconds against a git process's milliseconds. Caching it is not worth the risk of a stale
environment in tests that monkeypatch it.

**Windows.** `host_env()` already handles `nt` (`;`, `Scripts`, any case), pinned by 332's tests.
`git_env()` adds no platform code, no subprocess and no new text-mode run, and every `encoding=`
stays as it is.

### Boundaries

- **Always:** every git child of either script takes `git_env()`, with the call's own overrides
  over it. The argv, the arguments, the output read and the exit handling are untouched.
- **Ask first:** extending this to the trackers (a third pinned copy), or to the test helpers'
  own git calls, which are not the plugin's.
- **Never:** a `--no-verify` added, a `-c core.hooksPath` or any other argv change, a git call
  given `child_env()`, `os.environ` mutated in place, or the memo's key or classes changed.

## Contracts touched

- **"Never write `main` into a git call"** (`test_no_git_call_names_main_itself`): no argv changes,
  so the test sees the same calls.
- **"Every git step is one git refuses when something would be lost"** (closing): the steps, their
  order and their refusals are unchanged. Only the environment the hooks see changes. A hook that
  failed only because of the plugin's interpreter now passes. A hook that fails on its own merits
  still stops close, as it should.
- **The git memo (310, 326):** `_git_class()`, the key and `_git_forget()` before a write are
  untouched (R7).
- **`child_env()` and `host_env()` as the environment builders (293, 332;
  `test_one_env_builder`):** `git_env()` is defined on `host_env()` and adds only overrides. It
  defines no `share_env` or `agent_env`, so that test holds. AGENTS.md is updated to name it (R9).
  This sharpens the rule rather than changing it: git children gain the environment host commands
  already get.
- **"The scripts run on Windows":** no top-level platform import, no `shell=True`, every
  `encoding=` kept. The new static and unit tests are `portable`.
- **`take_markers()`:** git and its hooks still never see a loop's marker, because `git_env()`
  reads the popped `os.environ`.
- **`[review] sensitive` (`closing.py`, `landing.py`):** both are edited only at their git calls'
  `env=`, and `_git_run`'s `env` parameter is redefined as overrides. Its three callers are the
  only ones (grep in the plan), so the review sees the whole blast radius.

No invariant in AGENTS.md needs to change.

## Alternatives rejected

- **Only the calls that can fire a hook.** `core.fsmonitor` and `reference-transaction` make
  reads and ref updates hook-firing, so any list of verbs is wrong for some host. A test can't tell
  the two kinds apart without a classifier that drifts.
- **Strip the plugin's environment from `os.environ` once in `main()`.** It is one line, but a
  static test can't see it. Tests and the board reload load `sdlc.py` in-process without `main()`,
  so their git calls would keep the plugin's environment unseen. And it changes the environment
  for everything the process does, `uv run` of its own script included.
- **`child_env()` for the factory's git calls.** It brings `SDLC_CPUS` semantics git has no use
  for. Its marker-stripping is already done by `take_markers()`, and it would blur the line 293
  drew between host commands and git.
- **`-c core.hooksPath=…` or a wrapper `python` shim.** Either changes the argv or the person's
  hooks. The intent's constraints forbid both.
- **A third pinned `host_env` copy in `trackers/github.py`.** It is one config read that fires no
  hook, and the exemption is named in the test, where a second git call there would fail it.
- **Caching `git_env()`.** Microseconds saved, and tests that monkeypatch the environment would
  read a stale copy.

## Verification

- `./check.sh`: ruff clean, ruff format clean, pytest green (the new tests are
  `test_git_env_is_host_env_with_its_overrides`, `test_every_git_call_gets_git_env`,
  `test_the_factory_s_git_calls_get_git_env`, `test_a_git_hook_finds_the_persons_python`, and the
  extended `test_the_copies_of_host_env_are_sdlc_s` and doc test), and
  `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q -m portable`: the static and unit tests pass, as CI's Windows job
  runs them.
- `uv run --group dev pytest tests/test_adoption.py::test_a_git_hook_finds_the_persons_python -q`:
  passes. Reverting `_git()`'s or the `Close` loop's `env=` makes it fail, with the log showing a
  `.../uv/...` prefix.
- **The person's:** on a host whose `pre-commit` (or `pre-push`) hook calls a bare `python` that
  needs the host's packages, run `/sdlc:ship` and `/sdlc:close` through the installed plugin, and
  if `sdlc-factory` is installed, a factory landing. Healthy means the hook runs and passes as it
  does in the person's shell, with no refusal naming the hook.

