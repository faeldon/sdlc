- KEPT: test: C1: tests/test_modules.py: nothing fails if the `os.environ` spread comes back in the dict that resolve's or the landing's rebases pass as overrides, which would give their git hooks the plugin's `PATH` and `VIRTUAL_ENV` again
- KEPT: test: C2: tests/test_modules.py: R4's kept values are only partly tested; dropping `GIT_TERMINAL_PROMPT` from the notes fetch or update check, or `GIT_LFS_SKIP_SMUDGE`, goes unseen, as does a lost `GIT_EDITOR` where the shell already sets it

## Notes

- **The code is correct today.** Both kept changes are test gaps, not defects in the shipped code.
- **C1:** the static test inspects only the `env=` on the `subprocess` call, so it sees `git_env(env)` or `factory.git_env(env)` and never how `env` was built. That dict is built at `scripts/sdlc.py:6077` and at `landing.py:2184` and `3876`. The new factory behaviour test passes its own dict to `_git_run`, so it doesn't cover these callers either. One assertion on those dicts, or one behaviour test through these paths, is enough.
- **C2:**
  - A search of `tests/` finds `GIT_TERMINAL_PROMPT` asserted only for the push, in `tests/test_push.py:370`, and finds no mention of `GIT_LFS_SKIP_SMUDGE`.
  - This shell has `GIT_EDITOR=true`. R4's claim that a lost `GIT_EDITOR` would fail the existing resolve and train tests therefore doesn't hold in a session like this one.
- **What I ran:** `git status`, `git diff`, searches, and reads of the change folder, the test review and the start of the gate record (`PASS`, `./round-check.sh`, `Scope: round`).
- **Not run:** I ran no tests and no mutation. Both answers come from reading the code and tests.
