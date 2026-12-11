# Plan

> Tier 1, written because the Approach touches three test files. Tests only; no script changes.

## Files to change

- `tests/test_modules.py`: `GIT_PASSED`, `GIT_PASSED_AT`, `_passed()` and
  `test_each_override_is_passed_where_it_is_set`, beside 333's
  `test_each_git_call_keeps_its_overrides`, reusing its `GIT_OVERRIDES`, `GIT_FORWARDERS` and
  `_tree()`.
- `tests/test_resolve.py`, `tests/test_train.py`: an autouse fixture setting `GIT_EDITOR=false`.

## Work order

1. The static table: every call that passes overrides (`env=` on `subprocess.run` given
   `git_env(<value>)`, `env=` on `_git_run`, the overrides argument of `_git_env`, `_go_on` and
   `_rebase_settling`, and `git_env()`'s own argument), function by function, read from the AST
   and compared exactly to `GIT_PASSED`. A name passed must be either a forwarder's parameter, or a
   local bound once to the dict `GIT_OVERRIDES` pins for that function and read only where it is
   passed (so `env.clear()` or a second `env = {}` fails). Covers every site the intent names,
   variables passed through included, so no behavioural `subprocess.run` patch was needed (step 2
   of the Approach).
2. The editor: `GIT_EDITOR=false` in the two files that drive a real `rebase --continue`.

## Tests

- `test_each_override_is_passed_where_it_is_set`: each site of the Outcome's first bullet.
- `tests/test_resolve.py`, `tests/test_train.py` under the failing editor: the Outcome's second
  bullet.

## Rollback

`git revert` undoes it all: nothing written outside the repo.
