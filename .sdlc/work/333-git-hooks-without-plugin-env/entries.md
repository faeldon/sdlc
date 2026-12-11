# 333-git-hooks-without-plugin-env — entries

## [2026-12-11-3] [idea] Pin the override each landing rebase passes on to git

Left undone by 333-git-hooks-without-plugin-env, carried forward when it landed: code: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it.
See .sdlc/work/333-git-hooks-without-plugin-env/notes.md in its commit.
Raised 2026-12-11.
