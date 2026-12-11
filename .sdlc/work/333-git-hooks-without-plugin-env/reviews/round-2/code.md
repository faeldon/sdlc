VERDICT: CHANGES

- CHANGE: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it.

## Notes

**What is left of the CHANGE above.** The line is repeated word for word, but most of it is now done:

- **Done:** the notes fetch, the update check, `GIT_LFS_SKIP_SMUDGE` and `_go_on()`'s own `git_env(over)` are now pinned.
- **Still open:** the landing's rebases. `test_each_git_call_keeps_its_overrides` pins where the dict is built and where `git_env()` receives it, but not the calls that pass it between the two.
- **How I checked:** I mutated the parsed source in memory, writing no file. The test still passed with `env=env` removed from both `_git_run()` calls in `landing._rebase_settling()` (about lines 3732 and 3738). It also passed with it removed from the `rebase --continue` call in `landing.cmd_resolve()` (about line 4082). Where the shell has `GIT_EDITOR=true`, the behaviour tests wouldn't notice either.
- **Fix:** also pin, per function, each call to `_git_run`, `_rebase_settling`, `_go_on` and `_git_env` with the override argument it passes. By reading the test, this also covers `_go_on(tree, env)` in core's `cmd_resolve()`, where changing the argument to `{}` would pass today.

**The other kept change is done.** A `{**os.environ, "GIT_EDITOR": "true"}` dict at any of the three named places no longer matches the pinned text in `GIT_OVERRIDES`.

**Nits**
- NIT: tests/test_adoption.py:533: `len(lines) >= 2` doesn't show that one line came from close's `pre-commit`, since two `post-checkout` firings would also pass; have each hook log its own name and assert both appear {tests S low}

My other round-1 nit, about an `os.environ` spread passed as an override, is addressed by the new test.

**Done well**
- The new test compares the override dicts as written, so it doesn't depend on what the shell running the suite has set.
- The `docs/REFERENCE.md` sentence tells a host plainly what its hooks now see.

**What I ran**
- `test_each_git_call_keeps_its_overrides` and `test_every_git_call_gets_git_env`, in the foreground: 2 passed.
- The in-memory mutation check described above.
- `build/round-2.gate.md` records PASS for `./round-check.sh`. That is round scope, so the whole suite is left to the landing's gate.
