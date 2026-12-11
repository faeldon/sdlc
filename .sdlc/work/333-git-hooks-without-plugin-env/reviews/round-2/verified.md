- KEPT: code: C1: tests/test_modules.py: no test pins that the landing's rebases hand `GIT_EDITOR` on to git; `env=env` can be dropped from `_git_run()` in `_rebase_settling()` (landing.py:3732 and 3738) or in `cmd_resolve()` (landing.py:4082) and the static tests still pass
- KEPT: test: C2: tests/test_modules.py: the same gap as C1, so one fix covers both: pin the override each landing rebase call passes to `_git_run()` and `_rebase_settling()`, or assert the env git receives with `GIT_EDITOR=false` set around it

## Notes

- **What's left to fix:** only the landing's rebase calls. The rest of each change's text is already done: `test_each_git_call_keeps_its_overrides` pins the notes fetch, the update check's `ls-remote`, `_base_tree()`'s two values and `_go_on()`'s `git_env(over)`.
- **Why the gap is real:** that test records only dict literals holding a `GIT_*` key and `git_env(...)` calls given an argument. Removing `env=env` from a `_git_run()` call changes neither, and `env` is optional on `_git_run()`. The new test in `tests/test_land.py` passes its own dict to `_git_run()`, so it doesn't cover these callers. This shell has `GIT_EDITOR=true`, which would hide the loss from the behaviour tests here.
- **The code is correct today:** all three calls pass `env=env`. This is a test gap, not a defect.
- **What I ran:** `git status`, `git diff`, `grep`, `printenv GIT_EDITOR` and reads of the change folder, the round records and the landing code.
- **Not run:** I ran no tests and no mutations. The `code` and `test` reviewers report in-memory mutations confirming the gap, and my reading of the test agrees.
- **Unsure:** whether the existing train and resolve tests would catch a lost `GIT_EDITOR` on a machine that doesn't set it. Running them with the call mutated and `GIT_EDITOR` unset would settle it. Either way, they don't catch it in a shell like this one.
