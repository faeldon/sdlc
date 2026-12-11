---
id: 333
slug: git-hooks-without-plugin-env
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 333 — A host's git hooks run in the person's environment, not the plugin's own · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `git_env(over=None)` after `host_env()`; `env=git_env()` on `repo_root()`,
  `_git()`, `work_ignored()`, `_worktree()`'s `worktree add`, the `hash-object --stdin-paths`
  digest, `_status_entries()`, `_unmerged()`, `_unstaged()`, `_blocking()`, `_set_pending()`,
  `_go_on()` (`git_env(over)`), `_git_input()`, the `cat-file blob` read, `_git_err()`, the notes
  fetch (`git_env({"GIT_TERMINAL_PROMPT": "0"})`) and `cmd_inbox_commit`'s loop; `_git_env()`
  passes `git_env(env)`; `cmd_resolve()` holds `{"GIT_EDITOR": "true"}` alone. `host_env()`'s
  docstring names git (R9).
- `scripts/closing.py`: the `Close` commit's `git()` helper and loop, the cleanup's
  `check-ignore`, `_push()` (`sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"})`).
- `scripts/retro.py`: `_reader()`'s `show`, `cmd_retro_commit`'s loop.
- `scripts/updates.py`: `ls-remote` (`sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"})`).
- `plugins/factory/scripts/factory.py`: a pinned copy of `git_env`; `_git_call()`, the
  `hash-object`, `_conflicted()`'s `diff` and the `ls-files --stage` read take `git_env()`;
  `child_env()`'s docstring says git gets `git_env()` (R9).
- `plugins/factory/scripts/landing.py`: `_git_run()` reads `env` as overrides,
  `env=factory.git_env(env)` on both paths; its callers pass `{"GIT_EDITOR": "true"}`.
- `plugins/factory/scripts/autopilot.py`: `merge-base` takes `factory.git_env()`.
- `scripts/trackers/github.py`: unchanged, the one named exemption.
- `AGENTS.md`: the `host_env()` sentence names `git_env()` (R9).
- `docs/REFERENCE.md`: *The environment a host's command gets* says git, and its hooks, get it too.
- Tests: `tests/test_windows.py` (R1 new test, R2 pin), `tests/test_modules.py` (R3/R4/R8 static
  test, its floor 31, the git children found when built; R9 doc assertion), `tests/test_land.py`
  (R6/R7 behaviour test, beside the factory it loads), `tests/test_adoption.py` (R5 real hook).
- `scripts/closing.py`'s two `_close_commit` calls are kept to their old line count, since
  `test_close_is_a_sequence_of_named_steps` caps a function at 100 lines.

## Work order

1. **`git_env` and its copy.** R1's test and R2's pin go red; define `git_env` in `sdlc.py` and,
   source-identical, in `factory.py`. Green on those two tests.
2. **Every git child.** `test_every_git_call_gets_git_env` goes red listing every site; give each
   site its `git_env(...)` (core, bound modules, factory, landing, autopilot), moving each
   `{**os.environ, X}` to an override. Green, then the resolve, train, push and host-cases tests
   by name (R4).
3. **The factory by behaviour.** `test_the_factory_s_git_calls_get_git_env` (R6, R7): red before
   step 2's factory edits are in, green after.
4. **A real hook.** `test_a_git_hook_finds_the_persons_python` (R5): seen red by reverting
   `_git()`'s `env=` and the `Close` loop's, green with them.
5. **Docs.** The doc test asserts AGENTS.md names `git_env()`; red, then the AGENTS.md, `host_env`
   and `child_env` docstring edits.

## Tests

- R1: `tests/test_windows.py::test_git_env_is_host_env_with_its_overrides`.
- R2: `tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s`, extended.
- R3, R4 (no `os.environ`), R8: `tests/test_modules.py::test_every_git_call_gets_git_env`.
- R4 (each override pinned where it is set and where it reaches `git_env()`, and no `os.environ`
  beside a wrapper's overrides): `tests/test_modules.py::test_each_git_call_keeps_its_overrides`.
- R4 (values kept): `tests/test_resolve.py`, `tests/test_train.py`, `tests/test_host_cases.py`,
  `tests/test_push.py`, unchanged.
- R5: `tests/test_adoption.py::test_a_git_hook_finds_the_persons_python`.
- R6, R7: `tests/test_land.py::test_the_factory_s_git_calls_get_git_env`, and the memo tests
  unchanged.
- R9: `tests/test_modules.py::test_the_docs_point_to_the_parking_module`, extended.

## Rollback

`git revert` undoes all of it: the change writes no data, publishes nothing and renames nothing a
host points at. A host hook that started passing would fail again as before.
